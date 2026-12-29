# Creative review — Still Believe?

Every reel is reviewed BEFORE it goes to the owner, and the review is calibrated AFTER it airs.
A reel that fails a gate or scores under 75/100 is reworked, not shipped.

## 1. Hard gates (any fail = rework)
- Every claim on screen and in the VO matches the fact sheet (sources checked).
- `python3 pipeline/qa/creative_check.py reels/wN/*.mp4 --json stillbelieve/qa-wN.json` shows no FLAG
  (18–36 s hard limits, target 20–35 s; voice starts < 0.4 s; no dead air > 1.2 s; ≥ 3 visual beats per 10 s; mean luma ≥ 40; -15.5…-12.5 LUFS). Loudness: use pipeline/w1b/norm.py (gain + limiter, iterates to -14 ±0.4)..
- Contact sheet: no text outside the safe zone (top 260, bottom 1440, left 72, right 920), no overlap with subtitles, no "SB?" logo.
- First frame is not black, not a title card: it already shows the question or a striking image.
- First answer revealed at 7–12 s and length 20–35 s: `python3 pipeline/wN/timeline.py` (changed 2026-12-22: the < 8 s rule cut avg watch from 8.9 to 7.1 s — viewers stay until the first answer, so build to it with motion every ≤ 2 s).

## 2. Scorecard (100 points) — judge from the script + contact sheet + a 1 s/frame strip
Score each 0–max honestly; write one line of evidence per item.

| # | Item | Max | Full marks when |
|---|------|-----|-----------------|
| 1 | Hook (0–1 s) | 20 | Spoken line + on-screen text accuse/challenge the viewer about a famous belief or make a bold claim in ≤ 7 words; striking image; no intro, no greeting, no bare label ("Part two", "Animal edition" alone = max 14) |
| 2 | Clarity | 10 | One idea per beat; on-screen text ≤ 8 words per beat; a viewer with sound off still gets it |
| 3 | Retention structure | 15 | Open loop stated early, first answer at 7–12 s after a moving build, answer 1 = answer + reason + tease for a harder round 2, visual beat every ≤ 2–3 s, no filler line |
| 4 | Surprise / payoff | 15 | The answer genuinely flips an expectation (would make someone say "no way"); not common knowledge |
| 5 | Participation | 10 | 3–4 s timer with motion (no-timer retired 22 Dec) and one binary one-tap prompt ("Type A or B", "1, 2 or 3") or a share prompt ("Send this to someone who…") on screen/caption |
| 6 | Follow trigger | 10 | Clear reason to follow: series part, tomorrow's answer, or "Part 2" tease (series only) |
| 7 | Loop ending | 5 | Last line flows back into the first frame so a rewatch feels natural |
| 8 | Visual quality | 10 | ≥ 50% real photos/footage that match each line; bright enough on a phone; on-brand black/gold/silver |
| 9 | Audio | 5 | VO pace 160–185 wpm, clear over SFX, -14 LUFS |

Thresholds: ≥ 85 ship · 75–84 ship after one fix · < 75 rework (hook first, then payoff).

## 3. Common failure fixes
- Weak hook → lead with the most surprising number or the wrong belief ("Napoleon wasn't short.").
- Slow middle → cut a round, add a visual change every 2–3 s (new photo, zoom punch, text swap).
- Flat payoff → swap the fact for a more counter-intuitive one; drop anything people already know.
- Dark visuals → raise media brightness, lighter shade over photos, avoid near-black stock.
- Too long → 3 rounds max; ≤ 35 s.

## 4. Calibration after airing (weekly report)
For each reel compare the pre-launch score with real results: avg watch time ÷ length, shares and saves per reach, follows.
List which scorecard items best predicted the winners and which didn't; adjust the guidance above in the report
(e.g. "hook with a number beat hook with a question 2:1 on TikTok"). The goal is a scorecard that predicts performance.

## 5. Week 1 baseline (creative_check on 14 reels, 11 Dec 2026)
13/14 over 35 s (29–70 s) · visual beats 0.5–2.6 per 10 s (target ≥ 3) · 6/14 too dark (luma 33–41) · loudness -15.4…-16.3 LUFS (target -14; use two-pass loudnorm) · voice starts at 0 s (good) · no dead air (good).

## 6. Week 1 re-production (11 Dec 2026, pipeline/w1b) — what changed
- 11 remaining reels re-cut into 16 (3/day from Sat): 4-round reels split into Part 1 (19:00) → Part 2 (07:00 next day); all VO Kokoro at 1.1–1.2×; timers 4 s; hooks shortened.
- Template fixes (in pipeline/films/sb): beat punch-zoom on every beat and every timer second (sb.js), brighter media and lighter shade (sb.css), mandela media brightness .40→.62, rapid background .32→.42, single-round mandela shows "FINAL ROUND".
- Result: 18.7–36.7 s (was 29–70), visual beats 2.0–4.9/10 s (was 0.5–2.6), luma 35–73 (was 33–54), all -14.3/-14.4 LUFS. Remaining weak spots: wcf versus section is still static (r2: 2.0 beats/10 s) and lie reels ~2.8 — fix those templates in week 2.

## 7. Week 2 template changes (15 Dec 2026, pipeline/w2)
- Calibration from week 1: retention structure was the best predictor (r6 ladder 45% WT vs 15–34% for all others); the 4–5 s timer that
  section 2 used to reward was the drop point → participation item rewritten (2–3 s timer or no timer, binary prompt).
- lie.html `meta.mode='all'` (fast lie: cards at once, spotlight cycles during a 3 s timer, reveal < 8 s). Classic read-each mode kept for reference.
- wcf.html versus section: alternating plate spotlight every 0.6 s + photo push-in (was 2.0 beats/10 s). WCF paused in week 2, so not yet measured.
- sb.css end card translucent over the opening image (spec `end.media`, set automatically to the hook image by pipeline/w2/build.py) = visual loop.
- pipeline/render.py stand-in so reel.py imports in a fresh container; pipeline/w2/timeline.py gate.

## 8. Week 3 template changes (22 Dec 2026, pipeline/w3)
- Calibration from week 2: retention item was right about the tease (Real/Fake +4 s past reveal 1) but wrong about "first answer
  < 8 s" (r12a vs w2-07 natural pair); hook item under-weighted the accusation hook (all three ≥ 11 s reels used one). Items 1, 3, 5 rewritten.
- `rapid.html`: photo card 848×620 (was 500), background media brightness .55 (was .42); claim/options/timer shifted down.
- `lie.html`: classic mode keeps the cards readable during the timer (no dim), spotlight cycles 1-2-3, timer under the cards.
  This is the fix for the "slow lie" weakness: short statements (≤ 7 spoken words), VO 1.08×, 2 s timer, reveal 11–12 s.
- wcf versus section was fixed on 15 Dec (alternating spotlight + push-in); WCF stays paused (old-history timelines underperformed).

## 9. Week 4 changes (29 Dec 2026, pipeline/w4)
- Calibration: week 3 never aired, so the 22 Dec scorecard is still uncalibrated. Last week's scores vs results: w2-18 87 → 159 views /
  11.1 s (best), w2-20 88 → 117 / 8.8 s, w2-17 85 → 116 / 8.1 s, w2-21 84 → 24 / 4.5 s (a retired format scored too high), w2-19 81 → 12.
  Item 3 (retention) still predicts best; formats with a < 6 s history are now capped at 70 (= rework).
- Retention item: a ladder answer without a tease scores max 10/15 (w2-17/w2-20 lost viewers 0.4–1.5 s after answer 1). w4-20 is the
  w3-11 ladder rebuilt with teases on answers 1 and 2 and shorter questions (32.8 s).
- YouTube title is part of the review: the 12:00 reel's yt_title must state the famous belief as a yes/no question (or the AB5 challenge
  arm); ≤ 60 characters.
- Template weaknesses from §6: wcf versus section (fixed 15 Dec) and slow lie reels (classic v2, 22 Dec) — no new wcf or lie renders
  this week; the reused w3 lie reels use classic v2 (reveal 11.0–11.9 s).
