# Topic intelligence — Still Believe?

Format quality (CREATIVE_REVIEW.md) is necessary but not enough: a boring topic loses even when the edit is perfect.
Topics are chosen from three signals and reviewed every week. Every queue item carries `topic` (category) and `angle` (the specific hook family).

Categories in use: history · animals · geography · science · human body · space · pop culture · nostalgia · food · language · money · weird facts · seasonal.

## 1. Our audience (strongest signal) — `python3 stillbelieve/bin/topic_rank.py`
Ranks topics and angles by percentile performance across Instagram, TikTok and YouTube (watch-through, shares, saves,
comments, follows per view; reels older than 24 h). Small samples are shrunk toward average so one lucky post doesn't decide.
Also read the comments: what people argue about, get wrong, or ask for next = topic ideas. Log good ones in `stillbelieve/ideas.md`.

## 2. Market demand (what the niche is watching right now)
Each week, before planning:
- YouTube: search Shorts for 6–10 niche queries (e.g. "fun facts", "did you know", "history facts", "mandela effect",
  "christmas facts", "animal facts", "geography quiz") limited to the last 30 days and sorted by view count; note the topics of the
  top results and their views (Composio YouTube search tools; use COMPOSIO_SEARCH_TOOLS to find the slug).
- Web search for what is trending or seasonal this week (holidays, anniversaries, big news that has a safe trivia angle).
Write the findings in `stillbelieve/reports/week-N.md` as a "Demand" table: topic · evidence · strength (high/med/low).
- If the YouTube Data API answers 403 quotaExceeded (happened 15 Dec), fall back to web search + our own YouTube results and say so in the report.
- topic_rank.py caveat (15 Dec): YouTube contributes views only, and a failed Buffer upload counts as 0 views — check `xpost.youtube`
  for `error:` before reading a low YouTube score as a weak topic.

## 3. Topic scorecard (before writing a script) — 50 points, need ≥ 35
| Item | Max | Full marks when |
|------|-----|-----------------|
| Universal | 10 | Anyone, any country, already has a belief about it (school, childhood, everyday objects, famous things) |
| Belief violation | 10 | The truth contradicts what most people confidently believe — not just "a fact they didn't know" |
| Emotion / identity | 8 | Triggers nostalgia, pride, outrage-lite, "I'm smart" or "no way" — something people feel |
| Shareability | 8 | Viewer thinks of a specific friend to send it to, or wants to test someone |
| Comment fuel | 7 | People will argue, confess their wrong answer, or add their own fact |
| Visualisable | 7 | Real public-domain/CC images exist that show it clearly |
Dead topics: niche trivia only experts care about, facts with no prior belief, anything disputed or politically divisive.

## 4. Allocation (explore / exploit), recomputed weekly
- 50% of slots: top-ranked topics from section 1 (new facts, same topic family). Winners get a numbered series.
- 30% of slots: high-demand topics from section 2 not tried yet.
- 20% of slots: wild-card tests (new category or angle) so we keep discovering.
Until there are ≥ 3 reels per topic, lean on section 2 + the scorecard.

## 5. Agile rules
- Kill: a topic or angle in the bottom quartile on 2 platforms for 2 reels → paused 2 weeks.
- Double down: a reel in the top 10% on any platform → next week gets a 3-part series on that angle.
- Breakout: if any reel is clearly outperforming (≥ 5× the account's median views within 48 h), say so in the daily report so the
  next production can follow up fast.
- Every weekly report states: which topics were killed, which were doubled down, and why (with numbers).
- 15 Dec: doubled down on movie secrets (r4 986 YouTube = 5.6× median → 3-part series); deprioritised Which Came First / old-history timelines (IG 61–121, below median) for week 2.
- 22 Dec: doubled down on misquotes (#1 angle 37.1; r12a 12.8 s / 152 IG / 142 YT → two 2-part series in week 3) and famous-myth
  Real/Fake (w2-01 161, w2-05 146 → 9 reels). Paused 2 weeks: word origins (w2-15/16 bottom quartile, 0 YouTube). Topic scorecard
  "Belief violation" must be ≥ 8 for any 12:00/19:00 slot: the only ≥ 11 s reels attacked a belief almost everyone holds.
- Market scan route (22 Dec): when the YouTube Data API is out of quota, use TikHub `TIK_HUB_YOUTUBE_WEB_V2_GET_SHORTS_SEARCH_V2`
  (instant account, ~$0.002/query; `upload_date='this_month'`, `sort_by='view_count'`); several queries return empty — retry later.
- 29 Dec: week 3 never aired (no approval), so no topic was killed on new evidence. Doubled down: misquotes (37.5, top-3 angle → new
  2-part "sayings" series), mental map (40.7, #1 angle → ladder rebuilt with teases), famous-myth Real/Fake (w2-18 best IG reel, 159).
  YouTube breakout w2-09 (843 = 9× channel median) → 12:00 slot = strongest "famous belief is wrong" topic with a yes/no myth title (AB5).
  Market scan: New Year around the world (476K/109K), space events (264K), food facts (107K), Mandela effect (103K), animal facts (42K).
- Rollover rule (29 Dec): unaired evergreen reels count toward next week's allocation under their own topic. Re-check that seasonal ones
  still make sense on the new date; retire them otherwise (w3-01/02/08 Christmas retired).
