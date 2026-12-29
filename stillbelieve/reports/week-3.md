# Week 3 post-mortem + week 4 plan — written 29 Dec 2026 (09:22 WIB, scheduled run)

**Headline: week 3 never aired.** The 21 week-3 reels (w3-01 … w3-21) were sent for approval on 22 Dec and never approved, so
nothing was published on any platform from 24 to 29 Dec (the last post was w2-21 on 23 Dec 19:00 WIB). This report therefore covers
the five reels posted since the week-2 report (w2-17 … w2-21, plus final numbers for w2-14 … w2-16), the six silent days, and the
YouTube long tail. Week 3's A/B tests (AB3 hook, AB4 share CTA) and rules were never measured; they carry over into week 4.

Data: metrics.csv (daily IG insights, last row 29 Dec 08:14 WIB), ig.py MODE='insights' and MODE='comments' (29 Dec 09:30 WIB:
2 followers, 0 comments), YouTube public channel scan via TikHub (`UCtDagEs9VBzZ5bkPA8meLjQ`, 30 Shorts, 4,919 channel views,
subscriber count hidden), TikTok public profile via TikHub (0 followers, 40 videos, 1 like), xmetrics.jsonl (Buffer, to 26 Dec).
TikHub cost this run ≈ $0.03.

## 1. Followers vs target (10,000 by ~10 Jan 2027)
| Platform | Followers | Change since 22 Dec | Notes |
|---|---|---|---|
| Instagram @stillbelieve.daily | **2** | 0 | 40 reels, 4,130 views total (+446 since 22 Dec, but only +7 from 24 to 29 Dec) |
| YouTube @stillbelieve.trivia | hidden | — | 30 Shorts live (23 on 22 Dec), **4,919 channel views** (3,293 → +1,626) |
| TikTok @stillbelieve.daily | **0** | 0 | 40 videos, 1 like, Buffer reports 0 views on every post |
| **Total** | **2 + YouTube subs** | | 12 days left; the 10k goal is out of reach on current reach (see §9) |

## 2. Results per reel (latest snapshot, IG > 130 h old)
| Reel | Slot | Len | IG views | Reach | Avg watch | WT | First answer | YouTube | TikTok |
|---|---|---|---|---|---|---|---|---|---|
| w2-14-ladder-body | 21 Dec 12:00 | 31.9 | 67 | 60 | 4.4 | 14% | 7.1 | 103 | 0 |
| w2-15-mf-words-p1 | 21 Dec 19:00 | 28.1 | 40 | 35 | 5.5 | 20% | 6.3 | 72 | 0 |
| w2-16-mf-words-p2 | 22 Dec 07:00 | 25.6 | 17 | 15 | 4.8 | 19% | 6.1 | failed | 0 |
| w2-17-ladder-xmas (AB2 challenge hook) | 22 Dec 12:00 | 33.9 | 116 | 100 | 8.1 | 24% | 7.7 | 40 | 0 |
| w2-18-rf-xmasworld-p1 | 22 Dec 19:00 | 27.2 | **159** | 134 | **11.1** | **41%** | 7.7 | 110 | 0 |
| w2-19-rf-xmasworld-p2 | 23 Dec 07:00 | 28.0 | 12 | 9 | 7.2 | 26% | 7.0 | failed | 0 |
| w2-20-ladder-geo (AB2 number hook) | 23 Dec 12:00 | 34.0 | 117 | 102 | 8.8 | 26% | 7.3 | **231** | 0 |
| w2-21-lie-xmas (fast lie) | 23 Dec 19:00 | 23.5 | 24 | 22 | 4.5 | 19% | 7.2 | 62 | 0 |

Saves / shares / comments: 0 on all 40 IG reels. YouTube top 5 of 30: r4 movie lie 991 · **w2-09 "Was Xmas invented to take Christ
out of Christmas?" 843** · r6 "99% of people fail level three" 340 · "Is Russia bigger than Pluto?" 307 · wcf 233 / pyramids 231.

## 3. Retention point (avg watch on the beat timeline, pipeline/w2/timeline.json)
| Reel | Avg watch | Beat at that second |
|---|---|---|
| w2-18 rf-xmasworld-p1 | 11.1 s | answer 1 + 3.4 s — inside the "…the next one fools almost everyone" tease |
| w2-19 rf-xmasworld-p2 | 7.2 s | answer 1 + 0.2 s (12 viewers only) |
| w2-17 ladder-xmas | 8.1 s | answer 1 + 0.4 s ("Norway. Every year since 1947." — no tease) |
| w2-20 ladder-geo | 8.8 s | answer 1 + 1.5 s ("Sudan. About twice as many as Egypt." — no tease) |
| w2-21 fast lie | 4.5 s | inside the 3 s timer with all three cards on screen (same failure as w2-03/04/06) |
| w2-15 / w2-16 words | 5.5 / 4.8 s | 0.6 s pause before answer 1 (no timer) |

Same pattern as week 2: viewers stay to answer 1 and leave unless answer 1 carries a tease. Ladders have no tease → +0.4 to +1.5 s.

## 4. Natural A/B pairs
- **AB2 ladder hook, final (5 reels):** IG — challenge "Can you pass level three?" w2-08/w2-17: 7.8 / 8.1 s, 114 / 116 views (avg 8.0 s,
  115) vs number claim "Only 1% pass…" w2-02/w2-14/w2-20: 6.9 / 4.4 / 8.8 s, 33 / 67 / 117 views (avg 6.7 s, 72). YouTube —
  number-claim Shorts 156 ("Only 1% pass this geography quiz"), 340 ("99% of people fail level three"), 231 vs challenge 12 and 40.
  **Split verdict: challenge wins on Instagram, number claim wins on YouTube.**
- **Tease vs no tease after answer 1 (same week, same slot type):** w2-18 Real/Fake with tease +3.4 s vs ladders w2-17/w2-20 +0.4/+1.5 s.
- **Part 1 → Part 2:** w2-18 159 → w2-19 12 (8%); w2-15 40 → w2-16 17 (43%). Earlier parts kept 54–119%. Both weak Part 2s opened
  with a bare "part two" label (also true of w2-04, 61 views). Small sample; watched in week 4.
- **Slot:** w2-17..21: 12:00 avg 117 (2), 19:00 avg 92 (2), 07:00 12 (1). Over weeks 2–3, 07:00 is still the best IG slot on average (122).

## 5. Creative: top vs bottom
- Top: w2-18 (159, 11.1 s) — "Christmas around the world" + KFC-in-Japan photo, answer 1 = answer + reason (1974 ad) + tease, 41% WT.
- Bottom: w2-21 (24, 4.5 s) — fast lie: three dense cards at once (format already retired 22 Dec; this one was produced before);
  w2-16 (17, 4.8 s) — no timer, bare "part two" hook, small engravings.
- YouTube breakout w2-09: the title states a famous belief as a yes/no question ("Was Xmas invented to take Christ out of Christmas?").
  On IG the same reel was average (120). The title, not the edit, made the difference on YouTube.

## 6. The silent week (24–29 Dec)
- IG: **99.8% of a reel's lifetime views arrive within 48 h** (40 reels, views at ≤ 50 h vs latest). With no posts, IG total views went
  4,123 → 4,130 in five days. Followers stayed at 2.
- YouTube kept growing without new uploads: 3,293 → 4,919 channel views (+1,626), helped by 7 backlog Shorts uploaded 23–26 Dec and the
  Xmas Short's long tail. YouTube is the only platform where old reels keep working.
- Cause: the approval message of 22 Dec went unanswered (Christmas). Nothing in the system filled the gap.

## 7. Topics
`topic_rank.py` (40 reels): human body 38.8 (1) · science 34.4 · food 34.0 · weird facts 32.9 · animals 30.6 · history 26.5 · geography 25.1 ·
seasonal 21.0 · pop culture 20.9. Angles: **mental map 40.7** (w2-20 YouTube 231) · try-this body facts 38.8 · **misquotes 37.5** · tech origins 35.7.
- Double down: misquotes (still top-3 angle) → new 2-part "sayings" series; mental map → ladder rebuilt with teases; famous-myth
  Real/Fake (w2-18 best IG reel this week).
- Kill / pause (unchanged): word origins (w2-15/16 bottom quartile again: 40 / 17 IG), fast lie, no-timer formats.
- Breakout: w2-09 on YouTube (843 = 9× channel median ~92). Follow-up: myth-question yt_titles (AB5) and Christmas-myth style
  "famous belief is wrong" topics in the 12:00 slot.
- Instagram comments: 0 (MODE='comments').

## 8. Market demand (TikHub YouTube Shorts search, this month, sorted by views, 29 Dec)
| Topic | Evidence | Strength |
|---|---|---|
| New Year around the world / time zones | "This Country Doesn't Celebrate New Year" 476K; "This Country Is Already in 2027" 109K; "Can You Outrun New Year?" 39K | high |
| Space events / sky this month | "Astronomical Events In December 2026" 264K; "5 INSANE Space Events in December 2026" 184K | high |
| Food facts | "8 Food Facts You Won't Believe Are True" 107K | high |
| Mandela effect | "[PROOF] BRAND NEW MANDELA EFFECT" 103K; "No. 1 Mandela Effect" 56K | high |
| Animal facts | "5 Animal Facts That Sound Too Crazy To Be True" 42K; "Insane Animal Facts…" 40K | high |
| Myths you still believe | "Myths You Still Believe!" 17K; "3 History Myths You Probably Still Believe" 2.4K | med |
| Why New Year is on 1 January / 2027 calendar | five Shorts at 0.7–1.4K; "2027 Has the Same Calendar as 2021" 2.5K | med |
| Body facts | 5.5–6.9K | low–med |

## 9. Did last week's rules work? (LEARNINGS 2026-12-22)
| Rule | Success criterion | Result | Decision |
|---|---|---|---|
| 1 First answer 7–12 s, motion every ≤ 2 s | median IG avg watch ≥ 9.5 s | **not tested** (week 3 not posted) | keep; measure in week 4 |
| 2 Answer 1 = answer + reason + tease | ≥ 60% of reels ≥ first answer + 3 s | not tested; supported again by w2-18 (+3.4 s) vs ladders (+0.4/+1.5 s) | keep; extend to ladders (L4) |
| 3 AB3 accusation vs neutral hook | accusation arm ≥ +1.5 s | not run | carry over (week-4 arms below) |
| 4 Timer everywhere; classic lie v2; fast lie retired | week-3 lie reels ≥ 10 s | not tested; w2-21 fast lie 4.5 s / 24 views confirms the retirement | keep |
| 5 12:00 = YouTube priority; owner verifies channel | ≥ 7 Shorts live in week 3 | 7 backlog Shorts went live 23–26 Dec; no new reels to upload | keep; verification still not done |
| 6 AB4 share vs comment CTA | ≥ 1 share on ≥ 3 share reels | not run | carry over |
| AB2 ladder hook | — | final: challenge on IG, number claim on YouTube | closed → L4 |

## 10. Learnings (appended to LEARNINGS.md)
1. Silence costs everything on IG (99.8% of views in 48 h; +7 views in five silent days) → never leave a slot empty: unposted reels roll
   over, approval goes out with a standby pack, and the request is sent earlier.
2. YouTube is where breakouts happen and it rewards a famous belief stated as a yes/no title (991, 843 vs IG best 182) → 12:00 gets the
   strongest myth; AB5 tests myth-question vs challenge-question titles.
3. IG's first test pool is decided by avg watch: ≥ 10 s → median 152 views, none under 50; < 6 s → median 64, 3 of 8 stalled under 50.
4. Ladders lose viewers right after answer 1 because they have no tease; AB2 split (challenge on IG, number on YouTube) → teases in
   ladder answers; hook stays a challenge, yt_title carries the number.

## 11. Week 4 plan (Thu 31 Dec 2026 – Wed 6 Jan 2027) — 21 reels
**Re-use first.** 13 of the 21 unaired week-3 reels are evergreen, already fact-checked, rendered and scored (79–89), and they carry the
week-3 A/B arms that never ran. They are re-slotted into week 4 unchanged (video and cover stay at reels/w3, covers/w3; queue items get
new w4 ids with `reused_from`). Christmas-only reels (w3-01, w3-02, w3-08) are retired. w3-18 … w3-21 keep their original slots
(29–30 Dec) and are offered to the owner as a gap-filler. w3-11 is rebuilt as w4-20 with teases (L4). 7 new reels are made from the
demand scan and L2: New Year around the world (Samoa/Ethiopia), January true/false (2021 calendar, Blue Monday), food (tomato pills,
carrot myth), space on perihelion day (Earth closest to the Sun, ISS gravity), a 2-part "sayings you get wrong" series, animals (koala
prints, bulls and red).

Allocation (TOPICS.md §4): top audience topics 11 (52%: body ×2, science ×2, food, misquotes ×4, mental map, animals) · high-demand
untried 6 (29%: New Year world, New Year traditions ×2, space perihelion, space Sun colour, animal myths) · wild cards 4 (19%: January
myths/psychology, history lie ×2, invention origins). Format mix: winners 13 (62%: Real/Fake neutral ×3, Mandela ×4, True/False ×3,
classic lie ×3) · tests 8 (38%: accusation-hook Real/Fake ×7, teased ladder ×1).

**A/B tests**
- **AB3 hook (carried over): accusation vs neutral label** on Real/Fake. A neutral: w4-03 (=w3-12), w4-04 (=w3-13), w4-21 (=w3-05).
  B accusation: w4-02, w4-08, w4-09 (=w3-15), w4-10 (=w3-16), w4-11, w4-14 (=w3-17), w4-17. Metric: IG avg watch, views. Success: B ≥ A + 1.5 s.
- **AB4 end CTA (carried over): share vs comment.** B share: w4-01 (=w3-14), w4-02, w4-11, w4-14, w4-17, w4-20. A comment: the rest.
  Metric: IG shares. Success: ≥ 1 share on ≥ 3 share reels and more shares than the comment arm.
- **AB5 YouTube title (new): myth question vs challenge question** on the 12:00 YouTube slots. B myth ("Do carrots really help you see in
  the dark?"): w4-02, w4-08, w4-11, w4-17. A challenge ("Can only 1% pass this map quiz?"): w4-05, w4-14, w4-20. Metric: YouTube views at 72 h.
- Ladder tease test: w4-20 (teased) vs w2-17/w2-20 (no tease). Success: avg watch ≥ first answer + 3 s.

Series: New Year traditions (Thu 19 → Fri 07), misquotes movies (Fri 19 → Sat 07), body myths (Sat 19 → Sun 07), sayings (Sun 19 →
Mon 07), history myths (Mon 19 → Tue 07), school science (Tue 19 → Wed 07). Bonus questions: w4-04 (first country to see New Year),
w4-21 (goldfish memory). Facts: pipeline/w4/sources.md (3 claims narrowed or dropped). Schedule, topic and creative scores:
stillbelieve/scores-w4.json and queue items w4-01 … w4-21.

## 12. Growth levers outside the reels (owner)
1. **Approve faster / standing approval:** a 1-tap reply ("ya") on the Tuesday message keeps the account posting; or tell me to send it
   on Monday. The six silent days cost roughly 2,000 IG views (18 slots × ~115 median) and 500–1,000 YouTube views.
2. **YouTube phone verification** (youtube.com/verify) — still the only way to lift the ~1 upload/day cap; YouTube is where both breakouts happened.
3. **TikTok**: 40 videos, 1 like, 0 views in Buffer stats → the account is not distributed. Open TikTok Studio, check video privacy and
   any violation notice, and post one reel manually from the phone with a trending sound.
4. Pin a comment with the answer + a question on IG reels; share each new reel to Stories.
