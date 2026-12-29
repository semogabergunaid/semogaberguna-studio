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

## 2026-12-22 — week 2 post-mortem (22 reels, 15–22 Dec) → week 3 rules
Data: IG 5–182 views per reel (median 120 for reels > 24 h), avg watch median 7.1 s (week-1 re-cuts 8.9 s), 0 saves/shares/comments,
2 followers. YouTube: 6 of 16 week-2 uploads live (3–111 views); channel 3,293 views total. TikTok: 0 followers, 0 views.
Full report: stillbelieve/reports/week-2.md. Rules 1 and 3 of 15 Dec are retired by this section.

1. **Viewers stay until the first answer — then leave. Earlier answers just mean earlier exits.** Same template + angle, natural
   A/B: r12a misquotes (4 s timers, answer ~12 s) 12.8 s avg / 43% WT / 152 views vs w2-07 misquotes (2–3 s timers, answer 7.3 s)
   6.7 s / 31% / 126. Classic lie r7 (reveal ~13 s) 13.3 s / 182 views vs fast lie (reveal 6.5–7.8 s) 4.5–7.2 s. Week-2 median avg
   watch fell 8.9 → 7.1 s after the "< 8 s" rule. → Rule: first answer at **7–12 s** after a build with motion every ≤ 2 s
   (3–4 s timers, statement-by-statement reading); `timeline.py` gate is now ≤ 12 s. Success: week-3 median IG avg watch ≥ 9.5 s.
2. **Only a tease keeps people past answer 1.** Real/Fake and True/False reels with a 3–7 s answer + "the next one fools almost
   everyone" held +3.2 to +4.4 s past reveal 1 (w2-01 11.4 s, w2-05 10.7 s, w2-09 10.3 s); ladders and no-timer reels lost the viewer
   0–1.9 s after it. → Rule: every format's answer 1 = answer + reason + tease, and round 2 is announced as harder.
   Success: ≥ 60% of week-3 reels with avg watch ≥ first answer + 3 s.
3. **Accusation hooks about famous beliefs are our only ≥ 11 s reels.** "You've been quoting these wrong your whole life" (12.8 s),
   "Most people pick wrong" (13.3 s), Coca-Cola's Santa (11.4 s) vs neutral labels "Only one percent…", "Words you say every day…",
   "Part two…" (4.5–7.8 s). Correlational (formats differ) → **AB3** tests it on Real/Fake (neutral w3-01/05/12 vs accusation
   w3-08/15/16/17/20). Success: accusation arm ≥ 1.5 s more avg watch than the neutral arm.
4. **Timer beats no timer; fast lie and no-timer formats are retired.** AB1: w2-05 timer 10.7 s / 44% WT vs w2-11 no timer 7.2 s /
   35%; no-timer food/words 5.8–7.4 s; fast lie 4.5–7.2 s (cards read all at once = too much text). → Rule: every reel has a 3–4 s
   timer with motion; Spot the Lie uses classic v2 (one statement + its photo at a time, spotlight during the timer, reveal ≤ 12 s).
   Success: week-3 lie reels avg watch ≥ 10 s.
5. **YouTube is capped at ~1 upload/day right now, not 2–3.** 10 of 16 week-2 uploads failed (Buffer "daily limit 1/day", direct API
   "quota: video uploads per day"); the Data API quota also blocks stats. → Rule: the 12:00 reel is the YouTube priority (strongest
   topic of the day); owner verifies the channel by phone (youtube.com/verify) to lift the cap; read YouTube views from the public
   channel-shorts scan (TikHub) when the API is out of quota. Success: ≥ 7 Shorts live in week 3 (≥ 12 if verified).
6. **Zero shares on 35 reels: nobody has been asked to share.** Every CTA so far asked for a comment. → **AB4**: "Send this to
   someone who…" end line + caption on w3-02/11/14/17/21 vs binary comment prompts on the rest. Success: ≥ 1 share on ≥ 3 of the 5
   share reels, and more shares than the comment arm.
Carried over: 07:00 is the best IG slot again (avg 132 vs 98–99) → keep strong topics at 07:00; Part 2s keep 54–119% of Part 1.
Paused 2 weeks: word origins (w2-15 35 views, 5.8 s), no-timer quick-fire, fast lie. Ladder cut to 1 slot (33–114 views, 4.5–7.8 s).

## 2026-12-29 — week 3 post-mortem (week 3 never aired; w2-17 … w2-21 + the silent week) → week 4 rules
Data: the 21 week-3 reels were never approved → 0 posts from 24 to 29 Dec. IG 40 reels, 2 followers, 0 saves/shares/comments;
YouTube 30 Shorts, 4,919 channel views (+1,626 since 22 Dec); TikTok 40 videos, 0 followers, 1 like. Full report: stillbelieve/reports/week-3.md.
Week-3 rules 1–6 of 22 Dec were not measured (nothing aired); they stay in force and AB3/AB4 carry over into week 4.

1. **An empty slot is a lost slot on Instagram.** 99.8% of an IG reel's lifetime views arrive within 48 h (40 reels); with no posts,
   IG total views moved 4,123 → 4,130 in five days and followers stayed at 2. YouTube is the exception (+1,626 views with no new reels).
   → Rule: produced reels are never thrown away. Unposted evergreen reels roll into the next week (week 4 reuses 14 of week 3's). The
   approval message also offers a standby pack (reels whose slots are still ahead) and goes out at least 2 days before the week starts.
   Success: 21/21 week-4 slots posted on IG.
2. **YouTube makes the breakouts, and it rewards a famous belief asked as a yes/no title.** Two Shorts hold 37% of all channel views:
   r4 movie lie 991 and w2-09 "Was Xmas invented to take Christ out of Christmas?" 843. That is 4.6–5.4× the best IG reel ever (182),
   and w2-09 was only average on IG (120), so the title made the difference. → Rule: the 12:00 slot gets the strongest "famous belief is
   wrong" topic, and its yt_title states that belief as a yes/no question. **AB5** tests myth-question titles against challenge-question
   titles. Success: ≥ 1 week-4 Short ≥ 500 views, and the myth arm's median beats the challenge arm's.
3. **IG's first test pool is decided by avg watch.** Reels with avg watch ≥ 10 s: median 152 views, none under 50 (9 reels). Reels
   under 6 s: median 64 views, and 3 of 8 stalled under 50 (w2-21 fast lie 4.5 s → 24 views; w2-16 4.8 s → 17). → Rule: keep the
   retired formats retired (fast lie, no-timer, word origins), and don't ship a reel whose answer 1 lacks a tease.
   Success: no week-4 reel under 50 IG views.
4. **Ladders leak after answer 1 because they have no tease. AB2's verdict splits by platform.** w2-17 and w2-20 kept viewers only
   +0.4 s and +1.5 s past answer 1, while w2-18 (Real/Fake with a tease) kept them +3.4 s. Hook test: on IG the challenge hook won
   (8.0 s / 115 views, n = 2 vs 6.7 s / 72, n = 3). On YouTube the number-claim titles won (156–340 views vs 12–40).
   → Rule: ladder answers 1 and 2 end with a tease ("Level two fools half of you"). The on-screen hook stays a challenge, and the
   yt_title carries the number ("Can only 1% pass this map quiz?"). Success: w4-20 avg watch ≥ first answer + 3 s (≈ 11 s).
Watch (not yet a rule, n = 3): Part 2s that open with a bare "part two" label collapsed: w2-19 kept 8% of Part 1, w2-16 43%,
w2-04 54%. Compare week-4 Part 2s against their Part 1s. TikTok is still undistributed (owner action, see report §12).
