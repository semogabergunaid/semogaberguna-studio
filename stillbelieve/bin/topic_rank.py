#!/usr/bin/env python3
"""Rank topics and angles by how the AUDIENCE responded, across Instagram, TikTok and YouTube.
Run from repo root: python3 stillbelieve/bin/topic_rank.py   -> writes stillbelieve/topic_ranking.json, prints a table.

Per platform, each reel gets a percentile (0-100) on: watch-through (IG only), shares/view, saves/view,
comments/view, follows/view when available, and views. Topic score = mean of its reels' percentiles,
shrunk toward 50 when a topic has few reels (so one lucky post doesn't crown a topic).
Only reels older than 24 h count. Latest snapshot per reel/platform is used.
"""
import csv, json, os, statistics as st, datetime as dt

Q = json.load(open('stillbelieve/queue.json'))
info = {i['id']: i for i in Q}
rows = {}  # (platform, reel) -> metrics dict

if os.path.exists('stillbelieve/metrics.csv'):
    for r in csv.DictReader(open('stillbelieve/metrics.csv')):
        if not r.get('reel_id') or float(r.get('hours_since_post') or 0) < 24:
            continue
        f = lambda k: float(r[k]) if r.get(k) not in (None, '') else None
        views = f('views') or 0
        rows[('instagram', r['reel_id'])] = {
            'views': views,
            'watch': (f('avg_watch_ms') or 0) / 1000 / (f('duration_s') or 1),
            'shares': (f('shares') or 0) / views if views else None,
            'saves': (f('saves') or 0) / views if views else None,
            'comments': (f('comments') or 0) / views if views else None,
        }

if os.path.exists('stillbelieve/xmetrics.jsonl'):
    now = dt.datetime.now(dt.timezone.utc)
    for line in open('stillbelieve/xmetrics.jsonl'):
        r = json.loads(line)
        it = info.get(r.get('id'))
        if not it or now - dt.datetime.fromisoformat(it['slot']) < dt.timedelta(hours=24):
            continue
        flat = {}
        for k, v in r.items():  # metrics may be nested; flatten numeric leaves
            if isinstance(v, dict):
                flat.update({kk: vv for kk, vv in v.items() if isinstance(vv, (int, float))})
            elif isinstance(v, (int, float)):
                flat[k] = v
            elif isinstance(v, list):
                for m in v:
                    if isinstance(m, dict) and isinstance(m.get('value'), (int, float)):
                        flat[str(m.get('name') or m.get('type') or m.get('key'))] = m['value']
        low = {k.lower(): v for k, v in flat.items()}
        pick = lambda *names: next((low[n] for n in names if n in low), None)
        views = pick('views', 'impressions', 'plays', 'video_views') or 0
        per = lambda x: (x / views) if (x is not None and views) else None
        rows[(r['service'], r['id'])] = {
            'views': views,
            'shares': per(pick('shares', 'share_count')),
            'saves': per(pick('saves', 'favorites', 'collects')),
            'comments': per(pick('comments', 'comment_count')),
            'follows': per(pick('follows', 'subscribers_gained', 'new_followers')),
            'likes': per(pick('likes', 'reactions', 'like_count')),
        }


def pct(values, v):
    vals = [x for x in values if x is not None]
    if v is None or len(vals) < 2:
        return None
    return 100 * sum(1 for x in vals if x < v) / (len(vals) - 1)


reel_score = {}
for plat in {p for p, _ in rows}:
    items = {r: m for (p, r), m in rows.items() if p == plat}
    keys = {k for m in items.values() for k in m}
    for reel, m in items.items():
        ps = [pct([x.get(k) for x in items.values()], m.get(k)) for k in keys]
        ps = [p for p in ps if p is not None]
        if ps:
            reel_score.setdefault(reel, []).append(st.mean(ps))
reel_score = {r: st.mean(v) for r, v in reel_score.items()}


def rank(field):
    groups = {}
    for reel, s in reel_score.items():
        groups.setdefault(info.get(reel, {}).get(field, '?'), []).append(s)
    out = []
    for name, ss in groups.items():
        n = len(ss)
        shrunk = (st.mean(ss) * n + 50 * 2) / (n + 2)
        out.append({field: name, 'score': round(shrunk, 1), 'raw': round(st.mean(ss), 1), 'reels': n})
    return sorted(out, key=lambda x: -x['score'])


res = {'updated': dt.date.today().isoformat(), 'reels_scored': len(reel_score),
       'topics': rank('topic'), 'angles': rank('angle'),
       'reels': sorted(({'id': r, 'score': round(s, 1), 'topic': info.get(r, {}).get('topic')}
                        for r, s in reel_score.items()), key=lambda x: -x['score'])}
json.dump(res, open('stillbelieve/topic_ranking.json', 'w'), indent=1)
print(f"{res['reels_scored']} reels scored")
for t in res['topics']:
    print(f"  {t['topic']:14} {t['score']:5}  ({t['reels']} reels)")
for a in res['angles'][:5]:
    print(f"  angle {a['angle']:20} {a['score']:5}")
