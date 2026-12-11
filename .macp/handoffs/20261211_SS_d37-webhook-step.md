# Handoff: #70 merged; the GitHub App form's webhook box

**Agent:** SS (Claude Code) · **Date:** Fri 11 Dec 2026, 23:05–23:30 MYT · **For:** Alton and the next SS session

## Asked
"Activate SS, PR #70 is merged. But I cannot get the webhook insert on the webhook active setup so the Github App create is not done yet."

## Answered
- **The timer needs no webhook.** Untick **Webhook → Active** on the GitHub App form and leave **Webhook URL** empty. GitHub asks for a webhook URL only when Active is ticked. The timer calls GitHub; GitHub never calls the timer.
- The README's link sets `webhook_active=false`. GitHub's docs say an app registered from a link has its webhook off unless the link turns it on (`webhook_active=true`). GitHub's steps for the plain form say to deselect Active, so it starts ticked there, for example when the form is opened from GitHub's menus. Which way Alton reached the form isn't known; the fix is the same.

## Checked (23:05 MYT)
- **#70 merged** at 23:02 MYT (`50743dd`); its branch is deleted. No open PRs. #61 is the only open issue and has no new comments since 10 Dec.
- **SonarCloud on `main`,** now with the timer's code: gate OK, 0 issues, 0 hotspots to review, 4,526 lines.
- **Dependabot:** 0 open alerts. **OSV:** no known vulnerabilities in the 17 Python packages in `requirements.lock`. SS ran the check locally; the weekly watchdog last passed on 7 Dec.
- **Live site:** version 0.8.0+26. `latest.json` was scraped at 20:26 MYT, with MPOB's FFB price of 10 Dec, MPOC's CPO of 9 Dec and no warnings.
- **Scheduler (K29):** no scheduled run since 09:28 MYT. The scraper's 22:13 MYT slot hadn't started by 23:05, so GitHub has started 1 of the scraper's 8 slots today.

## Done
- **#71:** `timer/README.md`, step 1:
  - says to untick **Webhook → Active** and leave **Webhook URL** empty, and why;
  - says **Callback URL** and **Setup URL** stay empty too, and to leave the other boxes as GitHub has them;
  - says what to type if the form opens empty: the name and the homepage URL.
- `PROJECT_STATUS.md`: #70 merged, the setup's state, the open PR.

## Not done
- **The timer isn't running yet.** It waits for Alton's GitHub App, `npx wrangler deploy` and two Cloudflare secrets.
- The 16:00 missed-deadline alert from #61 is still for later, if Alton wants it once the timer is proven.

## For Alton
1. On the GitHub App form: untick **Webhook → Active**, leave the URL boxes empty, check **Actions: Read and write** and **Only on this account**, then **Create GitHub App**. Then carry on from step 1.4 of `timer/README.md`.
2. If GitHub still refuses the form, send SS the exact message GitHub shows under the box.
3. Merge #71 whenever convenient. It changes only text.

## For the next SS session
1. Ask Alton how far the setup got. If he ran `try_once.mjs`, look for a *Midday price watch* run started by `sawitsense-midday-timer[bot]`.
2. On the first weekday after setup, check the 11:50 MYT run: the actor, and the Worker's log line `Started the midday watch on main:`.
3. **Mon 14 Dec:** check whether MPOB marks 11 Dec PH or NT, or adds a price, and whether any watch started on GitHub's own schedule.
4. Keep counting for #61 who started each day's watch (the timer, GitHub's schedule, or a person).
