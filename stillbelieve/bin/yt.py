# Runs INSIDE the Composio workbench (needs run_composio_tool / upload_local_file / proxy_execute). Direct YouTube Shorts upload
# for what Buffer can't post (Buffer allows ~2 YouTube posts per rolling 24 h): the 07:00 reel and any failed Buffer post.
# Usage, one cell:  import requests, time; JOBS=<output of `xpost.py ytjobs`>; MODE='upload'
#                   exec(requests.get('https://raw.githubusercontent.com/semogabergunaid/semogaberguna-studio/main/stillbelieve/bin/yt.py', params={'t': int(time.time())}).text)
#   MODE='stats'; IDS=['videoId', ...]  -> views/likes/comments for directly uploaded Shorts
#   MODE='label'; IDS=`xpost.py ytpending`  -> retry the AI label on uploads whose label failed
# Prints exactly one line: RESULT {json}.  Mark each result with: xpost.py mark <id> youtube yt:<video_id>  (or error:directN:<reason>)
import json, io, contextlib, requests


def out(o):
    print('RESULT ' + json.dumps(o, ensure_ascii=False))


def quiet(fn, *a, **k):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        return fn(*a, **k)


def upload(job):
    path = f"/tmp/{job['id']}.mp4"
    with open(path, 'wb') as fh:
        fh.write(requests.get(job['video_url'], timeout=120).content)
    up, e = quiet(upload_local_file, path)
    if e:
        return {'id': job['id'], 'error': f'stage: {str(e)[:120]}'}
    d = up.get('data', up) if isinstance(up, dict) else {}
    key = d.get('s3key') or d.get('key')
    if not key:
        return {'id': job['id'], 'error': f'stage: no s3key {str(up)[:120]}'}
    r, e = quiet(run_composio_tool, 'YOUTUBE_MULTIPART_UPLOAD_VIDEO', {
        'title': job['yt_title'][:100], 'description': job['text'][:4900], 'categoryId': '27', 'privacyStatus': 'public',
        'tags': ['trivia', 'fun facts', 'quiz', 'did you know'],
        'videoFile': {'name': job['id'] + '.mp4', 'mimetype': 'video/mp4', 's3key': key}})
    txt = json.dumps(r)[:4000] if r else ''
    if e or not r or not r.get('successful', True):
        return {'id': job['id'], 'error': ('quota' if 'quota' in (str(e) + txt).lower() else 'upload') + ': ' + (str(e) or txt)[:140]}
    data = r.get('data', {})
    vid = data.get('id') or (data.get('response_data') or {}).get('id') or (data.get('video') or {}).get('id')
    if not vid:
        return {'id': job['id'], 'error': f'no video id: {txt[:140]}'}
    # AI disclosure + not made for kids (owner rule: AI label always on)
    return {'id': job['id'], 'video_id': vid, 'url': f'https://www.youtube.com/shorts/{vid}', 'ai_label': label(vid)}


def label(vid):
    """AI disclosure (containsSyntheticMedia) + not made for kids. Read quota is often exhausted on this connection: False = retry later."""
    s, e = quiet(proxy_execute, 'PUT', '/videos', 'youtube', query_params={'part': 'status'},
                 body={'id': vid, 'status': {'privacyStatus': 'public', 'selfDeclaredMadeForKids': False, 'containsSyntheticMedia': True}})
    d = (s or {}).get('data') if isinstance(s, dict) else None
    return bool(isinstance(d, dict) and d.get('id') == vid and (d.get('status') or {}).get('containsSyntheticMedia') is True and not e)


if MODE == 'upload':
    out({'results': [upload(j) for j in JOBS[:1]]})
elif MODE == 'label':   # IDS = ['videoId', ...] uploaded earlier with ai_label false
    out({'labels': [{'video_id': v, 'ai_label': label(v)} for v in IDS]})
elif MODE == 'stats':
    r, e = quiet(run_composio_tool, 'YOUTUBE_GET_VIDEO_DETAILS_BATCH', {'id': IDS, 'parts': ['statistics']})
    rows = []
    for it in ((r or {}).get('data', {}) or {}).get('items', []):
        st = it.get('statistics', {})
        rows.append({'video_id': it['id'], 'views': int(st.get('viewCount', 0)), 'likes': int(st.get('likeCount', 0)), 'comments': int(st.get('commentCount', 0))})
    out({'stats': rows, 'error': str(e)[:200] if e else None})
