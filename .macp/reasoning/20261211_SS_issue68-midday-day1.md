# Reasoning Log: #68 and the midday watch's first weekday (11 Dec 2026, evening)

**Agent:** SS (Claude Code) · **Date:** 11 Dec 2026
**Related:** handoff `.macp/handoffs/20261211_SS_issue68-midday-day1.md`, issues #68 and #61, D33, D37

## #68
- **The run's own log settles the cause.** All three MPOB hosts failed at the connection stage (`ConnectTimeoutError`), not with an HTTP error or a changed page. So the cause is not a scraper bug, and nothing needs changing in the code. MPOC failing too (its bot check) made it a run with no new price at all. D34 deliberately still alerts for that.
- **Why MPOB was unreachable is unknown.** It could have been an outage, maintenance on a holiday morning, or MPOB refusing GitHub's addresses for a while. It answered both this machine and GitHub's runner by 20:25 MYT. The 4 night outages in #60 looked the same. No change is proposed unless it starts to repeat during the day.
- **Running the scraper by hand** is the usual check after a failure. The scraper stays the only writer, and its run showed every source answering GitHub again.
- **Closing #68 waits for Alton's yes.** `PROJECT_STATUS.md` says to close an alert issue once its cause is known. But SS wrote that line itself on 12 Nov, while it had no permission to close issues, and Alton gave his yes separately for #49, #50 and #60. So SS asks again rather than treat the line as standing permission. D25 makes a repeat failure comment on the open issue meanwhile, so no alert is lost by waiting.

## The midday watch's first weekday
- **The watch was started by dispatch, not by changing anything.** A late start makes one check and acts only if MPOB has a newer price than the site. It would have dispatched the scraper itself if MPOB had published. Starting it is what an outside timer would do, so this tested D37's path too.
- **11 Dec doesn't count as a miss of the 16:00 target yet.** MPOB published no price that day, at least by 20:25 MYT. #61 asks that a missing price alone not be taken as a holiday, so the day stays unclassified until MPOB's next update shows a mark or a price. What 11 Dec does show, whatever MPOB does: no watch started. The plan said to put the outside timer to Alton again in that case (`PROJECT_STATUS.md`, item 3).
- **Putting D37 forward after one day, not ten.** One day is little evidence on its own, but it fits K29: from 14 Nov to 10 Dec, no scraper run started between noon and 16:00 on 12 of 19 trading days. Today 21 of 22 scheduled starts didn't run. GitHub seems to drop a whole window at once, so more scheduled times barely help, and the 10-day count can't change that. The timer needs Alton's accounts, and setting it up takes days, so asking now costs nothing. The count goes on either way: GitHub's run list shows whether each watch run was scheduled or dispatched.

## D37's options
- **Recommending #61's design (Cloudflare Worker with a GitHub App key)** over a Google Apps Script with a fine-grained token:
  - the App's short-lived tokens don't act as Alton and nothing expires;
  - #61 asked for exactly this.

  The Apps Script is quicker and uses an account Alton already has. It stays as option (2) if he'd rather not open a Cloudflare account.
- **The timer only dispatches the watch on `main`.** The logic stays in the repository, where it is tested and reviewed in PRs, and the outside part stays small enough to check by reading.
- **The same key can start or cancel this repository's workflows.** It can't change its code or data. The key belongs in the timer's secret store, never in the repository (`AGENTS.md`).

## v0.8.0
- Alton asked whether v0.8.0 is still the latest. `version.json` on the live site and `frontend/pubspec.yaml` both say 0.8.0+26, and no app code changed since 13 Nov. The three `[Unreleased]` entries are scraper and workflow changes, which don't call for a new app version.
