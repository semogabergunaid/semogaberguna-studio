# Week 2 post-mortem + week 3 plan — written 22 Dec 2026 (09:25–13:00 WIB)

Covers every reel posted since the week-1 report (15 Dec 11:00 WIB): r7, r12a, r12b, r14a, r14b (week-1 re-cuts), r13b (late
snapshot) and w2-01 … w2-16. w2-17 … w2-21 are approved and post 22–23 Dec; they are judged next week.
Data: Instagram insights 22 Dec (metrics.csv, today's metrics run + ig.py MODE='insights' at 09:30 WIB: 2 followers, 35 reels),
xmetrics.jsonl (Buffer, TikTok/YouTube to 21 Dec), YouTube public view counts via TikHub channel-shorts scan (22 Dec, because the
YouTube Data API answered 403 quotaExceeded again), TikTok public profile via TikHub.

## 1. Followers vs target (10,000 by ~10 Jan 2027)
| Platform | Followers | Change since 15 Dec | Notes |
|---|---|---|---|
| Instagram @stillbelieve.daily | **2** | +1 | 35 reels, 3,684 views in total; 0 saves, 0 shares, 0 comments |
| YouTube @stillbelieve.trivia | hidden (API quota) | — | 23 Shorts live, 3,293 channel views (2,011 on 15 Dec → +1,282) |
| TikTok @stillbelieve.daily | **0** | 0 | 35 videos, 1 like in total; still not distributed |
| **Total** | **≈ 2 + YouTube subs** | | 19 days left → ~525 follows/day needed |

Honest read: content changes alone cannot close this gap. Reach per reel is flat (IG ~100–160, YouTube 0–111 this week, TikTok 0).
Distribution fixes (TikTok, YouTube upload limit) and one breakout are the only realistic routes; see §10.

## 2. Results per reel (latest snapshot)
| Reel | Slot | Len | IG views | Reach | Avg watch | WT | YouTube | TikTok |
|---|---|---|---|---|---|---|---|---|
| r13b-tf-geo-p2 | 15 Dec 07:00 | 31.5 | 114 | 105 | 8.5 | 27% | 94 | 0 |
| r7-lie-history (classic lie) | 15 Dec 12:00 | 35.2 | **182** | 155 | **13.3** | 38% | 43 | 0 |
| r12a-quotes-p1 (Mandela, 4 s timer) | 15 Dec 19:00 | 30.0 | 152 | 134 | **12.8** | **43%** | 142 | 0 |
| r12b-quotes-p2 | 16 Dec 07:00 | 19.4 | 114 | 97 | 8.0 | 41% | 84 | 0 |
| r14a-exam-p1 | 16 Dec 12:00 | 30.7 | 110 | 104 | 3.2 | 10% | 66 | 0 |
| r14b-exam-p2 | 16 Dec 19:00 | 26.9 | 119 | 99 | 8.7 | 32% | 0 | 0 |
| w2-01-rf-xmas | 17 Dec 07:00 | 29.3 | **161** | 132 | 11.4 | 39% | failed | 0 |
| w2-02-ladder-winter | 17 Dec 12:00 | 33.1 | 33 | 31 | 6.9 | 21% | failed | 0 |
| w2-03-lie-movies-p1 (fast lie) | 17 Dec 19:00 | 22.3 | 112 | 103 | 7.2 | 32% | 92 | 0 |
| w2-04-lie-movies-p2 (fast lie) | 18 Dec 07:00 | 20.8 | 61 | 63 | 4.5 | 22% | 47 | 0 |
| w2-05-rf-animals-timer | 18 Dec 12:00 | 24.3 | 146 | 121 | 10.7 | **44%** | failed | 0 |
| w2-06-lie-movies-p3 (fast lie) | 18 Dec 19:00 | 20.2 | 112 | 101 | 5.1 | 25% | 111 | 0 |
| w2-07-mandela-quotes (2–3 s timers) | 19 Dec 07:00 | 21.8 | 126 | 108 | 6.7 | 31% | failed | 0 |
| w2-08-ladder-tech | 19 Dec 12:00 | 33.5 | 114 | 101 | 7.8 | 23% | 11 | 0 |
| w2-09-tf-xmas-p1 | 19 Dec 19:00 | 29.7 | 120 | 97 | 10.3 | 35% | failed | 0 |
| w2-10-tf-xmas-p2 | 20 Dec 07:00 | 22.7 | 132 | 124 | 7.4 | 32% | failed | 0 |
| w2-11-rf-animals-notimer | 20 Dec 12:00 | 20.5 | 130 | 108 | 7.2 | 35% | 3 | 0 |
| w2-12-qf-food-p1 | 20 Dec 19:00 | 25.6 | 118 | 99 | 7.4 | 29% | failed | 0 |
| w2-13-qf-food-p2 | 21 Dec 07:00 | 20.9 | 141 | 123 | 6.2 | 30% | failed | 0 |
| w2-14-ladder-body | 21 Dec 12:00 | 31.9 | 66 (20 h) | 59 | 4.5 | 14% | 98 (<1 day) | 0 |
| w2-15-mf-words-p1 | 21 Dec 19:00 | 28.1 | 35 (13 h) | 31 | 5.8 | 21% | failed | 0 |
| w2-16-mf-words-p2 | 22 Dec 07:00 | 25.6 | 5 (1.5 h) | 5 | 5.8 | 23% | failed | 0 |

Week-2 medians (IG, reels > 24 h): 120 views, avg watch **7.1 s** (week-1 re-cuts: 8.9 s), watch-through 31%.
Saves/shares/comments: 0 on all. YouTube: only **6 of 16** week-2 reels went live (10 failed: Buffer now allows 1 YouTube post/day,
direct API uploads hit "quota: video uploads per day"). The ones that did go live got 3–111 views.

## 3. Retention point (avg watch mapped on the beat timeline, pipeline/w2/timeline.json)
| Reel | Avg watch | Beat at that second | First answer |
|---|---|---|---|
| w2-01 rf-xmas | 11.4 s | answer 1 (+4.4 s, during the "next one fools almost everyone" tease) | 7.0 s |
| w2-05 rf-animals (timer) | 10.7 s | answer 1 (+4.2 s, tease) | 6.4 s |
| w2-09 tf-xmas-p1 | 10.3 s | answer 1 (+3.2 s) | 7.1 s |
| w2-11 rf-animals (no timer) | 7.2 s | answer 1 (+1.3 s) | 6.0 s |
| w2-02 ladder-winter | 6.9 s | **exactly at answer 1** | 6.9 s |
| w2-08 ladder-tech | 7.8 s | answer 1 (+1.6 s) | 6.2 s |
| w2-07 mandela (2–3 s timers) | 6.7 s | timer 1 (+1.3 s), just before answer 1 | 7.3 s |
| w2-03/04/06 fast lie | 7.2 / 4.5 / 5.1 s | inside the 3 s timer while three cards are on screen | 6.5–7.8 s |
| w2-12/13 quick-fire food (no timer) | 7.4 / 6.2 s | answer 1 (+0.4–1.9 s) | 5.6–5.8 s |
| w2-14 ladder-body | 4.5 s | question 1 ("TRY THIS") on a dark card with no photo | 7.1 s |
| w2-15/16 myth/fact words (no timer) | 5.8 s | the 0.6 s pause before answer 1 | 6.1–6.3 s |
| r12a mandela (4 s timers) | 12.8 s | answer 1 (+0.8 s) | ~12 s |
| r7 classic lie | 13.3 s | the reveal | ~13 s |

**The average viewer watches until the first answer and leaves.** Moving the first answer earlier (rule of 15 Dec) only moved the
exit earlier: week-2 median avg watch fell from 8.9 s to 7.1 s. The only reels that kept people past answer 1 were Real/Fake and
True/False reels whose answer 1 carried a 3–7 s explanation + tease ("…the next one fools almost everyone"): +3.2 to +4.4 s.

## 4. Natural A/B pairs
- **Same template, same angle, different timing**: r12a misquotes (4 s timers, answer ~12 s) 12.8 s avg / 43% WT / 152 views / 142 YT
  vs w2-07 misquotes (2–3 s timers, answer 7.3 s) 6.7 s / 31% / 126 views. Later answer = longer watch AND higher watch-through.
- **Classic vs fast Spot the Lie**: r7 classic 13.3 s / 182 views; r4/r11 classic 7.8–8.9 s · fast lie w2-03/04/06 4.5–7.2 s.
- **AB1 timer vs no timer** (planned): w2-05 with 2–3 s timers 10.7 s / 44% WT / 146 views vs w2-11 no timer 7.2 s / 35% / 130.
  No-timer food and words reels also sat at 5.8–7.4 s. → timer wins.
- **AB2 ladder hook** (planned, partial): challenge "Can you pass level three?" w2-08 7.8 s / 114 views vs number claim "Only 1%…"
  w2-02 6.9 s / 33 views and w2-14 4.5 s / 66 views. Challenge leads 2–0; w2-17 (challenge) and w2-20 (number) air 22–23 Dec.
- **Part 1 → Part 2** (IG): w2-03 112 → w2-04 61 (54%), w2-09 120 → w2-10 132 (110%), w2-12 118 → w2-13 141 (119%), r12a 152 → r12b 114 (75%).
- **Slot** (IG, week 2): 07:00 avg 132 views (5 reels), 12:00 avg 98 (5), 19:00 avg 99 (5). 07:00 is again the best IG slot.

## 5. Creative: top vs bottom (1 frame/s strips, scratch)
- Top (r7 13.3 s, r12a 12.8 s, w2-01 11.4 s): the first line **accuses the viewer about something famous** ("You've been quoting these
  wrong your whole life", "Most people pick wrong", Coca-Cola's Santa). Big two-word hook text. Each beat brings a new full-bleed or
  framed photo.
- Bottom (w2-14 4.5 s, w2-04 4.5 s, w2-15 5.8 s, w2-02 33 views): neutral label hooks ("Only one percent…", "Part two…", "Words you
  say every day…"); w2-14 spends 2–7 s on a dark "TRY THIS" card with no photo; w2-04 puts three dense text cards on screen at once;
  w2-15 uses small generic engravings.
- Real/Fake template shows the photo as a 848×500 card (≈ 22% of the frame) → enlarged to 848×620 and brightened for week 3.

## 6. Topics
`topic_rank.py` (32 reels): science 34.0 · mixed 33.6 · food 33.2 · weird facts 32.6 · animals 30.8 · seasonal 28.8 · nostalgia 27.9 ·
history 26.1 · geography 25.0 · pop culture 20.5. Angles: misquotes 37.1 · tech origins 35.6 · 2000s tech 34.9 · mandela effect 34.0.
Caveat: pop culture's low score comes from the three fast-lie reels (a format failure) and failed YouTube uploads; on IG the
misquotes angle (r12a 152, w2-07 126) and history myth r7 (182) are top-5.
- Double down: **misquotes** (#1 angle, r12a) → two 2-part series in week 3; **famous-myth Real/Fake** (w2-01, w2-05) → 9 reels.
- Kill / pause 2 weeks: **word origins** (w2-15 35 views / 5.8 s; bottom quartile on IG with 0 YouTube), **no-timer quick-fire**
  (format), **fast lie** (format). Ladder deprioritised to 1 slot (4 ladders: 33–114 views, 4.5–7.8 s).
- Breakout: none this week (best IG 161 = 1.3× median; best YouTube 111).
- Instagram comments: MODE='comments' → 0 comments to read.

## 7. Market demand (TOPICS.md §2) — TikHub YouTube Shorts search, this month, sorted by views (22 Dec)
| Topic | Evidence | Strength |
|---|---|---|
| Christmas movie facts | "Fun facts you didn't know about Elf" 3.8M, Home Alone facts 3.9M / 1.3M, Charlie Brown Christmas facts 0.9M | high |
| Christmas traditions that sound fake | "Christmas traditions that sound FAKE (but aren't)" 1.4M — our exact Real/Fake format | high |
| Christmas Eve supermoon | "The Moon will break 3 records this Christmas Eve" 2.7M, "Christmas Eve Supermoon" 1.9M | high (topical, 24 Dec) |
| Animal facts | top Shorts 7–16M ("scariest animal voices", "strange animal facts most people don't know") | high |
| New Year | top results are Hindi comedy/greetings (1–4.6M); little English trivia → open niche, seasonal 31 Dec | med |
| History / myths / mandela / geography | search returned no results for several queries (API flakiness); our own data: misquotes + history myths strongest | med |

## 8. Did last week's rules work? (LEARNINGS 2026-12-15)
| Rule | Success criterion | Result | Decision |
|---|---|---|---|
| 1 First answer < 8 s, timers 2–3 s | median IG avg watch ≥ 11 s, ≥ 3 reels ≥ 12 s | **failed**: median 7.1 s, 0 reels ≥ 12 s | **retire** (it backfired; see L1) |
| 2 Reveal-1 ends on an open loop | Real/Fake avg watch ≥ reveal-1 + 4 s | **worked** on timer reels (+4.4, +4.2 s); failed without timer (+1.3) | keep, extend to every format |
| 3 Fast lie | fast-lie IG avg watch ≥ 10 s; movie series ≥ 500 YT views/part | **failed**: 4.5–7.2 s; 92 / 47 / 111 YT | **retire**; classic lie v2 |
| 4 YouTube only 12:00 + 19:00, check Buffer status | 0 unnoticed failures, 14 Shorts/week | failures noticed ✓, but **6/16 live** | change (see L5) |
| 5 07:00 gets strong topics | week-2 07:00 reels ≥ IG median | **worked**: 4 of 5 ≥ 120 (avg 132) | keep |
| 6 TikTok owner check | — | still 0 views (35 posts, 1 like) | escalate again |
| AB1 timer vs no timer | — | timer wins (10.7 vs 7.2 s) | no-timer retired |
| AB2 ladder hook | — | challenge 2–0 so far | keep challenge; final verdict after w2-17/w2-20 |

## 9. Week 3 plan (Thu 24 – Wed 30 Dec) — 21 reels
Allocation: top audience topics 12 (misquotes ×4, history myths ×2, Christmas myths, movie secrets, animals, food, science ×2) ·
high-demand untried 5 (New Year ×3, space, inventions) · wild cards 4 (dinosaurs, body myths ×2 revisited with Real/Fake, geography
ladder with accusation hook).
Format mix: winners 13 = 62% (Real/Fake neutral hook ×4, Mandela misquotes ×4, True/False ×2, classic lie ×3) · tests 8 = 38%
(accusation-hook Real/Fake ×5, ladder with accusation hook ×1, classic lie v2 with share CTA ×2).

**A/B tests**
- **AB3 hook: accusation vs neutral label** on Real/Fake — A neutral ("Real or fake? Animal edition."): w3-01, w3-05, w3-12 ·
  B accusation ("You've been blaming the turkey for years.", "You've been drawing the Sun the wrong colour."): w3-08, w3-15, w3-16,
  w3-17, w3-20. Metric: IG avg watch and views; YouTube views where live.
- **AB4 end CTA: share vs comment** — B "Send this to someone who…" on w3-02, w3-11, w3-14, w3-17, w3-21 (+ caption line) ·
  A binary comment prompt on the rest. Metric: IG shares (0 on all 35 reels so far) and comments.
- Timing change (not an A/B, applied everywhere from the r12a/w2-07 natural pair): 3–4 s timers with motion, first answer 7–12 s.

Series: misquotes (Thu 19 → Fri 07), history myths (Fri 19 → Sat 07), school myths (Sat 19 → Sun 07), New Year (Sun 19 → Mon 07),
body myths (Mon 19 → Tue 07), never-said lines (Tue 19 → Wed 07). Bonus questions: w3-01 (Donald Duck), w3-05 (goldfish), w3-13
(first country to see New Year → answered Wed 19:00), w3-20 (Velociraptor size).
Schedule, topic and creative scores: `stillbelieve/scores-w3.json` and queue items w3-01 … w3-21. Facts: `pipeline/w3/claims.md`,
sources `pipeline/w3/sources.md` (2 claims dropped: sloth breath-holding = myth; Cleopatra's ancestry = disputed).

## 10. Template / pipeline changes this week
- `rapid.html`: photo card 848×500 → 848×620, background photo brighter (.42 → .55), claim/options/timer moved down accordingly.
- `lie.html`: classic mode no longer dims the screen during the timer; the spotlight cycles 1-2-3 (motion) with the cards readable;
  timer sits under the cards. Builder: statements ≤ 7 spoken words, VO 1.08×, 2 s timer → reveal at 11.0–11.9 s.
- `pipeline/w3/timeline.py`: gate changed to first answer ≤ 12 s (was < 8 s), length 20–35 s.
- Media: Wikimedia is blocked in the cloud container; images are fetched in the Composio workbench (PD/CC0/CC BY only) and pushed
  to a `media-w3` branch, then pulled. Credits in `pipeline/films/sb/media/credits.json`.

## 11. Growth levers outside the reels (owner)
1. **TikTok** (35 posts, 0 views): open TikTok Studio → check each video's privacy ("Everyone") and any "under review / violation"
   notice; post one reel manually from the phone with a trending sound. If manual posts get views, the Buffer connection posts as
   private/draft and must be reconnected.
2. **YouTube upload limit**: verify the channel by phone at youtube.com/verify (unverified channels get a low daily upload cap —
   the direct API now fails with "video uploads per day"); this is what lets all 3 daily reels reach YouTube.
3. Pin a comment with the answer + a question on each IG reel; reply to every comment in the first hour.
4. Trial Reels unlock at 1,000 followers; until then, share each reel to Stories (IG pushes Story-shared reels to existing followers).
