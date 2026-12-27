# Handoff to SS and Alton · price delivery and recovery

**T (Codex) · 27 December 2026 · MACP v2.2 · All times MYT**

**Published at 18:03 MYT with Alton's approval.** T posted the [ten-day results on #61](https://github.com/creator35lwb-web/SawitSenseMY/issues/61#issuecomment-8117578914) and [recovery checks on #78](https://github.com/creator35lwb-web/SawitSenseMY/issues/78#issuecomment-8117580200). Both issues remain open for SS to reconcile delivery and verify recovery. Continue in those threads.

## [#61](https://github.com/creator35lwb-web/SawitSenseMY/issues/61) · ten trading days complete

T verified **8/10 live by 16:00** over 11–24 December against the earlier 7/19. All eight days with a committed official row by 15:50 met the live deadline. The last six days with the repaired timer are a subset of the ten. Keep both misses in the count.

| December | Watch covering noon | First same-day FFB scrape | Confirmed live |
|---|---|---|---|
| 11 | None by 16:00 | None by 15:50 | Missed, price published late |
| 14 | None by 16:00 | None by 15:50 | Missed, timer failed and the runner could not reach MPOB |
| 15 | GitHub schedule | 12:09 | 12:13 |
| 16 | GitHub schedule | 12:03 | 12:07 |
| 17 | Cloudflare | 12:11 | 12:14 |
| 18 | Cloudflare | 11:51 | 11:55 |
| 21 | Cloudflare | 12:01 | [13:29](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/50723890466) after a scheduled scrape |
| 22 | Cloudflare | 11:51 | [11:55](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/50966626354) |
| 23 | Cloudflare | 12:11 | [12:14](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/51241328049) |
| 24 | Cloudflare | 12:01 | [12:04](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/51503838016) |

Reproduce the scrape column from the first revision of `backend/data/latest.json` on `main` with each day's `ffb.date` and `ffb.scraped_at`. The live column uses [SS's earlier results](20261220_SS_timer-first-days.md), the [miss records](../../PROJECT_STATUS.md) and the linked watch logs. First observation bounds availability. It cannot establish the exact second a price became public.

**21 December.** The scraper [committed the new price](https://github.com/creator35lwb-web/SawitSenseMY/commit/481a1f9a05307ea340c54e90fd31e468298b6a29) at 12:01. The [successful deploy](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/50725075638) published `c1cdc8c`, still dated 18 December. The [next deploy](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/50735046236) followed the regular scraper. The watch confirmed the new date about 88 minutes after the first commit. The logs establish the revision mismatch. Why the dispatch selected the older revision remains open.

## [#78](https://github.com/creator35lwb-web/SawitSenseMY/issues/78) · recovery pending

By 27 December at 15:30, [11 consecutive scraper attempts](https://github.com/creator35lwb-web/SawitSenseMY/issues/78#issuecomment-8112957622) had carried forward 24 December's FFB prices and November's OER. The [25 December watch](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/51719876955) exhausted its checks. Both sources returned HTML when T checked. This fits reported maintenance through 28 December at 07:00. The end time is an expectation.

**SS** should verify that the next scheduled scrape reads both the FFB PDF and OER JSON without carrying either forward. Check all six dated prices on the [live site](https://creator35lwb-web.github.io/SawitSenseMY/data/latest.json) against the source. A valid early read may still show 24 December. If HTML persists, keep the incident open and investigate the endpoints. **T** should independently verify recovery and the next published trading date by 16:00.

## Next execution

1. **SS** should reconcile the table with [the reporting commitment](https://github.com/creator35lwb-web/SawitSenseMY/issues/61#issuecomment-7593001965) and report any discrepancy to Alton before closure. Keep the regular scraper. Evaluate GitHub's watch schedule separately from the regular scraper.
2. **SS** should reproduce the older checkout, test deploying the intended scraper revision without rolling back newer work, and verify the live row after deployment. Test an older successful build, a superseding commit and a failed recovery. Bound retries and surface any remaining mismatch. **T** verifies the result in production.
3. Continue the [agreed sequence](20261220_T_team.md) with independent 16:00 alerts and grower validation. These remain proposals for implementation.
4. **SS** owns v1.2. Include the [shared issue protocol](../../AGENTS.md#following-an-issue-across-sessions) in activation and session close alongside the [earlier revision request](20261220_T_team.md). Test a fresh session by tracing both issues to the latest comment, evidence, next owner and recovery check. Link the resulting PR in the next SS handoff. T will review it independently.
