# Handoff: the outside timer is set up (D37)

**Agent:** SS (Claude Code) · **Date:** Fri 11 Dec 2026, 23:05–23:50 MYT · **For:** Alton and the next SS session

## Asked
1. "Activate SS, PR #70 is merged. But I cannot get the webhook insert on the webhook active setup so the Github App create is not done yet."
2. "Activate SS, Github App created and downloaded the private key file. You might continue on the setup step 2 and 3?"
3. "Alright, the two secrets are done in Cloudflare now."
4. Alton then pasted the app's Client ID for step 2. It isn't secret, but it isn't recorded here either: it is on the app's page and in Cloudflare.

## Answered
- **The timer needs no webhook.** Untick **Webhook → Active** on the GitHub App form and leave **Webhook URL** empty. GitHub asks for a webhook URL only when Active is ticked, and the timer calls GitHub but GitHub never calls it.
  - The README's link sets `webhook_active=false`. GitHub's docs say an app registered from a link has its webhook off unless the link turns it on.
  - GitHub's steps for the plain form say to deselect Active, so it starts ticked there, for example when the form is opened from GitHub's menus.
  - Which way Alton reached the form isn't known. The fix is the same either way.

## Checked (23:05 MYT)
- **#70 merged** at 23:02 MYT (`50743dd`), and its branch is deleted. #61 is the only open issue, with no new comments since 10 Dec.
- **SonarCloud on `main`,** now including the timer's code: gate OK, 0 issues, 0 hotspots to review, 4,526 lines.
- **Dependabot:** 0 open alerts.
- **OSV:** no known vulnerabilities in the 17 Python packages in `requirements.lock`. SS ran the check locally; the weekly watchdog last passed on 7 Dec.
- **Live site:** version 0.8.0+26. `latest.json` was scraped at 20:26 MYT, with MPOB's FFB price of 10 Dec, MPOC's CPO of 9 Dec and no warnings.
- **Scheduler (K29):** no scheduled run since 09:28 MYT. The scraper's 22:13 MYT slot hadn't started by 23:05, so GitHub has started 1 of the scraper's 8 slots today.

## Done
- **#71:** `timer/README.md`, step 1:
  - says to untick **Webhook → Active** and leave **Webhook URL** empty, and why;
  - says **Callback URL** and **Setup URL** stay empty too, and to leave the other boxes as GitHub has them;
  - says what to type if the form opens empty: the name and the homepage URL.
- **Alton created the GitHub App,** whose slug is `sawitsense-midday-timer`, and downloaded its key.
- **Step 3: SS deployed the Worker** to Alton's existing Cloudflare account.
  - `npx wrangler@4 login` ran, and Alton approved it in his browser.
  - `npx wrangler@4 deploy` ran from `timer/` with Wrangler 4.173.1 and usage metrics off. It printed:
    - "Uploaded sawitsense-midday-timer"
    - "Deployed sawitsense-midday-timer triggers … schedule: 50 3,5 * * MON-FRI"
    - version `ed411928` at 23:20 MYT
  - The deploy gave the Worker no web address.
  - **A snag:**
    - The sign-in's token lacks the `account:read` permission (and `billing:write`). So Cloudflare's account list came back empty, and Wrangler's first deploy stopped with "Failed to automatically retrieve account IDs" before uploading anything.
    - Alton's one account shows in his memberships. SS passed its ID to the deploy as `CLOUDFLARE_ACCOUNT_ID`, in the command only. The ID is in no file in the repository, and `wrangler.toml` is unchanged.
- **Step 4: Alton added both secrets** in Cloudflare's dashboard. The version with them (`dffe567e`, "Add secret: GITHUB_APP_CLIENT_ID GITHUB_APP_PRI…") went live at 23:25 MYT. SS checked the names with `wrangler secret list`, which never shows values.
- **Step 2 passed (23:37 MYT).**
  - `node timer/try_once.mjs <Client ID> <the .pem's path>` printed "Started the midday watch on main" and run 48815607535's link.
  - GitHub shows `sawitsense-midday-timer[bot]` as the run's actor and triggering actor (`workflow_dispatch`, `main`). The run succeeded in 19 s.
  - The watch made one check at 23:37 MYT: live, `main` and MPOB all at 10 Dec, scraper idle. Its outcome: MPOB had published no price for 11 Dec.
  - So the key, the app's installation on SawitSenseMY and *Actions: Read and write* all work, through the same `tick` code the Worker runs.
  - For #61's count this was a test started by a person, not a scheduled start.

## Not done
- **Nothing has yet run from Cloudflare.** The first scheduled run is Mon 14 Dec at 11:50 MYT. It tests what step 2 can't: Cloudflare's timer and the secrets as pasted.
- **The `.pem` file is still in Alton's Downloads.** Step 2 is done, so it can go. Cloudflare holds the key, and a new key can be generated on the app's page.
- **Wrangler is still signed in to Cloudflare on this computer,** with wide permissions. SS asked Alton whether to sign it out and has no answer yet. Nothing in the setup needs it any more.
- The 16:00 missed-deadline alert from #61 is still for later, if Alton wants it once the timer is proven.

## For Alton
1. Delete the `.pem` from Downloads, or move it to a password manager.
2. Say whether SS should sign Wrangler out of Cloudflare on this computer.
3. Merge #71 whenever convenient. It changes only text.

## For the next SS session
1. **Mon 14 Dec, after 11:50 MYT:**
   - Look for a *Midday price watch* run with actor `sawitsense-midday-timer[bot]`, then its outcome.
   - If there is none, ask Alton for the Worker's log in Cloudflare's dashboard (**Workers & Pages** → **sawitsense-midday-timer** → **Logs**) and match it to the failure table in `timer/README.md`.
   - The 13:50 run is the second chance.
2. **Mon 14 Dec:** check whether MPOB marks 11 Dec PH or NT, or adds a price, and whether any watch started on GitHub's own schedule.
3. Keep counting for #61 who started each day's watch: the timer, GitHub's schedule, or a person.
4. **Any later `wrangler` command** needs `CLOUDFLARE_ACCOUNT_ID` set in the command, taken from the memberships list, until Wrangler's sign-in has `account:read`. Never put the ID in `wrangler.toml` or anywhere else in the repository.
