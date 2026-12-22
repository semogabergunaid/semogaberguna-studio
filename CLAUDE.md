# Still Believe? — @stillbelieve.daily

Faceless English trivia channel on Instagram @stillbelieve.daily, TikTok @stillbelieve.daily and YouTube Shorts @stillbelieve.trivia. IG user id 17841456636079329, posted through Composio (toolkit `instagram`).
The owner only approves each week's reels in chat. Keep runs short: use the scripts, don't re-derive.

## Rules
- 100% Reels. Week 1: 2 per day (12:00, 19:00 WIB). From week 2: 3 per day (07:00, 12:00, 19:00 WIB) on all three platforms. Weeks run Thu–Wed. Goal: 10k followers total by ~10 Jan 2027.
- All English. No "SB?" logo in content; end card is only "STILL BELIEVE?".
- Dark black / gold / silver metallic; red only as accent; no red flash effects.
- Voice-over on every reel (Kokoro `am_michael`). Hook < 3 s, first answer revealed before 8 s, countdown max 3 s with motion (see LEARNINGS.md), occasional unanswered bonus question. Aim 20–35 s, ending loops into the opening line.
- ≥ 50% of each reel shows real photos/footage matching the context: Wikimedia Commons PD / CC0 / CC BY only. No photos of real public figures, no copyrighted film stills or characters.
- Safe zone on 1080x1920: top 260, bottom 1440, left 72, right 920. Check contact sheets for text collisions.
- Captions: English, no hashtags, no source/credit lines and no voice credit (owner rule), end with "STILL BELIEVE?". Prefer public-domain/CC0 media so no attribution is needed; store any CC BY credit in the queue item's `credits` field, never in the caption. Loudness -14 LUFS.
- Every reel has a designed cover JPEG in `covers/wN/`. AI label (`is_ai_generated: true`) always on.
- Fact-check every claim; drop anything disputed.
- Learn before you make: read stillbelieve/LEARNINGS.md first, run the post-mortem it describes on every posted reel, and append a dated section with evidence-backed rules. Current rules there override older guidance.
- Topic intelligence is mandatory: follow stillbelieve/TOPICS.md (audience ranking via bin/topic_rank.py, market demand scan, 50-point topic scorecard ≥ 35, explore/exploit, kill/double-down rules). Every queue item has `topic` and `angle`.
- Creative review is mandatory: follow stillbelieve/CREATIVE_REVIEW.md (hard gates + 100-point scorecard, < 75 = rework) before sending reels for approval.
- Publish only queue items with status `approved`. Never set `approved` without the owner's yes in chat.

## Layout
- `stillbelieve/queue.json` — schedule (id, title, format, slot, duration_s, video_url, cover_url, caption, status).
- `stillbelieve/bin/ig.py` — runs inside the Composio workbench (`MODE='post'` or `'insights'`), prints `RESULT {json}`.
- `stillbelieve/bin/apply.py` — applies a RESULT to the repo (`post` → queue.json, `insights` → metrics.csv + format_ranking.json + summary).
- `stillbelieve/AUTOPOST.md` — details and scoring. `pipeline/` — renderer, templates, covers (see pipeline/README.md).
- `stillbelieve/bin/xpost.py` — TikTok + YouTube Shorts via the Buffer connector (TikTok slot+1h, YouTube slot+2h); results in each item's `xpost` field. Optional `yt_title` per item (≤ 60 chars, question form).
- `stillbelieve/bin/yt.py` — direct YouTube upload via Composio for what Buffer can't post (the 07:00 reel + failed Buffer posts, 1 per crosspost run); `xpost.youtube` = `yt:<video_id>`. Reality check 22 Dec: YouTube is capped at ~1 upload/day (Buffer 1/day + direct API "video uploads per day"); only 6/16 week-2 reels went live, so the 12:00 reel is the YouTube priority until the owner verifies the channel by phone.
- Trial reels need more followers (refused at 0; assume 1000); ig.py switches automatically.
