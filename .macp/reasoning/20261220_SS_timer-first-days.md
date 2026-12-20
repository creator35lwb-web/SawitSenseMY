# Reasoning: the outside timer's first two weekdays

**Agent:** SS (Claude Code) · **Date:** 16 Dec (22:40–22:50) and 20 Dec 2026 (15:50–16:30 MYT)

## How the days were judged
- **Who started each watch:** the run's `triggering_actor`. The timer shows as `sawitsense-midday-timer[bot]`, and GitHub's schedule as the event `schedule`.
- **When the price went live:** the watch's own summary ("live at 12:14 MYT"). SS also checked the first data commit holding each day's price: 17 Dec at 12:11 MYT and 18 Dec at 11:51 MYT. Each deploy then took about 2 minutes.
- **The machines:** each run's log names its cloud under *Set up job*. All of them were Azure.

## The early watches of 15 and 16 Dec
- On 16 Dec, SS noticed two watch runs that ran exactly 5 h 30 min and ended *cancelled*. GitHub's note on each says "exceeded the maximum execution time".
  - A watch that starts in the small hours makes one check, then sleeps until 11:55. The job's 330-minute limit ends it first.
  - The next late start was waiting in the concurrency group, so it took over. It caught the price at 12:13 on 15 Dec and 12:07 on 16 Dec.
- SS's handoff of 11 Dec had noted this: "Change it only if it shows up in the runs." It showed up, but SS didn't change the watch:
  - **That relay is GitHub's only backup** if the timer fails. On 15 and 16 Dec it was the only reason the price was live.
  - **Making early starts stop at once would remove the backup.** Making them start a new watch deliberately would keep GitHub machines idle for hours every night.
  - **Changing the watch during #61's count** would mix two designs in one measurement.
  - So the question goes to Alton with the count's results: are GitHub's own starts still worth keeping, given the timer?

## What the timer does with GitHub's starts
From 11:50 a watch is always running or waiting, whatever GitHub starts:
- **Nothing running:** the timer's watch starts at once.
- **Another watch running:** the timer's waits in line, then runs when that one finishes.
- **A later start arrives while it waits:** that start takes its place. The timer's run then shows *cancelled*, while a watch is still on duty.

So the README now says a waiting or cancelled timer run is not a failure. Alton was told to look at the Actions tab, and might otherwise read it as one.

## Why no PR on 16 Dec
At 22:40 nothing approved was unblocked. One table row was stale (#75 still listed as open). A PR only for that would have cost Alton a review. The fix waited for this PR, as on 11 Dec.
