# The outside timer (D37)

A small Cloudflare Worker that starts SawitSense's **midday watch** at **11:50 and 13:50 MYT, Monday to Friday**, and the **16:00 check** (D40) at **16:05 MYT**. Any start from 16:00 MYT runs the check; an earlier one runs the watch (`start_watch.mjs`).

## Why

The midday watch gets MPOB's noon price onto the site by 16:00 (D33, #61). It only needs to be started once in the late morning. But GitHub drops most of this repository's scheduled runs (K29): on Fri 11 Dec 2026, the watch's first weekday, GitHub ran none of the watch's 11 scheduled starts.

A run started by request (a *dispatch*) starts at once. So Cloudflare's timer calls this Worker on schedule, and the Worker makes that request to GitHub. The watch (`.github/workflows/midday_watch.yml`) does all the rest, as before. GitHub's own schedule stays in place as a backup.

## What it is, and what it isn't

- **Not a website.** It has no page and no address (`workers_dev = false`), and any web request gets "Not found". Cloudflare only runs it on its timer. It can sit in a Cloudflare account that already holds websites, and doesn't touch them.
- **It never touches prices, data or the app.** The scraper stays the only writer.
- **It signs in as a GitHub App** that may use only Actions in this repository. Each run asks GitHub for a token for this repository's Actions only, which expires after an hour.
  - With the app's key, someone could start or cancel this repository's workflows.
  - They could not read or change its code or data.
- **Its key is a Cloudflare secret,** never a file in this repository. `.gitignore` already refuses `*.pem` files.
- **Free.** Cloudflare's free plan allows 5 cron triggers per account, and this uses 2 (one for the watch's two times, one for the check). Each run must use under 10 ms of CPU; signing in takes about 1 ms.

## Set it up (Alton, once, about 20–30 minutes)

### 1. Create the GitHub App

1. Signed in to GitHub, open [this link](https://github.com/settings/apps/new?name=SawitSense%20midday%20timer&description=Starts%20the%20SawitSenseMY%20midday%20price%20watch%20on%20weekdays%20%28D37%29.&url=https%3A%2F%2Fgithub.com%2Fcreator35lwb-web%2FSawitSenseMY&public=false&webhook_active=false&actions=write). It fills in the form.
   - If the form opens empty, for example because you reached it from GitHub's menus, fill it in by hand. Set **GitHub App name** to `SawitSense midday timer` and **Homepage URL** to `https://github.com/creator35lwb-web/SawitSenseMY`, then make the checks below.
2. Check the form before creating it:
   - **Webhook:** untick **Active** if it's ticked, and leave **Webhook URL** empty. GitHub asks for a webhook URL only when Active is ticked. The timer needs no webhook, because it calls GitHub and GitHub never calls it.
   - **Callback URL** and **Setup URL** also stay empty.
   - **Repository permissions → Actions** is **Read and write**. Leave every other permission at *No access*; *Metadata: Read-only* is added by GitHub and can't be removed.
   - **Where can this GitHub App be installed?** is **Only on this account**.
   - Leave the other boxes as GitHub has them.
3. Select **Create GitHub App**. If GitHub says the name is taken, add a word to it.
4. On the app's page (*General*), copy the **Client ID**. It starts with `Iv`.
5. At the bottom of that page, select **Generate a private key**. Your browser downloads a `.pem` file.
6. In the left menu, select **Install App**, then **Install** next to your account. Choose **Only select repositories**, then **SawitSenseMY**, then **Install**.

### 2. Check the app from this computer (optional, recommended)

From the repository folder:

```
node timer/try_once.mjs <the Client ID> "<path to the .pem file>"
```

It starts the midday watch once and prints the run's link, never the key. At a weekend the watch makes one check and stops. If something is wrong, the message names the step (see *When it fails* below).

### 3. Put the Worker on Cloudflare

From the repository folder, with `main` up to date:

```
cd timer
npx wrangler login --scopes account:read user:read workers_scripts:write workers_tail:read
npx wrangler deploy
```

- **`wrangler login`** opens Cloudflare in the browser and waits 2 minutes. Use your existing Cloudflare account.
  1. Check that the page names **Wrangler** and shows a green shield, which means Cloudflare made it.
  2. Choose your account.
  3. Leave the permissions as they are and select **Authorize**. With *Read only*, the deploy would fail.
  - `--scopes` keeps it to four permissions: see your account, see your user details, change Workers, and see their logs. Without it, Wrangler asks for about 30.
- **`wrangler deploy`** creates the Worker **sawitsense-midday-timer** with its timer, exactly as `wrangler.toml` says. A later deploy keeps the two secrets of step 4.

### 4. Give it its two secrets

In the same folder:

```
npx wrangler secret put GITHUB_APP_CLIENT_ID
npx wrangler secret put GITHUB_APP_PRIVATE_KEY < "<path to the .pem file>"
```

- The first command asks for its value: paste the Client ID.
- The second takes the key straight from its file. PowerShell has no `<`; use `Get-Content -Raw "<path to the .pem file>" | npx wrangler secret put GITHUB_APP_PRIVATE_KEY`.
- **Don't paste the key into Cloudflare's dashboard.** What was pasted there on 11 Dec 2026 wasn't the whole file, and the timer couldn't sign in (K32).

### 5. Check it the same day

1. Give it one extra start, at least 20 minutes ahead and in UTC, and listen to its log. For 20:45 MYT:

   ```
   npx wrangler deploy --triggers "50 3,5 * * MON-FRI" --triggers "5 8 * * MON-FRI" --triggers "45 12 * * MON-FRI"
   npx wrangler tail sawitsense-midday-timer
   ```

2. Within a minute of that time, the log shows `Started the midday watch on main:` with the run's link, for a start before 16:00 MYT. From 16:00 MYT, as at 20:45, a start runs the 16:00 check instead, and the log shows `Started the 16:00 check on main:`. On GitHub, the **Actions** tab shows the run (**Midday price watch** or **16:00 deadline check**) started by **sawitsense-midday-timer[bot]**. Either one proves the Worker signs in and starts workflows.
3. Remove the extra start, then sign out. The deploy must list only the times in `wrangler.toml`. The Worker keeps running.

   ```
   npx wrangler deploy
   npx wrangler logout
   ```

4. Delete the `.pem` file for good (Shift+Delete), or move it to a password manager. If it's lost, generate a new key on the app's page; nothing else changes.

On any later weekday, look shortly after 11:50 MYT. GitHub shows the watch's run, as above. Only one watch runs at a time, so if another is already running, the timer's run shows as waiting, then runs when the first has finished. It shows *cancelled* if a later start took its place in the queue. Either way, a watch was on duty. In Cloudflare, the Worker's **Settings**, under **Trigger Events**, then **View events**, list its last 100 starts.

Changes to the timer can take up to 15 minutes to reach Cloudflare.

## Add the 16:00 check (D40): Alton, once, about 15 minutes

Do this after the pull request that adds `deadline_check.yml` is merged. Until then Cloudflare keeps running the old version, which starts only the watch; GitHub's own 16:05 schedule starts the check as a backup.

In PowerShell, from the repository folder:

```
git checkout main
git pull
cd timer
$env:WRANGLER_WRITE_LOGS = "false"
npx wrangler login --scopes account:read user:read workers_scripts:write workers_tail:read
```

Sign in as in step 3 above: check for **Wrangler** and the green shield, choose your account, and select **Authorize**.

**1. Deploy it with one extra test start.** Pick a time at least 20 minutes ahead and after 16:00 MYT, and write it in UTC (MYT minus 8 hours). For 21:30 MYT that is `30 13`. The test start uses `*` for the day, so it also works on a weekend:

```
npx wrangler deploy --triggers "50 3,5 * * MON-FRI" --triggers "5 8 * * MON-FRI" --triggers "30 13 * * *"
npx wrangler tail sawitsense-midday-timer
```

- The deploy lists the three schedules. Check that `5 8 * * MON-FRI` is among them.
- The secrets stay as they are. Nothing to paste.

**2. Watch it work.** Within a minute of the test time, the log shows `Started the 16:00 check on main:` with the run's link. On GitHub, the **Actions** tab shows a **16:00 deadline check** run started by **sawitsense-midday-timer[bot]**. It finishes in about a minute. Its summary shows the day it judged:

- an evening test judges the latest weekday;
- it shows a **Note** or **On time**, and files no issue, unless that day's price really missed 16:00.

Stop the log with Ctrl+C.

**3. Remove the extra start, and sign out.** The deploy must list only the two schedules in `wrangler.toml`:

```
npx wrangler deploy
npx wrangler logout
```

**4. On the next weekday,** shortly after 16:05 MYT, the Actions tab should show a **16:00 deadline check** run started by the bot. GitHub's own start of the same check usually comes later. It finds the same answer and files nothing more.

If the log shows an error instead, see *When it fails* below. The App needs no new permission: it already may start this repository's workflows.

## When it fails

A failed run shows in the Worker's logs, with GitHub's answer. The 13:50 run tries again, and GitHub's own schedule remains as a backup.

| The log says | Meaning |
|---|---|
| `secret … isn't set` | Step 4 is missing a secret, or its name is misspelled |
| `isn't a PEM file` or `holds a PUBLIC KEY` | The key secret isn't the whole `.pem` file the app gave. Do step 4 again |
| `401` | The Client ID and the key don't belong to the same app, or the key was deleted |
| `404 to GET …/installation` | The app isn't installed on SawitSenseMY (step 1.6) |
| `403 … dispatches` | The app lacks **Actions: Read and write** |
| `Exceeded CPU` | Over the free plan's 10 ms. Not seen in tests (about 1 ms). |
| `Incorrect type for map entry` | Cloudflare can't start the Worker: `worker.mjs` exports something besides its handler |

## Change it, or turn it off

- **Times:** change `crons` in `wrangler.toml` through a pull request, then run `npx wrangler deploy` again. Cloudflare numbers weekdays from **1 = Sunday**, so keep the names (`MON-FRI`). `backend/tests/test_workflows.py` checks the times against the watch.
- **Code:** Cloudflare's runtime is stricter than Node, where the tests run, and a deploy doesn't show it. None of the first version's 6 starts (14 to 16 Dec 2026) reached GitHub: in that runtime it doesn't start. So before deploying a change to the code, run it there once, from this folder:
  1. Make a file `.dev.vars` (git ignores it) with a made-up `GITHUB_APP_CLIENT_ID` and a throwaway key as `GITHUB_APP_PRIVATE_KEY`. Never use the app's real key here.
  2. Run `npx wrangler dev --local --test-scheduled`.
  3. In a second terminal, run `curl "http://localhost:8787/cdn-cgi/handler/scheduled"`.
  4. It passes when the first terminal shows the timer's line (`Cron …, due …`), then GitHub's `404 … Integration not found`: the Worker started, signed in and was refused because the app is made up.
  5. Delete `.dev.vars`. After the deploy, check it the same day (step 5 above).
- **Stop it at once:** on GitHub, go to **Settings**, then **Applications**, then the app, then **Configure**. **Suspend** or **Uninstall** it there. Or delete the Worker in Cloudflare.
- **A new key:** generate one on the app's page, then do steps 3 to 5 again. When the timer has started a watch with it, delete the old key on the app's page.

## Files

- `worker.mjs`: the Worker's entry file. It exports only the handler Cloudflare calls; anything else there stops the Worker from starting.
- `start_watch.mjs`: what the Worker does, with no packages. `workflowFor` picks the watch or the check from the start's time. It uses only `fetch` and WebCrypto, which Cloudflare and Node share.
- `worker.test.mjs`: the tests for both, run in CI with `node --test timer/worker.test.mjs`.
- `wrangler.toml`: name, timer, no web address. Cloudflare takes the timer from this file only.
- `try_once.mjs`: step 2's check from this computer.
