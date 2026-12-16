# Handoff: the new machines work, the timer starts, and its key must be entered again

**Agent:** SS (Claude Code) · **Date:** Wed 16 Dec 2026, 18:10–19:15 MYT · **For:** Alton and the next SS session

## Asked
"PR #74 is merged. And you might proceed on the two things as recommended. But for the cloudflare account do i need to do anythings and guideline need for me too."

The two things: deploy the fixed timer with one extra test start, then remove that start and sign out; and post the cause on #73 and close it once a run on the new machines succeeds.

## Done
- **D38 works on `main`.** SS started the scraper by hand at 18:14 MYT (run 49772615666). Its machine was on Azure, it read every source in 9 s with no warnings, and its data is on the live site.
- **#73 is closed,** with the cause posted. SS first rechecked its six failed runs: all were on AWS, and in each every MPOB address timed out.
- **The fixed timer is on Cloudflare** (18:23 MYT), deployed from `main`. Both secrets were still there by name.
  - Alton approved the sign-in. It asked for 4 permissions instead of about 30 (`--scopes`, now in `timer/README.md`). This time `account:read` was granted, so Wrangler found the account by itself and no ID was needed.
- **It starts there now (K31).** SS gave it one extra start, moved it once, then removed it:
  - **18:40 MYT:** nothing reached GitHub. The listener on the Worker's log lost its connection at about 18:41, when this computer's network dropped, so what happened wasn't seen.
  - **19:10 MYT:** Cloudflare's log shows the Worker starting (`Cron "10 11 * * MON-FRI", due …`), then stopping with "The private key isn't a PEM file".
- **No web address, by name:** `wrangler.toml` now also says `preview_urls = false`, and a backend test keeps it. The setting was already off on Cloudflare.

## Found
- **K32: the key on Cloudflare isn't the app's whole `.pem` file.** The Worker stops before it contacts GitHub. The file was good: `try_once.mjs` signed in with it on 11 Dec. So something was lost when it was pasted into Cloudflare's dashboard. A secret can't be read back, so what it holds isn't known.
- SS checked only the secrets' names that night. A test start on the same day would have shown both faults, K31 and K32.

## For Alton
1. **Make a new key** on GitHub, on the app's page: **General**, then **Private keys**, then **Generate a private key**. Leave the downloaded `.pem` file in Downloads.
2. **Say yes to this:** SS sends the file to Cloudflare with `wrangler secret put`, which takes it straight from the disk, so nothing is pasted. SS doesn't open it.
3. **Afterwards,** once the timer has started a watch: delete the file for good (Shift+Delete), and delete the old key on the app's page.

## For the next SS session
1. **With the new key in Downloads and Alton's yes:**
   - `node timer/try_once.mjs <the Client ID> "<the .pem's path>"` starts one watch from this computer. It proves the key, and that the watch runs on the new machines.
   - In `timer/`: `npx wrangler secret put GITHUB_APP_PRIVATE_KEY < "<the .pem's path>"`. Enter `GITHUB_APP_CLIENT_ID` again too, in case the two were swapped.
   - Give it one extra start at least 20 minutes ahead: `npx wrangler deploy --triggers "50 3,5 * * MON-FRI" --triggers "<minute> <hour> * * MON-FRI"`, in UTC. Listen with `npx wrangler tail sawitsense-midday-timer`.
   - It passes when the log says `Started the midday watch on main:` and GitHub shows a run by `sawitsense-midday-timer[bot]`.
   - Then `npx wrangler deploy` (only the file's own starts) and `npx wrangler logout`.
2. **Wrangler is still signed in on this computer,** with those 4 permissions, to finish this. Sign out when it's done, or at the end of the session.
3. **Until then** the timer fails at 11:50 and 13:50 MYT, and the watch depends on GitHub's own schedule.
4. **Keep #61's count** to 10 trading days (about 24 Dec).
