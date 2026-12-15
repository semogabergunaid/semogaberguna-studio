"""Creative scorecard (CREATIVE_REVIEW.md §2) for week 2 -> stillbelieve/scores-w2.json. Run from repo root after QA.
Scores are judged from script + 1 fps contact sheet + QA json; one evidence line per reel."""
import json
qa = json.load(open('stillbelieve/qa-w2.json'))  # {reel_id: measurements + flags}
tl = json.load(open('pipeline/w2/timeline.json'))
K = ['hook', 'clarity', 'retention', 'surprise', 'participation', 'follow', 'loop', 'visual', 'audio']
# hook/20 clarity/10 retention/15 surprise/15 participation/10 follow/10 loop/5 visual/10 audio/5
S = {
 'w2-01-rf-xmas': ([17, 9, 13, 13, 9, 6, 4, 8, 5], 'Christmas + Coca-Cola myth in line 1; tease after reveal 1; strong flip (red Santa pre-1931)'),
 'w2-02-ladder-winter': ([17, 9, 14, 14, 9, 6, 5, 9, 5], '"Only 1%" + Earth image; January perihelion and clear snow are real flips; loop line returns to hook'),
 'w2-03-lie-movies-p1': ([17, 8, 13, 13, 9, 10, 3, 8, 5], 'Home Alone/Die Hard/Oz at 0–3 s, fast lie reveal 7.8 s, Part 2 tease with a specific promise'),
 'w2-04-lie-movies-p2': ([16, 8, 13, 13, 9, 9, 3, 8, 5], 'Psycho ketchup lie lands well; Part 3 tease; first answer 6.5 s'),
 'w2-05-rf-animals-timer': ([16, 9, 13, 14, 9, 5, 4, 8, 5], 'Reindeer blue eyes + owl eyes = two strong flips; 2–3 s timers; AB1-A'),
 'w2-06-lie-movies-p3': ([17, 8, 13, 14, 9, 7, 4, 8, 5], 'T. rex roar = baby elephant is the best payoff of the series; unanswered bonus drives comments'),
 'w2-07-mandela-quotes': ([16, 8, 13, 13, 9, 5, 5, 7, 5], 'Two famous misquotes; images generic (baseball field, moth) so visual is weaker'),
 'w2-08-ladder-tech': ([16, 9, 14, 13, 9, 6, 5, 8, 5], 'BackRub → Viking king → "Merry Christmas" escalates and ties to the season; AB2-B hook'),
 'w2-09-tf-xmas-p1': ([16, 9, 13, 14, 9, 10, 3, 8, 5], 'Xmas/chi and 1647 ban both flip beliefs; Part 2 tease'),
 'w2-10-tf-xmas-p2': ([15, 9, 12, 13, 9, 5, 4, 8, 5], '12 days run into January; poinsettias not deadly; two FALSE answers in a row slightly predictable'),
 'w2-11-rf-animals-notimer': ([16, 9, 13, 13, 7, 5, 4, 8, 5], '"No timer, so be quick" hook; elephant + polar bear skin; AB1-B (no countdown)'),
 'w2-12-qf-food-p1': ([15, 9, 12, 13, 7, 10, 3, 8, 5], 'Purple carrots / US fortune cookies; quick-fire without options; strong Part 2 tease (secret berry)'),
 'w2-13-qf-food-p2': ([15, 9, 12, 14, 8, 5, 4, 8, 5], 'Tomato pills as medicine + banana is a berry; binary prompt'),
 'w2-14-ladder-body': ([17, 9, 14, 12, 10, 5, 4, 7, 5], 'Pinch-and-hum "try this" = best participation; liver diagram busy (dimmed to 40%)'),
 'w2-15-mf-words-p1': ([15, 9, 12, 12, 7, 10, 3, 7, 5], 'Goodbye/OK/tittle; word-origin visuals are generic (type case, broadside)'),
 'w2-16-mf-words-p2': ([16, 9, 12, 13, 8, 5, 4, 8, 5], 'SOS on the Titanic image is a strong first beat; robot/R.U.R. photo matches'),
 'w2-17-ladder-xmas': ([16, 9, 14, 13, 9, 6, 4, 9, 5], 'Norway tree → goose feathers → Jingle Bells in orbit; Gemini 6 photo is a strong payoff image'),
 'w2-18-rf-xmasworld-p1': ([17, 9, 13, 13, 9, 10, 3, 8, 5], 'KFC in Japan is highly shareable; Part 2 tease'),
 'w2-19-rf-xmasworld-p2': ([15, 9, 13, 13, 9, 5, 4, 8, 5], 'Real-silver tinsel + reindeer antlers; binary prompt'),
 'w2-20-ladder-geo': ([17, 9, 14, 14, 9, 6, 5, 9, 5], 'Sudan pyramids, Canada lakes, London north of Calgary: three escalating flips, bright photos'),
 'w2-21-lie-xmas': ([17, 8, 13, 13, 9, 7, 4, 8, 5], 'Rudolph 1939 lie; unanswered bonus (trees vs cards) for comments'),
}
out = {}
for k, (v, ev) in S.items():
    q = qa[k]; t = tl[k]
    out[k] = {**dict(zip(K, v)), 'total': sum(v), 'evidence': ev, 'first_answer_s': t['first_answer'],
              'qa_flags': q.get('flags', []), 'gates_pass': not q.get('flags') and t['first_answer'] < 8}
json.dump({'scale': 'CREATIVE_REVIEW.md §2 (100)', 'ship_threshold': 75, 'reels': out}, open('stillbelieve/scores-w2.json', 'w'), indent=1)
print(min(r['total'] for r in out.values()), max(r['total'] for r in out.values()), all(r['gates_pass'] for r in out.values()))
