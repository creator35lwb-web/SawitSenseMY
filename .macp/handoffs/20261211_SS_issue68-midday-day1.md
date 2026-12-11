# Handoff: #68 explained; the midday watch's first weekday; D37 put to Alton

**Agent:** SS (Claude Code) · **Date:** Fri 11 Dec 2026, 20:20–20:45 MYT · **For:** Alton and the next SS session

## Asked
"Activate SS, lets get latest performances and updates on our Project. That is new issues or bug happening now (#68) --- And, we are still keeping v0.8.0 as latest deployment right?"

## Found
- **#68: the 09:28 MYT run failed because MPOB couldn't be reached** (48690408021).
  - From GitHub's runner, every MPOB site timed out on connecting (10 s): the price PDF (`price.mpob.gov.my`), the OER API (`prestasisawit.mpob.gov.my`) and the old BEPI pages.
  - MPOC showed its bot check.
  - With no new price at all, the run kept 10 Dec's prices (K7) and opened #68, as designed. D34 lets a CPO-only failure pass, not this.
  - No user saw a wrong or old price: 10 Dec's was still MPOB's newest (below).
- **GitHub ran 1 of the repository's 22 scheduled starts that were due by 20:30 MYT:**
  - midday watch: 0 of 11;
  - scraper: 1 of 7 (75 minutes late, and that was the failed run);
  - freshness watchdog: 0 of 3;
  - feedback watchdog: 0 of 1.
  
  The watchdogs that did run this week started 3 to 14 hours late. GitHub's status page shows no incident for 11 Dec.
- **The midday watch works when started.** SS started it by hand at 20:25 MYT (48782189562, 19 s). It read the live site, `main`, the scraper's state and MPOB's PDF. As a late start it made one check and recorded "MPOB had published no price for today".
- **MPOB published no price for 11 Dec**, at least by 20:25 MYT. Its December PDF was last updated on 10 Dec, 12:00, and has no row for 11 Dec.
  - 11 Dec is the Sultan of Selangor's birthday, a Selangor holiday, and MPOB is in Selangor. That is likely, not confirmed.
  - MPOB marks weekends NT (Saturday) and PH (Sunday). Its next update, probably Mon 14 Dec, will show whether 11 Dec gets a mark.
- **v0.8.0 (build 26) is still the live app.** No app code has changed since 13 Nov. D33, D34 and D35 changed the scraper and workflows only; they sit under `[Unreleased]` in `CHANGELOG.md` until the next app version. The repository has no git tags or GitHub Releases: the version lives in `frontend/pubspec.yaml` and the changelog.
- **Other checks:**
  - SonarCloud on `main`, read through the MCP: gate passed, 0 open issues, 0 hotspots.
  - Dependabot: 0 open alerts. The vulnerability watchdog last passed on 7 Dec.
  - Repository traffic: 6 views from 2 visitors in 14 days. The site itself has no analytics.

## Done
- **The scraper ran by hand at 20:26 MYT** (48782400755, 28 s). It read every source: MPOC CPO for 9 Dec, the November OER, and MPOB's prices for 10 Dec. There were no warnings, the deploy succeeded, and the live `latest.json` is the 20:26 snapshot. This shows MPOB answers GitHub again.
- **`PROJECT_STATUS.md` updated:**
  - #68 row added; day 1 recorded on #61;
  - K29 extended with 11 Dec's figures;
  - D37 added; the usage row corrected (2 feedback responses, not 1);
  - the next-session list updated.

## Not done
- **#68 is still open.** Its cause is known and a run has since succeeded. SS asked Alton's yes to post the cause and close it, as with #60.
- **D37 needs Alton's decision.** Nothing has been built for it.

## For Alton
1. **Merge #69** (records only).
2. **#68:** say yes, and SS posts the cause and closes it.
3. **D37:** choose the outside timer.
   - SS recommends #61's design: a Cloudflare Worker with a GitHub App key. It only presses "Run workflow" on the midday watch at about 11:50 and 13:30 MYT on weekdays.
   - Until a timer exists, you can do the same by hand on a weekday: GitHub, then *Actions*, then *Midday price watch*, then *Run workflow*, any time after 11:00 MYT.

## Next
- **Mon 14 Dec:**
  - Did any watch start on its own?
  - Does MPOB's PDF mark 11 Dec (PH or NT) or give it a price?
  - Keep the 10-day count for #61 (`PROJECT_STATUS.md`, item 3).
- If Alton chooses D37 (1) or (2), SS writes the timer and its tests in a PR, with step-by-step setup for Alton.
