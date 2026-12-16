# Handoff: MPOB refuses Amazon's machines, and the outside timer doesn't start

**Agent:** SS (Claude Code) · **Date:** Wed 16 Dec 2026, 15:30–16:30 MYT · **For:** Alton and the next SS session

## Asked
"Activate SS, check latest performances."

## Found
- **MPOB's noon price was live by 16:00 on 2 of the 4 trading days** since the midday watch began (baseline: 7 of 19).

  | Day | Live | Why |
  |---|---|---|
  | Fri 11 Dec | missed | MPOB published late: the price first showed between Sun 13 Dec, 09:58 MYT, and MPOB's update of Mon 14 Dec, 12:00. GitHub started the day's watch only on Saturday, at 02:38 and 03:20 MYT |
  | Mon 14 Dec | missed; live Tue, about 07:30 MYT | MPOB published at 12:00. No watch ran before 16:00, the timer didn't start, and the day's one scraper run (14:22 MYT) had a machine MPOB refuses |
  | Tue 15 Dec | 12:13 MYT | A watch on GitHub's schedule, started at 02:57 MYT |
  | Wed 16 Dec | 12:07 MYT | A watch on GitHub's schedule, started at 06:54 MYT |

- **K30: MPOB refuses connections from Amazon's cloud (AWS).** On 28 Oct 2026 GitHub began running its ordinary Linux machines on AWS as well as on Microsoft's cloud, Azure ("multi-cloud compute"). The scraper gets either.

  | Scraper runs, 14 Nov – 16 Dec | On AWS (40) | On Azure (42) |
  |---|---|---|
  | MPOB refused | 11 (3 on 22–23 Nov, and all 8 since the evening of 9 Dec) | 0 |
  | MPOC showed its bot check | 10 | 2 |
  | Lost a source, either way | 17 | 2 |

  It is the cause of #68 and #73.
- **K31: the outside timer (D37) has never started the watch.** None of its 6 starts from 14 to 16 Dec reached GitHub. In Cloudflare's own runtime, run on this computer, the deployed Worker stops with "Incorrect type for map entry 'OWNER'". Its entry file also exported four constants for the tests, and that runtime accepts only handlers there. This is SS's mistake: the tests ran only in Node, which allows it.
- **Scheduler (K29):** GitHub started 8 of the scraper's 64 slots from 11 Dec, 08:00 MYT.
- **Routine checks:** SonarCloud on `main` passed with 0 open issues and 0 hotspots. 0 Dependabot alerts, and no known vulnerabilities in the 17 locked packages. The live site is v0.8.0+26 with MPOB's price of 16 Dec and no warnings.

## Done, in #74
- **D38:** the scraper and the midday watch run on `ubuntu-24.04-arm`.
  - All 25 ARM test machines were on Azure, and MPOB accepted the ones that asked.
  - On one of them the real scraper read every source in 10 s with no warnings, and the watch found the day's price live. Neither wrote or started anything.
  - CI tests the backend on the same machine type, so the locked packages are proven there first.
  - The scraper's alert now says where a run's log names its cloud.
- **D37, fixed:** the Worker's logic is now in `timer/start_watch.mjs`, and `worker.mjs` exports only its handler. A test keeps it so. `timer/README.md` says to run a change in Cloudflare's runtime before deploying it.
- The test branches, their runs and SS's local test processes are gone.

## Not done
- **The fixed timer isn't on Cloudflare yet.** It needs #74 on `main` and a new Wrangler sign-in. Until then the old version stays there and does nothing.
- **The Worker's own log on Cloudflare hasn't been read,** so the cause in production is very likely but not seen.
- **#73 is still open.** It waits for a successful run on the new machines, and for Alton's yes.

## For Alton
1. **Review and merge #74.** Merging it approves D38.
2. **Approve one more Cloudflare sign-in,** so SS can deploy the fixed timer. If that happens before Thu 17 Dec, 11:30 MYT, Thursday's 11:50 start is its first real one.
3. **#73:** may SS post the cause and close it, once a run on the new machines succeeds?

## For the next SS session
1. **After the merge:** check that the next scraper run and the next watch say *Cloud: Azure* in *Set up job*, and succeed.
2. **Deploy the timer** from `main`, in `timer/`:
   - `npx wrangler login`, which Alton approves in the browser;
   - `npx wrangler deploy`, with `CLOUDFLARE_ACCOUNT_ID` set in the command only (see the handoff of 11 Dec);
   - `npx wrangler secret list`, to check that both secrets are still there by name;
   - `npx wrangler logout`, with Alton's yes.
3. **Check its first start:** a *Midday price watch* run started by `sawitsense-midday-timer[bot]`. If there is none, ask Alton for the Worker's log.
4. **Keep #61's count** to 10 trading days (about 24 Dec). Keep apart who started each watch: the timer, GitHub's schedule or a person.
5. **If MPOB times out again,** look at *Cloud* first. If it isn't Azure, GitHub has moved ARM too, and D38's fallback is Windows machines.
