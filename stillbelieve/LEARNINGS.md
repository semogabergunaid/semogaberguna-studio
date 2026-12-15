# Learnings log — Still Believe?

Cumulative. Every weekly production READS this first and APPENDS a dated section at the end of its run.
Each learning = evidence (numbers) → rule for next week → how we'll know it worked. Retire rules that the data stops supporting.

## How to run a post-mortem (every week, every posted reel)
1. Results: IG metrics.csv (views, reach, avg watch, saves, shares, comments), xmetrics.jsonl (TikTok, YouTube), follower counts.
2. Retention point: avg watch seconds ÷ length = watch-through. Map the avg watch second onto the reel's beat timeline
   (spec in pipeline/wN/spec + VO durations, or the contact sheet at 1 frame/s) → name the exact beat where the average viewer left.
   If most reels lose people at the same kind of beat, that beat is the problem, not the topic.
3. Compare within pairs that differ in one thing (long vs short version, Part 1 vs Part 2, same format different topic, same topic
   different platform) — these are our natural A/B tests.
4. Creative: re-watch the top and bottom reel per platform; write what the top one does that the bottom one doesn't (hook wording,
   first image, pace, payoff strength).
5. Topic: topic_rank.py + comments. Platform: which platform gives most views and follows per post — weight production toward it.
6. Write 3–6 learnings in the format below. No learning without a number.

## 2026-12-14 — first 12 reels (10–14 Dec)
Data: IG 7–155 views per reel, reach 3–134, 1 follower; 0 saves, 0 shares, 0 comments on IG. YouTube Shorts: r4 885 views,
r1 337, r9 232, r10a 154. TikTok: every post reports 0 views / 0 reach after 1–3 days (r1 never published: Buffer error).

1. **Shorter wins.** The 29–35 s re-cuts got 98–155 IG views; the 50–70 s originals got 7–61. Watch-through 27–34% vs 15–17%.
   → Rule: 20–35 s stays. Week 2 target ≤ 30 s for 07:00 quick-fires.
2. **Viewers leave at ~9–10 s on every reel, whatever its length** (avg watch 7.6–10.8 s on 11 of 12 reels). In our formats that is the
   end of the first question → start of the first countdown. The 4–5 s timer is a dead zone for cold viewers.
   → Rule: first timer max 3 s, with motion (punch, ticking numbers, hint image) during it; reveal one answer before 8 s; test a
   "no-timer rapid reveal" variant against the timer version. Success = avg watch > 12 s.
3. **YouTube Shorts is the growth engine right now** (885 views on one Short vs 155 best on IG; TikTok 0). YouTube allows 2 uploads/day
   via Buffer → YouTube gets the 12:00 and 19:00 reels, so those two slots get the strongest topics.
4. **Pop culture / movie secrets is the strongest topic so far** (r4: best on YouTube 885 and 3rd on IG 132). Real/Fake is the strongest
   IG format (155, 128). Old-history timelines (r9, r2) are weaker. → Double down: movie/TV secrets series; keep Real/Fake.
5. **Comment prompts are not converting (0 comments on IG).** "Comment your score" asks too much of a cold viewer.
   → Rule: binary one-tap prompts ("Type A or B", "1, 2 or 3"), show the prompt on screen during the timer, and end on a debatable
   bonus question. Success = any reel with ≥ 3 comments.
6. **Series parts keep ~80% of Part 1's reach** (r10b 128 vs r10a 155) — parts are fine; follows from them still unmeasured.
7. **TikTok distribution is broken, not the content** — 0 reach on every post means the videos are not being shown at all
   (possible causes: posts held as private/under review, account flagged, or metrics not available for this account type).
   Owner to check TikTok Studio; until fixed, don't judge content by TikTok numbers.

## 2026-12-15 — week 1 post-mortem (14 reels, 10–15 Dec) → week 2 rules
Data: IG 7–156 views per reel (1,371 total), 0 saves/shares/comments, 1 follower. YouTube: 7 Shorts live, 2,011 views (r4 986).
TikTok: 5 views on 14 posts. Full report: stillbelieve/reports/week-1.md.

1. **The first answer is the retention cliff.** 8 of 11 re-cut reels lost the average viewer before or at their first answer, which
   came at 9–17 s in every reel. The only reel past 12 s avg watch is r6 ladder-geo (16.5 s, 45% WT): visible 90/50/1% level bar +
   "only 1% pass all three" promise. → Rule: first answer < 8 s in every reel — check `python3 pipeline/wN/timeline.py` before
   rendering (prints first-answer time + length); timers 2–3 s; ladder structure gets ≥ 4 slots/week.
   Success: median IG avg watch ≥ 11 s and ≥ 3 week-2 reels ≥ 12 s.
2. **Viewers leave right after reveal 1 when nothing new is promised.** Real/Fake avg watch 10.0–10.7 s = 0–1 s after reveal 1 (~9.5 s).
   → Rule: the reveal-1 line always ends with an open loop ("But the next one fools almost everyone."), next question follows with no gap.
   Success: Real/Fake avg watch ≥ reveal-1 time + 4 s (≈ 11 s).
3. **Spot the Lie loses people while statements are read** (r4 8.9 s, r11 7.8 s — both mid statement 2; answer at ~17 s), yet r4 is our
   YouTube breakout (986 = 5.6× YouTube median). → Rule: "fast lie" — all three cards slam in after the hook, read during a 3 s
   spotlight timer, reveal by ~8 s (lie.html `meta.mode='all'`). Movie secrets gets a 3-part series (double-down rule).
   Success: fast-lie IG avg watch ≥ 10 s; movie series ≥ 500 YouTube views per part on YouTube.
4. **YouTube uploads fail silently.** 6 of 13 Buffer YouTube posts ended in `error: daily posting limit` while queue.json stored the
   Buffer id as done (limit behaves like 2 per rolling 24 h; any third attempt fails). → Rule: YouTube gets only the 12:00 and
   19:00 reels; every metrics run checks Buffer post status (list_posts on the YouTube channel) and writes `error:…` into
   `xpost.youtube` for failures. Success: 0 unnoticed failures; 14 Shorts live per week.
5. **07:00 is the best Instagram slot so far** (avg 130 views, 4 reels) vs 12:00 (107) and 19:00 (98); Part 2s at 07:00 kept 83–368% of
   Part 1. → Rule: 07:00 still gets strong topics (IG + TikTok), not leftovers. Success: week-2 07:00 reels ≥ IG median.
6. **TikTok is not distributing at all** (5 views / 14 posts / 5 days) and the comment-prompt rule failed (0 IG comments; reach ~100
   is too small for comments to appear). → Owner action: check TikTok video privacy + account status and post one reel manually from
   the phone. Comment prompts stay binary but are no longer a success metric until reach > 500 per reel.
