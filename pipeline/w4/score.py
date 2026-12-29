"""Creative scorecard (CREATIVE_REVIEW.md §2 + §9) for week 4 -> stillbelieve/scores-w4.json. Run from repo root after QA.
New renders judged from script + 1 fps contact sheet + QA json. Re-slotted week-3 reels keep their 22 Dec score (same file), re-checked
against the 29 Dec rules (all have a tease after answer 1, a 3–4 s timer, first answer 7.0–11.9 s)."""
import json
qa = json.load(open('stillbelieve/qa-w4.json'))
tl = {**json.load(open('pipeline/w3/timeline.json')), **json.load(open('pipeline/w4/timeline.json'))}
s3 = json.load(open('stillbelieve/scores-w3.json'))['reels']
reuse = json.load(open('pipeline/w4/reuse.json'))
K = ['hook', 'clarity', 'retention', 'surprise', 'participation', 'follow', 'loop', 'visual', 'audio']
S = {
 'w4-02-rf-newyear-world': ([17, 9, 13, 14, 9, 6, 4, 8, 5], 'Accusation hook on the night itself (9 words, -1); Samoa skipping 30 Dec 2011 and "Ethiopia is in 2019" both flip; demand 476K/109K; share CTA'),
 'w4-05-tf-january': ([16, 9, 13, 13, 9, 5, 3, 6, 5], 'Short accusation hook; Blue Monday PR stunt is the flip; grey perpetual-calendar photo is the weak visual'),
 'w4-08-rf-food': ([18, 9, 13, 14, 9, 5, 5, 8, 5], 'Mum-carrot accusation hook; WWII radar cover story = strong "no way"; tomato pills; loop line repeats the hook'),
 'w4-11-rf-perihelion': ([18, 9, 13, 15, 9, 6, 5, 9, 5], 'Posted on perihelion day; closest-to-the-Sun-in-winter + 90% gravity on the ISS are both high belief violations; NASA photos; share CTA'),
 'w4-12-mandela-sayings-p1': ([17, 8, 14, 13, 9, 10, 3, 7, 5], 'Misquotes angle (#3); 4 s timer, answer 10.8 s + tease; "care killed the cat" is the surprise; Part 2 named'),
 'w4-13-mandela-sayings-p2': ([14, 8, 13, 13, 9, 5, 4, 7, 5], 'Part-2 label hook (capped 14); Churchill four words is a clean flip; pudding photo brightened after the luma flag'),
 'w4-17-rf-animals': ([18, 9, 13, 14, 9, 6, 5, 9, 5], 'Accusation hook; koala prints = "no way"; bulls/red is universal; strong photos; share CTA'),
 'w4-20-ladder-geo': ([17, 9, 14, 13, 9, 6, 3, 9, 5], 'w3-11 rebuilt: teases after answers 1 and 2 (L4); shorter questions; 32.8 s; share CTA'),
}
for k, r in reuse.items():
    o = s3[r['from']]
    S[k] = ([o[x] for x in K], f"re-slotted {r['from']} (unaired): " + o['evidence'])
out = {}
for k, (v, ev) in S.items():
    src = reuse.get(k, {}).get('from', k)
    q = qa[src]; t = tl[src]
    out[k] = {**dict(zip(K, v)), 'total': sum(v), 'evidence': ev, 'first_answer_s': t['first_answer'], 'qa_flags': q.get('flags', []),
              'gates_pass': not q.get('flags') and 7 <= t['first_answer'] <= 12 and 20 <= q['duration_s'] <= 35}
json.dump({'scale': 'CREATIVE_REVIEW.md §2 (100) + §9', 'ship_threshold': 75, 'reels': dict(sorted(out.items()))},
          open('stillbelieve/scores-w4.json', 'w'), indent=1, ensure_ascii=False)
print(len(out), min(r['total'] for r in out.values()), max(r['total'] for r in out.values()), all(r['gates_pass'] for r in out.values()),
      [k for k, r in out.items() if not r['gates_pass']])
