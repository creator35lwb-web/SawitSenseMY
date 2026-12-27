# SawitSenseMY — Project Status

**This file is the single source of truth for the project's current state.** SS (Claude Code) maintains it and updates it at the end of every working session.

**Last updated:** 27 December 2026, 18:20 MYT · SS (Claude Code) · [#61 reconciled, the 21 Dec deploy explained and fixed (K33, #80), MPOB not yet recovered (#78), Genesis v1.2](.macp/handoffs/20261227_SS_genesis-v1.2-and-k33.md). Before that: 27 December · T (Codex) · [Ten-day review, outage and next steps for SS](.macp/handoffs/20261227_T_delivery.md).

**Latest operations check:** 27 December 2026, 15:30 MYT · T (Codex). [#78](https://github.com/creator35lwb-web/SawitSenseMY/issues/78) remains open. The last 11 scraper attempts retained the six official 24 December FFB prices and November OER. Both feeds returned HTML. SS should verify both feeds and the live result after the reported maintenance window ends on 28 December at 07:00 MYT. **18:05 MYT · SS:** still not recovered. Every address on both MPOB hosts redirects (301) to MPOB's home page, which carries no maintenance notice; SS couldn't confirm the announced end time from anything MPOB serves. No trading-day price has been lost yet: 24 Dec's went live at 12:04, 25 Dec was a public holiday and 26–27 Dec a weekend. The first price at risk is Monday 28 Dec's.

> **Next session starts here:**
> 1. Read [SS's handoff of 27 Dec](.macp/handoffs/20261227_SS_genesis-v1.2-and-k33.md) and [T's delivery handoff](.macp/handoffs/20261227_T_delivery.md), then the latest comments on #78 and #61 (T posted on both at 18:03 MYT, 27 Dec). SS owns recovery (#78) and the deploy fix (K33, #80); T verifies both in production. SS works from [Genesis v1.2](SS_Claude_Code_Genesis_Master_Prompt_v1.2.md).
> 2. Routine checks:
>    - check open issues and PRs. Verify recovery before proposing closure of an incident. Follow the [issue protocol](AGENTS.md#following-an-issue-across-sessions).
>    - `gh api repos/creator35lwb-web/SawitSenseMY/dependabot/alerts?state=open`;
>    - the OSV check on `backend/requirements.lock`: `cd backend && python -m monitor.vulnerabilities`, the same check the weekly watchdog runs (D19). Dependabot only sees the 2 direct Python packages (D17);
>    - SonarCloud on `main`: `https://sonarcloud.io/api/issues/search?componentKeys=creator35lwb-web_SawitSenseMY&resolved=false` needs no login. The SonarCloud MCP (below) does the same; its issue search needs `organization: creator35lwb-web`.
> 3. **#61's ten trading days, 11–24 Dec.** T verified 8/10 live by 16:00 MYT (baseline 7/19). All eight with the official row scraped by 15:50 met the deadline. [Daily evidence and limits](.macp/handoffs/20261227_T_delivery.md).
>    - **Fri 11 Dec, missed:** MPOB published late. The price first showed between Sun 13 Dec, 09:58 MYT, and MPOB's update of Mon 14 Dec, 12:00. GitHub's starts of the day's watch came on Saturday, at 02:38 and 03:20 MYT.
>    - **Mon 14 Dec, missed:** MPOB published at 12:00. No watch ran before 16:00, the timer didn't start (K31), and the day's one scraper run, at 14:22 MYT, had a machine that MPOB refuses (K30). Live at about 07:30 MYT on 15 Dec.
>    - **Tue 15 Dec, live at 12:13 MYT. Wed 16 Dec, live at 12:07 MYT.** Both by a watch on GitHub's own schedule, and both by luck. Each day's first late watch (01:57 and 06:04 MYT) hit the job's 330-minute limit before noon and was cancelled. A second late watch, waiting in line (from 02:57 and 06:54), took over and caught the price. Each day's first dispatch of the scraper also met a machine MPOB refuses (K30), and the second one read it.
>    - **Thu 17 Dec, live at 12:14 MYT. Fri 18 Dec, live at 11:55 MYT.** Both by the timer's 11:50 start (D37). On 17 Dec MPOB's PDF had the price at the 12:10 check; on 18 Dec it was there at 11:50, before its 12:00 stamp. The 13:50 starts found the price live and stopped. GitHub's own starts came after 16:00 (16:48 and 17:36; 16:42 and 17:24).
>    - **21–24 Dec, confirmed live at 13:29, 11:55, 12:14 and 12:04 MYT.** Cloudflare started the watch on all four dates. On 21 Dec the first deployment published an older revision. A subsequent scheduled scrape and deployment recovered the date.
>    - **SS reconciled the count on 27 Dec: 8 of 10, as T found.** The scrape times are the first commit on `main` holding each day's price (15 Dec 12:09 to 24 Dec 12:01); the live times are each watch's own record. The days the watch never started before 16:00: 11 and 14 Dec, the two misses. **Why 21 Dec deployed the older revision (K33):** the deploy was dispatched 3 s after the push and GitHub recorded it against the previous head of `main`; the checkout builds that recorded revision. 2 of 250 dispatched deploys since 15 Oct (also 11 Nov). Fixed in #80.
>    - **If MPOB times out again (K30):** open the run's log, *Set up job*, then *Runner Image Provisioner*. *Cloud* should say `Azure`.
> 4. **D34 in production:** not seen yet. Since it merged on 11 Dec, MPOC's bot check has only met runs that MPOB refused too. The first run that meets it alone should pass with a `::warning::` note and open no alert issue. `history.json` should keep more than 60 MPOB days from about 28 Dec (D35; 60 on 27 Dec).
> 5. **#61:** T posted the ten-day results at 18:03 MYT on 27 Dec, with Alton's approval. SS's reply (count reconciled, K33's cause, #80) is drafted in SS's handoff and waits for Alton's yes to post. Next in the agreed sequence: **B** (GitHub's backup starts of the watch) and **C** (an independent 16:00 check), both for Alton to approve as designs; then **D** (grower value). #60 is closed (11 Dec).
> 6. **SonarCloud MCP:** in Alton's user config (`claude mcp add --scope user --transport http sonarqube https://api.sonarcloud.io/mcp`), signed in by Alton on 11 Dec. It can change an issue's status, which SS does only with Alton's yes for that decision.
> 7. **Decisions waiting for Alton:** **D40**, an independent 16:00 check (step C), and SS's unposted reply on #61 ([handoff](.macp/handoffs/20261227_SS_genesis-v1.2-and-k33.md)). D32 is approved for later. D15, D9 and D6 stay Alton's calls.
> 7a. **D37, the outside timer, works since 16 Dec, 20:45 MYT, and all 12 scheduled starts reached GitHub on 17–18 and 21–24 Dec.** Each weekday, look for two *Midday price watch* runs started by `sawitsense-midday-timer[bot]`, at about 11:50 and 13:50 MYT. One may show *pending*, or *cancelled* if a later start took its place in the queue: only one watch runs at a time. If one is missing, its log says why (`timer/README.md`, *When it fails*). Reading it needs Alton's sign-in, or Alton's look at it in Cloudflare.
>    - **Backup coverage.** GitHub's queued watch caught the price on 15 and 16 Dec. Its regular scraper recovered delivery on 21 Dec. SS should assess the two schedules separately before recommending changes to Alton.
>    - Wrangler needs Alton's `npx wrangler login` each time, with the four permissions in `timer/README.md`. With `account:read` it finds the account by itself, so no ID goes into a command. Set `WRANGLER_WRITE_LOGS=false`, and sign out afterwards. Never put the account's ID anywhere in the repository.
> 8. **Feedback:** read on 11 Dec with Alton's yes: still the 2 responses of October, none since 23 Oct. SS reads the sheet only when Alton says yes.
> 9. MPOB's December OER is due around 10 January. On 1 January, until MPOB publishes January's first price, the runs should keep December's last prices without an alert (K26; it worked on 1 December).
---

## At a glance

| | |
|---|---|
| Live site | https://creator35lwb-web.github.io/SawitSenseMY/ |
| Version | **0.8.0 live** (an offer measured against the reader's own usual, D30; My Sales, a journal kept on the reader's phone with CSV export and import, D29; compare dealers' offers in the calculator, D27; four checks before accepting a price, D31; MPOB's price history by region in the History tab, D26; MPOB's official daily FFB reference price; a target to negotiate towards in the calculator, D23; when MPOB publishes, D24; EN, BM and 中文; feedback form; Share button; "Latest from MPOB" with MPOB's PDF; checked every 2 hours) |
| Data mode | **MPOB's official price (since v0.4.0, 23 Oct; D22).** Each region's price per 1% OER is MPOB's daily FFB reference price at the mill gate, read from [MPOB's public PDF](https://price.mpob.gov.my/pdf/daily/ffb/2026-11-11) ([ADR-002](docs/ADR-002-mpob-official-daily-price.md)). The earlier estimate, CPO × 0.01 × 0.93, was 6–11% too low in Peninsular Malaysia and 1–6% too high in Sabah and Sarawak (K25). |
| Live site freshness | **Weaker since mid-November: GitHub starts fewer of the scraper's runs (K29).** The schedule asks for a check every 2 hours (D13). From 14 Nov to 10 Dec GitHub started 68 of the 320 slots, 2.55 a day (3.75 a day from 24 Oct to 12 Nov), a median 8 h 49 min apart and 28 h 15 min at most. The live site's freshness badge was GREEN 62% of the time, AMBER 31% and RED 7% (24 Oct – 12 Nov, measured the same way: 80%, 17%, 2%). MPOB's price for each trading day reached the site a median 5.3 h after MPOB's noon update (0.2–11.1 h), against 2.7 h before. It was live by 16:00 on 7 of 19 trading days, and 9 Dec's price was never the dashboard's (#61). The first run after noon found the new price every time; the wait is for GitHub to start a run. The midday watch (D33, #62) is live from 11 Dec, the first weekday after it merged. On that day GitHub ran none of its 11 scheduled starts; an outside timer to start it is D37. **11–16 Dec:** GitHub started 8 of the scraper's 64 slots, and MPOB refused 7 of the 15 runs, because their machines were on Amazon's cloud (K30; D38, #74). **17–20 Dec:** with the timer, MPOB's price was live by 12:14 on both trading days; GitHub started 15 of the scraper's slots between Wednesday night and Sunday afternoon, about 4 a day, all on Azure and all successful. **11–24 Dec:** MPOB's price was verified live by 16:00 on 8 of 10 trading days, including all 6 under the repaired timer. The freshness watchdog runs on the same scheduler, so it missed a 28-hour gap on 2–3 Dec. |
| Data pipeline | The scraper runs every 2 hours, every day (since #21, D13) and dispatches a deploy after each data commit. On weekdays a midday watch dispatches it as soon as MPOB publishes (D33, #62, from 11 Dec). An outside timer on Cloudflare starts the watch at 11:50 and 13:50 MYT, because GitHub drops most scheduled runs (D37, #70; set up on 11 Dec, working since 16 Dec after two fixes, K31 and K32). The scraper and the watch run on GitHub's ARM machines, because MPOB refuses Amazon's cloud (D38, #74). Supply chain: 17 hash-locked packages, wheels only, checked weekly for known vulnerabilities (D19). |
| Active team | SS (Claude Code) leads maintenance. T (Codex) provides independent CTO review. Both report to Alton, who merges every PR. |

### Verified in production on 30 Sep 2026
- The live `latest.json` matches `main`: the snapshot scraped at 15:09 MYT.
- A manual scraper run went green end to end. It covered the hash-locked install, the fixed OER mapping, the data-quality check (no warnings), and the **first bot-dispatched deploy**.
- Sarawak is live at **19.58% / RM 849.38 per tonne**, down from 21.06% / RM 913.58.
- The freshness watchdog passed with "Live site is current".
- MPOC's latest settlement is dated 28 Sep. MPOC publishes a day or two late; this is not a scraper fault.
- **v0.3.1 is live, checked after #9 merged.** The footer reads v0.3.1, the freshness badge shows in EN and BM, the honest unavailable state is present, and no demo data or old disclaimer remains in the app bundle.
- **v0.3.2 is live, checked after #10 merged.**
  - A manual scrape put the new fields in the live data.
  - Redoing the published sum from the live figures gives exactly the published price: RM 4664.00 × 0.01 × 0.93 = RM 43.38.
  - The footer reads v0.3.2, and the method sheet's text is present in EN and BM.
  - All four links the app shows return HTTP 200: MPOC, MPOB OER, ADR-001, and open data.
- **v0.3.3 is live, checked after #11 merged.** A manual run of the new code passed every step, and so did its deploy. The live data matches `main` with no warnings, the OER is fresh (not carried forward), and the footer reads v0.3.3.
- **v0.3.4 is live, checked after #12 merged.**
  - Scraper run `#36695407003` and its deploy `#36695456998` both succeeded.
  - `history.json` is live with 60 entries (26 Jun → 28 Sep), the app bundle reads it, and the footer reads v0.3.4.
  - The merge-triggered deploy `#36695284529` shows *cancelled*. This is expected: a newer deploy that included the same code superseded it, and a cancellation doesn't raise an alert.
- **v0.3.5 is live, checked after #14 merged.**
  - Deploy `#36716196010` succeeded.
  - The new icons and share image return HTTP 200, the manifest lists the three intended icons, and the old 2.7 MB `logo.png` returns 404 as intended.
  - The footer reads v0.3.5.
  - Phone-emulated screenshots of the live site at 412 and 360 px show the launch screen, the logo badge, and chart labels that no longer collide.

- **v0.3.6 is live, checked after #15 merged.**
  - Deploy `#36721381958` succeeded, and the live bundle is v0.3.6.
  - On the live site at 412 and 360 px, SS ran the whole Chinese flow: dashboard, method sheet, a calculator verdict (北马 → RM 43.38; RM 700 paid → 黄灯), and History.
  - #15 was merged as drafted; no wording changes were suggested on the PR.
- **v0.3.7 is live, checked after #16 merged.**
  - Deploy `#36724782679` succeeded, and the live bundle is v0.3.7.
  - Phones emulated on the live site, each with empty storage:
    - Chinese opens in 中文, and after the reader picks English and reloads it stays English (`en` stored);
    - Malay opens in BM;
    - English and French open in English.
  - All nine top-bar titles show in full at 360 px in EN, BM and 中文.
- **v0.3.8 is live, checked after #17 merged.**
  - Deploy after the merge succeeded, and the live bundle is v0.3.8.
  - It contains "within 5% of benchmark", and the old "within 5% of MPOB benchmark" is gone.
  - On the live calculator, North (RM 43.38 × 18% = RM 780.84) with RM 780 paid gives the green verdict in all three languages, and none of them names MPOB:
    - FAIR — within 5% of benchmark;
    - ADIL — dalam 5% penanda aras;
    - 公平 — 与基准相差 5% 以内.
- **v0.3.9 is live, checked after #19 merged.**
  - Deploy `#36823054923` **succeeded under the narrower permissions**, which proves K14 in a real deploy.
  - SonarCloud on `main` now shows **0 bugs and 0 vulnerabilities, rated A** for reliability and security (it was C). The quality gate passes.
  - The page's `lang` was `en` before the app started but `en-US` afterwards, on every phone. Choosing from the menu set it correctly. The startup gap is fixed in #20 (K19).
- **The outside timer's first two weekdays** (checked Sun 20 Dec, 15:50–16:30 MYT; #75 merged on 16 Dec, 22:40):
  - **Thu 17 Dec:** the timer started the watch at 11:50 (run 49970864339). MPOB's PDF had the day's price at the 12:10 check; the watch dispatched the scraper, and the price was live at 12:14. The 13:50 start (49986898302) found it live and stopped.
  - **Fri 18 Dec:** the 11:50 start (50220151857) found MPOB's price at once, before its 12:00 stamp, and it was live at 11:55. The 13:50 start (50235260438) found it live.
  - GitHub's own starts of the watch came after 16:00 both days, and each made one check.
  - **Every run since 16 Dec succeeded:** 15 scheduled scraper runs and 2 dispatched by the watch, all on Azure, each followed by a successful deploy; the freshness and feedback form watchdogs passed every run. No issue opened.
  - **Live now:** v0.8.0+26, MPOB's price of Fri 18 Dec, CPO of 17 Dec, November's OER, scraped at 08:53 MYT, no warnings; the live data equals `main`.
  - **Looking again at 15 and 16 Dec:** each day's first late watch hit its 330-minute limit before noon, and the price was caught by a second one that had waited in line. Without it, both days would have been missed.
  - SonarCloud on `main`: gate passed, 0 open issues, 0 hotspots. 0 Dependabot alerts, and no known vulnerabilities in the 17 locked packages. The key file is gone from Alton's Downloads and Recycle Bin.
- **The outside timer works; #74 merged; #73 closed** (16 Dec, 18:10–20:50 MYT):
  - **The new machines work (D38):** the first scraper run on `main` (49772615666, started by SS at 18:14 MYT) was on Azure, read every source in 9 s with no warnings, and its data is on the live site.
  - **#73 is closed** with its cause, with Alton's yes. All six of its failed runs were on Amazon's cloud, with every MPOB address timing out.
  - **The timer works from end to end (D37).** The fixed version went onto Cloudflare at 18:23 MYT. At a test start at 19:10 its log showed it starting (K31 fixed), then stopping with "The private key isn't a PEM file" (K32). With a new key from Alton, sent from its file, the start at 20:45 MYT began a watch on GitHub (run 49799708173, by `sawitsense-midday-timer[bot]`). The test starts are removed, and Wrangler is signed out.
  - **The midday watch works on the new machines too:** both of the evening's runs were on Azure, read MPOB, found the day's price live and stopped.
  - **SonarCloud on `main`:** gate passed, 0 open issues, 0 hotspots. 0 Dependabot alerts, and no known vulnerabilities in the 17 locked packages.
- **Check of 16 Dec** (Wed, 15:30–16:30 MYT; Alton asked for the latest performance):
  - **Live site:** v0.8.0+26, MPOB's price of 16 Dec (updated 12:00), CPO of 15 Dec, November's OER, scraped at 12:03 MYT, no warnings.
  - **MPOB's price by 16:00:** 2 of 4 trading days since the midday watch began. The list is at the top of this file.
  - **Nearly all of the scraper's failures come from Amazon's machines (K30).** GitHub's log names each machine's cloud, under *Set up job*. Since 14 Nov, 17 of the 40 runs on Amazon's cloud lost a source (MPOB's refusal, MPOC's bot check, or both), against 2 of the 42 on Microsoft's.
  - **Which machines avoid it:** on a test branch, since deleted, SS started each type at once. MPOB refused 9 of 10 `ubuntu-24.04` machines. The accepted one was on Microsoft's cloud; SS read the log of one refused machine, and it was on Amazon's. MPOB accepted all 20 of the other types (4 each of `ubuntu-24.04-arm`, `ubuntu-22.04`, `ubuntu-slim`, `windows-2025` and `macos-15`). 21 more ARM machines were all on Microsoft's cloud.
  - **The change works:** on one of those ARM machines the real scraper read MPOC, MPOB's OER and MPOB's price in 10 s with no warnings, and the watch found the day's price live. Neither wrote or started anything.
  - **The outside timer has never worked (K31).** In Cloudflare's own runtime, run on this computer, the deployed version stops with "Incorrect type for map entry 'OWNER'". The fixed one starts there, and a timer event reaches GitHub.
  - Also checked: SonarCloud on `main` (gate passed, 0 open issues, 0 hotspots), 0 Dependabot alerts, no known vulnerabilities in the 17 locked packages. Since 11 Dec the watchdogs have passed every run, and every deploy succeeded except one, cancelled because a newer one replaced it.
- **The outside timer is set up** (11 Dec, 23:15–23:30 MYT, D37):
  - Alton created the GitHub App, `sawitsense-midday-timer`, and downloaded its key.
  - SS ran `npx wrangler@4 login`, which Alton approved in his browser, then `npx wrangler@4 deploy` from `timer/`. Wrangler 4.173.1 answered "Uploaded sawitsense-midday-timer" and "Deployed … triggers … schedule: 50 3,5 * * MON-FRI". The Worker has no web address.
  - Wrangler's sign-in came back without `account:read`, so it couldn't find the account by itself. Alton's one account shows in his memberships, and SS passed its ID in the command only; it is in no file here.
  - Alton added both secrets in Cloudflare's dashboard; they went live at 23:25 MYT. SS checked the names with `wrangler secret list`, which never shows values.
  - **Step 2 passed (23:37 MYT).**
    - Once Alton gave the Client ID, `try_once.mjs` started run 48815607535. GitHub shows `sawitsense-midday-timer[bot]` as its actor.
    - The run succeeded in 19 s with one check: live, `main` and MPOB were all at 10 Dec, so it dispatched nothing. MPOB still had no price for 11 Dec.
    - This proves the app's key, its installation on SawitSenseMY and *Actions: Read and write*, through the same code the Worker runs.
  - **The first run from Cloudflare is Mon 14 Dec, 11:50 MYT.** It tests what step 2 can't: Cloudflare's timer and the secrets as pasted.
  - **Tidied up (23:50–23:55 MYT):**
    - Alton deleted the key file and merged #71.
    - With his yes, SS signed Wrangler out. `whoami` then answered "not authenticated", and the token file is gone.
    - SS also deleted the night's Wrangler logs, all from its own commands. Four held Alton's email and account ID, because the diagnosis had turned redaction off. None held a token.
- **#70 merged** (11 Dec, 23:02 MYT; checked at 23:05):
  - SonarCloud on `main`, now with the timer's code: gate OK, 0 issues, 0 hotspots, 4,526 lines. Dependabot: 0 alerts. OSV: no known vulnerabilities in the 17 locked packages. No open PRs. #61 is the only open issue and has no new comments.
  - **Alton started the timer's setup and stopped at the GitHub App form,** which asked for a webhook URL. None is needed: GitHub asks for one only when **Webhook → Active** is ticked, and the timer calls GitHub but GitHub never calls it. So the answer is to untick Active.
  - GitHub's docs say an app registered from a link like the README's has its webhook off unless the link turns it on. GitHub's steps for the plain form say to deselect Active, so it starts ticked there. Which way Alton reached the form isn't known.
  - #71 turns the README's check into an instruction, and says what to fill in if the form opens empty.
  - Scheduler (K29): no scheduled run since 09:28 MYT. The scraper's 22:13 MYT slot hadn't started by 23:05, so GitHub has started 1 of the scraper's 8 slots today.
- **#69 merged; #68 closed; D37 approved** (11 Dec, 21:20 MYT). With Alton's yes, SS posted the cause on #68 and closed it. Alton chose D37 (1), and asked whether it means a live pricing dashboard, like the static site he already runs on Cloudflare. It doesn't: the Worker has no page and no address, and only starts the midday watch. It can sit in the same Cloudflare account. SS built it in #70.
- **#68 and the midday watch's first weekday** (Fri 11 Dec, checked 20:20–20:30 MYT):
  - **GitHub ran 1 of the repository's 22 scheduled starts** that were due by 20:30 MYT. It ran none of the midday watch's 11, none of the freshness watchdog's 3, and not the feedback watchdog. The one scraper run came 75 minutes after its slot. The watchdogs that did run this week started 3 to 14 hours late (K29). GitHub's status page shows no incident for 11 Dec.
  - **#68: that run failed (48690408021, 09:28 MYT).** Every MPOB site timed out on connecting (10 s): the price PDF, the OER API and the old BEPI pages. MPOC showed its bot check. With no new price at all, the run kept 10 Dec's prices (K7) and opened #68. From this machine MPOB answered at 20:20 MYT.
  - **SS started the midday watch by hand** (48782189562, 20:25 MYT, 19 s). It was the watch's first run, and it worked end to end. It read the live site, `main`, the scraper's state and MPOB's PDF, and found MPOB's newest price was still 10 Dec. As a late start it made one check, recorded "MPOB had published no price for today", and dispatched nothing.
  - **MPOB published no price for 11 Dec**, at least by 20:25 MYT. Its PDF was last updated on 10 Dec, 12:00. 11 Dec is the Sultan of Selangor's birthday, a Selangor holiday, and MPOB is in Selangor. Weekends show as NT (Saturday) and PH (Sunday) in MPOB's table; whether 11 Dec gets a mark shows on its next update.
  - **SS then ran the scraper by hand** (48782400755, 20:26 MYT, 28 s). It read MPOC (CPO, 9 Dec), MPOB's November OER and MPOB's 10 Dec prices, with no warnings. Its deploy succeeded; the live `latest.json` is the 20:26 MYT snapshot.
  - Also checked: SonarCloud on `main` through the MCP (gate passed, 0 open issues, 0 hotspots); 0 Dependabot alerts; `version.json` still 0.8.0+26.
- **#64 and #65 merged** (11 Dec, 00:24 MYT), checked on GitHub:
  - SS ran the scraper by hand on the merged code (48594188819, 27 s): MPOC's CPO price for 9 Dec, MPOB's November OER, MPOB's 10 Dec prices, no warnings. Its deploy succeeded, and the live `latest.json` is the 00:33 MYT snapshot. `history.json` holds 60 CPO days and 50 MPOB days, as before (D35 shows from about 28 Dec). MPOC answered, so D34's path wasn't needed.
  - **SonarCloud on `main`: 1 open issue** (S1192 in `mpob_bepi.py`, D36), down from 12. The gate passed; 0 bugs, 0 vulnerabilities, 0 hotspots.
  - Backend 272 tests on `main`, all passing.
- **#60 closed and #61 answered** (11 Dec, with Alton's yes). #60's closing comment lists its 12 failures and their causes. On #61 SS confirmed T's figures, described the midday watch and what isn't built yet (the outside timer and its 16:00 alert), recorded D28, D34 and D35, and set out the 10-day measurement Alton asked for.
- **Feedback, read on 11 Dec** with Alton's yes: the response sheet holds the same 2 responses, of 16 Oct and 23 Oct (D18 and D23). None has arrived for v0.4.0 to v0.8.0.
- **The SonarCloud MCP signed in (11 Dec, later).** Read through it: the gate passes, 0 bugs, 0 vulnerabilities, 0 hotspots to review. **D36 done:** with Alton's yes, SS marked S1192 in `mpob_bepi.py` *Accepted*, so `main` shows **0 open issues**. The gate also lists "coverage on new code at least 80%". It passes for now only because SonarCloud's automatic analysis receives no coverage; sending coverage from CI would make that condition count.
- **The SonarCloud MCP wasn't listed for Alton.** It was in local scope, which shows only in this project's folder, and a session that was already running doesn't load a server added later. SS moved it to user scope; it now shows from any folder.
- **#62 and #63 merged** (10 Dec, 23:31 MYT; checked 11 Dec, 00:45 MYT):
  - The merge's deploy succeeded. `version.json` still reads 0.8.0+26: neither PR changed the app's code.
  - GitHub lists the **Midday price watch** workflow as active. It has no runs yet: its first scheduled start is Fri 11 Dec, 10:40 MYT.
- **SonarCloud, 11 Dec** (Alton saw "12 issues"). SS read them through SonarCloud's public API.
  - All 12 are code smells. There are 0 bugs, 0 vulnerabilities and 0 hotspots, the quality gate passed, and every rating is A.
  - 6 came with the midday watch (#62): `watch()`'s cognitive complexity (26), a nested conditional, `logger.error` in an `except`, and three composite asserts in tests. 6 are older: `parse_ffb_pdf()`'s complexity (16), a regex with backtracking in the feedback watchdog, `logger.error` in two legacy `except` blocks, a composite assert, and `"MPOB BEPI"` written three times in `mpob_bepi.py`.
  - **#64 fixes 11 without changing what the code does.** The 12th is in `mpob_bepi.py`, which `AGENTS.md` says not to refactor (D36). The PR's SonarCloud check: gate passed, 0 new issues, 0 hotspots.
  - Found while fixing them: the legacy Telegram and Commodities-API code logged the request error's text. That text includes the URL, and the URL holds the bot token or the access key. Neither is in use (no repository secrets are set; Telegram is off, D5), and GitHub masks secrets in logs. #64 logs only the error's kind, and two tests guard it.
- **D34 and D35 approved** (Alton, 11 Dec) **and built in #65.** SS measured how long MPOC went unread in the 8 bot-check runs of 14 Nov – 10 Dec: 18 hours at most, from the data commits' `cpo.scraped_at`. So a kept CPO price raises no alert until MPOC has gone unread for more than 3 days.
- **Health check, 10 Dec 2026** (14 Nov – 10 Dec):
  - **v0.8.0 is live** (`version.json` 0.8.0+26). On the live calculator at 360 px in EN, BM and 中文, with four sales in My Sales: "From My Sales: your last 4 sales paid for 17.5% OER on average" and "This offer is RM 4 a tonne below your usual". The page made GET requests only, to the site and to Google's font and engine servers.
  - **Alton uses My Sales on his phone** and exports his records to check the figures on his own machine (10 Dec).
  - **Every MPOB price the site holds is right.** All 300 prices in the live `history.json` (6 regions × 50 trading days, 1 Oct – 10 Dec) equal MPOB's own October, November and December PDFs to the cent. No trading day is missing, and the dashboard equals MPOB's 10 Dec row. These are the prices My Sales sets each sale against.
  - **MPOB's November OER** reached the site on 10 Dec (`oer.month` 11, `in_app_since` 2026-12-10).
  - **1 December (K26):** the 05:19 MYT run kept November's last prices without an alert; December's first price reached the site at 18:50.
  - **12 of the 68 scraper runs failed, all explained (#60).** 8 met MPOC's bot check: MPOB's prices were still read and published (K28), and each repeat commented on #60 (D25), 11 comments in all. 4 couldn't reach any of MPOB's three servers, at 01:46, 07:33 and 04:06 MYT on 23–24 Nov and at 01:51 on 10 Dec: MPOB's last prices stayed up with their date (K7), and MPOC's CPO price was still published. All 68 deploys succeeded.
  - **Security:** 0 Dependabot alerts; the OSV check finds nothing in the 17 pinned packages; the weekly watchdog passed 4 of 4. SonarCloud: quality gate passed, with 0 bugs, 0 vulnerabilities and 0 hotspots.
  - **Usage:** 7 repository views from 3 visitors in 14 days; 2 stars. The feedback sheet wasn't read: SS asks Alton first.
  - **#61, written by T at Alton's request,** says MPOB's noon price was live by 16:00 on 7 of 19 trading days. SS measured it independently from the run records and the data commits, and every figure in it matches. D33 and #62 are the response.
- **v0.8.0's "your usual", seen in the preview build before merging** (13 Nov). With four sales in the North in My Sales and MPOB's North price at RM 44.10, an offer of RM 790 less RM 25 transport showed, in EN, BM and 中文 at 360 px:
  - "From My Sales: your last 4 sales paid for 16.5% OER on average."
  - "This offer is RM 35 a tonne above your usual, at this price per 1% OER."
  - The page made GET requests only.
- **v0.7.0 is live, checked after #57 and #58 merged** (13 Nov, 20:20 MYT):
  - The merge's deploy (43423068997) succeeded, and `version.json` reads 0.7.0+25.
  - **My Sales on the live site at 360 px,** driven as a reader would: a sale was added, was still there after a page reload, was exported as `sawitsense-sales-2026-11-13.csv`, and a file with two new sales was imported ("Sales added: 2. Left out: 2"). The journal in BM and 中文 was seen too.
  - **Nothing sent:** the page made 30 requests, all GET, all to the site itself. The browser's storage held `sawitsense.language` and `sawitsense.journal` only.
  - **soupsieve 4.1 in production:** a manual scraper run on the merged code (43423630742) installed it from the lock and finished clean, with MPOB's 13 Nov prices and no warnings. The OSV check on `main` finds nothing.
  - No open issues or PRs, 0 Dependabot alerts.
- **Feedback, checked at Alton's request** (13 Nov). The response sheet holds two responses, of 16 Oct and 23 Oct, which became D18 and D23. None has arrived since, so none yet for v0.4.2 to v0.7.0.
- **v0.7.0's journal, used in the preview build before merging** (13 Nov). SS served the PR's `web-preview` build at 360 px and drove it as a reader would.
  - **Adding a sale:** a test sale in the North with made-up figures, transport taken off and an OER on the receipt, dealer A. The card showed the weight times the price kept, the OER the price paid for at MPOB's price that day (44.10 on 13 Nov), and the gap to the mill-gate value at the receipt's OER.
  - **Kept on the phone:** the browser's storage held two keys, `sawitsense.language` and `sawitsense.journal`, the second as the JSON text the README describes. After a page reload the sale was still there.
  - **Nothing sent:** over the whole session the page made GET requests only: the app's own files, and `latest.json` and `history.json`.
  - **Export:** the browser saved `sawitsense-sales-2026-11-13.csv` with a header row and one row per sale, oldest first.
  - **Import:** a file with two new sales, one already in the journal and one line that wasn't a sale gave "Sales added: 2. Left out: 2". A Saturday sale written `24/10/2026` was read and set against Friday's price (47.87 on 23 Oct); a 13 Oct sale against 46.63.
  - **In BM and 中文:** the screen, a sale older than the app's history ("cannot be compared"), and the form.
  - **Found and fixed:** with four tabs, the Malay "Papan Pemuka" wrapped onto two lines, so the tab reads "Utama"; a Chinese line broke before MPOB's price and was shortened. Both were seen again in the rebuilt preview.
- **A new advisory, handled the day it was published** (13 Nov, #57). The session's OSV check found GHSA-mmhr-3c5m-f64f in soupsieve 2.10 (rated high): matching a CSS selector against a deeply nested page can take polynomial time.
  - **The scraper was not exposed.** It reads MPOC's and MPOB's pages with `find()` and `find_all()` only, and never uses a CSS selector, the only way into Soup Sieve.
  - The lock file moves to soupsieve 4.1. Hashes are PyPI's, and both files were downloaded and checked. The backend's 227 tests pass with it, and CI installed it from the lock with `--require-hashes`.
  - Dependabot can't see the package (D17). Monday's watchdog (D19) would have found it too.
- **#56 is merged, checked on `main`** (13 Nov, 19:20 MYT): the site still reads v0.6.0, the 14:32 MYT run was clean with MPOB's 13 Nov prices, and no issue or PR was open.
- **v0.6.0 is live, checked after #54 and #55 merged** (13 Nov, 08:40 MYT):
  - The merge's deploy (43337926900) succeeded, and `version.json` reads 0.6.0+24.
  - **The calculator on the live site at 360 px,** in EN, BM and 中文. North chosen (MPOB's RM 43.70 for 12 Nov), RM 790 quoted, RM 25 transport taken off:
    - "RM 790 less RM 25 transport = RM 765 a tonne", GREEN, gap RM -21.60 (-2.8%);
    - "This price pays for 17.5% OER", with "RM 765 ÷ 43.70" and "North mills averaged 19.70% OER (MPOB, Oct 2026)";
    - the same in BM ("Harga ini bersamaan 17.5% OER") and 中文 ("这个价格相当于 17.5% 出油率"). No label is cut off.
  - **The guide** opens from "Before you accept a price: 4 checks" and shows its four checks and its limits in each language.
  - The live data: `formula_status` OFFICIAL, no warnings, MPOB's prices for 12 Nov; `history.json` still holds 30 days of MPOB's prices (1 Oct to 12 Nov). 13 Nov's price is due after MPOB's noon update.
  - No open issues or PRs, 0 Dependabot alerts, 0 OSV findings.
  - Alton merged #55 as drafted; no wording changes were suggested on the PR.
- **v0.6.0's calculator, seen before merging** (13 Nov). SS served the PR's `web-preview` build and used the calculator at 360 px in EN, BM and 中文, with the live prices.
  - **The sum, on MPOB's North price for 12 Nov (RM 43.70):** RM 790 quoted with RM 25 transport taken off gives "RM 790 less RM 25 transport = RM 765 a tonne", a gap of RM -21.60 (-2.8%) at 18% OER, and "This price pays for 17.5% OER" with "RM 765 ÷ 43.70" beneath it and the North's average (19.70%, October) beside it.
  - **The guide** opens from the link under the transport field and shows its four checks and its limits in each language.
  - **Found and fixed:** the transport field's label was cut off in EN and BM ("Transport taken off (RM/tonne)…"), so "optional" moved to the line beneath it. The region's average broke before its last word in all three languages, and two lines in BM and 中文 broke badly; they were reworded and seen again in the rebuilt preview.
- **v0.5.0 is live, checked after #53 merged** (13 Nov, 01:30 MYT):
  - The merge's deploy succeeded, and `version.json` reads 0.5.0+23.
  - SS ran the scraper by hand on the merged code (43267433644, 33 s): MPOC, the OER and MPOB's 12 Nov prices, no warnings. Its deploy succeeded.
  - **The live `history.json` has 30 days of MPOB's prices,** from 1 Oct to 12 Nov, with 26 Oct. October's PDF was read in that one run.
  - **The History tab on the live site at 360 px,** in EN, BM and 中文: it opens on MPOB's price for the North, ending on 12 Nov at RM 43.70; the Sarawak chip shows Sarawak's (RM 39.53); "CPO price" shows the CPO history to 11 Nov. The page asked for `history.json` once.
  - 0 Dependabot alerts, 0 OSV findings, no open issues.
- **v0.5.0's History tab, seen before merging** (12 Nov). SS served the PR's `web-preview` build and opened the History tab at 360 px in EN, BM and 中文, with MPOB's days from a dry run of the new scraper code.
  - The tab opens on MPOB's price for the North: six region chips, the chart from 14 Oct to 11 Nov on whole-ringgit gridlines, and 20 trading days in the table, each with its change. 26 Oct, which MPOB added a day late, is there.
  - **Found and fixed:** at 360 px the "MPOB price / CPO price" switch wrapped its labels and cut them off; it now spans the width, one line each. In BM the "Perubahan" heading touched its neighbour; the columns were rebalanced. Both were seen again, fixed, in the rebuilt preview.
  - The dry run, against MPOB and writing to a temp folder: the first run stored 29 days (1 Oct to 11 Nov) and asked for October once; the second asked for November only. `history.json` is about 7 KB.
- **Why dealers' prices differ from MPOB's** (12 Nov; Alton asked, and whether the app helps a smallholder at all).
  - **The data is right.** The site's prices equal MPOB's PDF to the cent on every day checked. The difference is real.
  - **They are prices for two different things.** MPOB's is what a mill pays for fruit at its gate, per 1% of the oil the mill gets from it. A dealer's is for fruit taken at the farm or the ramp, paid at once, before anyone knows its oil. Between the two sit the dealer's transport, handling, risk and profit.
  - **The OER on the receipt isn't measured.** Each dealer writes one fixed figure. If the mill would grade the fruit lower than that figure, the real gap is smaller than the RM 77 it looks; if higher, larger. The records can't say which.
  - **Dealers' prices move in RM 10 steps, a day behind.** So the gap widens when MPOB's price rises and narrows when it falls.
  - **What the app can and can't do with this.** It can't say what a dealer should pay: no margin is published (D23), and one grower's month isn't one. Its verdict called 20 of 21 ordinary sales AMBER, which tells the reader nothing to act on. What the records show it can help with: choosing between dealers on the day (net prices were RM 7 to RM 40 a tonne apart), seeing each dealer's OER figure for what it is, and seeing when the gap has grown. D27 and D29 to D32 are how.
- **Alton's October sales against MPOB's price** (12 Nov; Alton's answers added 13 Nov). Alton shared his own sales records for October 2026: 23 sales to five dealers in the North region. The records are private and stay out of this repo; these are the figures without names or amounts.
  - **Alton's answers (13 Nov):**
    1. the dates are day/month, all in October;
    2. "included" means the price is what was paid, with the dealer's margin and transport already inside it;
    3. one dealer quoted its price before transport, and about RM 23 a tonne came off the payment. The other four quoted transport included;
    4. the OER on a receipt is the figure the dealer offers, not a grade of the load.
  - **A misreading, corrected the same day.** Alton's first wording of answer 3 could be read two ways, and SS read it as "the fee is already inside the price". For a few hours the figures here left the fee in (a median gap of RM 70). SS asked Alton to confirm with the amount he received for one load; it was the lower one. The figures below take the fee off, as they did on 12 Nov.
  - **Method:** each sale was set against MPOB's North price for its day (the last trading day's, for the two Saturday sales), times the OER on the receipt. Where a dealer took transport off, it was taken off the price first. 21 sales had an OER on the receipt.
  - **The dealers paid a median RM 77 a tonne (9.2%) below MPOB's mill-gate price** at the receipt's OER. The mean was RM 73 (8.7%), and the range RM 19 to RM 93 (2.4% to 10.7%).
  - **The app's verdict:** 1 sale GREEN, 20 AMBER, none RED. The target to negotiate towards (D23) was reached once in 21 sales; on average the price was RM 32 a tonne short of it.
  - **The OER on a receipt is the dealer's offer, one fixed figure per dealer.** Every receipt from one dealer says 18%, another's always 17.25%, another's 18.25%, and one states none. So the receipt's OER can't be compared across dealers.
  - **A fairer comparison is the price divided by MPOB's price per 1% OER:** the OER the price really pays for. It was 15.7% to 16.8% across all 23 sales, and 15.8% to 16.4% on average by dealer. MPOB's average OER for mills in the North was 19.70% in October.
  - **The price quoted isn't always the price paid.** One dealer quoted RM 30 a tonne above another on the same day, but RM 23 a tonne came off for transport, so the real difference was RM 7. On the four days with two dealers, the net prices were equal once, and RM 7, RM 20 and RM 40 a tonne apart on the others.
  - **A lower OER figure flatters the offer.** The dealer that offered the lowest OER figure looked closest to the mill gate (6% below), because a lower figure makes the mill-gate value smaller. Its price paid for no more OER (16.2%) than the other three that state one (16.2% to 16.4%).
  - **Dealers' prices move in RM 10 steps and follow MPOB slowly.** MPOB's North price averaged 46.49 over 1–10 Oct and 47.28 over 13–30 Oct; the prices quoted averaged RM 770 and RM 771. So the gap grew from RM 63 to RM 80 a tonne. For the main dealer, the price followed the previous trading day's MPOB price (correlation 0.59, 13 sales) more than the same day's (0.22). MPOB publishes at about noon, so a morning price can't follow the same day's.
  - **Limits:** one grower, one district, one month. This is not a dealer margin for the region, and SawitSense shouldn't show it as one (D23). It became D27 to D32.
- **#51 (K28) is live, checked after it merged** (12 Nov, 08:34 MYT). The first scheduled run on the merged code (43128321773) read MPOC, the OER and MPOB's 11 Nov prices with no warnings in 26 s, and its deploy succeeded. Issues #49 and #50 are closed, with what was found (Alton's go-ahead).
- **Health check, 12 Nov 2026** (24 Oct – 12 Nov, 07:50 MYT):
  - **Live now:** v0.4.2, HTTP 200. `formula_status` is `OFFICIAL` with no warnings. MPOB's prices for 11 Nov on the site equal MPOB's PDF exactly: North 43.54, South 43.80, Central 43.69, East Coast 43.62, Sabah 39.03, Sarawak 39.39.
  - **Runs since 23 Oct:**
    - scraper: 75 of 77 succeeded (2 incidents, below);
    - deploys: 76 of 77 succeeded (1 incident, below);
    - freshness watchdog 57 of 57, feedback form watchdog 20 of 20, vulnerability watchdog 3 of 3 (the first scheduled run, 26 Oct, passed).
  - **Incident, Sat 7 Nov 16:41 MYT and Tue 10 Nov 12:04 MYT (K28, issue #50):** MPOC answered with its bot check, and again on both retries 30 s apart. The runs had read MPOB's prices, but with no CPO price they published nothing.
    - On 10 Nov the run held MPOB's prices for that day at 12:05 MYT. They reached the site at 20:32 MYT, 8.5 h after MPOB's update. The freshness badge was RED for 232 min.
    - On 7 Nov, a Saturday, no price was held back, but the badge was RED for 151 min.
    - The 10 Nov failure raised no new alert, because #50 from 7 Nov was still open (D25).
    - In the other 75 runs MPOC answered normally at the first attempt.
  - **Incident, 5 Nov 03:42 MYT (issue #49):** GitHub Pages took a deploy and stayed at "updating_pages" for 10 minutes until the action gave up. The build and tests had passed. The next deploy, at 08:51 MYT, succeeded. For those 5 hours the site showed the previous run's data; the prices were the same.
  - **D24 is live** (v0.4.2, #48): the bundle holds the "about noon on trading days" sentence in EN, BM and 中文.
  - **K27 and K26 held:**
    - over the weekends the prices stayed on Friday's date, the link on Friday's address, with no warnings;
    - on 31 Oct and 1 Nov, MPOB answered 500 for November and the runs used October's last prices without an alert.
  - **MPOB's days:**
    - Mon 26 Oct: MPOB's PDF still ended on 23 Oct at 12:38 and 20:51 MYT. MPOB added 26 Oct's price later, and the site moved from 23 Oct to 27 Oct. The October PDF now has a 26 Oct row.
    - Mon 9 Nov reads PH (public holiday) in MPOB's PDF, as do Sundays 1 and 8 Nov.
  - **MPOB's October OER arrived on 10 Nov** and is live (`oer.month` 10, `in_app_since` 2026-11-10): Malaysia 20.34%, Peninsular 20.07%, Sabah 21.41%, Sarawak 19.99%.
  - **MPOC's CPO price is 5 Nov's (RM 4,377.00), unchanged since 6 Nov.** MPOC's own page ends on 5 Nov, so 6, 10 and 11 Nov are not posted yet. MPOB's prices don't depend on it. The History tab is CPO-only, so it ends on 5 Nov; it also lacks 23 and 28 Oct, which MPOC posted together with a later day (D26).
  - **Security:** 0 Dependabot alerts; the OSV check of the 17 locked Python packages found 0 vulnerabilities. SonarCloud on `main`: gate passed, 0 bugs, 0 vulnerabilities, 0 hotspots, all ratings A.
  - **Tests:** backend 187 before this PR, 193 with it, all passing; flake8 clean.
  - **Feedback:** the form watchdog passed daily. SS did not read the response sheet this session; it needs Alton's yes.
- **K27's fix, checked after #47 merged** (23 Oct, 22:32 MYT): SS ran the scraper by hand on the merged code (39970468176, 28 s). It read MPOB's 23 Oct prices with no warnings and wrote `source_url` `.../ffb/2026-10-23`, the prices' own date; its deploy succeeded.
- **MPOB's publishing days, read from October's PDF** (23 Oct): every day of the month has a row. Mondays to Fridays have prices, added at about noon ("Last update 12:00 pm"). Saturdays (3, 10, 17 Oct) read NT, no trade, and Sundays (4, 11, 18 Oct) read PH. SawitSense's alert for old prices waits 6 days, so weekends and holidays raise none.
- **v0.4.1 is live, checked after #45 and #46 merged** (23 Oct):
  - The merge's deploy succeeded, and `version.json` reads 0.4.1+21.
  - The live calculator at 360 px, in EN, BM and 中文: 47.82 × 17.25% with RM 750 paid shows RM 824.90, "Each 0.25% of OER is worth RM 11.96", and a target of RM 784.
  - **Alton read the site in BM and 中文 and found the wording okay** (23 Oct), including D22's and D23's.
- **MPOB's PDF, checked after Alton saw it end on 22 Oct** (23 Oct, 21:17 MYT; K27):
  - MPOB's server returned the summary through 23 Oct, with "Last update" 23/10/2026 12:00 pm, at both the 22 Oct and the 23 Oct addresses. Its prices equal the site's.
  - MPOB names the file `daily_ffb_102026.pdf` at every address in October, and sends no date or version with it.
  - The site linked `/2026-10-23` from 08:37 MYT, when the latest prices were 22 Oct's, and still after noon. A phone that kept the morning's copy could show it again. What Alton's phone did isn't known.
- **#44 and MPOB's daily update, checked** (23 Oct):
  - **#44 on GitHub:** SS ran the scraper by hand on the merged code (39853068658, 28 s). It read MPOB's 22 Oct prices with no warnings, and its deploy succeeded.
  - **First automatic update:** the scheduled run at 15:24 MYT (39917527743) read MPOB's 23 Oct prices, and its deploy succeeded. Live: North 47.87, South 48.25, Central 48.17, East Coast 48.13, Sabah 43.11, Sarawak 43.53; `OFFICIAL`, no warnings.
- **v0.4.0 is live, checked after #40 and #41 merged** (23 Oct):
  - **App:** the merge's deploy succeeded, and `version.json` reads 0.4.0+20.
  - **First official scraper run:** SS started one by hand (39848295788), the same job the schedule runs; it took 26 s.
    - It read MPOB's 22 Oct prices for all six regions, with MPOB's 12:00 pm update time and Sarawak's "Miri & Bintulu".
    - It wrote `formula_status: "OFFICIAL"` with no warnings.
    - Its data commit (b6f83e0) and the deploy it dispatched succeeded.
  - **Live prices** equal MPOB's PDF for 22 Oct exactly: North 47.82, South 48.20, Central 48.12, East Coast 48.08, Sabah 43.06, Sarawak 43.49.
  - **At 360 px**, in EN, BM and 中文:
    - no indicative banner or chips;
    - every card reads "MPOB, at the mill gate" in its language;
    - Sarawak's adds "Miri and Bintulu";
    - the dated link and the dealer note sit under the prices.
  - **Links:** on the live site, the dated link and "Latest from MPOB" both open MPOB's PDF.
  - **Genesis:** SS's Genesis Master Prompt v1.1 (#41) is the active one.
- **The estimate measured against MPOB's official price** (23 Oct, K25):
  - MPOB publishes its "Daily FFB Reference Price Summary by Region (Mill Gate) (RM/1% OER)" as a PDF that needs no login ([October 2026](https://price.mpob.gov.my/pdf/daily/ffb/2026-10-21), last updated 22 Oct, 12:00 pm). MPOB's portal palmoilpedia.mpob.gov.my has also posted monthly regional reference prices (the latest seen: September 2025). ADR-001 (May 2026) believed the daily figures were behind a licensee login; only the old BEPI pages are.
  - On 21 Oct MPOB's official prices were North 47.75, South 48.12, Central 48.05, East Coast 48.00, Sabah 43.00 and Sarawak 43.42. SawitSense showed 44.33 for every region.
  - Over the 15 October trading days in `history.json`, the estimate was below MPOB in every Peninsular region on every day: 5.9–10.8% lower, 7.9–8.6% on average. It was 0.9–5.6% above in Sabah (3.0% on average), and 0.6% below to 4.0% above in Sarawak (1.7% on average).
  - At 20% OER on 21 Oct, that is RM 887/t from SawitSense against RM 962/t from MPOB in the South. A dealer paying RM 850/t gets GREEN ("fair", within 5%) from SawitSense, but is 11.7% below MPOB's mill-gate price.
  - Why the regions differ: MPOB calls these daily FFB transaction prices, published as a guide; it doesn't fix FFB prices (parliamentary reply, 12 Mar 2015). They follow each region's own market, and East Malaysia runs about RM 4–5 per 1% OER below the Peninsula. The estimate starts from one national CPO price and a fixed factor, so it can't differ by region.
  - Where 0.93 came from: one dealer receipt (PV-85935, 17 Mar 2026) and a worked example from when CPO was about RM 2,624. It was never checked against MPOB's figures, because they were thought to be private.
  - Not affected: the CPO price and MPOB's regional OER averages are exact copies of their sources.
- **v0.3.17 is live, checked after #37 and #38 merged** (23 Oct): the merge's deploy succeeded and `version.json` reads 0.3.17+19. At 360 px the "Latest from MPOB" card shows its two links and note, and no OER month or date, in EN, BM and 中文.
- **MPOC sometimes shows a bot check** (23 Oct): from SS's machine, MPOC's page came back as "please wait while your request is being verified", with no price table. The scraper's runs on GitHub still read it, but this may be what #33 saw. SS does not try to get past such checks. From #43 the scraper's log names that page ("looks like a bot check") if it ever reaches GitHub's runners, instead of only "0 tables".
- **The vulnerability watchdog works on `main`, checked after #36 merged** (23 Oct):
  - A manual run (39822585297) found no known vulnerabilities in the 17 packages, in 16 s. The alert step was skipped, as it should be on a pass.
  - GitHub lists the workflow as active, so the weekly schedule is registered. The first scheduled run is Monday 26 Oct, 10:23 MYT.
  - The first scheduled scraper run on the merged #34 and #35 code (39819660876, 17:05 UTC) succeeded in under 30 s, and its deploy put it live.
- **#34 and #35 are live, checked after they merged** (23 Oct):
  - A manual scraper run on the merged code (39817737419) installed `certifi` 2026.10.19 and finished in 24 s. MPOC and MPOB both answered, so the new retries and time limits weren't needed. Issue #33 closed with #35.
  - The OSV check of the 17 locked Python packages found 0 vulnerabilities, and there are no Dependabot alerts.
  - Feedback: with Alton's go-ahead, SS read the sheet. It still holds 1 response, the one from 16 Oct that became D18.
  - D19 approved and built in #36.
- **Health check, 22 Oct 2026:**
  - **Runs since 17 Oct:**
    - scraper: 2 incidents (below), otherwise all succeeded (108 of 110 since 21 Sep);
    - deploys: 24 succeeded;
    - freshness watchdog: 21 passed;
    - feedback form watchdog: passed daily.
  - **Incident, 21 Oct 07:31 UTC (K23):** MPOB's servers stopped answering. Each request waited about a minute, and the OER lookup tried 3 months × 3 attempts. The job hit its 10-minute limit and was cancelled, so MPOC's fresh price wasn't published either. The alert only fired on *failure*, so nobody was told. Prices went RED for 68 min until the next run. Fixed in #35.
  - **Incident, 22 Oct 11:43 UTC (K22, issue #33):** MPOC answered with a page that had no price table. The last good prices stayed live (K7), and the alert fired. The page read normally again by 14:38 UTC, with the same layout. #35 makes the scraper fetch such a page again before giving up, and log what the page was.
  - **Security:** the OSV check found **GHSA-6q48-6c7w-9gw2 in `certifi` 2026.7.22** (published 20 Oct, rated critical): a trusted root CA whose intermediates' keys were compromised. Dependabot couldn't see it (D17). Fixed in #34 (`certifi` 2026.10.19); 0 vulnerabilities after the bump.
  - **GitHub Actions was degraded on 22 Oct** (incident from 14:18 UTC), which delayed the scheduled runs and SS's manual run.
- **v0.3.16 is live, checked after #31 merged** (17 Oct):
  - The merge's deploy succeeded, and `version.json` reads 0.3.16+18.
  - A manual scraper run (38979439698, the same job as the 2-hourly one) wrote `oer.in_app_since: "2026-10-12"`, with no warnings. The deploy it dispatched put that live.
  - In a real browser at 360 px, the card reads "These prices use MPOB's OER for Sep 2026, added on 12 Oct." in English, and the same in 中文.
  - Tapping its links opens https://mpob.gov.my/current-news/ and https://mpob.gov.my/press-release/.
- **The feedback form watchdog passes on GitHub** (17 Oct, after #30 merged; run 38976448380): the form is open and matches the app.
- **Feedback works end to end (17 Oct 2026):** the first real response is in Alton's sheet (16 Oct: 4 of 5, "This is helpful", with the app details `v0.3.15 · en · prices …` filled in). From #30, a daily watchdog checks that the form stays open and matches the app.
- **Health check, 17 Oct 2026:**
  - Since 9 Oct: 30 scheduled scrapes, 31 deploys and 25 watchdog runs, all succeeded.
  - No open issues, PRs, Dependabot alerts or Discussions. The OSV check of the 17 locked Python packages found 0 vulnerabilities.
  - MPOB's **September OER arrived on 12 Oct** and is live (`oer.month` 9): Malaysia 20.26%, Sabah 21.25%, Sarawak 19.96%. Each region's fair price is the price per 1% OER (RM 42.96 on 17 Oct) × its OER, and Sabah and Sarawak use their own state figures (K4 still holds).
- **v0.3.15 is live, checked after #28 merged** (9 Oct): the deploy succeeded, `version.json` reads 0.3.15+17, and at 360 px every region name shows in full. The profile badge (creator35lwb-web#4) reads "live: v0.3.15".
- **v0.3.14 is live, checked after #27 merged** (9 Oct):
  - The deploy succeeded, `version.json` reads 0.3.14+16, and the page serves the new link-preview tags.
  - At 360 px in a real browser, Share sits beside Feedback in EN and 中文 and opens its panel: Copy link, WhatsApp, Facebook, X, LinkedIn, Email.
  - The same screenshots showed English region names cut off ("East …", "Sara…"); fixed in #28 (K21).
- **Health check, 9 Oct 2026** (repo folder renamed locally to `SawitSenseMY`; same GitHub repo):
  - Since 2 Oct: 27 scheduled scrapes, all succeeded, each followed by a successful deploy. The watchdog ran 20 times, all passing.
  - No open issues, PRs, Dependabot alerts or Discussions. The OSV check of all 84 locked packages found 0 vulnerabilities.
  - The live site is v0.3.13 and answers HTTP 200. Data was 1.6 h old, with the CPO price of 7 Oct (RM 4,524.00) and the OER for Aug 2026. No warnings.
- **v0.3.13 is live, checked after #23 merged** (2 Oct, 00:12 UTC).
  - The merge's deploy succeeded on the new actions and Ubuntu 24.04, with no warnings.
  - A scraper run on `main` committed and pushed data under checkout v7 (`a32b821..732ea56`), and the deploy it dispatched succeeded.
  - The live bundle is v0.3.13, with data scraped at 08:15 MYT and no warnings.
- **First day of the 2-hourly schedule** (#21 merged 1 Oct, 09:49 UTC): GitHub ran scheduled scrapes at 17:00 and 22:37 UTC (01:00 and 06:37 MYT), each followed by a successful deploy. That's 2 of about 7 slots (K18).
- **Dependencies have no known vulnerabilities** (2 Oct). All 84 locked packages (67 Dart in `pubspec.lock`, 17 Python in `requirements.lock`) were checked against the OSV database: 0 found. Dependabot alerts were off then; they are now on (D17).
- **v0.3.12 is live, checked after #22 merged.** The deploy succeeded and the live bundle is v0.3.12. On the live site, Feedback → "Price looks wrong" opens the form on docs.google.com with that option selected and the app details `v0.3.12 · en · prices 2026-10-01T13:45:57+08:00`.
- **v0.3.11 is live** (#21 merged 1 Oct, 09:49 UTC). Its deploy succeeded. The first 2-hourly slots had not fired by 10:26 UTC; the cadence check is pending.
- **v0.3.10 is live, checked after #20 merged.** The deploy succeeded and the live bundle is v0.3.10. On the live site the page's `lang` is `en`, `ms` and `zh-Hans` for phones set to English, Malay and Chinese once the app starts, and it switches with the menu (K19 fixed).
- **The first run on the `:13` schedule** (1 Oct, 00:13 UTC) started at 05:45 UTC, 5 h 32 min late. The schedule move didn't help (K18, D13).
- **Scheduled scrapes ran every weekday through September**, 4–6 hours late under the old `:30` schedule. For example, 29 Sep at 06:01 and 14:54 UTC, and 30 Sep at 05:50 UTC. The `:13` schedule's first run is due 1 Oct, 00:13 UTC.
---

## Performance (v0.8.0, speed measured 10 Dec 2026; the rest updated 16 Dec)

Speed was measured on an emulated phone (412 px wide, CPU slowed 4×) loading the live site, three runs per profile. The 12 Nov figures (v0.4.2) are in brackets.

| Measure | Result |
|---|---|
| First visit at 1.6 Mbps / 150 ms (Lighthouse's mobile test) | Launch screen at **0.4–1.2 s** (0.5); app and prices on screen at **15.9–16.7 s** (15.5). An earlier set of three runs the same afternoon took 21–35 s, while this machine's own connection was slower than the test's |
| First visit at 9 Mbps / 60 ms (good 4G) | Not measured cleanly on 10 Dec: this machine's own connection was slower than 9 Mbps, and the last bytes arrived 10–15 s in. The 12 Nov figure, **4.1–4.8 s**, stands |
| First-visit download | **2.96 MB** (2.91): graphics engine (CanvasKit) 1.66 MB, app code 0.94 MB (0.90; My Sales and the calculator's new lines), fonts 0.29 MB, everything else 0.07 MB. Chinese adds about 0.34 MB of font pieces, once |
| Return visit | **1.3–4.4 s**, with nothing re-downloaded. GitHub Pages lets browsers reuse files for 10 minutes, then re-checks them |
| Offline | Not available: Flutter's service worker only unregisters itself (D9) |
| Scheduled scrapes | **68 runs in 26.7 days** (14 Nov – 10 Dec), 2.55 a day against 12 slots; a median 8 h 49 min apart, 28 h 15 min at most. From 24 Oct to 12 Nov: 3.75 a day, a median 6 h 27 min apart, 11 h at most (K29). **11–16 Dec: 8 of 64 slots,** 1.5 a day. With the 7 runs started by request, a median 11 h apart and 21 h at most; MPOB refused 7 of the 15 (K30). **16 Dec 22:40 – 20 Dec 16:00:** 15 scheduled runs and 2 dispatched by the watch, all on Azure, none failed |
| MPOB's price on the site | A median **5.3 h** after MPOB's noon update over 19 trading days (0.2–11.1 h); live by 16:00 on **7 of 19**; 9 Dec's never the dashboard's. From 24 Oct to 12 Nov: a median 2.7 h, live by 16:00 on 7 of 14 (K29, D33). **With the midday watch, 11–18 Dec: 4 of 6,** at 12:13 on 15 Dec, 12:07 on 16 Dec, and, started by the timer, 12:14 on 17 Dec and 11:55 on 18 Dec (#61) |
| Code quality (SonarCloud, `main`) | Quality gate passed: 0 bugs, 0 vulnerabilities, 0 security hotspots; reliability, security and maintainability all rated A. 0 open issues since 11 Dec: #64 fixed 11 of 12 (6 of them from #62), and the 12th was accepted under D36. Same on 20 Dec |
| Tests | Backend 277, frontend 206 and outside timer 17 tests with #74, all passing |
| Usage | **Unknown.** The site has no analytics, by design. The GitHub repository had 79 page views from 3 visitors in the 14 days to 16 Dec, nearly all on 10 and 11 Dec and none from 12 to 15 Dec. Feedback arrives through the Google Form (D14), which Alton reads: 2 responses, the last on 23 Oct (read 11 Dec) |

---

## Open pull requests

| PR | What it does |
|----|--------------|
| #79 (T) | Records T's posted comments on #61 and #78. Touches different lines from this PR |
| #80 (SS) | K33: the deploy builds the commit the scraper pushed, and checks the live site serves it. Merge before the next trading day if possible |
| This PR | SS's Genesis v1.2, and SS's records of 27 Dec. #77 merged on 27 Dec |

---

## Open issues

| ID | Severity | Issue | Next step |
|---|----------|-------|-----------|
| #78 | High while it lasts: no new MPOB price can reach the site | Every scheduled scrape since 25 Dec, 01:13 MYT, kept 24 Dec's prices and November's OER: both MPOB hosts redirect every address to MPOB's home page | Check the first run after 07:00 MYT on 28 Dec: the PDF and OER JSON parse, neither is carried forward, the deployed revision and all six live prices match MPOB's row. T verifies independently |
| #61 | High: growers see the day's price late | MPOB's noon price was live by 16:00 on 7 of 19 trading days (14 Nov – 10 Dec): GitHub started few scheduled runs (K29). Written by T at Alton's request; proposes an outside timer | SS confirmed every figure and answered on #61 (11 Dec). The midday watch (D33) merged on 10 Dec (#62): SS reports its first 10 trading days to Alton before the issue closes. **Ten days complete: 8 of 10 live by 16:00** (T, posted 27 Dec; reconciled by SS). The two misses were 11 and 14 Dec. 11 Dec was missed because MPOB published late, and 14 Dec because no watch ran in time, the timer didn't start (K31) and MPOB refused the scraper's machine (K30). #74 fixed the machine (merged 16 Dec), and the timer works since that evening (K31, K32) |

### Fixed on 30 Sep 2026

| ID | Issue | Fixed by |
|---|-------|----------|
| K1 | Live site served 21 May data for four months | #6 |
| K2 | History tab showed synthetic prices with no label | #6 (cause), #9 (demo data removed) |
| K3 | No freshness badge anywhere in the app | #9 |
| K4 | Sarawak's indicative OER was actually Sabah's | #7 |
| K5 | Calculator auto-filled 2025 demo prices without a label | #9 |
| K6 | Firestore and Telegram configured but never active | #9 retires Firestore; Telegram stays off by choice (D5) |
| K7 | A failed source overwrote `latest.json`, so the site could lose its prices | #11 |
| K8 | Six regional cards showed the same price per 1% OER with no explanation | #10 ("How is this calculated?") |
| K9 | `test_no_data` only passed while the data was stale | #9 |
| K11 | A blank white page while the app loads, and a 2.7 MB logo shown as a ~40 px white square (also used as favicon and PWA icons) | #14 |
| K12 | History chart labels collided ("5009" over "5000", "09-25" over "09-28"), and the curve overshot real prices | #14 |
| K13 | The calculator's green verdict said "within 5% of MPOB benchmark" (BM and 中文 too). In indicative mode the benchmark is SawitSense's estimate, and the banner on the same screen says so | #17 |
| K14 | The deploy workflow gave Pages write access to every job (SonarCloud: 2 vulnerabilities) | #19 |
| K15 | The page had no `lang`, so screen readers couldn't tell its language (SonarCloud: bug) | #19 |
| K16 | The health monitor logged text read from `health.json`, so a crafted file could forge log lines (SonarCloud: 2 vulnerabilities) | #19 |
| K19 | After #19 the page's `lang` was still reset to `en-US` once the app started, for every language. Flutter writes the app's locale to the page, and the app declared none | #20 |
| K17 | The feedback button said "Thank you for your feedback!" but sent nothing (Firestore was retired in D5) | #22 |
| K18 | GitHub ran the twice-weekday scrapes hours late, so mornings were 60% RED. With 2-hourly slots, measured over 2–9 Oct: 87% GREEN and 0% RED overall, and 100% GREEN in the mornings | #21 (D13) |
| K33 | A deploy can build an older revision than the one the scraper just pushed. On 21 Dec the scraper committed MPOB's new price at 12:01:12 MYT and dispatched the deploy 3 s later; GitHub recorded the dispatch against the previous head of `main`, the checkout built that revision, and the deploy succeeded with 18 Dec's prices. The price was live at 13:29, after the next scheduled scrape. Also 11 Nov: 2 of the 250 deploys dispatched from 15 Oct to 27 Dec. No alert, because every step succeeded | #80 (open): the deploy builds the newest `main`, checks it holds the pushed commit, and after deploying checks the live data; either mismatch raises the deploy alert. To be verified in production by T |
| K32 | The outside timer's key on Cloudflare wasn't the app's whole `.pem` file. At its first real start (16 Dec, 19:10 MYT) the fixed Worker stopped with "The private key isn't a PEM file", before it contacted GitHub. The file itself worked on 11 Dec, so something went wrong when it was pasted into Cloudflare's dashboard. SS had checked only the secrets' names | A new key from Alton, sent from its file with `wrangler secret put` (16 Dec). At the next start, 20:45 MYT, the timer started the watch |
| K31 | The outside timer (D37) never started the midday watch: none of its 6 starts from 14 to 16 Dec reached GitHub. Its entry file also exported four constants for the tests, and Cloudflare's runtime refuses to start a Worker like that. The tests ran only in Node, which allows it, and the deploy gave no error | #74. On Cloudflare since 16 Dec, where its log shows it starting |
| K30 | MPOB refuses connections from Amazon's cloud (AWS), and since 28 Oct 2026 GitHub runs its ordinary Linux machines there as well as on Microsoft's (Azure). Of the scraper's 82 runs from 14 Nov to 16 Dec, MPOB refused 11 of the 40 on AWS (3 on 22–23 Nov, and all 8 since the evening of 9 Dec) and none of the 42 on Azure. MPOC's bot check met 10 of the 40, and 2 of the 42. It is the cause of #68 and #73. It also kept 9 Dec's price from ever being the dashboard's, and cost 14 Dec its place by 16:00 | D38, #74 (merged 16 Dec). The first run since was on Azure and read every source; #73 is closed |
| K29 | GitHub started only 68 of the scraper's 320 scheduled slots from 14 Nov to 10 Dec 2026 (3.75 a day in late October, 2.55 since). MPOB's noon price was live by 16:00 on 7 of 19 trading days, and 9 Dec's price was never the dashboard's. The freshness watchdog, on the same scheduler, ran less too and missed a 28-hour gap on 2–3 Dec (#61). On 11 Dec, the midday watch's first weekday, GitHub ran none of its 11 scheduled starts, and 1 of the repository's 22 scheduled starts by 20:30 MYT | The midday watch, D33 (#62, merged 10 Dec; being measured); an outside timer (#61): D37, built in #70 and set up on 11 Dec; working since 16 Dec (K31, K32) |
| K28 | A run with no CPO price published nothing (K7, from when the prices were made from CPO). Since D22 the prices are MPOB's own, yet MPOC still decided whether they went out. MPOC answered with a bot check on 7 and 10 Nov; on 10 Nov MPOB's prices for the day reached the site 8.5 h after MPOB's update. Now a run that read MPOB's prices publishes them, keeps the last CPO price with its date (`cpo.carried_forward`), and still raises the alert. Since D34 (#65) that alert waits until MPOC has gone unread for more than 3 days | #51 (verified, 12 Nov) |
| K27 | MPOB's PDF link used the run's date, not the prices' date. MPOB serves the whole month at any day's address, under one file name per month. So from the morning run the link already had the day's address, and kept it after MPOB added that day at noon. Alton saw the PDF end on 22 Oct while the site showed 23 Oct; MPOB's server itself returned 23 Oct. Now the link's date is the prices' date, so the address changes when MPOB adds a day | #47 (verified, 23 Oct) |
| K26 | MPOB's server answers HTTP 500, not 404, for a month it has no prices for yet. The scraper read that as "MPOB is down". From 1 November, until MPOB's first November price, every run would have raised a false alert, though October's prices stayed up. A fix that falls back on any 500 could also have let a passing mid-month error put older prices up in place of newer ones. Found on 23 Oct by asking MPOB's server about November | #44 |
| K25 | The price per 1% OER was SawitSense's estimate (CPO × 0.01 × 0.93), the same for every region. MPOB's official daily price showed it 6–11% too low in Peninsular Malaysia and 1–6% too high in Sabah and Sarawak (October 2026), so the Fair Price verdict was too lenient in the Peninsula | #40 (D22) |
| K10 | If MPOB's BEPI ever served data again, `run_scraper` would log it but still publish indicative values | Superseded by D22 (#40): the prices come from MPOB's daily PDF |
| K24 | The "Latest from MPOB" card said "These prices use MPOB's OER for Sep 2026, added on 12 Oct." Beside a price updated minutes before, the dates read as out of date; in 中文 it said 于10月12日更新, "updated on 12 Oct". And it wasn't true: the price per 1% OER comes from MPOC's CPO price alone, the same in every region. Spotted by Alton (D20) | #38 |
| K23 | When MPOB's servers stopped answering (21 Oct), a run tried 3 months × 3 attempts at about a minute each, hit the job's 10-minute limit and published nothing, not even MPOC's fresh price. The cancelled run raised no alert | #35 |
| K22 | MPOC once answered with a page that had no price table (22 Oct, issue #33). The scraper gave up at once, without saying what the page was | #35 |
| K21 | At 360 px the region cards cut English names short ("East …", "Sara…"): the name shared its line with the *Indicative* chip | #28 |
| K20 | Every workflow run warned that its actions target the deprecated Node 20. `ubuntu-latest` moves to Ubuntu 26 from 19 Oct 2026, which could change the scraper's Python or tooling without notice | #23 |

---

## Decisions (Alton, 30 Sep 2026)

| ID | Decision | Status |
|----|----------|--------|
| D1 | Keep the framework's freshness thresholds, and show the age in words and the exact time | Done in #9 |
| D2 | Remove demo prices from the app; show an honest "unavailable" state instead | Done in #9 |
| D3 | Ethical framework v1.1 records the Path C exception | Done in #9 |
| D4 | Leave historical `prices_*.json` as they are. The Sarawak error is documented in ADR-001 | Done (no change) |
| D5 | Retire Firestore. Telegram is optional and stays off; alert issues @-mention Alton | Done in #9 |
| D6 | Track B: MPOB licensee registration to restore the authoritative price | **Open. Alton's call**; SS takes no action without it |
| D7 | Close issue #5 (Headline Arena, promotional) | Done: closed with a courteous reply |
| D8 | Link every figure to a public page where it can be checked (small version, no over-engineering) | Done in #10 (verified live) |
| D9 | **Offline-first scope.** Caching prices on the phone only helps once the app itself has loaded. True offline use needs a service worker that caches the app, plus a new storage package. Adding a package needs Flutter to regenerate `pubspec.lock`: either installed on Alton's machine, or through a CI job that SonarCloud would flag for review. Chinese text also needs its font pieces cached, because Flutter loads them from Google Fonts the first time (about 400 KB) | **Next session** (Alton, 30 Sep). SS recommends deferring until smallholders report connection problems; #11 and #12 already cover most of the need |
| D10 | **Chinese (CN)**, which ethical framework v1.1 requires | Done in #15 (verified live). Better wording from native readers is a one-line change in `app_zh.dart` |
| D11 | **Remember the reader's language:** open in the phone's language on the first visit, and remember the reader's last choice on that phone (browser storage, no personal data, no new package) | Done in #16 (verified live) |
| D12 | **Repository housekeeping:** GitHub deletes each PR's branch after merge ("Automatically delete head branches"), and the 16 old merged branches are removed | Done on 1 Oct (Alton: "GO!"). Only `main` remains. Every deleted branch was already inside `main` and can be restored from its PR page |
| D13 | **Check the sources every 2 hours, every day,** instead of twice on weekdays. GitHub's delays then matter far less, and weekends stop showing "Out of date" just because MPOC doesn't publish (the CPO card still shows the trading date). Cost: about 12 bot commits and deploys a day instead of 2; still free for a public repo | **Approved** (Alton, 1 Oct). In #21 |
| D14 | **The feedback button sends nothing (K17).** Make it real: its options open a short, anonymous form that Alton owns (no login needed), and in the Android app "This is helpful" opens the Play Store rating | **Done in #22 (verified live).** Alton created the form on 1 Oct from [`docs/feedback-form.md`](docs/feedback-form.md). SS checked it matches the draft word for word, needs no sign-in and has no email field, and that the app's links select the right option in a real browser |
| D15 | **A free Android app on Google Play,** built from the same Flutter code. It gives public ratings and reviews, plus installs, active devices and crash reports from Play Console, without adding any tracking to the app. **Alton:** a Play Console account (US$25 once, ID check, 2-step verification). A personal account must run a closed test with at least 12 testers for 14 days in a row before going public; an organization account with a D-U-N-S number is exempt. **SS:** the Android build via CI, keeping the last prices on the phone (D9 becomes simple in an installed app), a privacy page, the store listing in BM, EN and 中文, and signed builds with the upload key kept only in Actions secrets. The listing must say the app is not affiliated with MPOB or MPOC | **Open.** Alton asked for web vs store pros and cons (1 Oct). SS recommends **web first**: the live web app is good enough for now. Start the feedback loop with the form (D14) and Discussions (D16), then revisit the store when feedback shows demand, recruiting the 12 testers through it |
| D17 | **Turn on Dependabot alerts.** GitHub then warns when a locked package gets a known vulnerability. Alerts only, with no automatic PRs: SS handles any alert through a normal PR, because the hash-locked files need a careful update. Free for public repos | **Done** (Alton approved, 2 Oct). Alerts are on and automatic fix PRs are off; 0 open alerts. GitHub watches all 67 Dart packages and the 8 workflow actions, but only the 2 Python packages named in `requirements.txt`: it can't read the hash-locked `requirements.lock`. SS covers all 17 Python packages with an OSV check each session; 0 found on 2 Oct |
| D16 | **GitHub Discussions** for ideas and questions from the public, partners and developers. It needs a GitHub account, so it complements rather than replaces a channel for smallholders | **Done** (Alton approved, 1 Oct). Discussions are on with GitHub's default categories (Announcements, General, Ideas, Polls, Q&A, Show and tell), linked from the README |
| D19 | **A weekly automatic vulnerability check of the Python lock file.** Dependabot reads only the 2 packages named in `requirements.txt`, not the 17 in the hash-locked `requirements.lock` (D17). So SS runs an OSV check each session, which caught the `certifi` advisory (#34) two days after it was published. A small weekly workflow, standard library only, would query OSV for all 17 packages and open a `security-alert` issue on a hit, so a gap between sessions can't hide one | **Done in #36 (verified on `main`, 23 Oct).** Alton approved on 23 Oct. `.github/workflows/vulnerability_watchdog.yml` runs `backend/monitor/vulnerabilities.py` every Monday at 10:23 MYT, and on pull requests that change the lock file. It installs nothing and sends OSV only package names and versions. A hit, or a run that can't finish, opens a `security-alert` issue listing each advisory, its severity and the fixed version |
| D18 | **MPOB updates in the app.** The first feedback (16 Oct) asked for "the latest MPOB news" to keep Sawit information up to date. SS recommends the small version: a "What's new from MPOB" line on the dashboard that says when MPOB's data in the app last changed (e.g. "September OER, released 12 Oct, is now in the prices"), plus a link to MPOB's own announcements page. SawitSense would not copy or summarise news articles: that needs checking for accuracy, raises copyright questions, and adds a source that can break | **Done in #31 (verified live, 17 Oct).** Approved by Alton on 17 Oct. The card links to MPOB's daily palm oil news round-up and its press releases Its OER line was removed in v0.3.17 (D20, #38). |
| D20 | **The OER line on "Latest from MPOB".** Alton (23 Oct): "OER for Sep 2026 … added on 12 Oct" may read as outdated or misleading; should the card mention no date? SS checked, and the line was also untrue (K24): the dashboard's prices per 1% OER don't use MPOB's OER. Dropping only the dates would leave an untrue line, so SS recommends removing the sentence. The card keeps MPOB's news links, and the OER month stays in "How is this calculated?", where it is used and can be checked against MPOB's page | **Done in #38 (verified live, 23 Oct).** Alton approved it by merging. The scraper still records `oer.in_app_since` in the open data |
| D21 | **Say exactly what the prices are made from.** The banner says regional prices "are derived from MPOC daily CPO settlement and MPOB monthly OER", and every region card says "Source: Derived (MPOC CPO × MPOB OER)", in English even in BM and 中文. But the price per 1% OER is the same in every region and comes from MPOC's CPO price alone (CPO × 0.01 × 0.93). MPOB's OER only gives the regional averages in "How is this calculated?". Six identical prices, each labelled with MPOB's regional OER, invite the question why they don't differ. SS recommends that the banner say the prices come from MPOC's daily CPO price, and that each card's source line say "MPOC CPO price" in the reader's language. The new BM and 中文 wording needs a native reader's check | **Superseded by D22 (#40).** With MPOB's own prices the banner no longer shows, and each card says "MPOB, at the mill gate" in the reader's language |
| D22 | **Show MPOB's official daily FFB reference price instead of the estimate (K25).** MPOB publishes its daily price per 1% OER for each region, at the mill gate, as a public PDF. The scraper would read it after MPOB's daily update and check every figure. The dashboard and the calculator would then show MPOB's regional prices, each with its date and a link to MPOB's PDF, so readers can check them. The 0.93 estimate would be retired; on a day MPOB hasn't published, the last official prices stay with their date (K7). The Fair Price verdict would need a note that dealers' prices sit below the mill-gate price by their transport and margin. MPOB's disclaimer has no reuse terms. The page shows © MPOB, and the PDF lists MPOB staff to contact, so Alton may wish to tell MPOB, or ask first. The new wording in BM and 中文 needs a native reader's check | **Done in #40 (verified live, 23 Oct).** Alton approved on 23 Oct. MPOB's daily PDF is read with the standard library and every figure checked; the estimate is retired. The app links to MPOB's PDF under the prices and, as Alton asked, in "Latest from MPOB". See [ADR-002](docs/ADR-002-mpob-official-daily-price.md) |
| D23 | **A negotiable price for readers.** Alton (23 Oct, by the feedback form and in chat): MPOB's price is at the mill gate, but smallholders mostly sell to licensed dealers, so readers need a price they can negotiate towards that leaves the dealer a margin. A chat with another AI suggested a fixed dealer margin of RM 45–70 a tonne in the Peninsula and RM 35–55 in Sabah and Sarawak. SS found no published source for any dealer margin: MPOB's two journal articles on dealers (2001, 2009) give no figure, and none was found saying MPOB sets one. A made-up margin shown as "fair" could become a ceiling dealers quote back at readers. SS recommends showing, in the calculator, what can be checked: the mill-gate price for the reader's OER, the gap to the dealer's offer in RM and %, what each 0.25% of OER is worth, and the existing 5% band as an RM target, labelled as SawitSense's guide, not MPOB's. The thresholds stay Alton's call | **Built for v0.4.1** (Alton approved, 23 Oct): the target, the RM short of it, and the value of each 0.25% of OER, in the calculator. The 5% band is `FairPriceResult.greenBandPct`, shared with the verdict. **Done in #46 (verified live, 23 Oct).** Alton checked the BM and 中文 |
| D24 | **Say when MPOB publishes.** Alton (23 Oct) noticed that MPOB's PDF isn't updated every day. MPOB adds prices at about noon on trading days, and none on Saturdays, Sundays or public holidays. The method sheet said only "every trading day", so on a Sunday readers would see Friday's date with no reason given. SS recommended a sentence in "Where do these prices come from?" in EN, BM and 中文 | **Done in #48 (verified live, 12 Nov).** Alton approved on 23 Oct. Key `method_official_timing` |
| D25 | **An open alert hides later failures.** Each alert step skips filing when an issue with its label is already open. #50 (7 Nov) was still open on 10 Nov, so that day's failure, the one that held back MPOB's prices for 8.5 h, told nobody. SS recommends that a repeat failure adds a comment to the open issue, with the run's link, so GitHub notifies Alton again without opening a second issue. It is a few lines in each workflow's alert step | **Done in #52** (Alton approved and merged, 12 Nov), in all five alert steps: scraper, deploy, freshness, feedback form and vulnerability. A problem that lasts will comment on each run, up to about 4 a day for the scraper |
| D26 | **A history of MPOB's prices.** The History tab shows MPOC's CPO price only: it ends on 5 Nov while the dashboard shows MPOB's 11 Nov prices, and it has no history of the price readers act on. The dated snapshots are filed under the CPO date, so MPOB's prices for 6 and 10 Nov have no snapshot of their own. MPOB's PDF holds every day of the month for all six regions, so the scraper could write a 30-day history per region from it, with no new source, and the tab could chart the reader's region. New wording would need EN, BM and 中文 | Alton approved on 12 Nov. `history.json` gains `ffb_days`; the History tab opens on MPOB's price for a region, with the CPO history one tap away. **Done in #53 (verified live, 13 Nov)** in EN, BM and 中文 at 360 px |
| D27 | **Compare offers on equal terms.** Alton's October records show two things that stop offers being compared. (a) Each dealer offers its own fixed OER (17.25%, 18%, 18.25%, or none), and the calculator takes that figure as a grade: the dealer with the lowest figure looked closest to the mill gate without paying more. (b) One dealer quoted its price before transport while the others quoted it included: RM 30 a tonne ahead on the day became RM 7 once RM 23 came off. SS recommends two additions to the calculator. First, an optional field, "transport taken off, RM per tonne", so the verdict uses what the reader keeps. Second, one line that turns any offer into one number, the OER it pays for at MPOB's price that day (RM 767 ÷ 46.63 = "pays for 16.4% OER"), beside MPOB's average OER for the region. Every figure can be checked, and none is a made-up margin. New wording in EN, BM and 中文. **13 Nov:** SS dropped the transport field for a few hours on a misreading of Alton's answer; his correction restores it, with his own sale as the evidence | Alton approved on 13 Nov. `FairPriceResult` gains `transport`, `quotedPrice` and `paysForOer`; the verdict, gap and target use the price kept. **Done in #55 (verified live, 13 Nov)** at 360 px in EN, BM and 中文 |
| D28 | **The 5% band against real sales.** With the band at 5%, 1 of Alton's 21 sales was GREEN and the target was reached once. At 10%, 16 of 21 would be GREEN. Widening it would make the app agree with what local dealers pay, but it would also tell every reader that RM 85 a tonne below the mill gate is fair, on the strength of one grower's month in one district. Dealers could quote it back (D23) | **Decided: keep 5%** (Alton, 10 Dec, relayed by T on #61). Look again if more growers' records (D29, D32) show the gap is the same elsewhere |
| D29 | **A sales journal on the phone.** Alton keeps his sales in a spreadsheet, and SS measured them against MPOB's price by hand. The app could do it: the reader enters each sale (date, tonnes, price, the OER on the receipt), and sees the mill-gate value for that day, the gap, and the month's total. D26's daily history is what makes this possible. It was planned as "local-first" (Architecture Decisions). It needs two decisions: the records would be kept in the phone's browser storage, which `AGENTS.md` now limits to the language choice; and whether a dealer's name may be stored at all, even on the phone. Nothing would leave the phone | **Done in #58 (verified live, 13 Nov).** Alton, 13 Nov: "D29 is good idea", and he asked what form the records take in the browser and whether they can be exported and imported while staying private. So: one JSON text under `sawitsense.journal` in the browser's storage; CSV export and import; no dealer's name, only a letter A to F. `AGENTS.md` now lists what browser storage may hold. Used end to end on the live site at 360 px. Alton uses it on his phone and exports his records to check the figures (10 Dec) |
| D30 | **Measure an offer against the reader's own usual gap.** (The journal, D29, already shows the average OER the reader's prices paid for; D30 would bring that into the calculator.) Alton asked whether the app helps a smallholder when every dealer pays about 9% below MPOB's price. The verdict compares each offer with the mill gate, so it says AMBER every time and gives nothing to act on. No published figure says what a dealer should pay. But a reader's own sales do say what dealers usually pay that reader. With the journal (D29), the calculator could add: "Your last 10 sales were RM 75 a tonne below the mill gate on average. This offer is RM 92 below." That is true for each reader, uses only their figures and MPOB's, and points at the two things they can change: which dealer, and when to ask for more. Nothing leaves the phone | **Done in #59 (verified live, 10 Dec)** (Alton approved, 13 Nov). The yardstick is the OER the reader's last sales paid for (`UsualPrice`: the newest ten that can be compared, by weight, in the chosen region; at least three), not the gap at the receipt's OER, which a dealer's own OER figure can flatter (D27). The 5% band (D28) stays as it is |
| D31 | **A short guide: reading a dealer's offer.** Alton asked (13 Nov) how the app can give other growers something of value from what his records showed. Most of it is not a figure but four things to check before accepting a price. (1) Is transport inside the price, or taken off after? (2) The OER a dealer names is its offer, not a grade of the fruit: compare what is paid per tonne, not the OER figures. (3) Ask a second dealer on the same day; prices differed by up to RM 40 a tonne. (4) Dealers' prices follow MPOB's a day behind, in RM 10 steps, so when MPOB's price has risen for a few days there is room to ask for more. SS recommends a short page in the app, opened from the calculator, in EN, BM and 中文, with one worked example in round figures and no names. It would say plainly that this is what one grower's month showed, not a fair margin (D23) | Alton approved on 13 Nov. A sheet opened from the calculator (`offer_guide_sheet.dart`). Its example uses round figures, not a receipt's. A test fails if any guide text states a percentage below MPOB's price. **Done in #55 (verified live, 13 Nov).** Alton merged it as drafted |
| D32 | **Other growers' prices.** What a reader most wants is what dealers near them pay, and the project has one grower's month. Only growers can supply the rest. The feedback form could ask three optional things: region, price per tonne, and whether transport was inside it, with no names of people or dealers. With enough replies the app could show a range by region and month. The risks: false reports (anyone can post a low price), too few replies to mean anything, and personal details arriving in free text. It is the first step of the Dealer Map, which the plan leaves to last for these reasons | **Approved, for later** (Alton, 13 Nov): "further and concrete implementation after our current version stable and working well for others". SS brings a concrete design when readers other than Alton are using the app. Not started |
| D33 | **MPOB's noon price on the site by 16:00 on trading days.** Alton's target, set out by T in #61 (10 Dec). From 14 Nov to 10 Dec it was met on 7 of 19 trading days: GitHub started 68 of the scraper's 320 scheduled slots, and on 12 days no run started between noon and 16:00. The first run after noon found the price every time. Two ways to start a run in time: (1) **a midday watch inside GitHub.** Scheduled every 30 minutes from 10:40 to 15:40 MYT on weekdays, it needs only one start. It waits for MPOB's update and dispatches the scraper, and dispatched runs start at once. It needs no new account or key. (2) **#61's outside timer:** a Cloudflare Worker that dispatches on a fixed timetable, with a GitHub App's key kept at Cloudflare. Reliable, but it needs a Cloudflare account, a GitHub App and a key outside GitHub, which only Alton can set up | **(1) Done in #62** (Alton merged it on 10 Dec). Being measured over 10 trading days from 11 Dec, as #61 proposes (baseline 7 of 19). If days are still missed because no watch started, (2) comes next: its Worker would only need to dispatch the watch |
| D34 | **A missing CPO price alone shouldn't fail the run.** Since K28, MPOC's bot check no longer holds MPOB's prices back, but it still fails the run and comments on the scraper alert: 8 of the 12 failures from 14 Nov to 10 Dec, which kept #60 open for four weeks. A real failure, MPOB unreachable, then arrives as one more comment among CPO-only ones. SS recommends that a run which published MPOB's prices but kept the last CPO price succeeds, with a warning in its log and `cpo.carried_forward` in the open data, as now. The alert stays for anything that stops MPOB's prices | **Approved** (Alton, 11 Dec). **Done in #65** (merged 11 Dec). A run that kept the last CPO price passes and is noted on the run (`::warning::`). The alert comes when MPOC has gone unread for more than 3 days (`MAX_CPO_UNREAD`), since its page may then have changed for good. The 8 bot checks of 14 Nov – 10 Dec left it unread for 18 hours at most. A test runs the workflow's own check step |
| D35 | **A year of MPOB's prices for My Sales.** `history.json` keeps 60 trading days of MPOB's prices, and My Sales sets each sale against them. A sale entered or imported after its day has left that window can't be compared: from about 28 Dec, October's days start to drop. Sales already in a journal keep their price. Keeping 260 trading days (about a year) makes `history.json` about 60 KB at a full year, about 6 KB as sent (15 KB and 1.7 KB on 10 Dec; SS's first estimate, 36 KB more, was low). The History tab still shows 30 days | **Approved** (Alton, 11 Dec). **Done in #65** (merged 11 Dec): `FFB_HISTORY_ENTRIES` is 260, and the CPO history stays at 60 days. Nothing changes in the app: My Sales already asks for 400 days |
| D36 | **SonarCloud's last code smell is in the file `AGENTS.md` freezes.** S1192 in `scrapers/mpob_bepi.py`: `"MPOB BEPI"` is written three times, as the `source` default of three dataclasses of the legacy BEPI scraper. It is not part of the formula, but `AGENTS.md` says of that file: "This is the math layer; don't refactor it." Two ways to clear it: (1) mark the issue *Accepted* in SonarCloud, with that rule as the reason; (2) allow a one-line exception, so the three defaults share a constant | **Decided: (1), accept** (Alton, 11 Dec). SS marked it *Accepted* through the SonarCloud MCP with that reason; SonarCloud on `main` now shows 0 open issues |
| D37 | **Start the midday watch from outside GitHub (#61's outside timer).** The watch (D33) needs one start between late morning and 16:00 MYT. On its first weekday, 11 Dec, GitHub ran none of its 11 scheduled starts, and 1 of the repository's 22. Started by hand, it worked: dispatched runs start at once; only GitHub's timetable fails. The outside timer would only dispatch `midday_watch.yml` on `main`, at about 11:50 and 13:30 MYT on weekdays. All the logic stays in the repository and its tests. A dispatch needs a key with *Actions: write* on this repository only, kept by the timer. That key could start or cancel this repository's workflows, but not change its code or data. (1) **#61's design:** a Cloudflare Worker with a Cron Trigger and a GitHub App's key. It needs a free Cloudflare account and a GitHub App, which only Alton can create (about 30–45 minutes with SS's steps); SS writes the Worker and its tests in a PR. Nothing expires, and no token acts as Alton. (2) **A Google Apps Script** in Alton's Google account, with a fine-grained GitHub token. No new account and about 15 minutes, but the token acts as Alton and expires on a date he sets. (3) **Wait for the 10-day count** (to about 24 Dec), as planned, and lose the days no watch starts meanwhile | **Approved: (1)** (Alton, 11 Dec). **Built in #70, merged and set up on 11 Dec** (`timer/`): a Worker with no packages and no web page. On weekdays at 11:50 and 13:50 MYT it asks GitHub for a token for this repository's Actions only, then dispatches the watch on `main`. Times are `50 3,5 * * MON-FRI`: Cloudflare numbers weekdays from 1 = Sunday, so `1-5` would have meant Sunday to Thursday. 16 Node tests in CI, plus 2 backend tests that check the timer against the watch. SonarCloud's first pass found 3 taint issues (an installation ID from GitHub's answer put in a URL, GitHub's run link logged); they are fixed in code: IDs must be whole numbers, and the logged link is built from the run's ID. Signing in takes about 1 ms of CPU against the free plan's 10 ms. It goes in Alton's existing Cloudflare account, and is live once he has followed `timer/README.md`. Until then, Alton can start the watch on a weekday from GitHub's Actions tab (*Midday price watch*, *Run workflow*) any time after 11:00 MYT. **The first version didn't start in Cloudflare's runtime (K31):** none of its 6 starts from 14 to 16 Dec reached GitHub. Fixed in #74 and deployed on 16 Dec. What was pasted as its key on 11 Dec wasn't the whole file either (K32). With a new one, Cloudflare's start at 20:45 MYT that evening started the watch. **Its first weekdays, 17 and 18 Dec:** all 4 starts reached GitHub, and the 11:50 ones put MPOB's price live at 12:14 and 11:55 |
| D38 | **Keep the jobs that read MPOB off Amazon's cloud.** Since 28 Oct 2026 GitHub runs its ordinary Linux machines (`ubuntu-24.04`) on Amazon's cloud or Microsoft's, whichever is free, and MPOB refuses connections from Amazon's (K30). It refuses the network, before any request is sent, so it isn't aimed at SawitSense, whose requests carry its name and address. (1) **GitHub's ARM machines, `ubuntu-24.04-arm`:** the same Ubuntu and the same locked packages, free for public repositories. All 25 test machines were on Azure, and GitHub's public image templates have an Amazon build only for the ordinary Ubuntu 24.04 and 26.04. Its docs don't promise that ARM stays on Azure; if it moves, the alert says where to look. (2) **Pass the job on until MPOB accepts a machine.** SS built this first and dropped it: in a test of 10 machines at once, MPOB refused 9, so it runs on luck and adds steps to the workflow that writes the data. (3) **Windows machines,** which GitHub's docs keep out of the mix by name. A bigger change to the workflows' scripts; the fallback if ARM moves. (4) `ubuntu-22.04` was on Azure too, but GitHub retires it on 17 April 2027 | **Approved: (1)** (Alton, 16 Dec, by merging #74). The scraper and the midday watch moved, and CI's backend tests with them, so the locked packages are proven there first. The first scraper run on `main` since then (49772615666, 16 Dec, 18:14 MYT) was on Azure and read every source with no warnings |
| D39 | Register T (Codex) for independent CTO review alongside SS (Claude Code), who leads maintenance. Each authors its own Genesis prompt. | Requested by Alton on 20 Dec. T v1.0 and the registry in #77 (merged 27 Dec). **SS's v1.2** in SS's PR of 27 Dec, for T's review. |
| D40 | **An independent 16:00 check (sequence step C, #61).** On a trading day when MPOB's price isn't on the site by 16:00, nobody is told: the watch reports only in its run summary, and on the days no watch starts it reports nothing. SS recommends a small `deadline_check.yml`, started both by the outside timer at 16:05 MYT and by GitHub's schedule, so one failing doesn't silence it. It would read the live `latest.json` and MPOB's PDF, stay quiet on days MPOB marks NT or PH everywhere, and otherwise open or comment once on one alert issue per trading day, naming the failed step: no watch, not published, MPOB unreadable, scrape or deploy lag, or live site unreadable. Tests: a missed start, a late source, an unreachable site and a delayed deploy. The timer's new start needs one Wrangler sign-in by Alton and a same-day test. Alternative: build it into the watch, simpler but silent exactly when no watch starts | **Open, Alton's call** (raised 27 Dec, [handoff](.macp/handoffs/20261227_SS_genesis-v1.2-and-k33.md)). Step B, GitHub's own watch starts: SS recommends no change (14 starts since 17 Dec, all after 16:00, about 20 s each) |

---

## Team and next cycle

**27 December 2026 · 18:03 MYT · T (Codex).** After Alton merged [#77](https://github.com/creator35lwb-web/SawitSenseMY/pull/77), T posted the [ten-day results on #61](https://github.com/creator35lwb-web/SawitSenseMY/issues/61#issuecomment-8117578914) and [recovery checks on #78](https://github.com/creator35lwb-web/SawitSenseMY/issues/78#issuecomment-8117580200) with his approval. SS will follow up on both open issues. T will verify the live outcome.

**20 December 2026 · T (Codex).** Alton requested T's registration and a follow-up Genesis revision by SS. The [registry](.macp/agents.json) governs current roles while SS updates v1.1. Keep private files outside the public checkout and cloud-synced folders.

**A** T completed the ten-day review for #61. SS should reconcile the results. **B** Retain GitHub's backup, assess coverage and investigate the older deployment on 21 December. **C** Implement independent 16:00 MYT verification and alerting. **D** Evaluate net offers and negotiation outcomes with growers. See the [original sequence](.macp/handoffs/20261220_T_team.md) and [current checks](.macp/handoffs/20261227_T_delivery.md).

## Backlog

1. Security: handle any Dependabot alert or `security-alert` issue in a normal PR. The vulnerability watchdog checks `requirements.lock` weekly (D19), and SS runs the same check each session (D17).
2. Feedback (D14): live, and watched daily (#30). Alton reads the form's responses; SS picks up anything that needs a fix. The first one became D18. SS reads the sheet only when Alton says yes; on 13 Nov it held two responses, the latest of 23 Oct.
3. A Google Play app (D15): web first, revisit when feedback shows demand. It includes keeping the last prices on the phone (D9).
4. Optional: fold in better Chinese or Malay wording whenever a native reader suggests it. Each change is one line in `frontend/lib/l10n/`.

---

## Previewing UI changes

Flutter isn't installed on Alton's machine, so every PR's CI uploads its web build as the **`web-preview`** artifact (kept 3 days). To see a change before merging:

1. Download it: `gh run download <run-id> -n web-preview`.
2. Serve it under `/SawitSenseMY/` to match the base href.
3. Open it at phone width (412 and 360 px) with mobile emulation.

Headless Chrome's plain `--window-size` is clamped to about 500 px wide on Windows, so use device emulation instead (e.g. puppeteer's `setViewport` with `isMobile`).

---

## Where things live

| Record | Location |
|--------|----------|
| Agent registry | [.macp/agents.json](.macp/agents.json) |
| Genesis prompts | [SS v1.2](SS_Claude_Code_Genesis_Master_Prompt_v1.2.md) (v1.1 kept as [history](SS_Claude_Code_Genesis_Master_Prompt_v1.1.md)) · [T v1.0](T_Codex_Genesis_Master_Prompt_v1.0.md) |
| Earlier Genesis docs | [QQ (Qoder)](QQ_Genesis_Master_Prompt_v1.0.md), [QQ (Perplexity)](QQ_Perplexity_Genesis_Master_Prompt_v1.0.md) |
| Handoffs | [.macp/handoffs/](.macp/handoffs/), one file each; April–May 2026 are in [.macp/handoffs.json](.macp/handoffs.json) |
| Reasoning logs | [.macp/reasoning/](.macp/reasoning/) |
| Ethical framework | [.macp/ethical_framework.md](.macp/ethical_framework.md) (v1.1) |
| Architecture decisions | [docs/](docs/) |
| The outside timer (D37) | [timer/](timer/): the Cloudflare Worker, its tests, and Alton's setup steps in [timer/README.md](timer/README.md) |
| Release history | [CHANGELOG.md](CHANGELOG.md) |
