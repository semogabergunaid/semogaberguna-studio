"""Append the 21 week-3 items to stillbelieve/queue.json (status awaiting_approval). Run from repo root:
python3 pipeline/w3/queue_items.py            (idempotent: replaces existing w3-* items)
Needs stillbelieve/scores-w3.json (creative scores) and the final MP4s in reels/w3/."""
import json, subprocess
RAW = 'https://raw.githubusercontent.com/semogabergunaid/semogaberguna-studio/main/'
items = json.load(open('pipeline/w3/items.json'))
scores = json.load(open('stillbelieve/scores-w3.json'))['reels']
cred = json.load(open('pipeline/films/sb/media/credits.json'))
q = [i for i in json.load(open('stillbelieve/queue.json')) if not i['id'].startswith('w3-')]


def media_of(spec):
    m = set()
    for p in spec['plan']:
        for k in ('media', 'img'):
            if isinstance(p.get(k), str) and p[k].endswith('.jpg'): m.add(p[k])
    for k in ('hookImg',):
        if spec['meta'].get(k): m.add(spec['meta'][k])
    if spec['end'].get('media'): m.add(spec['end']['media'])
    return sorted(m)


for it in items:
    spec = json.load(open(f"pipeline/w3/spec/{it['id']}.json"))
    mp4 = f"reels/w3/{it['id']}.mp4"
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4],
                               capture_output=True, text=True).stdout)
    credits = []
    for f in media_of(spec):
        c = cred.get(f[:-4])
        if c and c['lic'] != 'PD/CC0':
            credits.append(f"{c['title'].replace('File:', '')} — {c['artist'].strip()} — {c['lic']} — {c['page']}")
    q.append({
        'id': it['id'], 'title': it['title'], 'format': it['format'], 'topic': it['topic'], 'angle': it['angle'],
        'slot': it['slot'], 'duration_s': round(dur, 1),
        'video_url': RAW + mp4, 'cover_url': RAW + f"covers/w3/{it['id']}.jpg",
        'caption': it['caption'], 'yt_title': it['yt_title'],
        'topic_score': it['topic_score']['total'], 'score': scores[it['id']]['total'],
        **({'ab_test': it['ab_test']} if it.get('ab_test') else {}),
        **({'series': it['series']} if it.get('series') else {}),
        'credits': credits, 'status': 'awaiting_approval'})
q.sort(key=lambda i: i['slot'])
ids = [i['id'] for i in q]; slots = [i['slot'] for i in q]
assert len(ids) == len(set(ids)), 'duplicate ids'
assert len(slots) == len(set(slots)), 'duplicate slots'
for i in q:
    if i['id'].startswith('w3-'):
        assert len(i['yt_title']) <= 60 and i['yt_title'].endswith('?'), i['yt_title']
        assert i['caption'].rstrip().endswith('STILL BELIEVE?') and '#' not in i['caption']
json.dump(q, open('stillbelieve/queue.json', 'w'), indent=1, ensure_ascii=False)
print(len([i for i in q if i['id'].startswith('w3-')]), 'week-3 items; queue total', len(q))
