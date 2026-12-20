# SawitSense MY

<p align="center">
  <img src="docs/logo.png" alt="SawitSense MY Logo" width="200">
</p>

<p align="center">
  <strong>Sawit Kita, Harga Kita</strong> | Open-Source CPO Price Tracker & OER Signal
</p>

> **Current status (Sep 2026): indicative mode.** In May 2026 MPOB moved its Daily FFB Reference Price behind a licensee login. Until that price is available again, SawitSense shows **indicative** regional prices. They are derived from the MPOC daily CPO price and MPOB's monthly OER, and the app labels them as indicative. See [ADR-001](docs/ADR-001-mpob-data-source-change.md) and [PROJECT_STATUS.md](PROJECT_STATUS.md).

**Ideas, questions or a price that looks wrong?** Join the [Discussions](https://github.com/creator35lwb-web/SawitSenseMY/discussions). Use *Q&A* for questions, *Ideas* for suggestions and *General* for anything else.

---

## What Is SawitSense?

SawitSense is an open-source, smallholder-first FFB (Fresh Fruit Bunch) price transparency tool for Malaysian oil palm farmers.

It solves a structural **information asymmetry** in the palm oil supply chain: the dealer knows the CPO price and assigns the OER grading — the smallholder usually doesn't see either before being quoted a price.

```
SMALLHOLDER (you)
       | sells FFB at dealer's quoted price
LICENSED DEALER
       | deducts transport, assigns OER, takes margin
PALM OIL MILL
       | processes at CPO market rate
MARKET PRICE (Bursa / MPOB)
```

**SawitSense puts the numbers in the smallholder's hand before they sell.**

---

## The Core Formula (Confirmed)

```
Price/mt = MPOB Price_1% x Graded_OER%
```

- **Price_1%** — MPOB publishes a Daily FFB Reference Price at 1% OER, broken down by 6 regions: North, South, Central, East Coast, Sabah, Sarawak ([MPOB's daily PDF](https://price.mpob.gov.my/pdf/daily/ffb/2026-10-23), a new one each month). SawitSense shows it as MPOB publishes it ([ADR-002](docs/ADR-002-mpob-official-daily-price.md))
- **Graded_OER%** — The Oil Extraction Rate your dealer/mill assigns to your FFB (typically 17-22%)
- **Each 1% OER is worth ~RM 42+/tonne** — this is the hidden lever

Example: If the rate is RM 42.77/1% OER and your OER is 18%:
`RM 42.77 x 18 = RM 769.86/tonne`

> **Rejected Formula:** `CPO x 0.2? x 0.7?` — An unofficial shorthand circulating among dealers using unverifiable constants of unknown origin. Permanently excluded from SawitSense to protect data integrity.

---

## Feature Modules

### Phase 1 (Prototype) — Public Dashboard

| Module | Description | Status |
|--------|-------------|--------|
| **M1: Daily Price Dashboard** | Today's MPOB FFB Reference Price by region (MPOB's own daily figure, at the mill gate) + CPO spot price | Done |
| **M2: Fair Price Calculator** | Input OER% + Region = benchmark price. Compare vs dealer quote, less any transport the dealer takes off. GREEN/AMBER/RED verdict, a target to negotiate towards, and the OER a price pays for, so two offers can be compared whatever OER each dealer names. With three or more sales in My Sales, the offer is also measured against what the reader's own sales usually paid for. A short guide, "Before you accept a price: 4 checks" | Done |
| **M4: Price History** | MPOB's daily price per 1% OER for each region over the last 30 days, as a chart and a table with each day's change. The CPO price history is one tap away | Done |
| **Languages** | Bahasa Malaysia / English / 简体中文. Opens in the phone's language and remembers the reader's choice on that phone | Done |
| **Feedback** | 3 quick options open a short Google Form with a 1–5 star rating; no sign-in, no personal data | Done |
| **Share** | Phones: the phone's own share sheet. Elsewhere: copy link, WhatsApp, Facebook, X, LinkedIn or email. The plain site link, no tracking | Done |
| **M3: My Sales Journal** | Log each sale: date, region, weight, price, transport taken off, the OER on the receipt, and a letter for the dealer. Each sale is set against MPOB's price for its day. Kept on the phone only; export and import as a CSV file. See [Your sales journal](#your-sales-journal) | Done |
| **Latest from MPOB** | Links to MPOB's daily FFB reference prices (PDF), its news and its press releases | Done |

### Phase 2 (Production) — After Market Fit Confirmed

| Module | Description | Status |
|--------|-------------|--------|
| **M3: Sales Journal sync** | Keeping the journal on more than one of the reader's own devices. Opt-in only; today it moves by export and import. | Planned |
| **M5: Dealer Transparency Map** | Anonymous crowdsourced dealer pricing by area. Deferred to last with anti-manipulation safeguards. | Planned |

---

## Tech Stack

| Layer | Technology | Rationale |
|-------|-----------|----------|
| Frontend | Flutter Web | Cross-platform, mobile-responsive |
| State Management | Riverpod | Scalable upgrade from Provider |
| Backend/Scraper | Python + GitHub Actions | Zero hosting cost |
| Outside timer | Cloudflare Worker (Cron Trigger) | Starts the midday watch on time; free plan |
| Data | JSON snapshots on GitHub Pages | Zero hosting cost |
| Charts | fl_chart | Interactive price visualization |
| Auth (Production) | Firebase Auth (Phone OTP) | Smallholders use phone numbers |
| Languages | BM + English + Chinese | Malaysian multicultural reality |
| Hosting | GitHub Pages | Free tier |

---

## Data Pipeline

```
MPOB daily FFB reference price (PDF)  +  MPOC daily CPO price  +  MPOB monthly OER by state
    -> scraper, every 2 hours (GitHub Actions); on weekdays a midday watch
       starts it as soon as MPOB publishes the day's price (D33). GitHub drops
       most scheduled runs, so a Cloudflare timer starts the watch (D37)
    -> MPOB's price per 1% OER for each region, as MPOB publishes it (ADR-002)
         |
    backend/data/*.json committed to main
         |
    deploy dispatched -> Flutter Web App (GitHub Pages)
         |
    freshness watchdog: alerts if the live site falls behind main
```

Before May 2026 the scraper read the Daily FFB Reference Price from MPOB BEPI, which now requires a licensee login. From May to October 2026 SawitSense showed its own estimate instead, believing MPOB's price was no longer public. Since v0.4.0 it reads MPOB's public daily PDF (ADR-002).

Every screen with prices shows a data freshness badge, as the ethical framework requires: GREEN (<6h) | AMBER (6-12h) | RED (>12h), with the age in words and the exact update time. When prices can't be loaded, the app says so. It never shows demo prices.

### Check the numbers yourself

Every figure SawitSense shows can be checked against a public page, or recalculated by hand:

| Figure | Where to check it |
|---|---|
| CPO settlement price | [MPOC Daily Palm Oil Prices](https://mpoc.org.my/daily-palm-oil-prices/) lists the same price for the same date |
| Regional OER | [MPOB Prestasi Sawit, OER Performance](https://prestasisawit.mpob.gov.my/en/oer). Choose the month shown in the app |
| Price per 1% OER, by region | [MPOB's daily FFB reference price summary](https://price.mpob.gov.my/pdf/daily/ffb/2026-10-23) lists the same price for the same day; the app links to the current month's |
| Every price we've published | [backend/data/](backend/data/): open data, one JSON file per day, plus `history.json`: a 60-day index of the CPO price, and MPOB's price for each region on each of the last 260 trading days, about a year (`ffb_days`) |

In the app, tap **Where do these prices come from?** for MPOB's PDF and each region's average OER. MPOB's price is at the mill gate; dealers usually pay less, for transport and their margin.

## Your sales journal

**My Sales** is the reader's own record of each sale, set against MPOB's price for the day it was made.

- **Where it is kept:** in the browser's storage on that phone, under the key `sawitsense.journal`. SawitSense has no server and never receives it. Clearing the browser's data removes it, and it doesn't follow the reader to another phone, so the app offers Export.
- **Dealers:** no name is kept. A sale may carry a letter, A to F, that the reader chooses.
- **On the phone** it is one JSON text:

  ```json
  {"v":1,"sales":[{"date":"2026-10-23","region":"North","tonnes":5,"price":790,
    "transport":25,"oer":18.25,"label":"A","mpob_price":47.87,"mpob_date":"2026-10-23"}]}
  ```

- **Export** saves a CSV file with the same names as its columns. It opens in Excel or Google Sheets and stays wherever the reader saves it:

  ```
  date,region,tonnes,price,transport,oer,label,mpob_price,mpob_date
  2026-10-23,North,5,790,25,18.25,A,47.87,2026-10-23
  ```

- **Import** reads such a file back, on the phone, and adds the sales that aren't there already. Only `date`, `region`, `tonnes` and `price` are needed. A row that doesn't make a sale is left out and counted.

| Column | Meaning |
|---|---|
| `date` | Day of the sale, `2026-10-23` (a spreadsheet's `23/10/2026` is read too) |
| `region` | North, South, Central, East Coast, Sabah or Sarawak |
| `tonnes` | Weight sold |
| `price` | The price the dealer named, RM per tonne |
| `transport` | RM per tonne the dealer took off; empty when it was inside the price |
| `oer` | The OER on the receipt, in %, if any |
| `label` | A letter for the dealer, A to F, if any |
| `mpob_price`, `mpob_date` | MPOB's price per 1% OER for the region, and the day it is for. The app fills these in |

---

## Project Structure

```
SawitSenseMY/
+-- backend/               # Python data pipeline
|   +-- scrapers/          # MPOC CPO, MPOB OER, legacy MPOB BEPI + core formula
|   +-- writer/            # JSON writer
|   +-- monitor/           # Health check + watchdogs: live site, feedback form, vulnerabilities; midday watch
|   +-- data/              # Published price snapshots (written by the scraper)
|   +-- tests/             # Unit tests
|   +-- run_scraper.py     # Pipeline orchestrator
|   +-- requirements.txt   # Python deps
+-- frontend/              # Flutter web app
+-- timer/                 # Outside timer: Cloudflare Worker that starts the midday watch (D37)
+-- docs/                  # Architecture decision records (ADRs)
+-- .macp/                 # MACP v2.2: agents, handoffs, reasoning logs, ethics
+-- .github/workflows/     # Scraper, deploy, watchdog, CI
+-- AGENTS.md              # Agent instructions
+-- PROJECT_STATUS.md      # Current state — the project's single source of truth
+-- README.md              # This file
```

---

## Risk Register

| # | Risk | Severity | Mitigation | Phase |
|---|------|----------|------------|-------|
| R1 | MPOB scraper fragility | HIGH | Health monitor + Commodities-API fallback + freshness indicator | 1 |
| R2 | Rural connectivity | MEDIUM | Offline-first, cached prices with timestamp | 2 |
| R3 | Digital literacy | MEDIUM | Picture-based tutorial, WhatsApp share button | 2 |
| R4 | Dealer map manipulation | HIGH | Deferred to Phase 2 with: anomaly detection, rate limiting, account age, median not mean | 2 |
| R5 | Sybil attacks | HIGH | Device fingerprinting, 30-day account age, MPOB anchor display | 2 |
| R6 | Smallholder data privacy | MEDIUM | Local-first storage, cloud opt-in, user-scoped Firestore rules | 2 |

---

## Team (MACP v2.2)

| Agent | Role | Platform | Status |
|-------|------|----------|--------|
| **Alton** | Human Orchestrator, Founder, Smallholder | Human | Always |
| [**SS**](SS_Claude_Code_Genesis_Master_Prompt_v1.1.md) | CTO & Lead Maintainer | Claude Code (Claude.ai in Phase 0) | Active |
| [**T**](T_Codex_Genesis_Master_Prompt_v1.0.md) | CTO, Independent Technical Review | OpenAI Codex | Active |
| **QQ** | CSO, Execution Lead (project originator) | Qoder | Inactive |
| **QQ (Perplexity)** | CSO, Active Executor (May 2026 recovery) | Perplexity Computer | Paused |

SS and T report to Alton, who makes final decisions and merges changes. The [MACP registry](.macp/agents.json) records who owns each role. For an example, follow [the price delivery investigation](https://github.com/creator35lwb-web/SawitSenseMY/issues/61) from T's measurements through SS's implementation and [weekday verification](.macp/handoffs/20261220_SS_timer-first-days.md).

Public handoffs contain decisions and verifiable results. Keep private notes and sales exports on your device, outside the repository and synced folders. Use fictional sales in public examples.

---

## Validation

| Run | Score | Verdict |
|-----|-------|---------|
| Trinity Run 1 (Full Platform) | 8.0/10 | PROCEED |
| Trinity Run 2 (Prototype-First) | 8.4/10 | STRONGLY PROCEED |
| CS Deep-Dive (v1.2 Calculator) | 8.5/10 | PROCEED, 0 vulnerabilities |

---

## Why This Matters

Indonesia and Malaysia together constitute 85% of the world's palm oil supply. In 2024, Malaysia's CPO average price hit RM 4,179.50/tonne, with total export earnings surging to RM 109.39 billion. There are **500,000+ smallholder farmers** who check CPO prices daily — yet there's no clean, open-source, mobile-friendly tool for them.

SawitSense fills that gap.

---

## License

MIT License. See [LICENSE](LICENSE).

**Sawit Kita, Harga Kita.**
