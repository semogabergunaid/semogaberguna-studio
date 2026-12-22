"""Creative scorecard (CREATIVE_REVIEW.md §2, rewritten 22 Dec) for week 3 -> stillbelieve/scores-w3.json. Run from repo root after QA.
Judged from script + 1 fps contact sheet + QA json; one evidence line per reel."""
import json
qa = json.load(open('stillbelieve/qa-w3.json'))
tl = json.load(open('pipeline/w3/timeline.json'))
K = ['hook', 'clarity', 'retention', 'surprise', 'participation', 'follow', 'loop', 'visual', 'audio']
# hook/20 clarity/10 retention/15 surprise/15 participation/10 follow/10 loop/5 visual/10 audio/5
S = {
 'w3-01-rf-xmaseve': ([14, 9, 13, 12, 9, 6, 3, 8, 5], 'Neutral label hook (AB3-A, capped 14); supermoon is topical (2.7M-view demand), 1870 holiday is the real flip; answer 10 s + tease'),
 'w3-02-lie-xmasmovies': ([16, 8, 13, 13, 9, 5, 3, 7, 5], 'Christmas movies (3.8M-view demand); CIA Grinch trainer is the "no way"; reveal 11.7 s; share CTA (AB4-B)'),
 'w3-03-mandela-movies-p1': ([18, 9, 14, 13, 9, 10, 4, 7, 5], 'Copies the r12a winner: accusation hook, 4 s timer, answer 11 s + tease; Part 2 promise names Star Trek and Oz'),
 'w3-04-mandela-movies-p2': ([15, 9, 13, 14, 9, 5, 4, 7, 5], '"Beam me up, Scotty" never said is a strong flip; Part-2 hook is a tease not an accusation'),
 'w3-05-rf-animals': ([14, 9, 13, 12, 9, 6, 3, 9, 5], 'Neutral hook (AB3-A); camel hump = universal myth; octopus hearts known to many; goldfish bonus for comments'),
 'w3-06-lie-history-p1': ([17, 8, 13, 13, 9, 10, 3, 8, 5], 'Accusation hook "History class lied"; Einstein maths myth; classic lie v2 reveal 11.9 s; Part 2 tease'),
 'w3-07-lie-history-p2': ([15, 8, 13, 13, 9, 5, 4, 8, 5], 'Columbus flat-Earth myth; naked Olympians adds comment fuel; Part-2 hook weaker'),
 'w3-08-rf-xmasfood': ([18, 9, 13, 14, 9, 5, 5, 8, 5], 'Accusation hook (AB3-B) on the most repeated Christmas myth (tryptophan); loop line repeats the hook'),
 'w3-09-tf-science-p1': ([16, 9, 13, 13, 9, 10, 3, 8, 5], 'Lightning twice + radioactive bananas; tease after reveal 1; Part 2 named'),
 'w3-10-tf-science-p2': ([15, 9, 13, 13, 9, 5, 4, 7, 5], 'Head-heat myth fits winter; sound in water is a softer second payoff'),
 'w3-11-ladder-geo': ([17, 9, 13, 13, 9, 6, 3, 8, 5], 'Challenge + accusation hook on a Mercator map; Canberra/Greenland/Antarctica escalate; share CTA (AB4-B)'),
 'w3-12-rf-newyear-p1': ([14, 9, 13, 11, 9, 10, 3, 8, 5], 'Neutral hook (AB3-A); grapes are known in Spanish-speaking audiences; 1907 ball drop is the flip'),
 'w3-13-rf-newyear-p2': ([15, 9, 13, 13, 9, 6, 3, 7, 5], 'March New Year until 1752 is a strong belief violation; bonus question answered in w3-21'),
 'w3-14-lie-inventions': ([16, 8, 13, 14, 9, 5, 3, 8, 5], 'NASA Velcro is a near-universal myth; wallpaper bubble wrap and melted chocolate are both "no way"; share CTA'),
 'w3-15-rf-body-p1': ([17, 9, 13, 14, 9, 10, 3, 7, 5], 'Accusation hook (AB3-B); humans glow is a high-surprise fact; knuckle myth = comment fuel'),
 'w3-16-rf-body-p2': ([15, 9, 13, 12, 9, 5, 4, 7, 5], 'Shaving myth is universal; stomach lining fact less visual (old engraving)'),
 'w3-17-rf-space': ([19, 9, 13, 15, 9, 6, 5, 8, 5], 'Strongest hook of the week ("drawing the Sun the wrong colour"); trees > stars and white Sun both flip; share CTA'),
 'w3-18-mandela-history-p1': ([17, 9, 14, 13, 9, 10, 3, 8, 5], 'Never-said lines: Marie Antoinette + Sherlock; misquotes angle is #1; 4 s timer, answer 9.6 s'),
 'w3-19-mandela-history-p2': ([15, 9, 13, 13, 9, 5, 4, 8, 5], 'Frankenstein name + Spencer/Darwin; strong engraving visuals'),
 'w3-20-rf-dinos': ([18, 9, 13, 14, 9, 6, 3, 9, 5], 'Accusation hook (AB3-B); T. rex/Stegosaurus time gap is a top "no way"; museum skeleton photos; raptor bonus'),
 'w3-21-lie-nye': ([16, 8, 13, 13, 9, 6, 3, 8, 5], "New Year's Eve eve timing; Dom Pérignon myth; closes the Kiribati bonus from w3-13; share CTA"),
}
out = {}
for k, (v, ev) in S.items():
    q = qa[k]; t = tl[k]
    out[k] = {**dict(zip(K, v)), 'total': sum(v), 'evidence': ev, 'first_answer_s': t['first_answer'],
              'qa_flags': q.get('flags', []), 'gates_pass': not q.get('flags') and t['first_answer'] <= 12 and 20 <= q['duration_s'] <= 35}
json.dump({'scale': 'CREATIVE_REVIEW.md §2 (100), rewritten 22 Dec', 'ship_threshold': 75, 'reels': out}, open('stillbelieve/scores-w3.json', 'w'), indent=1)
print(min(r['total'] for r in out.values()), max(r['total'] for r in out.values()), all(r['gates_pass'] for r in out.values()))
