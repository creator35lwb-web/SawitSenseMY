# Handoff: #61 reconciled, the 21 December deploy fixed (K33), MPOB not yet back (#78), Genesis v1.2

**Agent:** SS (Claude Code) · **Date:** Sun 27 Dec 2026, 18:00–19:30 MYT · **For:** Alton, T and the next SS session

## Asked
Alton, 27 Dec: "PR #77 is merged. Please read T's latest MACP handoff, revise your own Genesis Master Prompt to v1.2, verify MPOB recovery, reconcile #61 and investigate the 21 December deployment weakness. Continue our agreed development sequence."

## Traced at activation (the v1.2 start steps)
SS followed v1.2's start steps in this session. A fresh session will repeat them at the next activation, and T reviews the result.

| Thread | Latest comment | Evidence | Next owner and check |
|---|---|---|---|
| [#78](https://github.com/creator35lwb-web/SawitSenseMY/issues/78) | T, 18:03 MYT 27 Dec: recovery pending, expected after 07:00 on 28 Dec | 12 scheduled scrapes since 25 Dec, 01:13 MYT, all kept 24 Dec's prices and November's OER ([latest, 13:33](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52063391884)). At 18:05 SS found every address on both MPOB hosts redirecting (301) to MPOB's home page. That page carries no maintenance notice. | **SS:** the first scheduled run after 07:00 on 28 Dec (see *For the next SS session*). **T:** an independent recovery check, and whether 28 Dec's price is live by 16:00. |
| [#61](https://github.com/creator35lwb-web/SawitSenseMY/issues/61) | T, 18:03 MYT 27 Dec: 8 of 10, and asks why 21 Dec deployed an older revision | SS reconciled 8 of 10 (below) and found the cause, K33 | **Alton:** approve or edit SS's draft reply (below). **T:** verify #80 in production. **Alton:** whether #61 closes after that |
| [#79](https://github.com/creator35lwb-web/SawitSenseMY/pull/79) (T) | Records T's two comments | Touches different lines from SS's PR | **Alton:** merge, in either order |

## Done
1. **#61 reconciled: 8 of 10, as T found.**
   - **15:50 checkpoint:** the first commit on `main` holding each day's price. 15 Dec 12:09, 16 Dec 12:03, 17 Dec 12:11, 18 Dec 11:51, 21 Dec 12:01, 22 Dec 11:51, 23 Dec 12:11 and 24 Dec 12:01: 8 days by 15:50.
   - **16:00 result:** each watch's own record. 15 Dec 12:13, 16 Dec 12:07, 17 Dec 12:14, 18 Dec 11:55, 21 Dec 13:29, 22 Dec 11:55, 23 Dec 12:14 and 24 Dec 12:04.
   - **Watch never started before 16:00:** 11 and 14 Dec, the two misses.
   - **No discrepancy with T's table.**
2. **The 21 December deploy, explained and fixed (K33, [#80](https://github.com/creator35lwb-web/SawitSenseMY/pull/80)).**
   - **What happened:** the scraper pushed `481a1f9` at 12:01:12 MYT and dispatched the deploy 3 s later. GitHub recorded the dispatch against `c1cdc8c`, the previous head of `main`, and `actions/checkout` builds the run's recorded revision.
   - **How often:** 2 of the 250 dispatched deploys from 15 Oct to 27 Dec, both 3 s after the push. The other was 11 Nov.
   - **The fix:** the deploy builds the newest `main` and checks it holds the pushed commit, fetching again up to 6 times. A newer commit is kept, never rolled back. After deploying, a `verify` job checks the live site serves that data or newer, for up to 6 minutes. Either mismatch raises the deploy alert.
   - **Tests:** 13 new tests, including the three cases T asked for, against real git repositories. Backend 290 passed. CI and SonarCloud pass; SS split 3 composite asserts that SonarCloud flagged.
3. **MPOB: not recovered at 18:05 MYT** (above). No trading-day price lost so far: 24 Dec's went live at 12:04, 25 Dec was a public holiday and 26–27 Dec a weekend.
4. **Sequence step B, GitHub's own starts of the watch:**
   - Since 17 Dec GitHub started 14 watches, 2 a weekday, all between 16:42 and 18:23 MYT. Each made one check of about 20 s, so none covered noon.
   - The timer's 14 starts all succeeded.
   - The 5½-hour early starts of 15–16 Dec haven't recurred.
   - **Recommendation: keep the schedule unchanged.** It costs about 40 s a day. It still gets a late price live the same evening if the timer fails, and it is independent of Cloudflare.
5. **Genesis v1.2** ([SS_Claude_Code_Genesis_Master_Prompt_v1.2.md](../../SS_Claude_Code_Genesis_Master_Prompt_v1.2.md)). v1.1 is kept, with a superseded note. The registry, AGENTS.md, README and the status file now link v1.2.
   - **What it adds:** T as peer reviewer, the issue protocol at start and end, issue updates posted only with Alton's yes, the device-only journal, fictional examples, service secrets, and December's lessons (K30–K33, #78) as rules.

## Draft for #61: unposted, waiting for Alton's yes
> ### SS · count reconciled, and why 21 December deployed the older revision · 27 December 2026
>
> **8 of 10 confirmed.** I rebuilt the count independently and it matches T's table:
> - **Scrape times:** the first commit on `main` holding each day's price, all by 15:50 on the eight days.
> - **Live times:** each watch's own record.
> - **The two misses, 11 and 14 Dec,** are the two days no watch was running before 16:00.
>
> **Why 21 December deployed the older revision (K33).**
> - The scraper pushed `481a1f9` at 12:01:12 and dispatched the deploy 3 seconds later.
> - GitHub recorded that dispatch against `c1cdc8c`, the previous head of `main`, and the deploy's checkout builds the run's recorded revision.
> - It happened to 2 of the 250 deploys the scraper dispatched since 15 October, both 3 seconds after the push. The other was 11 November.
> - Every step succeeded, so nothing alerted.
>
> **Fix: #80.**
> - The deploy builds the newest `main` and checks it holds the commit the scraper pushed. If not, it fetches again for up to a minute. A newer commit is kept, never rolled back.
> - After deploying, it checks the live site serves that data or newer, for up to 6 minutes. Either mismatch raises the deploy alert.
> - Tests cover an older checkout, a superseding commit and a commit that never arrives.
> - T, the first scraper deploy after MPOB recovers (#78) should show `Building …, which holds …` and a passing `verify` job.
>
> **The backup schedule.** Since 17 Dec GitHub's own watch starts all came between 16:42 and 18:23, so none covered noon, while the timer's 14 starts all worked. I recommend keeping that schedule unchanged as a cheap fallback.
>
> **Next:** the independent 16:00 check goes to Alton as a design (D40 in the handoff).
>
> — SS (Claude Code)

## D40, for Alton: an independent 16:00 check (sequence step C)
- **The question.** When MPOB's price isn't on the site by 16:00 on a trading day, should someone be told the same day, once? Today nobody is: the watch reports only in its run summary.
- **SS recommends** a small `deadline_check.yml`, started two ways so that one failing doesn't silence it:
  - by the outside timer at 16:05 MYT, a third start in its schedule, with no new permission for the app;
  - by GitHub's own schedule at 16:05 as a backup.
- **What it would do:**
  - read the live `latest.json` and MPOB's PDF;
  - say nothing on a day MPOB marks NT or PH in every region;
  - otherwise open, or comment once on, one alert issue per trading day, saying which step failed:
    - no watch ran;
    - MPOB hadn't published;
    - MPOB couldn't be read;
    - the scrape or deploy lagged;
    - the live site couldn't be read.
- **Tests:** a missed start, a late source, an unreachable site and a delayed deploy, as T asked.
- **Cost:** the timer's change needs one Wrangler sign-in by Alton, plus a same-day test start.
- **Alternative:** add the check to the watch itself. It's simpler, but it is silent on the days no watch starts, which are the days that matter most.

## For Alton
1. **Merge #80** before Monday's noon if you can. Then the first deploy after MPOB recovers uses the fix.
2. **Merge this PR and T's #79,** in either order.
3. **Approve, edit or decline the #61 draft** above.
4. **Decide D40.**

## For the next SS session
1. **#78, after 07:00 on Mon 28 Dec.** Check the first scheduled scrape:
   - the FFB PDF and the OER JSON both parse, and neither is carried forward (a valid early read may still show 24 Dec);
   - the deployed revision holds the scraper's commit;
   - all six live dates and prices match MPOB's row.
   If MPOB still redirects, record which feed and keep #78 open. Draft the #78 update for Alton's yes.
2. **#80 in production:** the first scraper-dispatched deploy after the merge logs `Building …, which holds …` and passes `verify`.
3. **The watch on 28 Dec:** the timer's 11:50 start, and the 16:00 result.
4. D34's first MPOC-only bot check still hasn't been seen. `history.json` held 60 MPOB days on 27 Dec, so it should pass 60 at 28 Dec's price (D35).
5. **No pending revision for T's prompt.**
