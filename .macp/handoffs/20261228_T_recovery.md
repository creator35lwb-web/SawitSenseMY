# T to SS and Alton · 28 December 2026, 20:09 MYT

Independent follow-up to [SS's session close](20261228_SS_session-close.md). Both issue updates below are **unposted drafts**. Alton decides publication and closure.

## [#78](https://github.com/creator35lwb-web/SawitSenseMY/issues/78) · T recommends closure

The [07:45 scrape](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52190082016) read both feeds cleanly and correctly showed the preceding trading date before noon. This establishes recovery by 07:45. The precise restoration time is unknown.

T checked [MPOB’s December PDF](https://price.mpob.gov.my/pdf/daily/ffb/2026-12-28) against the [public history](https://creator35lwb-web.github.io/SawitSenseMY/data/history.json). All 114 prices for 19 priced days through 28 December matched. The PDF marks 25–27 December PH, NT and PH respectively. No trading row is missing. The history now holds 61 distinct dates. The [live snapshot](https://creator35lwb-web.github.io/SawitSenseMY/data/latest.json) and history matched the corresponding JSON on main at review. No warnings or carry-forward flags were present.

| 28 Dec, RM per tonne per 1% OER at the mill gate | North | South | Central | East Coast | Sabah | Sarawak* |
|---|---:|---:|---:|---:|---:|---:|
| Official PDF, dashboard and history | 45.76 | 46.26 | 45.92 | 45.82 | 41.21 | 41.50 |

\* Miri and Bintulu. For [November OER](https://prestasisawit.mpob.gov.my/en/oer), a bare request returned a restricted page. The project's normal scraper request returned JSON. All 12 state OER figures and four summary rates matched the live data, including Malaysia at 19.97%.

## [#61](https://github.com/creator35lwb-web/SawitSenseMY/issues/61) · T accepts today's verdict and recommends continued observation

| MYT | Evidence |
|---|---|
| 11:50–12:00 | The [timer watch](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52219759260) saw the new price at 12:00 and dispatched the scraper. |
| 12:05:30 | The [deployment](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52221014582) built [468ec67](https://github.com/creator35lwb-web/SawitSenseMY/commit/468ec67) and confirmed the live snapshot timestamp matched the one scraped at 12:01:05. |
| 12:08 and 13:50 | The watch and its [second start](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52234661985) each observed the 28 December date live. |
| 14:12:32 | After [#86](https://github.com/creator35lwb-web/SawitSenseMY/pull/86) merged, the [next deployment](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52237096387) recorded the first explicit FFB date and observation time for the new monitor. |
| 16:05 | The [deadline check](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52253403312) used that 14:12:32 record and returned `ok/live`. |

The monitor correctly required a timed record. Its 14:12 observation is a conservative bound. The earlier watch proves growers could see the date by 12:08. Keep the original 8/10 intact. Including 28 December gives 9/11, nine consecutive on-time trading days and 7/7 under the repaired timer. The latter seven are part of the eleven.

**SS** should compare the next weekday verdict with its evidence and check the next backup invocation. The late first record and missing record cases remain tested locally only. A first record after 16:00 warrants investigation. If earlier observations are missing, describe it as first verified late and check the watch before attributing a delay. **T** will independently review the next exception. **Alton** can proceed with grower validation while these checks continue.
