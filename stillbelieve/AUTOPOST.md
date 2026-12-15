# Still Believe? — autopost runbook

Account: @stillbelieve.daily (handle changed from @semogaberguna.id) (IG user id 17841456636079329), connected in Composio (toolkit `instagram`).
Queue: `stillbelieve/queue.json` in this repo. Each item: `slot` (ISO time, Asia/Jakarta), `video_url` (raw GitHub URL), `caption`, `status` (`approved` | `posted` | `failed`), `media_id`, `posted_at`.
Only items with status `approved` may be published. Items are approved by the owner in chat, week by week.

## Posting run (2x per day)
1. Read `stillbelieve/queue.json` (GitHub raw or GITHUB_GET_REPOSITORY_CONTENT).
2. Pick the single item whose `slot` is the earliest one that is <= now + 20 min, `status == "approved"`. If none, stop and report "nothing due".
3. Check `INSTAGRAM_GET_USER_INFO` (ig_user_id "me", fields followers_count). If followers_count >= 1000, create the container as a TRIAL reel:
   proxy POST `/v23.0/17841456636079329/media` with body `{media_type: REELS, video_url, caption, trial_params: {graduation_strategy: "SS_PERFORMANCE"}, cover_url, is_ai_generated: true}`.
   Otherwise create a regular reel via the same proxy endpoint with body `{media_type: REELS, video_url, caption, cover_url, share_to_feed: true, is_ai_generated: true}`.
   Always include `cover_url` (the item's designed cover, JPEG) and `is_ai_generated: true` (owner wants the AI label on; narration is AI voice). Fallback if the proxy is unavailable: `INSTAGRAM_POST_IG_USER_MEDIA` with cover_url + share_to_feed.
4. Publish with `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` (max_wait_seconds 240). Never publish the same creation_id twice. On container ERROR create one new container and retry once; then mark `failed`.
5. Verify with proxy GET `/v23.0/<media_id>?fields=is_ai_generated,permalink` and store `ai_label` and `permalink`. Update the item in queue.json: status `posted`, `media_id`, `posted_at`, `trial` true/false. Commit with message `posted <id>`.
6. Report: title, permalink, trial or regular.

## Daily analysis run
- `INSTAGRAM_GET_IG_USER_MEDIA` with fields `id,caption,timestamp,permalink,media_product_type,insights.metric(views,reach,saved,shares,total_interactions,ig_reels_avg_watch_time)`.
- Append a row per reel to `stillbelieve/metrics.csv` (date, media_id, format, views, reach, avg_watch_ms, saves, shares, comments).
- Score = 0.4*avg_watch_ratio + 0.3*shares_per_reach + 0.2*saves_per_reach + 0.1*comments_per_reach. Rank formats (1% vs 99%, Which Came First, Spot the Lie, Mandela, Fact/Myth, Real/Fake, True/False, Exam).

## Weekly
- Write `stillbelieve/reports/week-N.md`: top 3 / bottom 3 reels, format ranking, best hook, best posting slot.
- Next week's 14 reels: give more slots to the top formats, drop or rework the bottom one, keep at least 4 different formats.

## YouTube upload check (added 15 Dec 2026)
Buffer accepts a YouTube post and only fails at send time (`error: The daily posting limit for this channel has been reached`; ~2 per
rolling 24 h). After each cross-post run, list the YouTube channel's posts in Buffer (status `error`) and run
`python3 stillbelieve/bin/xpost.py mark <id> youtube "error:YouTube daily limit (Buffer post failed)"` for each failure, so metrics and
topic_rank.py don't read a failed upload as 0 views.

## YouTube direct upload (added 15 Dec 2026, owner: "youtube atur aja ... yang penting keposting")
Buffer takes the 12:00 and 19:00 reels for YouTube. Everything Buffer can't do goes straight to YouTube through the Composio
YouTube connection (`stillbelieve/bin/yt.py`, runs in the workbench): the 07:00 reel, plus any Buffer YouTube post that failed
(backlog, last 3 days). One upload per crosspost run (API quota). Flow inside the crosspost run:
1. Buffer `list_posts` on the YouTube channel with status `error` → `xpost.py buferr '<ids>'`.
2. `xpost.py ytjobs` → if non-empty, workbench `JOBS=<that>; MODE='upload'` + exec yt.py.
3. Success → `xpost.py mark <id> youtube yt:<video_id>` and `xpost.py ytlabel <id> <ai_label>`. Failure → `mark <id> youtube error:directN:<reason>` (N = previous tries + 1; gives up after 3).
4. `xpost.py ytpending` non-empty → workbench `IDS=<that>; MODE='label'` and record the result with ytlabel (the read/update quota on this
   connection is sometimes exhausted while uploads still work; the label is retried every run).
