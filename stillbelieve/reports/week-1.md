# Week 1 post-mortem + week 2 plan — written 15 Dec 2026 (09:20–11:00 WIB)

Covers every reel posted 10–15 Dec (14 on Instagram, 14 sent to TikTok, 7 actually live on YouTube).
Data: Instagram insights pulled 15 Dec 09:25 WIB (ig.py MODE='insights'), Buffer per-post metrics (TikTok updated 15 Dec 07:11 WIB,
YouTube updated 14 Dec 18:25 WIB — the YouTube Data API quota was exhausted today, so no fresher YouTube numbers or subscriber count).

## 1. Followers vs target
| Platform | Followers | Notes |
|---|---|---|
| Instagram @stillbelieve.daily | **1** | 14 reels, 1,371 views total |
| YouTube @stillbelieve.trivia | unknown (API quota exceeded) | 7 Shorts live, 2,011 views, 21 likes, 1 comment |
| TikTok @stillbelieve.daily | ~0 | 14 posts, **5 views total** |
| **Total** | **≈1–5 of 10,000** | 26 days left → ~385 new followers/day needed |

We are far off pace. The two blockers are distribution, not content: TikTok shows nothing, and YouTube (our best platform) silently dropped 6 of 13 uploads.

## 2. Results per reel
Instagram (latest snapshot; watch-through = avg watch ÷ length):

| Reel | Slot | Len | IG views | Reach | Avg watch | WT | YouTube views | TikTok views |
|---|---|---|---|---|---|---|---|---|
| r8-myth-school | Thu 12 (orig 60 s) | 59.7 | 25 | 17 | 10.3 | 17% | 6 | 0 |
| r1-ladder-animals | Thu 19 (orig 50 s) | 50.1 | 7 | 3 | 22.5 | 45% | 339 | 4 |
| r9-wcf-quickfire | Fri 12 (orig 70 s) | 70.3 | 61 | 46 | 10.8 | 15% | 233 | 1 |
| r2-wcf-mammoth | Fri 19 | 34.7 | 98 | 77 | 9.5 | 27% | failed | 0 |
| r5-wcf-oxford | Sat 07 | 29.0 | 121 | 105 | 9.4 | 32% | failed | 0 |
| r4-lie-cinema | Sat 12 | 33.0 | 133 | 115 | 8.9 | 27% | **986** | 0 |
| r10a-real-fake-p1 | Sat 19 | 31.0 | **156** | 135 | 10.7 | 34% | 176 | 0 |
| r10b-real-fake-p2 | Sun 07 | 32.7 | 130 | 111 | 10.0 | 31% | failed | 0 |
| r11-lie-nostalgia | Sun 12 | 35.4 | 111 | 104 | 7.8 | 22% | failed | 0 |
| r3a-mandela-p1 | Sun 19 | 30.5 | 108 | 96 | 8.9 | 29% | 138 | 0 |
| r3b-mandela-p2 | Mon 07 | 18.7 | 153 | 139 | 6.0 | 32% | 133 | 0 |
| r6-ladder-geo | Mon 12 | 36.7 | 123 | 100 | **16.5** | **45%** | failed | 0 |
| r13a-tf-geo-p1 | Mon 19 | 32.2 | 31 | 27 | 5.3 | 16% | failed | 0 |
| r13b-tf-geo-p2 | Tue 07 | 31.5 | 114 (1.5 h) | 105 | 8.6 | 27% | — (07:00) | 0 |

Saves, shares, comments on Instagram: **0 on all 14**. IG median views (re-cut era, r2–r13b) ≈ 117.

YouTube "failed" = Buffer post status `error: daily posting limit reached`, although queue.json had stored the Buffer id as if it
were done. Fixed in queue.json today (r5, r10b, r11, r6 now `error:…`; r2 and r13a were already marked).

## 3. Retention point (where the average viewer leaves)
Method: 1 frame/s contact sheet of every re-cut reel, avg-watch second marked (scratch sheet, not committed).

| Reel | Avg watch | Beat at that second | First answer at |
|---|---|---|---|
| r4 lie-cinema | 8.9 s | reading statement 2 of 3 | ~17 s |
| r11 lie-nostalgia | 7.8 s | reading statement 2 of 3 | ~17 s |
| r10a real-fake p1 | 10.7 s | 1 s after reveal 1 | ~9.5 s |
| r10b real-fake p2 | 10.0 s | at reveal 1 | ~9.5 s |
| r3a mandela p1 | 8.9 s | last second of the 4 s timer | ~9.3 s |
| r3b mandela p2 | 6.0 s | options appear, before the timer | ~11 s |
| r13a tf-geo p1 | 5.3 s | question 1 card, before the timer | ~9.5 s |
| r13b tf-geo p2 | 8.6 s | timer, second 2 of 4 | ~10 s |
| r5 wcf-oxford | 9.4 s | 5 s timer | ~11.5 s |
| r2 wcf-mammoth | 9.5 s | 5 s timer ("3") | ~12 s |
| **r6 ladder-geo** | **16.5 s** | level-2 timer (stayed through answer 1 at 9 s) | ~9 s |

**8 of 11 reels lose the average viewer before or right at their first answer; every first answer came at 9–17 s.**
The one exception, r6, has a visible 90% / 50% / 1% level bar and a hook that promises escalation ("only 1% pass all three").
Real/Fake viewers wait for answer 1 and then leave: nothing new was promised.

## 4. Natural A/B pairs
- **Long vs short** (same content): 50–70 s originals 7–61 IG views, 29–37 s re-cuts 98–156 → shorter keeps winning.
- **Part 1 → Part 2**: r10a 156 → r10b 130 (83%) · r3a 108 → r3b 153 (142%) · r13a 31 → r13b 114 in 1.5 h. Part 2s at 07:00 hold or beat Part 1.
- **Slot (IG)**: 07:00 avg 130 views (4 reels) · 12:00 avg 107 (4) · 19:00 avg 98 (4). 07:00 is the best IG slot so far.
- **Same reel, two platforms**: r4 133 IG vs 986 YouTube (7.4×); r1 7 IG vs 339 YouTube. YouTube Shorts gives 2–7× IG per post.
- **Same format, different topic**: Spot the Lie movies (r4) 8.9 s / 133 views vs nostalgia (r11) 7.8 s / 111 views.

## 5. Creative: top vs bottom
- Top retention (r6 ladder-geo, 45% WT): big single-word answers full-screen (PACIFIC, FRANCE), bright full-bleed media (blue ocean
  footage, time-zone map), progress pills that fill up, a hook number (1%) that sets a goal.
- Top YouTube (r4 lie-cinema, 986): famous films in the first line, a shark photo, strong "no way" payoff (raptor calls = tortoises).
- Bottom (r13a tf-geo-p1, 16% WT, 31 views): busy first image (Reno arch sign with its own text) behind a long claim — the eye
  has two texts to read at 5 s; a 4 s timer follows. Lie reels read three statements before any payoff.

## 6. Topics
`topic_rank.py` (11 reels > 24 h; IG + TikTok + YouTube): animals 40.6 (1 reel) · nostalgia 35.7 (1) · weird facts 33.0 (2) ·
history 32.2 (4) · pop culture 30.8 (3). Angles: movie secrets 40.7 · animal facts 40.6 · school myths 38.0 · timeline surprises 35.9.
Caveat: YouTube contributes views only and failed uploads count as 0 views, so pop culture is under-ranked; on raw YouTube views
pop culture/movie secrets is the clear #1 (r4 986).
- **Breakout**: r4 movie secrets = 986 YouTube views = 5.6× the YouTube median (176) → double down: 3-part movie-secrets series (Thu 19:00 – Fri 19:00).
- **Deprioritised**: old-history timelines / Which Came First (r9 61, r2 98 IG views — bottom third; r5 never reached YouTube). Not used in week 2.
- Instagram comments: none to read (MODE='comments' returned 0 unanswered comments; 0 comments in total).

## 7. Market demand (TOPICS.md §2)
The YouTube search scan could not run: YouTube Data API quota exceeded (403 quotaExceeded) on the connected account today.
Fallback: web search + our own YouTube results.

| Topic | Evidence | Strength |
|---|---|---|
| Christmas trivia / myths | Every major list site runs Christmas fact/quiz pages this week (Mental Floss quizzes, Bored Panda, Reader's Digest-style lists); 7–10 days to 25 Dec | high |
| Christmas movie secrets | Our r4 movie secrets = 986 YouTube views; Home Alone / Die Hard trivia resurfaces every December | high |
| Winter / solstice science | Solstice 21 Dec (Monday), perihelion 3 Jan | med |
| Animal facts (reindeer, polar bears) | Evergreen Shorts niche, seasonal reindeer angle; our r1 animals 339 YouTube | med |
| Food origins | Evergreen "food lies" format, untried by us | med |
| Tech nostalgia / word origins | Our r11 2000s tech 111 IG; word origins untried (wild card) | low–med |

## 8. Did last week's rules work? (LEARNINGS 2026-12-14)
| Rule | Verdict | Evidence | Decision |
|---|---|---|---|
| 1 Shorter wins (20–35 s) | worked | re-cuts 98–156 views vs originals 7–61; r3b 18.7 s = 153 | keep |
| 2 Timer ≤ 3 s, answer < 8 s, test no-timer | not yet testable — no aired reel was built with it | retention map above strengthens it (8/11 leave before answer 1) | keep, now enforced by `pipeline/w2/timeline.py` |
| 3 YouTube = growth engine, gets 12:00 + 19:00 | partly | 7 Shorts 2,011 views vs IG 14 reels 1,371 — but 6/13 uploads failed silently | keep + verify Buffer status every run |
| 4 Pop culture / movie secrets strongest; Real/Fake strongest IG | worked | r4 breakout 986; r10a still #1 IG (156) | keep, 3-part series |
| 5 Binary comment prompts → ≥ 3 comments | failed | 0 IG comments on 14 reels (r4/r11 already used "comment 1, 2 or 3") | change: with ~100 reach comments can't move; push reach first, keep binary prompts in caption line 2 and on the timer |
| 6 Series parts keep ~80% | worked (better) | 83%, 142%, 368% | keep series (Part 2 at 07:00) |
| 7 TikTok broken | still broken | 5 views on 14 posts in 5 days | escalate to owner (manual test post from the phone) |

## 9. Week 2 plan (Thu 17 – Wed 23 Dec) — 21 reels
Allocation: top audience topics (pop culture / movie secrets, animals, nostalgia, seasonal follow-ups) 11 · high-demand untried
(Christmas myths/world, winter science, food, human body) 6 · wild cards (word origins, geography revisit) 4.
Format mix: winners 13 = 62% (Spot the Lie 4 incl. the 3-part movie series, Real/Fake 4, ladder 4, Mandela 1) · tests 8 = 38%
(no-timer Real/Fake, challenge-hook ladder, True/False Christmas ×2, quick-fire food ×2, no-timer Myth/Fact words ×2).

**A/B tests**
- **AB1 timer vs no timer** — w2-05 Real/Fake animals WITH 2–3 s timers (Fri 12:00) vs w2-11 Real/Fake animals with NO timer (Sun 12:00). Same format, topic, slot, 2 rounds. Metric: IG avg watch & watch-through, YouTube views.
- **AB2 ladder hook: number claim vs challenge question** — "Only 1% …" (w2-02, w2-14, w2-20) vs "Can you pass level three?" (w2-08, w2-17). All 12:00, all on YouTube. Metric: avg watch at 3 s (IG) and views.
- Format test: "fast lie" (all three cards at once, read during a 3 s spotlight timer, reveal 6.5–7.8 s) on all 4 lie reels; baseline = r4/r11 (7.8–8.9 s avg watch).

Schedule, topic and creative scores: see `stillbelieve/scores-w2.json` and the queue items (ids w2-01 … w2-21).
Facts and sources: `pipeline/w2/claims.md` + `pipeline/w2/sources.md`.

## 10. Template / pipeline changes this week
- `lie.html`: `meta.mode='all'` — cards slam in right after the hook, stay readable during the timer, spotlight cycles 1-2-3 every 0.5 s (motion during the countdown).
- `wcf.html`: versus section no longer static — plates trade a spotlight every 0.6 s, photos push in (WCF paused this week, fix ready).
- `sb.css`: end card is now translucent over the reel's opening image (spec `end.media` = hook image) → the last frame loops visually into the first.
- `pipeline/render.py` added (reel.py imported a never-committed module; stand-in keeps the renderer working in a fresh container).
- `pipeline/w2/timeline.py` prints first-answer time and length for every spec before rendering (gate: first answer < 8 s, 20–35 s).
