# Runs INSIDE the Composio workbench (needs its proxy_execute helper).
# Usage in one workbench cell:
#   import requests; MODE='post'   # or 'insights'
#   exec(requests.get('https://raw.githubusercontent.com/semogabergunaid/semogaberguna-studio/main/stillbelieve/bin/ig.py').text)
# Prints exactly one line: RESULT {json}
import json, os, io, time, contextlib, datetime as dt, requests

UID = '17841456636079329'
RAW = 'https://raw.githubusercontent.com/semogabergunaid/semogaberguna-studio/main/stillbelieve/queue.json'
ST = '/mnt/files/sb_state.json'
UTC = dt.timezone.utc


def px(method, ep, q=None, body=None):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):  # proxy helper prints verbose schema dumps
        r, e = proxy_execute(method, '/v23.0' + ep, 'instagram', query_params=q, body=body)
    if e:
        return None, str(e)[:300]
    r = dict(r) if r is not None else {}
    if 'error' in r and r['error']:
        return None, json.dumps(r['error'])[:300]
    return r, None


def load_state():
    try:
        return json.load(open(ST))
    except Exception:
        return {'done': []}


def save_state(s):
    os.makedirs(os.path.dirname(ST), exist_ok=True)
    json.dump(s, open(ST, 'w'))


def out(obj):
    print('RESULT ' + json.dumps(obj, ensure_ascii=False))


def ts(s):
    return dt.datetime.fromisoformat(s.replace('Z', '+00:00'))


def create(item, trial):
    body = {'media_type': 'REELS', 'video_url': item['video_url'], 'caption': item['caption'],
            'cover_url': item['cover_url'], 'share_to_feed': True, 'is_ai_generated': True}
    if trial:
        body['trial_params'] = {'graduation_strategy': 'SS_PERFORMANCE'}
    r, e = px('POST', f'/{UID}/media', body=body)
    if e and trial:
        return create(item, False)
    return (r or {}).get('id'), trial, e


def finish(st, item, mid):
    st['done'] = (st.get('done', []) + [item['id']])[-60:]
    st.pop('cur', None)
    save_state(st)
    v, _ = px('GET', f'/{mid}', {'fields': 'is_ai_generated,permalink'})
    v = v or {}
    return {'id': item['id'], 'status': 'posted', 'media_id': mid,
            'posted_at': dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).isoformat(timespec='seconds'),
            'trial': st.get('trial', False), 'ai_label': v.get('is_ai_generated'), 'permalink': v.get('permalink')}


def run_post():
    q = requests.get(RAW, params={'t': int(time.time())}, timeout=30).json()
    st = load_state()
    now = dt.datetime.now(UTC)
    missed, due = [], None
    for it in sorted(q, key=lambda i: i['slot']):
        if it.get('status') != 'approved' or it['id'] in st.get('done', []):
            continue
        s = ts(it['slot'])
        if s < now - dt.timedelta(hours=6):
            missed.append(it['id'])
        elif s <= now + dt.timedelta(minutes=20) and due is None:
            due = it
    if due is None:
        return out({'action': 'none', 'missed': missed})
    cur = st.get('cur')
    if not cur or cur.get('id') != due['id']:
        f, _ = px('GET', f'/{UID}', {'fields': 'followers_count'})
        cid, trial, e = create(due, (f or {}).get('followers_count', 0) >= 1000)
        if not cid and e and ('is_transient' in e and 'True' in e or '"is_transient": true' in e):
            return out({'action': 'pending', 'note': f'transient error, retry: {e[:120]}'})
        if not cid:
            return out({'action': 'failed', 'patch': {'id': due['id'], 'status': 'failed', 'error': e}, 'missed': missed})
        cur = st['cur'] = {'id': due['id'], 'cid': cid, 'tries': 1}
        st['trial'] = trial
        save_state(st)
    t0 = time.time()
    while time.time() - t0 < 140:
        c, e = px('GET', f"/{cur['cid']}", {'fields': 'status_code'})
        code = (c or {}).get('status_code')
        if code == 'PUBLISHED':  # published by an earlier run whose result was lost
            m, _ = px('GET', f'/{UID}/media', {'fields': 'id', 'limit': '1'})
            return out({'action': 'posted', 'patch': finish(st, due, m['data'][0]['id']), 'missed': missed})
        if code == 'FINISHED':
            if cur.get('pub'):
                return out({'action': 'pending', 'note': 'publish already attempted; waiting'})
            cur['pub'] = True
            save_state(st)
            p, e = px('POST', f'/{UID}/media_publish', body={'creation_id': cur['cid']})
            if p and p.get('id'):
                return out({'action': 'posted', 'patch': finish(st, due, p['id']), 'missed': missed})
            return out({'action': 'pending', 'note': f'publish error: {e}'})
        if code in ('ERROR', 'EXPIRED'):
            if cur['tries'] >= 2:
                st.pop('cur', None)
                save_state(st)
                return out({'action': 'failed', 'patch': {'id': due['id'], 'status': 'failed', 'error': code}, 'missed': missed})
            cid, trial, e = create(due, False)
            cur.update(cid=cid, tries=cur['tries'] + 1, pub=False)
            save_state(st)
        time.sleep(10)
    return out({'action': 'pending', 'id': due['id']})


def run_insights():
    f, _ = px('GET', f'/{UID}', {'fields': 'followers_count,media_count'})
    m, _ = px('GET', f'/{UID}/media', {'fields': 'id,timestamp,media_product_type,permalink', 'limit': '100'})
    rows = []
    for it in (m or {}).get('data', []):
        if it.get('media_product_type') != 'REELS':
            continue
        r, _ = px('GET', f"/{it['id']}/insights",
                  {'metric': 'views,reach,saved,shares,comments,total_interactions,ig_reels_avg_watch_time'})
        vals = {d['name']: d['values'][0]['value'] for d in (r or {}).get('data', [])}
        rows.append({'media_id': it['id'], 'timestamp': it['timestamp'], **vals})
    out({'followers': (f or {}).get('followers_count'), 'reels': rows})


ME = 'stillbelieve.daily'


def run_comments():
    """Unanswered comments on reels from the last 7 days."""
    m, _ = px('GET', f'/{UID}/media', {'fields': 'id,timestamp,caption', 'limit': '20'})
    since = dt.datetime.now(UTC) - dt.timedelta(days=7)
    todo = []
    for it in (m or {}).get('data', []):
        if ts(it['timestamp'].replace('+0000', '+00:00')) < since:
            continue
        c, _ = px('GET', f"/{it['id']}/comments",
                  {'fields': 'id,text,username,timestamp,replies{username}', 'limit': '50'})
        for cm in (c or {}).get('data', []):
            if cm.get('username') == ME:
                continue
            if any(r.get('username') == ME for r in cm.get('replies', {}).get('data', [])):
                continue
            todo.append({'comment_id': cm['id'], 'media_id': it['id'], 'user': cm.get('username'),
                         'text': cm.get('text', '')[:300], 'reel_caption': (it.get('caption') or '')[:200]})
    out({'comments': todo[:25]})


def run_reply():
    """REPLIES = [{'comment_id': ..., 'message': ...}] must be defined before exec."""
    done = []
    for r in REPLIES[:25]:
        p, e = px('POST', f"/{r['comment_id']}/replies", body={'message': r['message'][:300]})
        done.append({'comment_id': r['comment_id'], 'ok': bool(p and p.get('id')), 'err': e})
    out({'replied': done})


{'post': run_post, 'insights': run_insights, 'comments': run_comments, 'reply': run_reply}[MODE]()
