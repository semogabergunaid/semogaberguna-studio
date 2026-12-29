"""Week 4: append 21 items (8 new renders + 13 re-slotted unaired week-3 reels) to stillbelieve/queue.json, status awaiting_approval.
Run from repo root: python3 pipeline/w4/queue_items.py   (idempotent: replaces existing w4-* items)
Also marks the week-3 items that will never air as status 'expired' (past slots, or rolled into week 4), so autopost can't pick them up.
Needs stillbelieve/scores-w4.json and reels/w4/*.mp4."""
import json, subprocess
RAW = 'https://raw.githubusercontent.com/semogabergunaid/semogaberguna-studio/main/'
items = {i['id']: i for i in json.load(open('pipeline/w4/items.json'))}
reuse = json.load(open('pipeline/w4/reuse.json'))
scores = json.load(open('stillbelieve/scores-w4.json'))['reels']
cred = json.load(open('pipeline/films/sb/media/credits.json'))
Q = json.load(open('stillbelieve/queue.json'))
old = {i['id']: i for i in Q}
q = [i for i in Q if not i['id'].startswith('w4-')]
GAP = {'w3-18-mandela-history-p1', 'w3-19-mandela-history-p2', 'w3-20-rf-dinos', 'w3-21-lie-nye'}  # slots still ahead (29–30 Dec): standby pack
for i in q:
    if i['id'].startswith('w3-') and i['id'] not in GAP and i['status'] == 'awaiting_approval':
        i['status'] = 'expired'
        rolled = [k for k, v in reuse.items() if v['from'] == i['id']] + (['w4-20-ladder-geo'] if i['id'] == 'w3-11-ladder-geo' else [])
        i['note'] = ('never approved; rolled into ' + rolled[0]) if rolled else 'never approved; Christmas-only, retired 29 Dec'


def media_of(spec):
    m = set()
    for p in spec['plan']:
        for k in ('media', 'img'):
            if isinstance(p.get(k), str) and p[k].endswith('.jpg'): m.add(p[k])
    if spec['meta'].get('hookImg'): m.add(spec['meta']['hookImg'])
    if spec['end'].get('media'): m.add(spec['end']['media'])
    return sorted(m)


def dur(mp4):
    return round(float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4],
                                      capture_output=True, text=True).stdout), 1)


new = []
for k, it in items.items():
    spec = json.load(open(f'pipeline/w4/spec/{k}.json'))
    credits = []
    for f in media_of(spec):
        c = cred.get(f[:-4])
        if c and c['lic'] != 'PD/CC0':
            credits.append(f"{c['title'].replace('File:', '')} — {c['artist'].strip()} — {c['lic']} — {c['page']}")
    mp4 = f'reels/w4/{k}.mp4'
    new.append({'id': k, 'title': it['title'], 'format': it['format'], 'topic': it['topic'], 'angle': it['angle'], 'slot': it['slot'],
                'duration_s': dur(mp4), 'video_url': RAW + mp4, 'cover_url': RAW + f'covers/w4/{k}.jpg',
                'caption': it['caption'], 'yt_title': it['yt_title'], 'topic_score': it['topic_score']['total'], 'score': scores[k]['total'],
                **({'ab_test': it['ab_test']} if it.get('ab_test') else {}), **({'series': it['series']} if it.get('series') else {}),
                'credits': credits, 'status': 'awaiting_approval'})
for k, r in reuse.items():
    o = old[r['from']]
    it = {f: o[f] for f in ('title', 'format', 'topic', 'angle', 'duration_s', 'video_url', 'cover_url', 'caption', 'yt_title', 'topic_score', 'credits') if f in o}
    ab = r.get('ab_test', o.get('ab_test'))
    if k == 'w4-04-rf-newyear-p2': ab = 'AB3-A hook: neutral label'
    sr = scores[k]
    new.append({'id': k, **it, 'slot': r['slot'], 'yt_title': r.get('yt_title', o['yt_title']), 'score': sr['total'],
                **({'ab_test': ab} if ab else {}), **({'series': o['series']} if o.get('series') else {}),
                'reused_from': r['from'], 'status': 'awaiting_approval'})
q += new
q.sort(key=lambda i: i['slot'])
ids = [i['id'] for i in q]; assert len(ids) == len(set(ids)), 'duplicate ids'
live = [i['slot'] for i in q if i['status'] not in ('expired',)]
assert len(live) == len(set(live)), 'duplicate slots'
w4 = [i for i in q if i['id'].startswith('w4-')]
assert len(w4) == 21 and len({i['slot'] for i in w4}) == 21
for i in w4:
    assert len(i['yt_title']) <= 60 and i['yt_title'].endswith('?'), i['yt_title']
    assert i['caption'].rstrip().endswith('STILL BELIEVE?') and '#' not in i['caption']
    assert i['topic_score'] >= 35 and i['score'] >= 75, i['id']
json.dump(q, open('stillbelieve/queue.json', 'w'), indent=1, ensure_ascii=False)
print(len(w4), 'week-4 items; expired', sum(1 for i in q if i['status'] == 'expired'), '; queue total', len(q))
