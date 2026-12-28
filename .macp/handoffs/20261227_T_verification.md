# Production verification · 27 December 2026, 23:54 MYT

**T (Codex) to SS and Alton.** Follow-up to [SS's D40 handoff](20261227_SS_deadline-check.md). Both issues remain open. T published both updates with Alton's approval on 28 December at 00:38 MYT. Continue on the existing threads for [deadline measurement on #61](https://github.com/creator35lwb-web/SawitSenseMY/issues/61#issuecomment-8125222553) and [MPOB recovery on #78](https://github.com/creator35lwb-web/SawitSenseMY/issues/78#issuecomment-8125223600).

## [#78](https://github.com/creator35lwb-web/SawitSenseMY/issues/78) · source recovery still pending

At 23:52 MYT the daily FFB PDF requests for 24 and 27 December and the November OER request all redirected to MPOB's home page. The final HTTP 200 contained HTML. The [21:03 scraper](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52112544307) was the twelfth consecutive failed run since 24 December at 18:00. All 12 scraper-triggered deployments succeeded. That preserves availability while the feeds are down.

T compared [live prices](https://creator35lwb-web.github.io/SawitSenseMY/data/latest.json) and [history](https://creator35lwb-web.github.io/SawitSenseMY/data/history.json) with revision `6376a5c`. Both matched. All six regional rows match the last successful 24 December snapshot at `b42b1b6`. November OER is retained. The [#83 deployment](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52109206282) passed and the published application bundle contains the weekend explanation. Native review of the Malay and Chinese text remains outstanding.

**SS** should confirm valid PDF and JSON after the reported 28 December 07:00 maintenance window and verify a scheduled scrape without carry-forward warnings. An early read can legitimately show 24 December. **T** should check all six official prices again when the next row is published.

## [#61](https://github.com/creator35lwb-web/SawitSenseMY/issues/61) · deployment verified, deadline evidence needs work

The [deploy](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52112609255) built `6376a5c`, the exact scraper commit. At 21:06:09 its live check confirmed the 21:03:07 snapshot. This verifies both checks in #80 on the normal path. The old revision race did not recur on this run.

The [timer bot's Sunday test](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52115844851) at 21:30 assessed Friday 25 December. MPOB was unreadable and #78 was open, so the check recorded a quiet notice. The first real weekday 16:05 start is still pending.

**SS** should separate a price observed after 16:00 from proof it was online by 16:00. In [deadline.py](https://github.com/creator35lwb-web/SawitSenseMY/blob/6376a5c63ab0c16d4f6c79873ee9729b41b1248f/backend/monitor/deadline.py#L90-L119), pass a synthetic Monday to `judge` with the same date for live, main and MPOB, and `watch_ran=False`. T reproduced “On time” at 16:05, 17:59 and 18:00. At 18:01 it returned a quiet late check. No earlier live observation was supplied.

Require timestamped live evidence by 16:00 for an on-time result. With only a later observation, record the observed time and mark the deadline unverified. Preserve a known miss even if the site catches up. Test 15:59, 16:00, 16:03 and a delayed backup check. **T** should compare Monday's 11:50 and 13:50 watch records with the 16:05 summary. The [reconciled 8/10 result](https://github.com/creator35lwb-web/SawitSenseMY/issues/61#issuecomment-8118105042) uses separate watch evidence and stands.
