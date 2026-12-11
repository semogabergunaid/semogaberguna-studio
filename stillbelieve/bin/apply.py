#!/usr/bin/env python3
"""Apply a workbench RESULT to the repo. Run from the repo root.
  python3 stillbelieve/bin/apply.py post '<RESULT json>'      -> updates queue.json, prints commit message
  python3 stillbelieve/bin/apply.py insights '<RESULT json>'  -> appends metrics.csv, updates format_ranking.json, prints summary
"""
import csv, json, os, sys, datetime as dt

Q = 'stillbelieve/queue.json'
M = 'stillbelieve/metrics.csv'
R = 'stillbelieve/format_ranking.json'
COLS = ['date', 'media_id', 'reel_id', 'format', 'hours_since_post', 'views', 'reach', 'avg_watch_ms',
        'duration_s', 'saves', 'shares', 'comments', 'interactions', 'followers', 'score']
WIB = dt.timezone(dt.timedelta(hours=7))

mode, res = sys.argv[1], json.loads(sys.argv[2])
q = json.load(open(Q))
byid = {i['id']: i for i in q}

if mode == 'post':
    msgs = []
    for mid in res.get('missed', []):
        byid[mid]['status'] = 'missed'
        msgs.append(f'missed {mid}')
    p = res.get('patch')
    if p:
        byid[p['id']].update({k: v for k, v in p.items() if k != 'id'})
        msgs.append(f"{p['status']} {p['id']}")
    json.dump(q, open(Q, 'w'), indent=1, ensure_ascii=False)
    print('; '.join(msgs) or 'nothing')

elif mode == 'insights':
    bymedia = {i.get('media_id'): i for i in q if i.get('media_id')}
    now = dt.datetime.now(dt.timezone.utc)
    today = now.astimezone(WIB).date().isoformat()
    new = not os.path.exists(M)
    rows = []
    for r in res['reels']:
        it = bymedia.get(r['media_id'], {})
        age = (now - dt.datetime.strptime(r['timestamp'], '%Y-%m-%dT%H:%M:%S%z')).total_seconds() / 3600
        reach = r.get('reach') or 0
        dur = it.get('duration_s')
        score = ''
        if age >= 24 and reach and dur:
            ratio = min((r.get('ig_reels_avg_watch_time') or 0) / 1000 / dur, 1)
            score = round(0.4 * ratio + 0.3 * (r.get('shares') or 0) / reach
                          + 0.2 * (r.get('saved') or 0) / reach + 0.1 * (r.get('comments') or 0) / reach, 4)
        rows.append({'date': today, 'media_id': r['media_id'], 'reel_id': it.get('id', ''),
                     'format': it.get('format', ''), 'hours_since_post': round(age, 1), 'views': r.get('views'),
                     'reach': reach, 'avg_watch_ms': r.get('ig_reels_avg_watch_time'), 'duration_s': dur,
                     'saves': r.get('saved'), 'shares': r.get('shares'), 'comments': r.get('comments'),
                     'interactions': r.get('total_interactions'), 'followers': res.get('followers'), 'score': score})
    with open(M, 'a', newline='') as fh:
        w = csv.DictWriter(fh, COLS)
        if new:
            w.writeheader()
        w.writerows(rows)
    agg = {}
    for r in rows:
        if r['score'] != '' and r['format']:
            agg.setdefault(r['format'], []).append(r['score'])
    rank = sorted(({'format': f, 'avg_score': round(sum(s) / len(s), 4), 'reels': len(s)} for f, s in agg.items()),
                  key=lambda x: -x['avg_score'])
    json.dump({'updated': today, 'ranking': rank}, open(R, 'w'), indent=1)
    # summary for the report
    title = lambda r: byid.get(r['reel_id'], {}).get('title', r['media_id'])
    sec = lambda r: f"{(r['avg_watch_ms'] or 0) / 1000:.1f}s"
    print(f"followers={res.get('followers')} reels={len(rows)} total_views={sum(r['views'] or 0 for r in rows)}")
    if rows:
        best = max(rows, key=lambda r: (r['views'] or 0))
        print(f"most_views: {title(best)} views={best['views']} avg_watch={sec(best)}")
        scored = [r for r in rows if r['score'] != '']
        if scored:
            b, w_ = max(scored, key=lambda r: r['score']), min(scored, key=lambda r: r['score'])
            print(f"best_score: {title(b)} {b['score']} avg_watch={sec(b)}/{b['duration_s']}s")
            print(f"worst_score: {title(w_)} {w_['score']} avg_watch={sec(w_)}/{w_['duration_s']}s")
    if rank:
        print('format_ranking: ' + ', '.join(f"{x['format']} {x['avg_score']}" for x in rank))
    vs = sorted(r['views'] or 0 for r in rows)
    if len(vs) >= 4:
        med = vs[len(vs) // 2] or 1
        for r in rows:
            if (r['views'] or 0) >= 5 * med and r['hours_since_post'] <= 72:
                print(f"BREAKOUT: {title(r)} views={r['views']} (median {med}) -> follow up with a series on this angle")
    if (res.get('followers') or 0) >= 1000:
        print('TRIAL_REELS_AVAILABLE: followers >= 1000')
