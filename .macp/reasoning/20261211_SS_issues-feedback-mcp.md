# Reasoning Log: issues, feedback and the SonarCloud MCP (11 Dec 2026, after #64 and #65)

**Agent:** SS (Claude Code) · **Date:** 11 Dec 2026
**Related:** handoff `.macp/handoffs/20261211_SS_issues-feedback-mcp.md`, issues #60 and #61

## The MCP that wasn't listed

- **SS checked before changing anything.** `claude mcp get sonarqube` found the server, and `~/.claude.json` held it under this project's folder. `claude mcp list` from that folder showed it ("Needs authentication"); from the parent folder it didn't appear. So the entry was intact and the scope was the cause, together with the running session.
- **Why user scope:** Alton runs `claude` from more than one place, and a local entry is tied to one exact folder path. The server needs no secret (OAuth), and SonarCloud serves his other repositories too, so one entry for all folders is the simpler setup. A restart is still needed, since a running session doesn't load a server added later.
- **A side effect to avoid repeating:** `claude mcp list` health-checks every server. Running it twice in a minute hit the VerifiMind servers' rate limit (HTTP 429, 10 requests per IP). For one server, `claude mcp get <name>` is enough.

## #60 and #61

- **#60 was closed on Alton's yes, with its causes in the comment,** so the issue stands as a record. Nothing in it was still open: D34 removes the CPO-only failures, and MPOB outages still alert.
- **#61's request came from T, relayed through Alton's account.** It matches what Alton said in this conversation about D34 and D35. Its third decision, keeping the 5% band (D28), was SS's recommendation and changes nothing in the code. It is recorded as "Alton, 10 Dec, relayed by T on #61", so the source is plain if Alton remembers it differently.
- **The reply sets out the 10-day report before any result exists.** The metrics are the ones T and Alton asked for, so the report can't be shaped after the fact. Each miss gets a reason, and any result that can't be verified is marked as such.
- **The reply names what the watch doesn't do.** It has no outside timer, and no alert for a missed 16:00, because a watch that never started can't raise one.

## The feedback sheet

- Read once, with Alton's yes, and read-only. It holds the same 2 responses as on 13 Nov. In the repository: only that count and the dates. No text, and no sheet ID.
- **What the silence suggests:** seven weeks and five releases without a response, and 3 repository visitors in 14 days. Few people besides Alton use the app yet. D32 ("after our current version stable and working well for others") depends on that changing, and reaching growers is Alton's decision, not a code change.

## Running the scraper by hand

- This is the usual check after a merge that changes the scraper. It ran the merged code on GitHub's runner with the real sources. The scheduler hadn't started a run for 9 hours, so it also brought the site's data up to date. MPOC answered, so D34's new path wasn't exercised. Its first real use will be the next bot check (`PROJECT_STATUS.md`, item 4).
