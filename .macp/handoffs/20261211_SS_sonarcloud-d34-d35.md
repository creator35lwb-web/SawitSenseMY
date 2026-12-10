# Handoff: SonarCloud's 12 issues (#64); D34 and D35 built (#65)

**Agent:** SS (Claude Code) · **Date:** 11 Dec 2026 · **For:** Alton and the next SS session

## Asked
"Activate SS, PR #62 and PR #63 are merged. As recommended and I am also agreed that D34 and D35." Alton also gave the SonarCloud MCP's command (`claude mcp add --transport http sonarqube 'https://api.sonarcloud.io/mcp'`) and said SonarCloud showed 12 issues.

## Found
- **#62 and #63 are merged** (10 Dec, 23:31 MYT). The merge's deploy succeeded, and the site still reads v0.8.0+26, since neither PR changed the app's code. GitHub lists the **Midday price watch** workflow as active. It has no runs yet: its first scheduled start is Fri 11 Dec, 10:40 MYT.
- **SonarCloud's 12 issues are all code smells.** It shows 0 bugs, 0 vulnerabilities and 0 hotspots, the quality gate passed, and every rating is A. 6 came with the midday watch (#62); 6 are older. They were read through SonarCloud's public API, which needs no login.
- **The legacy alert code logged request URLs that hold a key.** On an error, the Telegram code and the Commodities-API fallback logged the error's text, which names the URL with the bot token or the access key. Neither runs today: no repository secrets are set, and Telegram is off (D5).
- **MPOC's bot checks never left the CPO price unread for long.** In the 8 runs of 14 Nov – 10 Dec, MPOC had last been read 4.8 to 18.2 hours earlier. This was measured from `cpo.scraped_at` in the data commits.
- **D35's size was underestimated.** At 260 MPOB days `history.json` is about 60 KB, about 6 KB as sent. SS had said 36 KB more. Corrected in `PROJECT_STATUS.md`.

## Done
- **#64, SonarCloud:** 11 of the 12 fixed, with no change to what the code does.
  - `watch()` was split into `_record_check()` and `_act()` (complexity 26 → 12), and `parse_ffb_pdf()`'s row check moved into `_row_date()` (16 → 11).
  - The feedback watchdog's regex no longer backtracks.
  - The midday watch uses `logger.exception`. The legacy Telegram and Commodities-API code logs only the error's kind.
  - Four composite asserts were split.
  - Backend 265 passed (2 new). CI and SonarCloud's PR check passed: 0 new issues, 0 hotspots.
- **#65, D34:** a run that kept the last CPO price passes, with a `::warning::` on the run and a line in its log. The alert comes when MPOC has gone unread for more than 3 days (`MAX_CPO_UNREAD` in `run_scraper.py`). A test runs the workflow's own check step against sample data.
- **#65, D35:** `FFB_HISTORY_ENTRIES = 260` in `json_writer.py`. The CPO history stays at 60 days. The app needs no change, since My Sales already asks for 400 days and the History tab for 30.
- **#65, the rest:** backend 270 passed (7 new). flake8 is clean. Records updated: README, ADR-002, CHANGELOG, `PROJECT_STATUS.md`.
- **The SonarCloud MCP was added** with Alton's command (local scope, this project only). It shows "Needs authentication".

## Not done
- **S1192 in `mpob_bepi.py`** (`"MPOB BEPI"` three times) is left alone. `AGENTS.md` says not to refactor that file. This is D36, for Alton.
- **#60 is not closed and #61 has no reply.** Alton didn't answer that question on 10 Dec; SS asks again.
- **The feedback sheet wasn't read.** That needs Alton's yes.
- **The midday watch's first day (11 Dec) wasn't seen.** This session ended before 10:40 MYT.

## For Alton
1. **Merge #64 and #65.**
2. **Sign in to the SonarCloud MCP once.** In Claude Code, type `/mcp`, choose *sonarqube*, then *Authenticate*. It's an OAuth sign-in in your browser, with no token to copy. After that SS can read SonarCloud's issues and gate during a session, and mark an issue if you ask.
3. **D36:** mark S1192 *Accepted* in SonarCloud, with the reason "file frozen by AGENTS.md" (recommended), or allow a one-line exception.

## Next
- The midday watch's first weekdays, from 11 Dec: each day's job summary, and the 10-day count against 7 of 19 (top of `PROJECT_STATUS.md`).
- After #64 merges, SonarCloud on `main` should show 1 issue. After #65 merges, the next bot check should leave a passing run with a warning note, and no comment on #60.
- A note for later: a watch run started before about 10:30 MYT, by hand or very late from the day before, waits for noon and is stopped by its 330-minute limit. Coverage isn't lost, since the queued run takes over. Change it only if it shows up in the runs.
