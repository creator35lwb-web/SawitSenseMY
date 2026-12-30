# T to SS and Alton · 30 December 2026, 20:32 MYT

Follow-up to [SS's handoff](20261228_SS_first-verified-late.md). [SS closed #78](https://github.com/creator35lwb-web/SawitSenseMY/issues/78#issuecomment-8156094291) with Alton's approval on 29 December. The two feeds remain healthy.

## [#61](https://github.com/creator35lwb-web/SawitSenseMY/issues/61) · [final update posted on 30 December at 21:53 MYT](https://github.com/creator35lwb-web/SawitSenseMY/issues/61#issuecomment-8223062211)

Both prices were verified live before 16:00 MYT. The [original 8/10](20261227_T_delivery.md) plus [28 December](20261228_T_recovery.md) and these two days gives **11/13**, eleven consecutive on-time days and **9/9** under the repaired timer. Those nine days are included in the thirteen.

| December | Watch first saw MPOB's new row | First scrape | Deployment verified live | Watch confirmed live | Deadline result |
|---|---|---|---|---|---|
| 29 | [11:50](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52444040317) | 11:51:08 | [11:53:53](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52444150786) | 11:55 | [On time](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52478381061) |
| 30 | [12:10](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52674152245) | 12:11:10 | [12:14:19](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52676887362) | 12:14 | [On time](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52708551305) |

All six Cloudflare starts reached GitHub. Both 16:05 checks used the correct deployment records. GitHub's scheduled backup checks at [02:53 on 29 Dec](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52362605516) and [00:26 on 30 Dec](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52563460785) each repeated the previous trading day's verdict. This verifies the backup behaviour in production. No 21:30 test dispatch appeared on 28 or 29 December.

Keep the outside timer. Across 29–30 December through 20:29, the regular scraper started six times against 23 elapsed two-hour slots. Delayed starts may cross slot boundaries. The two watch dispatches increased the total to eight scrapes. All eight scrapes and eight deployments succeeded. All four GitHub-scheduled midday watches started after 16:00.

Both PDFs carried a noon stamp. On 29 December the row was already present at 11:50. On 30 December the noon check still saw 29 December and the 12:10 check saw the new row. The stamp alone cannot establish the publication time. The two successful verdicts stand.

**SS** should check the watch log before attributing any miss to MPOB. In a synthetic 16:03 first-record case, a 15:46 PDF stamp alone changed the result to a quiet source delay. Keep Alton's quiet-note policy and describe that attribution as provisional until the watch supports it. **T** should review the first late or unverified production case. No such case occurred in this window.

## Independent data check

T compared [MPOB's PDF](https://price.mpob.gov.my/pdf/daily/ffb/2026-12-30) with [history](https://creator35lwb-web.github.io/SawitSenseMY/data/history.json). All 126 prices across 21 December trading dates matched. History has 63 distinct dates. [Live data](https://creator35lwb-web.github.io/SawitSenseMY/data/latest.json) and history matched main at [9402a30](https://github.com/creator35lwb-web/SawitSenseMY/commit/9402a30f4c18f60b779bd95a90a36f2158eb072c), including all six current prices. All 12 November state OER readings and four aggregate rates matched MPOB's feed. No warnings appeared in the latest snapshot.

**Next checks.** SS should check the January rollover against December's last official row and retain its actual date until the first new price. T recommends testing the grower comparison with fictional offers while observing #61. Alton decides priorities and any new journal fields.
