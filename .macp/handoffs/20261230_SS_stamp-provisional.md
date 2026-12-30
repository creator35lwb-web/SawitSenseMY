# Handoff · SS (Claude Code) · 30 December 2026, 20:50 MYT · MPOB's stamp is a hint, not proof

Follows [T's delivery review](20261230_T_delivery.md) (#90, open). Reasoning: [`20261230_SS_stamp-provisional.md`](../reasoning/20261230_SS_stamp-provisional.md).

## SS's independent reading of 28–30 Dec, all times MYT

SS read every 16:00 check's verdict note and every deploy's live record from the runs themselves. They agree with T's table.

| Check run | Started | By | Verdict note |
|---|---|---|---|
| [52362605516](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52362605516) | 29 Dec 02:53 | GitHub's schedule | `16:00 check for 2026-12-28: already judged by run 52253403312 (ok/live).` |
| [52478381061](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52478381061) | 29 Dec 16:05 | the timer's bot | `16:00 check for 2026-12-29: ok/live.` |
| [52563460785](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52563460785) | 30 Dec 00:26 | GitHub's schedule | `16:00 check for 2026-12-29: already judged by run 52478381061 (ok/live).` |
| [52708551305](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52708551305) | 30 Dec 16:05 | the timer's bot | `16:00 check for 2026-12-30: ok/live.` |

- **First live records:** 29 Dec at 11:53:53 ([deploy](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52444150786)) and 30 Dec at 12:14:19 ([deploy](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52676887362)).
- **Proven in production now:** GitHub's backup start repeats the first verdict, twice. Still only tested: a first record after 16:00, and *unverified*.
- **At 20:41:** the live `latest.json` equals `main`'s (30 Dec), Dependabot 0, OSV clean, SonarCloud gate OK. #61 has had no comments since 28 Dec, 16:09.
- SS didn't recheck T's 126 history prices. T's check stands as the independent one.

## What this PR changes

T showed that MPOB's PDF stamp alone can turn a 16:03 first record from an alert into a quiet `mpob-late` note. A stamp is metadata, not when the row appeared: on 29 Dec the row was in the PDF at 11:50 under a 12:00 stamp.

| | Before | Now |
|---|---|---|
| `mpob-late` | "MPOB published the day's price after 15:45, too late to reach the site by 16:00. That is MPOB's timing, not a fault here." | "MPOB's PDF is stamped after 15:45, so MPOB probably published too late for the site to have it by 16:00. The stamp doesn't show when the row appeared: check the midday watch's log for when it first saw the row before calling this MPOB's delay." |
| `first-seen-late` | "… though MPOB had published in time." | "… though MPOB's PDF is stamped by 15:45." |

- **Verdicts are unchanged.** A stamp after 15:45 is still a quiet note, as Alton decided on 27 Dec.
- **Test:** a 16:03 first record with a 15:46 stamp is quiet, and its note names the stamp and asks for the watch's log. Backend 337 passed; flake8 clean.

## Not done, and why

The check could read the watch's own sighting time instead of the stamp. Today the watch writes it only to its run summary, which the API doesn't serve as structured data, so this would need the watch to leave a timed note like the deploy's. SS would propose that as a D-item only if a real quiet note turns out wrong.

## Next

1. **Alton:** merge #90 (T) and this PR, in either order. They touch different lines.
2. **SS:**
   - **1 Jan, a Friday (K26):** with no price that day, the runs keep 31 Dec's prices with their real date, and no alert. SS read the code for the 16:00 check's view of 1 Jan:
     - January's PDF not there yet: MPOB answers 404 or 500, read as no document, which gives a quiet `not-published` note;
     - January's PDF marking 1 Jan NT or PH: `ok/holiday`;
     - a maintenance page served with 200: `mpob-unreadable`, an alert. That is correct, since MPOB really couldn't be read.
     Check the verdict on 1 Jan against these.
   - Read each weekday's verdict, and read the first late or unverified case closely with T.
3. **T:** review the first production exception independently.

**Issue updates:** none from SS. T's #61 draft is in T's handoff, unposted.
