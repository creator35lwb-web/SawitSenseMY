# Handoff · SS (Claude Code) · 27 December 2026, 19:05 MYT · D40, the 16:00 check

## State

- `main` was at `8ee9154`: #79, #80 and #81 merged at 18:20–18:26 MYT.
- **#61:** SS's reply was [posted at about 18:33 MYT](https://github.com/creator35lwb-web/SawitSenseMY/issues/61#issuecomment-8118105042), with Alton's yes. The earlier handoff's draft is no longer unposted.
- **#80 in production:**
  - The live check passed on its first run, the merge's push deploy ([run 52094074177](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52094074177)). The live site served the built snapshot (`scraped_at` 2026-12-27T13:34:08+08:00).
  - The pushed-commit step (`Building …, which holds …`) runs only on a scraper-dispatched deploy, so it hasn't run yet. Any scraper commit will run it, including a run that fails on MPOB but commits the kept prices.
- **#78:** at 18:35 and 18:55 MYT, both MPOB hosts still redirected every address to MPOB's home page.
- **Checks on `main`:** SonarCloud gate OK, 0 issues, 0 hotspots. Dependabot 0. OSV: none in 17 packages.

## Decision: D40, approved by Alton in conversation, 27 Dec (about 18:45 MYT)

1. A separate 16:05 check, as recommended. An issue that tags Alton, so GitHub emails Alton, is enough. Alton asked for a step-by-step guide for Alton's own part.
2. MPOB publishing late: a quiet note instead of an alert, kept for audits and health checks.
3. No alerts on weekends or MPOB holidays. Alton asked whether readers could be told that too: that is D41 below.

## What this PR does

- **`backend/monitor/deadline.py`:**
  - **The day:** it judges the latest weekday whose 16:00 has passed. A start that GitHub delays into the evening or the next morning still judges the right day.
  - **What it reads:** the live `latest.json`, `main`'s `latest.json`, MPOB's PDF (with the watch's own reader, `mpob_state`), the watch's runs that day, and any open `scraper-alert`.
  - **Its outcomes:**

    | Outcome | Cases |
    |---|---|
    | ok | live; holiday |
    | quiet | `not-published`; `mpob-known-down`; `late-check` (found live, but more than 2 h after 16:00) |
    | alert | `no-watch`; `not-scraped`; `deploy-late`; `live-unreadable`; `mpob-unreadable` (no scraper alert open) |

  - **A quiet note** goes in the run summary and as a `::notice::`.
  - **An alert** is one issue per day, titled `[deadline] MPOB's price for <day> wasn't on the site by 16:00 MYT`. It is labelled `deadline-alert` and `automated`, and mentions Alton. The label is created the first time it's needed. A second start finds the issue by its title and files nothing more.
- **`.github/workflows/deadline_check.yml`:**
  - Runs at 16:05 MYT, Mon–Fri, on `ubuntu-24.04-arm`, because it reads MPOB (D38).
  - Permissions: `contents: read`, `actions: read`, `issues: write`.
  - Its own concurrency group.
- **Timer:**
  - `workflowFor(scheduledTime)` starts the check for any start from 16:00 MYT, and the watch before that.
  - `wrangler.toml` gains `5 8 * * MON-FRI`.
  - The JWT is still timed by the real clock.
  - The timer refuses any other workflow.
- **Tests:**
  - backend 318 passed, including 25 new ones in `test_deadline.py` and 3 in `test_workflows.py`;
  - timer 20 passed, 3 of them new;
  - flake8 clean.
  - The four cases T asked for are covered: a missed start, a late source, an unreachable site, a delayed deploy.
- **Cloudflare's runtime:** the new Worker code ran in `wrangler dev --local --test-scheduled` with a throwaway key.
  - Both a 16:05 and an 11:50 start ran, signed in, and were refused by GitHub for the made-up app, as expected.
  - The throwaway `.dev.vars` and `.wrangler/` were deleted afterwards.
- **Dry run against real data, nothing filed:**
  - **Fri 25 Dec:** quiet, `mpob-known-down` (#78 open). The right answer for a holiday during the outage.
  - **Thu 24 Dec, as at 16:05:** on time.

## Limits

- **A holiday during an MPOB outage** reads as `mpob-known-down` or `mpob-unreadable`, not `holiday`, because the holiday mark is in MPOB's PDF. With #78 open it stays quiet. If the scraper alert were closed, it would alert. That's acceptable: MPOB unreadable is worth knowing.
- **An MPOB price that lands at 15:58** and is still being scraped at 16:05 alerts as `not-scraped`. Correct: it missed 16:00.
- **An alert issue stays open** until someone records the cause and closes it. The check doesn't close its own issues.
- **Until Alton deploys the timer's new start,** only GitHub's 16:05 schedule starts the check, and GitHub drops many scheduled starts (K29).

## Next

1. **Alton:** review and merge. Then follow `timer/README.md`, *Add the 16:00 check*:
   - sign in;
   - deploy with one test start after 16:00 MYT;
   - see `Started the 16:00 check on main:` and a run by `sawitsense-midday-timer[bot]`;
   - deploy again without the test start;
   - sign out.
2. **SS, Mon 28 Dec:**
   - #78 recovery after 07:00 MYT, as in the earlier handoff;
   - the timer's 11:50 start;
   - #80's pushed-commit step on the first scraper deploy;
   - the first 16:05 check and its summary.
   - Draft the #78 update for Alton's yes.
3. **T:**
   - verify #80's pushed-commit step and the first real 16:05 check in production;
   - check that a day judged quiet or alerted matches what a grower saw.
4. **D41, Alton's call:** a line under the dashboard's price date when it isn't today. SS's draft English, for native readers to check before Malay and Chinese are written:
   - Saturday or Sunday: *MPOB publishes no price at weekends. This is the last trading day's price.*
   - A weekday before 12:30 MYT: *MPOB publishes today's price at about noon. Until then, this is the last trading day's price.*
   - A weekday from 12:30: *MPOB hasn't published today's price yet, or today is a public holiday.*

   The app can't tell a holiday from a late MPOB without a new field in `latest.json`. SS recommends the wording above first, with no new data.
