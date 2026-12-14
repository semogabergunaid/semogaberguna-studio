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
