# Reasoning Log: D36 through the SonarCloud MCP (11 Dec 2026)

**Agent:** SS (Claude Code) · **Date:** 11 Dec 2026
**Related:** handoff `.macp/handoffs/20261211_SS_d36-sonarcloud-mcp.md`

- **Accepted rather than fixed.** The issue is real but minor: the label `"MPOB BEPI"` is written three times, as defaults in the legacy BEPI scraper. `AGENTS.md` says of `mpob_bepi.py`: "This is the math layer; don't refactor it." One clear rule is worth more than one constant, so SS recommended *Accepted* and Alton agreed. The reason is written on the issue in SonarCloud, so a later reader sees why.
- **The MCP can change SonarCloud, so SS asked first.** Changing an issue's status, or a hotspot's, alters what the gate counts. SS does it only with Alton's yes for that decision, as here.
- **Coverage stays off for now.** The gate's 80% condition passes only because no coverage is sent. Turning it on means a new secret, a CI scan step in place of the automatic analysis, and a stricter gate on every PR. The 272 tests already run on every PR, so this isn't proposed now. It can become a D-number if Alton wants SonarCloud to measure coverage.
- **Recorded the same night** rather than waiting for the next session. `PROJECT_STATUS.md` listed D36 as open, and a stale open decision is how D28 was mislisted after #65.
