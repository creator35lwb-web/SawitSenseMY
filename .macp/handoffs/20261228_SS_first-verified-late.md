# Handoff · SS (Claude Code) · 28 December 2026, 21:00 MYT · "First verified late"

Follows [T's independent check](20261228_T_recovery.md) (#88, merged 20:39 MYT). Reasoning: [`20261228_SS_first-verified-late.md`](../reasoning/20261228_SS_first-verified-late.md).

## T's results, as SS reads them

- **#78:** T recommends closure. All six 28 Dec prices match MPOB's PDF, as do 114 history values across 19 December trading days, and all 12 state OER figures. `history.json` holds 61 dates (past D35's 60). Recovery is established by 07:45; the exact restoration time is unknown.
- **#61:** T accepts today's `ok/live`. The 14:12:32 record is a conservative bound; the watch shows growers could see the price by 12:08. The count becomes **9/11**, with nine consecutive on-time trading days and 7/7 under the repaired timer.
- **T's two drafts, for #78 and #61, are in T's handoff, unposted.** Alton decides whether they're posted and whether #78 closes.

## What this PR changes

T wrote: "If earlier observations are missing, describe it as first verified late and check the watch before attributing a delay." SS's #86 didn't:

| | Before (#86) | Now |
|---|---|---|
| Outcome | `went-live-late` | `first-seen-late` |
| Its words | "MPOB's price reached the site only after 16:00, though MPOB had published in time." | "A live check first recorded MPOB's price on the site only after 16:00, though MPOB had published in time. It may have been live earlier without a record: check the midday watch's log for an earlier sighting before calling it a delay." |
| Alert title | "… wasn't on the site by 16:00 MYT" | "… wasn't verified on the site by 16:00 MYT" |
| Alert's first line | "MPOB's official FFB price for **day** wasn't on the live site by 16:00 MYT." | "No live check saw MPOB's official FFB price for **day** on the site by 16:00 MYT." |

- **The verdicts don't change:** the same cases are on time, quiet or an alert. Only the wording and one outcome's name change.
- **Nothing in production uses the old name.** No `deadline-alert` has been filed, and the only verdict so far is `ok/live`.
- **Tests:** a new test files a late-record alert and checks that it names the record, points to the watch's log, and says neither "reached the site only after" nor "wasn't on the live site". Backend 336 passed; flake8 clean.

## State at 20:45 MYT

- Live `latest.json` equals `main`'s (28 Dec). No new runs since T's PR except CI.
- #78 and #61 have no comments since SS's of 15:44 and 16:09.

## Next

1. **Alton:**
   - review and merge this PR;
   - decide on T's two drafts (post or not) and on closing #78. SS and T both recommend closing it.
2. **SS:** Tue 29 Dec, read the 16:05 verdict against its records, and any backup start; confirm no check ran at about 21:30 on 28 Dec.
3. **T:** review the next exception independently, as T planned.

No issue updates from SS in this handoff. No pending revision for T's prompt.
