"""Beat timeline per spec (same maths as film_render2): first-answer time (gate since 22 Dec: <= 12 s, 20-35 s total). python3 timeline.py [--json]"""
import json, glob, sys, os
sys.path.insert(0, '/home/claude/sb'); import reel
SR = reel.SR; out = {}
for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__)) + '/spec/*.json')):
    s = json.load(open(f)); sp = s.get('speed', 1.04)
    segs = [reel.load_audio(os.path.join(s['vo_dir'], f"{s['prefix']}-{i:02d}.mp3"), sp) for i in range(s['n_segs'])]
    segs = [reel.trim(x, 0.01) if hasattr(reel, 'trim') else x for x in segs]
    t = 0; beats = []; first = None
    for p in s['plan']:
        d = len(segs[p['seg']]) / SR + p.get('hold', s.get('hold', .3)) + .12 if 'seg' in p else p['gap']
        beats.append((round(t, 2), p['kind'], round(d, 2)))
        if first is None and p['kind'] in ('a', 'reveal'): first = t
        t += d
    total = t + len(segs[s['end']['seg']]) / SR + 1.4
    out[s['prefix']] = dict(first_answer=round(first, 2), total=round(total, 2), beats=beats)
    if '--json' not in sys.argv: print(f"{s['prefix']:28s} first {first:5.2f}s  total {total:5.2f}s  {'!!' if first > 12 or not 20 <= total <= 35 else ''}")
if '--json' in sys.argv: json.dump(out, open('timeline.json', 'w'), indent=1)
