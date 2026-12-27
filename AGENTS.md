# AGENTS.md — SawitSenseMY

## Active team

**Alton** is the Founder and Human Orchestrator. Two peers report to him. [SS (Claude Code)](SS_Claude_Code_Genesis_Master_Prompt_v1.2.md) leads maintenance, implementation and incident response. [T (Codex)](T_Codex_Genesis_Master_Prompt_v1.0.md) provides independent CTO review, verifies outcomes and coordinates technical recommendations. Alton resolves disagreements and merges. Use the [registry](.macp/agents.json) for current roles where older prompts differ.

## Session Protocol

1. **Start:** Read this file, then `PROJECT_STATUS.md`, then the newest handoff in `.macp/handoffs/`. Check open issues (including `scraper-alert`, `deploy-alert`, `freshness-alert`, `feedback-alert`, `security-alert`, `deadline-alert`) and open PRs. Read the latest comments on each relevant thread. Check what changed since the handoff and who owns the next action.
2. **Work:** Branch, diagnose before patching, test.
3. **Land:** Open a pull request. CI must pass. Alton reviews and merges. Agents never push to `main` and never merge. GitHub deletes the PR's branch after the merge (D12), so run `git fetch --prune` and start the next change from a fresh branch off `main`.
4. **End:** Update `PROJECT_STATUS.md`. Use `YYYYMMDD_<agent>_<topic>.md` in both `.macp/handoffs/` and `.macp/reasoning/`, signing as the actual author (`SS` or `T`). Record the decision, evidence, limits and next owner. Each agent revises its own Genesis prompt.

Handoffs up to 21 May 2026 are archived in `.macp/handoffs.json`.

### Following an issue across sessions

SS records the diagnosis, proposed fix and recovery checks. T independently verifies the outcome a grower sees. When evidence, a decision or ownership changes, record the time in MYT, link the run or PR, state what remains uncertain and name the next owner and check. With Alton's approval, post the update on the existing issue and link it from the handoff. Otherwise leave a draft there and label it unposted. Avoid repeating bot alerts.

Verify recovery before recommending closure. For a price incident, check the affected sources, the revision deployed and the dated regional prices on the public site. Keep changing counts in the issue and project status. Each agent carries repeatable lessons into its own Genesis prompt and records any pending revision for the other agent.

## Lint / Test Commands

```bash
# Backend
cd backend && pip install -r requirements.txt pytest flake8
pytest tests/ -v
python -m flake8 scrapers/ writer/ monitor/ run_scraper.py --max-line-length=120

# Frontend
cd frontend && flutter pub get
flutter analyze
flutter test

# Outside timer (a Cloudflare Worker, D37)
node --test timer/worker.test.mjs
```

Workflows run on `ubuntu-24.04`, not `ubuntu-latest`, so a runner upgrade is a deliberate change rather than a surprise. The scraper, the midday watch and CI's backend tests run on `ubuntu-24.04-arm`: since 28 Oct 2026 GitHub runs its ordinary Linux machines on Amazon's cloud as well as Microsoft's, and MPOB refuses connections from Amazon's (D38). GitHub's own actions use their current major versions; check the release notes for breaking changes before bumping one.

On every pull request, CI (`.github/workflows/ci.yml`) runs all of the above plus a credential scan. It also uploads the web build as a `web-preview` artifact, so UI changes can be seen at phone width before merging (see "Previewing UI changes" in `PROJECT_STATUS.md`).

## Key Files

- `backend/run_scraper.py`: pipeline orchestrator (ADR-002)
- `backend/scrapers/mpoc_cpo.py`: daily CPO price (MPOC)
- `backend/scrapers/mpob_oer.py`: monthly OER by state (MPOB Prestasi Sawit)
- `backend/scrapers/mpob_ffb.py`: MPOB's daily FFB reference price by region (D22), read from MPOB's public PDF
- `backend/scrapers/mpob_bepi.py`: core formula plus the legacy MPOB BEPI scraper. This is the math layer; don't refactor it.
- `backend/writer/json_writer.py`: writes the JSON snapshots the app reads
- `frontend/lib/models/sale.dart`, `frontend/lib/services/journal_codec.dart`, `frontend/lib/services/journal_device_web.dart`: the sales journal's sums, its stored and exported forms, and the only code that touches the browser's storage and files for it
- `backend/monitor/`: scraper health check, live-site freshness watchdog, feedback form watchdog, vulnerability check, the midday price watch, and the 16:00 check
- `.github/workflows/scraper_cron.yml`: scrapes every 2 hours, every day (D13), then dispatches the deploy
- `.github/workflows/deploy_web.yml`: builds and deploys the Flutter web app
- `.github/workflows/freshness_watchdog.yml`: raises an alert when the live site falls behind `main`
- `.github/workflows/feedback_watchdog.yml`: daily check that the feedback form is open and still matches the app; it never submits
- `.github/workflows/midday_watch.yml`: on weekdays from late morning to 16:00 MYT, waits for MPOB's noon update and dispatches the scraper as soon as MPOB has a newer price than the site (D33), because GitHub drops most scheduled runs. It never writes data; the scraper stays the only writer
- `.github/workflows/deadline_check.yml`: at 16:05 MYT on weekdays, checks that MPOB's price for the day was on the site by 16:00 (D40). A late MPOB, or MPOB down with a scraper alert open, gets a quiet note on the run; any other miss files one `deadline-alert` issue for the day, naming the step that failed. Started by the outside timer and by GitHub's schedule
- `timer/worker.mjs`: the outside timer (D37), a Cloudflare Worker that starts the midday watch at 11:50 and 13:50 MYT on weekdays, and the 16:00 check at 16:05, because GitHub drops most scheduled runs. It only dispatches the watch on `main`, signed in as a GitHub App limited to this repository's Actions. Its key is a Cloudflare secret, never a file here (`timer/README.md`). What it does is in `timer/start_watch.mjs`: `worker.mjs` may export only its handler, or Cloudflare refuses to start it
- `.github/workflows/vulnerability_watchdog.yml`: weekly check of every Python package pinned in `backend/requirements.lock` against the OSV database (D19), since Dependabot can't read that file

## Languages

Every string a user sees goes in all three tables in `frontend/lib/l10n/`: `app_en.dart`, `app_ms.dart` and `app_zh.dart` (Simplified Chinese). `frontend/test/l10n_test.dart` fails if a key is missing from any of them. A native reader should check new Malay or Chinese wording before it ships.

The app opens in the reader's last choice on that phone, or else the phone's language, or else English (`initialLocale` in `l10n_provider.dart`). The choice is kept in the browser's localStorage as `en`, `ms` or `zh` under `sawitsense.language`. Keep it that small.

## Browser storage

The app keeps two things in the browser's localStorage, and nothing else:

- `sawitsense.language`: the reader's language, `en`, `ms` or `zh`.
- `sawitsense.journal`: the reader's own sales journal (D29), as one JSON text. Alton approved it on 13 Nov 2026.

Rules for the journal:

- It stays on the reader's phone. No code may send it anywhere; the app has no server to receive it.
- It leaves the phone only as a CSV file the reader exports, and comes back only from a file the reader picks.
- No dealer's name is kept. A sale may carry a letter, A to F; anything else is dropped when a sale is read (`Sale.tryParse`).
- A new key in browser storage, or a new kind of data in the journal, is Alton's decision.

## Core Formula

```
Price/mt = MPOB_Price_1% x Graded_OER%
```

Do NOT use: `CPO x 0.2? x 0.7?` (rejected — unverifiable constants from unofficial dealer shorthand)

`MPOB_Price_1%` is MPOB's daily FFB reference price for the region, at the mill gate, read from MPOB's public PDF (ADR-002).

The indicative `CPO x 0.01 x 0.93` (ADR-001) is retired: against MPOB's price it was 6-11% off in the Peninsula (K25). Never put an estimate in place of MPOB's price. When MPOB can't be read, keep the last official prices with their date (K7).

## Secrets and Privacy

This public repo is the project's single source of truth, so never commit:

- credentials (use GitHub Actions secrets or Cloudflare Worker secrets for the service that needs them)
- personal data about smallholders, dealers or mills
- private notes

Keep private working files, receipts, journal exports and raw feedback outside the checkout and cloud-synced folders. Ask Alton before accessing private files. Use invented examples in tests and documentation. Apply the same privacy check to issues, PR descriptions, logs, screenshots and commit messages. Git ignore rules only reduce accidental staging.

Only the scraper writes to `backend/data/`.

## Architecture Decisions

- Prototype-first: public read-only dashboard, zero auth
- Offline-first: always cache last known prices (not built yet; see `PROJECT_STATUS.md`)
- Local-first: Sales Journal data stored locally by default
- Module 5 (Dealer Map): deferred to last phase with anti-manipulation safeguards
