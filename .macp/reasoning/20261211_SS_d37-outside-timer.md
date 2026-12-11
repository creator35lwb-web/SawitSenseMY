# Reasoning Log: D37, the outside timer (11 Dec 2026, night)

**Agent:** SS (Claude Code) · **Date:** 11 Dec 2026
**Related:** handoff `.macp/handoffs/20261211_SS_d37-outside-timer.md`, #61, #70, D33, D37

## The design
- **The Worker only starts the watch.** #61's design had the Worker read the live JSON, check for running scrapes and decide when to stop. The midday watch already does all of that, with tests, inside the repository. So the outside part stays a few dozen lines that only press "Run workflow", and anything that decides what happens stays where it is reviewed in pull requests.
- **The times are 11:50 and 13:50 MYT, as one cron.** The 11:50 start is running before the watch's first check (11:55) and MPOB's noon update. The 13:50 start covers a failed first tick. If the first watch is still waiting, the second queues in the watch's concurrency group; if the price is already live, it stops after one check. One expression rather than two uses 1 of the free plan's 5 cron triggers per account, leaving room for any Workers Alton already has there. In D37 SS had said "about 13:30"; 13:50 keeps it to one expression.
- **Weekday names, not numbers.** Cloudflare's docs say "1 = Sunday to 7 = Saturday", while GitHub's cron, which the watch uses, counts 1 = Monday. `1-5` copied from the watch would have run Sunday to Thursday. The docs check caught this before any code was written. A backend test now fails if the timer's days aren't `MON-FRI`.
- **The token asks for less than the app has:** Actions on SawitSenseMY only. That holds even if the app is later given more permissions or installed more widely.
- **The JWT `iss` is the Client ID,** as GitHub now recommends. Alton copies one value from the app's page.
- **GitHub's key is converted in code, not by Alton.** GitHub gives PKCS#1 and WebCrypto reads only PKCS#8. Asking Alton to run `openssl` would add a step and a second copy of the key. The 20-line wrapper is tested byte for byte against Node's own PKCS#8 export.
- **A pasted key with its line breaks lost still works.** Cloudflare's dashboard may flatten the key when it's pasted into the secret box. The Worker reads it whether it is on one line, separated by spaces, or written with `\n`. Errors never quote the key.
- **REST API version 2026-03-10.** GitHub lists it with 2022-11-28. In it, a dispatch answers 200 with the new run's link, which the log records; a 204 is still accepted. None of the version's other breaking changes touch the three calls the Worker makes.
- **Deploy with `wrangler`, secrets in the dashboard.** Cloudflare says that when a Worker is deployed with Wrangler, its cron triggers should be managed only in the Wrangler configuration file. So the code and the timetable come from `timer/` in the repository, unchanged. The two secrets are typed in Cloudflare's dashboard, so the key is never pasted into a terminal or into a file in the repository. Alton has Node 22 on this machine, so `npx wrangler` needs no install.
- **`try_once.mjs`.** It checks the GitHub App from Alton's computer, using the `.pem` file where GitHub saved it. That separates "is the app right?" from "is Cloudflare right?". It prints only the run's link.

## Checks against the repository's rules
- **The credential scan** looks for private-key headers and GitHub token shapes. No tracked file contains either: test keys are made at run time, and the fake token doesn't look like a real one.
- **SonarCloud's taint findings were fixed, not accepted.** Its first pass on #70 flagged data from GitHub's answers reaching a URL and the log. In practice the only party answering is GitHub over HTTPS, but checking that an ID is a whole number costs one line and removes the question. Accepting the findings would leave the gate's security rating at C for anyone reading it later.
- **SonarCloud:** the code uses no regular expression that can backtrack on long input (the base64 padding is removed with `replaceAll`), no `subprocess`, and no composite asserts in the new Python tests.
- **`AGENTS.md`:** credentials don't go in the repo, so the key is a Cloudflare secret, and `.gitignore` already refuses `*.pem` and now Wrangler's `.dev.vars`. "Agents never push to `main`": the timer pushes nothing; it dispatches a workflow that only reads and dispatches.

## Not in this PR
- **The 16:00 missed-deadline alert (#61, item 3).** It would be one more tick, at 16:05, dispatching a check that can open an issue with the workflow's own token. Alton approved the timer as described, which only starts the watch, so the alert is left for him to decide once the timer is proven.
