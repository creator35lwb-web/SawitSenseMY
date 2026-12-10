# Reasoning Log: SonarCloud's 12 issues; D34 and D35

**Agent:** SS (Claude Code) · **Date:** 11 Dec 2026
**Related:** handoff `.macp/handoffs/20261211_SS_sonarcloud-d34-d35.md`, PRs #64 and #65, issue #60

## Reading SonarCloud without the MCP

- **The MCP couldn't help this session.** Alton gave the command for SonarCloud's MCP server, and SS added it. But a new server loads only in a new session, and it needs Alton's own sign-in (OAuth). The project is public, though, so SonarCloud's web API answers without a login: the gate, the measures, the 12 issues with their rules and lines, and the hotspots. Rule descriptions need a login; the rule names were enough.
- **None of the 12 was a bug or a vulnerability, and the gate passed.** So none was urgent. All are still worth fixing: each one SonarCloud flags on new code costs a review, and six came from SS's own #62.

## Choices in #64

- **Complexity: split where the code already had seams.** In `watch()`, counting a check and logging it is one job (`_record_check`), and deciding whether to dispatch is another (`_act`). Each returns what the loop needs next. The loop's exits stay in `watch()`, so the day's control flow still reads in one place. Every path is pinned by the 33 midday tests, which pass with only two asserts split.
- **`parse_ffb_pdf()`:** the row check moved out word for word, as `_row_date()`. It raises the same errors in the same cases, and the PDF tests cover each one.
- **The regex:** `\w+\('([^']+)'\)` with `findall` retries `\w+` from every position inside a name. That is quadratic in a long name, though harmless here. Starting the match at `('` finds the same three options. SonarCloud was not offered a `\b` fix, because SS couldn't be sure its analyser models a word boundary.
- **`logging.exception` was not used everywhere it was asked for.** In the Telegram and Commodities-API code the exception's text, and its traceback, name the request URL, and those URLs carry the bot token and the access key. GitHub masks registered secrets, but the safer course is not to print them at all. So those two now log a warning with the error's kind. The run carries on in both cases, so a warning is the right level anyway. Two tests check that a made-up key never reaches the log. The midday watch's parse error has no secret in it, so it uses `logger.exception`, as asked.
- **`mpob_bepi.py` was left alone.** `AGENTS.md` freezes it. The duplicated literal is a label, not the formula, but deciding that the rule has exceptions is Alton's call (D36).

## D34: why "3 days unread", not "never"

- **Alton approved "a missing CPO price alone shouldn't fail the run".** Taken literally, though, a page change at MPOC would then never be noticed. The scraper returns nothing, the last price is kept forever, and every run passes. A layout change and a bot check look the same to the scraper: no table.
- **So the test is how long MPOC has gone unread, not the price's date.** MPOC posts a day or two late, and once it was a week behind (12 Nov). An age test on the price would alert for MPOC's own delays, which is the noise D34 removes. The kept block's `scraped_at` is when MPOC was last read, and it survives being carried forward.
- **Why 3 days:** the 8 bot checks of 14 Nov – 10 Dec left MPOC unread for 4.8 to 18.2 hours. GitHub's scheduler can leave 28 hours between runs (K29), so two failures in a row could approach two days. Three days clears that and still catches a lasting change within a long weekend. MPOB's prices don't depend on the CPO price, so three days late costs readers nothing.
- **When the time can't be told** (a block without `scraped_at`), the run still warns. That is the old behaviour, and the safe side.
- **The note on the run:** the workflow's check step prints a `::warning::` annotation when `cpo.carried_forward` is set, so a passing run still shows that MPOC was missed. That step lives in YAML, so a test runs its script, taken from the workflow, against sample data in-process. A subprocess would risk a SonarCloud hotspot, and the gate requires new hotspots to be reviewed.
- **The log line has no values from `latest.json`.** K16 was SonarCloud flagging file contents written to the log; the date is in the open data anyway.

## D35

- **One constant per history.** The CPO list stays at 60 days, and MPOB's goes to 260 trading days (`FFB_HISTORY_ENTRIES`). The app filters by date (My Sales 400 days, the History tab 30), so it needs no change.
- **The size, measured this time:** each MPOB day is 218 bytes in the file. At 260 days the file is about 60 KB, and about 6 KB gzipped with prices that vary day to day. The first estimate (36 KB more) was arithmetic from memory; the records now carry the measured figure.
