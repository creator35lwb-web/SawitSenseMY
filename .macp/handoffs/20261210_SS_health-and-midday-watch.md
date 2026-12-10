# Handoff: health check, 10 Dec 2026; the midday watch (D33) in review

**Agent:** SS (Claude Code) · **Date:** 10 Dec 2026 · **For:** Alton and the next SS session

## Asked
"Activate SS, lets get latest performances and updates on our Project." Alton added that My Sales works well: he exports his sales records to check the prices on his own machine.

## Found
- **v0.8.0 is live and works.** On the live calculator at 360 px in EN, BM and 中文, with four sales in My Sales, the "From My Sales" lines show and are right. The page made GET requests only.
- **Every MPOB price on the site is right.** All 300 prices in the live `history.json` (6 regions × 50 trading days, 1 Oct – 10 Dec) equal MPOB's own PDFs to the cent, with no trading day missing. These are the prices in Alton's My Sales exports.
- **MPOB's noon price reaches the site late.** From 14 Nov to 10 Dec GitHub started 68 of the scraper's 320 scheduled slots (2.55 a day, against 3.75 in late October). The price was live by 16:00 on 7 of 19 trading days, a median 5.3 h after MPOB's update (2.7 h before). The scraper and the deploy are fast; the wait is for GitHub to start a run (K29).
- **#61, written by T at Alton's request, says the same.** SS measured it independently from the run records and the data commits: every figure in it matches.
- **12 of 68 scraper runs failed, all explained (#60):**
  - 8 met MPOC's bot check. MPOB's prices were still published beside the last CPO price (K28 works), and each repeat commented on #60 (D25 works: 11 comments).
  - 4 couldn't reach any of MPOB's servers at night. MPOB's last prices stayed up with their date (K7), and MPOC's CPO price was still published.
- **The freshness watchdog runs on the same scheduler,** so it ran less too and missed a 28-hour gap on 2–3 Dec.
- **The rest is healthy:** MPOB's November OER arrived on 10 Dec; 1 December's month start went as designed (K26); 0 Dependabot alerts, 0 OSV findings; SonarCloud's gate passed; all 68 deploys succeeded. Speed is unchanged: 2.96 MB on a first visit, about 16 s on Lighthouse's slow mobile profile.

## Done
- **#62: the midday watch (D33).** A workflow scheduled every 30 minutes from 10:40 to 15:40 MYT on weekdays. It needs only one start: it then checks every 10 minutes, and as soon as MPOB's PDF has a newer price than the site, it dispatches the scraper, which stays the only writer.
  - `backend/monitor/midday.py`, `.github/workflows/midday_watch.yml`, and `day_without_prices` in `backend/scrapers/mpob_ffb.py`.
  - 36 new backend tests, covering the cases #61 lists. Backend: 263 pass; flake8 clean.
  - Its checks were run once against the real site, GitHub and MPOB, read-only: today's price was found live.
- **#63, privacy:** on 13 Nov SS had used one of Alton's real sales (weight, price, transport, amount received; no dealer or date) as example and test figures for My Sales. They are replaced with made-up ones. Old commits still hold them; rewriting history isn't recommended.
- **Records:** `PROJECT_STATUS.md` (performance measured again, #60 and #61 in the issues table, K29, D33 to D35), README, AGENTS.md, ADR-002 (an outdated risk corrected) and CHANGELOG.

## Not done
- **#60 is not closed and #61 has no reply on GitHub.** SS asks Alton first.
- **The feedback sheet wasn't read.** SS reads it only with Alton's yes.
- **#61's outside timer is not built.** It needs a Cloudflare account and a GitHub App, which only Alton can set up. SS recommends measuring the midday watch first.

## For Alton
1. **Merge #62,** or close it if you'd rather go straight to #61's outside timer.
2. **Decisions:**
   - D34: stop failing the run when only the CPO price is missing.
   - D35: keep a year of MPOB's prices for My Sales.
   - D28: keep the 5% band.
   SS recommends yes, yes and keep.
3. **Checking My Sales' figures:** the export's `mpob_date` column shows which MPOB day each sale was set against. A sale entered before that day's price reaches the site is set against the last trading day's price at first. It moves to its own day's price the next time My Sales is opened after the price arrives.

## Next
- After #62 merges: watch the first weekday's run and its job summary, then count 10 trading days against the 7-of-19 baseline (top of `PROJECT_STATUS.md`).
