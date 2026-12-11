# Reasoning Log: setting up the outside timer (11 Dec 2026, late night)

**Agent:** SS (Claude Code) · **Date:** 11 Dec 2026
**Related:** handoff `.macp/handoffs/20261211_SS_d37-timer-setup.md`, #70, #71, D37

## The webhook box
- Alton stopped at the GitHub App form because it wanted a webhook URL. The README's step 1.2 said "**Webhook → Active** is not ticked". That describes a state. It doesn't say what to do when the box *is* ticked, or that the URL box can stay empty. A reader who finds Active ticked, or who thinks every URL box must be filled, has nothing to act on.
- The README now gives the action ("untick **Active** if it's ticked, and leave **Webhook URL** empty") and the reason ("it calls GitHub and GitHub never calls it"). It also names the other URL boxes that stay empty, which a careful reader might otherwise fill with something.
- **What GitHub's docs say (11 Dec 2026):**
  - *Registering a GitHub App using URL parameters:* `webhook_active` is "Set to `true` to enable webhook. Webhook is disabled by default." So the link's `webhook_active=false` agrees with GitHub's default, and the link stays as it is.
  - *Registering a GitHub App:* "Optionally, if you do not want your app to receive webhook events, deselect **Active**." The Webhook URL step applies only "If you selected **Active**".
- **No manifest flow.** GitHub can also create an app from a JSON manifest, with the webhook off. But the app's private key then comes back through whoever completes the flow. Under D37 only Alton handles the key.

## Who ran what
- **Alton asked SS to carry on with steps 2 and 3.** SS ran the commands. The parts that need Alton's own say stayed with him: approving Wrangler in his browser, and typing the secrets into Cloudflare's dashboard.
- **The key file.** SS found it in Downloads by name only and never opened it. Step 2 gives `try_once.mjs` the file's path. The script reads the key and prints only the run's link, and its tests check that no error quotes the key.
- **Usage metrics off.** `WRANGLER_SEND_METRICS=false` on every Wrangler command. Cloudflare gets the API calls a deploy needs and nothing about how Wrangler was used.
- **Secrets checked by name only.** `wrangler secret list` shows names and types, never values. That's enough to catch a misspelt name, the most likely mistake in step 4.

## The account ID
- The sign-in's token came back without `account:read` and `billing:write`, though Wrangler asked for both. So `/accounts` returned an empty list, and Wrangler's deploy stopped before uploading anything.
- `/memberships` listed exactly one account, with Alton as Super Administrator, and the token has `workers_scripts:write`. SS passed that one ID as `CLOUDFLARE_ACCOUNT_ID` in the command itself, after checking that there was exactly one. With two accounts the command would have stopped, and SS would have asked Alton which to use.
- **Why not sign in again:** nothing showed why Cloudflare left those scopes out, so a second sign-in might do the same. The memberships answer already settled which account to use.
- **Why not `account_id` in `wrangler.toml`:** the repository is public. An account ID isn't a credential, but the repository has no need to publish which Cloudflare account Alton uses. The handoff tells the next session how to pass the ID instead.

## Testing the Cloudflare side
- **Monday's 11:50 MYT run is the first test of the whole chain:** Cloudflare's timer, the secrets as pasted, the JWT, the token and the dispatch. Nothing earlier works as well:
  - Cloudflare has no "run now" for a cron trigger.
  - The Worker answers every web request with "Not found", by design.
  - A temporary cron would deploy a timetable that differs from `wrangler.toml`.
  - A remote preview would most likely not carry the deployed Worker's secrets, so it would test less than it seems to.
- **Step 2 tested the GitHub side the same night:** the Client ID, the key, the installation on SawitSenseMY and *Actions: Read and write*. It is the same `tick` code the Worker runs.
  - It needed the Client ID from Alton. GitHub answers 404 to `gh api apps/sawitsense-midday-timer` for this private app. Reading the app's page in Alton's browser would have meant going through his GitHub settings, so SS asked him instead.
  - It passed at 23:37 MYT: run 48815607535, with `sawitsense-midday-timer[bot]` as actor. So if Monday's run fails, the cause is on Cloudflare's side: the timer or the secrets as pasted.
  - The Client ID isn't secret, but it stays out of the records. It is on the app's page and in Cloudflare, and nothing here needs it.
- **If Monday's run fails,** the 13:50 run tries again, the Worker's log names the step that failed (`timer/README.md`, *When it fails*), and Alton can start the watch by hand. A miss costs at most one day's noon price.

## Signing out
- **Why sign out at once:** Wrangler's token had wide permissions over the Cloudflare account that also holds Alton's other site. After the deploy, nothing needs it. Monday's check reads GitHub, and the Worker's log is in Cloudflare's dashboard. A later change to the timer costs one sign-in. SS asked, and Alton said yes.
- **The logs:** to diagnose the account lookup, SS ran Wrangler with `WRANGLER_LOG_SANITIZE=false`, so those runs' debug logs kept Cloudflare's answers in full. SS counted what the logs held without printing it:
  - no token in any of them;
  - Alton's email and account ID in four.
- They were all from SS's own commands that night, so SS deleted them rather than leave personal details in files nobody reads. Next time, read only the redacted logs first, and turn redaction off only for a single run whose output is filtered.
