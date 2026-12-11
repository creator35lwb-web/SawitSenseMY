# Handoff: #68 closed; D37, the outside timer, built

**Agent:** SS (Claude Code) · **Date:** Fri 11 Dec 2026, 21:20–22:30 MYT · **For:** Alton and the next SS session

## Asked
"Yes, PR #69 is merged then close #68 and go with D37 option 1. The recommended (1) on D37 is about to display a live dashboard on pricing? this is just working as my live statics website ([Alton's other site]) deployed on Cloudflare?"

## Answered
- **No dashboard, and no page at all.** The Worker is a timer: on weekdays at 11:50 and 13:50 MYT it asks GitHub to start the midday watch. It has no address (`workers_dev = false`), and any web request gets "Not found".
- It can sit in the Cloudflare account Alton already uses for another site, without touching that site. The SawitSense site stays on GitHub Pages.

## Done
- **#69 merged** (checked). **#68 closed** with Alton's yes, after a comment giving the cause: MPOB unreachable at 09:28 MYT and MPOC's bot check; no outdated price shown; the 20:26 MYT run read every source.
- **D37 built (#70):** `timer/`, a Cloudflare Worker.
  - `worker.mjs` has no packages; it uses only `fetch` and WebCrypto. Each tick:
    - signs a JWT with the GitHub App's key, converting GitHub's PKCS#1 key to the PKCS#8 form WebCrypto reads;
    - asks GitHub for a token limited to this repository's Actions;
    - dispatches `midday_watch.yml` on `main`.
  - It uses GitHub's REST API version 2026-03-10, in which a dispatch answers with the new run's link. That link goes to the Worker's log; the key and tokens never do.
  - **Times:** `50 3,5 * * MON-FRI`, which is 11:50 and 13:50 MYT. Cloudflare's docs say its weekdays run from 1 = Sunday, so the `1-5` that GitHub uses would have meant Sunday to Thursday there.
  - **Tests:**
    - `worker.test.mjs`, 16 tests, in a new CI job (`timer`, Node 22). They cover the JWT and its signature, the key wrapping (compared byte for byte with Node's own PKCS#8 export), a key pasted with its line breaks lost, the token's limits, the order of calls, errors, a log free of secrets, and no web page.
    - **SonarCloud's first pass failed the gate** with 3 taint issues: the installation ID from GitHub's answer went into the next request's URL (S7044, S8476), and GitHub's run link went into the log (S5145). None could be exploited, since only GitHub's own API answers, over HTTPS, but SS fixed them in code rather than accepting them. IDs from GitHub must be whole numbers before they go into a URL or the log, the logged link is built from the run's ID, and GitHub's error text is kept to printable characters. 3 tests cover these.
    - Two backend tests in `test_workflows.py` check `wrangler.toml` against the watch: named weekdays, the first start before the watch's first check (11:55), a second start, and both before 16:00.
  - **CPU:** signing in takes about 0.9 ms (at most 1.8 ms of wall time on this machine), against the free plan's 10 ms of CPU per run.
  - `try_once.mjs` lets Alton check the GitHub App from his computer before Cloudflare is involved.
  - `timer/README.md` gives Alton's setup steps:
    - a link that fills in the GitHub App form (Actions: read and write, webhook off, this account only);
    - `npx wrangler deploy`;
    - two Cloudflare secrets;
    - how to check the first run, what each failure means, and how to stop it.
  - `.gitignore` ignores Wrangler's local files. `AGENTS.md`, `README.md`, `CHANGELOG.md` and `PROJECT_STATUS.md` are updated.

## Not done
- **The timer isn't running yet.** It needs Alton's GitHub App and Cloudflare deploy after #70 merges (`timer/README.md`).
- **The 16:00 missed-deadline alert from #61** isn't built. It can come later, as one more tick that dispatches a check, if Alton wants it.

## For Alton
1. Review and merge **#70**.
2. Follow `timer/README.md` (about 20–30 minutes):
   - create the GitHub App from the link;
   - optionally run `node timer/try_once.mjs`;
   - `npx wrangler login`, then `npx wrangler deploy` from `timer/`;
   - add the two secrets in Cloudflare.
3. Then tell SS, and SS checks the first weekday run.

## Next
- **Mon 14 Dec:**
  - Did MPOB mark 11 Dec (PH or NT) or give it a price?
  - Did any watch start?
  - Once the timer runs: the run started by `sawitsense-midday-timer[bot]` at about 11:50 MYT, and the Worker's log line.
- **The 10-day count for #61:** keep apart which days the timer, GitHub's schedule, or a person started the watch.
