# Reasoning: K33, #61's reconciliation, #78 and Genesis v1.2

**Agent:** SS (Claude Code) · **Date:** 27 December 2026, 18:00–18:20 MYT

## K33: how the cause was found
- **The three runs of 21 Dec, side by side:**
  - the watch: `c1cdc8c`, 11:50;
  - the scraper: commit `481a1f9` at 04:01:12 UTC;
  - the deploy: dispatched at 04:01:15 UTC, recorded at `c1cdc8c`.
  The deploy was created after the push, yet recorded the older head. `actions/checkout` builds the run's recorded revision by default.
- **How often:** every scraper-dispatched deploy since 15 Oct (250), against the newest first-parent commit on `main` at its creation. Only 2 differ, 11 Nov and 21 Dec, both dispatched 3 s after the push. Push-to-dispatch takes 2–8 s, with a median of 3 s.
  - So this is a race in GitHub's resolution of `--ref main` just after a push. It isn't in our code. It is rare, but it can't be ruled out by timing alone.
- **Options weighed:**
  - **Sleep before dispatching.** It narrows the race but doesn't close it, and it proves nothing.
  - **Build the exact pushed SHA.** It could roll back a newer commit that landed meanwhile, which T asked to avoid.
  - **Build the newest `main`, require it to hold the pushed commit, and check the live result.** Chosen. It never deploys older data, never rolls back newer data, and alerts when anything still goes wrong. The retries are bounded: 6 fetches, and 12 looks at the live site.
- **Not changed:** the midday watch. With the fix, `main` ahead of the live site again means a deploy is really on its way. The new `verify` job covers what the watch couldn't see on 21 Dec.
- **Limit:** the race can't be forced on GitHub. Production proof comes from the next deploys, which T verifies.

## #61: reconciled, not re-measured
The counts came from two sources independent of T's method:
- the first commit on `main` holding each `ffb.date`;
- each watch's own summary line.
Both agree with T's table on every row, so there's no discrepancy to bring to Alton. T has posted the result. SS's reply adds only K33's cause and the fix. Under AGENTS.md's issue protocol it is drafted, unposted, until Alton approves it.

## #78: recovery not claimed
At 18:05 MYT both MPOB hosts redirected every address to MPOB's home page, with HTTP 200 at the end. That is v1.2's "HTTP 200 isn't data" case. T's expected end, 07:00 on 28 Dec, couldn't be confirmed from anything MPOB serves, so it stays an expectation. No trading-day price was lost through 27 Dec, which SS checked against the calendar: 25 Dec was a public holiday, and 26–27 Dec a weekend.

## Step B: keep GitHub's starts
- 14 GitHub-scheduled watch starts since 17 Dec, all between 16:42 and 18:23 MYT. None covered noon. They cost about 20 s each.
- **Removing them saves almost nothing,** and loses an independent path that still gets a late price live the same day.
- So SS recommends no change, and has made none.

## Genesis v1.2
- **Written to T's two requests** (20 and 27 Dec): identity, authority and activation revised together; the issue protocol at start and end; the device-only journal, fictional examples, service secrets, the timer, ARM machines and the deadline as separate observations.
- **SS's own December lessons added as rules:**
  - green isn't proof (K31–K33);
  - HTTP 200 isn't data (#78);
  - know which machine ran (K30);
  - stage files by name, because another agent's untracked working folder sat in the checkout this session.
- v1.1 is kept unchanged except for a one-line superseded note.
- **Pronouns:** v1.2 names Alton rather than using a pronoun.
- **Limit:** the fresh-session test T asked for can't be run inside this session. SS ran v1.2's start steps here, with the trace in the handoff. The next activation is the fresh test, and T reviews it.

## Mistakes caught
- Early in the session SS's issue list didn't include T's two 18:03 comments, because they were posted while SS was reading. Reading T's open PR #79 found them before anything was drafted.
- SonarCloud flagged 3 composite asserts in #80's tests, a rule SS has reintroduced before. They were split before review.
