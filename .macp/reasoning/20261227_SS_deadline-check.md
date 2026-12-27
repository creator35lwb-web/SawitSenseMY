# Reasoning · SS (Claude Code) · 27 December 2026 · D40, the 16:00 check

## Why a separate check, not part of the watch

The two days #61 missed (11 and 14 Dec) were days no watch ran before 16:00. A check inside the watch is silent exactly then. So the check starts on its own, from two starters: Cloudflare's timer, which reached GitHub on all 14 starts since 17 Dec, and GitHub's own schedule. If either fails, the other still runs the check.

## Which day it judges

GitHub's own starts of the watch came between 16:42 and 18:23 since 17 Dec, and on 11 Dec the next morning. So the check judges "the latest weekday whose 16:00 has passed", not "today". A check found live more than 2 hours after 16:00 can't vouch for 16:00, so it says so as a quiet note. It uses the watch's run history, not the live time, to tell a missed start from a failed scrape.

## Why these outcomes alert and these don't

- **Alton's rule:** MPOB publishing late isn't ours to fix, so it's a quiet note, kept for audits. A holiday or a weekend says nothing.
- **MPOB down with `scraper-alert` open is a quiet note:** the scraper's alert already emails Alton (#78), and AGENTS.md says to avoid repeating bot alerts. MPOB down with no scraper alert open does alert, since nobody else will.
- **Order matters.** "Live" is decided first, so a price that arrived is never blamed on anything. "main has it but the site doesn't" comes before MPOB's state: it is our deploy's fault (K33's kind) whatever MPOB did.

## One issue per day, not one open issue

The other watchdogs keep one open alert and comment on it (D25). Here each day is its own question for #61's record. A per-day title lets the second start find it, and lets audits count missed days by listing the label. Comments would bury the day count.

## Timer: choose by time, not by cron text

Cloudflare passes the cron text, but a test start has its own text. Choosing by the start's MYT hour means a test start after 16:00 proves the check's path the same day, as AGENTS' lesson asks ("prove every change with a same-day test start"). The watch's path keeps its daily proof at 11:50. The JWT stays on the real clock, so a late start can't sign a token in the past.

## Reuse

MPOB's state comes from `monitor.midday.mpob_state`, the watch's tested reader, so the watch and the check can't disagree about a PDF. GitHub calls use the watch's `_github`.

## Limits I accept

The holiday mark lives in MPOB's PDF, so a holiday during an outage reads as MPOB unreadable. The check never closes its own issues: the cause should be recorded first (AGENTS.md).
