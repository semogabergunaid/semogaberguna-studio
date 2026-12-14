#!/usr/bin/env python3
"""Cross-post plan for TikTok + YouTube Shorts via Buffer. Run from repo root.
  python3 stillbelieve/bin/xpost.py next '<channels json>'   channels = {"tiktok": "<buffer channel id>", "youtube": "<id>"} (only those present)
      -> prints JSON list of jobs: {id, service, channel_id, video_url, text, yt_title, due_at}
  python3 stillbelieve/bin/xpost.py mark <id> <service> <buffer_post_id|error:...>
Rules: items with status approved/posted, slot between now-3 days and now+20 min, not yet done for that service.
TikTok goes out slot+1h, YouTube slot+2h (or 15/30 min from now when catching up).
"""
import json, sys, datetime as dt

Q = 'stillbelieve/queue.json'
WIB = dt.timezone(dt.timedelta(hours=7))
OFFSET = {'tiktok': 1, 'youtube': 2}
q = json.load(open(Q))


def clean(caption):
    return '\n\n'.join(p for p in caption.split('\n\n')
                       if not p.startswith('Images & footage') and p.strip() != 'Voice: ElevenLabs')


def yt_title(it):
    if it.get('yt_title'):
        return it['yt_title']
    first = clean(it['caption']).split('\n')[0]
    s = first.split('?')[0] + '?' if '?' in first[:95] else first.split('. ')[0]
    return s[:95].strip()


if sys.argv[1] == 'next':
    chans = json.loads(sys.argv[2])
    now = dt.datetime.now(WIB)
    jobs = []
    k = 0
    for it in sorted(q, key=lambda i: i['slot']):
        if it.get('status') not in ('approved', 'posted'):
            continue
        slot = dt.datetime.fromisoformat(it['slot'])
        if not (now - dt.timedelta(days=3) <= slot <= now + dt.timedelta(minutes=20)):
            continue
        for svc, cid in chans.items():
            if it.get('xpost', {}).get(svc):
                continue
            # Buffer/YouTube allows 2 uploads per day: YouTube gets the 12:00 and 19:00 reels only
            if svc == 'youtube' and slot.hour == 7:
                continue
            due = slot + dt.timedelta(hours=OFFSET[svc])
            if due < now + dt.timedelta(minutes=10):
                k += 1
                due = now + dt.timedelta(minutes=15 * k)
            jobs.append({'id': it['id'], 'service': svc, 'channel_id': cid, 'video_url': it['video_url'],
                         'text': clean(it['caption']), 'yt_title': yt_title(it) if svc == 'youtube' else None,
                         'due_at': due.replace(second=0, microsecond=0).isoformat()})
    print(json.dumps(jobs, ensure_ascii=False, indent=1))

elif sys.argv[1] == 'metric':
    # append Buffer per-post metrics: '<json list of {id, service, ...metrics}>'
    rows = json.loads(sys.argv[2])
    stamp = dt.datetime.now(WIB).isoformat(timespec='minutes')
    with open('stillbelieve/xmetrics.jsonl', 'a') as fh:
        for r in rows:
            fh.write(json.dumps({'at': stamp, **r}, ensure_ascii=False) + '\n')
    print(f'{len(rows)} metric rows')

elif sys.argv[1] == 'sent':
    # list Buffer post ids sent in the last 3 days, for metrics
    now = dt.datetime.now(WIB)
    out = []
    for it in q:
        for svc, pid in it.get('xpost', {}).items():
            if pid and not pid.startswith('error') and dt.datetime.fromisoformat(it['slot']) >= now - dt.timedelta(days=3):
                out.append({'id': it['id'], 'service': svc, 'post_id': pid})
    print(json.dumps(out))

elif sys.argv[1] == 'mark':
    _, _, iid, svc, val = sys.argv
    for it in q:
        if it['id'] == iid:
            it.setdefault('xpost', {})[svc] = val
    json.dump(q, open(Q, 'w'), indent=1, ensure_ascii=False)
    print(f'xpost {iid} {svc}')
