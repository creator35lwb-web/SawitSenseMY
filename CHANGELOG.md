# Changelog

All notable changes to SawitSense MY will be documented in this file.

Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- **The dashboard says why MPOB's price is from an earlier day** (D41). Below the price's date, one line, in the reader's language, whenever it isn't today's in Malaysia: MPOB publishes none at weekends; it publishes at about noon (before 12:30 MYT); MPOB's website can't be read and these are its last prices; or it hasn't published yet, or today is a public holiday. The app can't tell those last two apart, so it names both.
- **A 16:00 check** (D40, #61). Nobody was told when MPOB's price missed 16:00 MYT, and on a day no watch started nothing recorded anything. At 16:05 on weekdays, `deadline_check.yml` reads the live site, `main` and MPOB's PDF, and checks whether a watch started that day.
  - On time, or a day MPOB marks as a holiday in every region: nothing to say.
  - MPOB published late, or MPOB is down and the scraper's alert is already open: a quiet note on the run, for audits; no email.
  - Anything else (no watch started, the scrape or the deploy didn't land, the site or MPOB unreadable): one `deadline-alert` issue for the day, naming the step that failed, which emails Alton.
  - The outside timer starts it, and GitHub's schedule starts it too; the second start of a day finds the issue and adds nothing. It only reads, and files that issue.
- **An outside timer starts the midday watch** (D37, #61). On 11 Dec 2026, the watch's first weekday, GitHub ran none of its 11 scheduled starts. A Cloudflare Worker (`timer/`) now asks GitHub to start the watch at 11:50 and 13:50 MYT on weekdays, and a run started that way begins at once. GitHub's own schedule stays as a backup. It works since 16 Dec 2026 (`timer/README.md`).
  - It only starts the watch on `main`. It signs in as a GitHub App limited to this repository's Actions, and has no web page.
  - Its key is a Cloudflare secret, never a file in the repository.

### Changed
- **MPOB's noon price reaches the site sooner** (D33, #61). GitHub started only 68 of the scraper's 320 scheduled slots from 14 Nov to 10 Dec 2026, so MPOB's noon price was live by 16:00 on 7 of 19 trading days, though the first run after noon always found it. A new midday watch (`.github/workflows/midday_watch.yml`) needs only one start between 10:40 and 15:40 MYT on a weekday. It then checks every 10 minutes and dispatches the scraper as soon as MPOB's PDF has a newer price than the site. A dispatched run starts at once. The scraper stays the only writer; the watch only reads and dispatches.
- **MPOC's bot check no longer raises the scraper alert** (D34). Since K28 a run that can't read MPOC still publishes MPOB's prices and keeps the last CPO price with its date. From 14 Nov to 10 Dec 2026 that still failed 8 runs and kept the alert issue open for four weeks, though MPOC was never unread for more than 18 hours. Now such a run passes, with a note on the run. If MPOC goes unread for more than 3 days, its page may have changed for good, so the alert is raised. Anything that stops MPOB's prices still raises it at once.
- **A year of MPOB's prices for My Sales** (D35). `history.json` now keeps MPOB's prices for the last 260 trading days instead of 60. A sale entered or imported months later can then still be set against its own day's price. The CPO history stays at 60 days, and the History tab still shows the last 30. At a full year the file is about 60 KB, about 6 KB as sent.

### Fixed
- **The 16:00 check treats MPOB's PDF stamp as a hint, not proof** (#61, T's review of 30 Dec). A stamp after 15:45 still gives a quiet note rather than an alert, as Alton decided. The note now says the stamp doesn't show when the row appeared, and asks for the midday watch's log before calling it MPOB's delay. On 29 Dec the row was in MPOB's PDF at 11:50 under a 12:00 stamp. The late-record alert also says "stamped by 15:45" rather than "published in time".
- **The 16:00 check says "first verified late", not "went live late"** (#61, T's review of 28 Dec). A first live record after 16:00 only bounds when the price was live: it may have been live earlier with no record. The outcome is now `first-seen-late`, and its alert sends the reader to the midday watch's log before calling it a delay. The alert's title and first line now say the price *wasn't verified* on the site by 16:00.
- **The 16:00 check now proves "on time"** (#61, found by T on 28 Dec). It said "on time" whenever it found MPOB's price live, up to two hours after 16:00, without proof the price was live by 16:00. Each deploy's live check now leaves a timestamped note of the live FFB date, and the check counts the day as on time only if a note shows the day's price by 16:00:00. A first sighting after 16:00 is a miss, even once the site catches up. A price live at the check but never noted is recorded as unverified. The first verdict for a day stands; a later backup start repeats it.
- **A deploy no longer publishes older prices than the scraper pushed** (K33). On 21 Dec 2026 the scraper pushed MPOB's new price at 12:01 MYT and started the deploy 3 seconds later. GitHub recorded that start against the previous version of `main`, so the deploy succeeded with 18 Dec's prices, and the new price showed only at 13:29. The same happened on 11 Nov: 2 of the 250 deploys the scraper started from 15 Oct. The deploy now builds the newest `main` and checks that it holds the commit the scraper pushed, fetching again for up to a minute; a newer commit is kept, never rolled back. After deploying, it checks that the live site serves that data or newer, for up to 6 minutes. Either mismatch fails the deploy and raises the deploy alert.
- **MPOB no longer refuses the scraper's machine** (D38, #73). On 28 Oct 2026 GitHub began running its ordinary Linux machines on Amazon's cloud as well as Microsoft's, and MPOB refuses connections from Amazon's. From 14 Nov to 16 Dec it refused 11 of the scraper's 40 runs there, including the last 8, and none of the 42 on Microsoft's, so some days' prices came late. MPOC's bot check also met 10 of those 40 runs, against 2 of the 42. The scraper and the midday watch now run on GitHub's ARM machines, which have only been seen on Microsoft's cloud. CI tests the backend on the same machine type.
- **The outside timer starts** (D37). None of its 6 starts from 14 to 16 Dec reached GitHub. Its entry file also exported four names for the tests, and Cloudflare's runtime refuses to start a Worker like that. The entry file now exports only its handler, and a test keeps it so. The key pasted into Cloudflare wasn't the whole file either: a new one went there straight from its file, and at its next start, on 16 Dec at 20:45 MYT, the timer started the watch.

## [0.8.0] - 2026-11-13

### Added
- **An offer measured against your own usual** (D30). When My Sales holds at least three sales that can be compared with MPOB's price, the calculator's result adds two lines: what OER your last sales paid for on average (the newest ten, by weight), and how many RM a tonne the offer sits above or below that at the price per 1% OER in use. With a region chosen, only sales in that region count.
  - It is read from the journal on the phone, in the phone. Nothing is sent.
  - No dealer margin is published (D23), so the yardstick is what dealers have in fact paid this reader.

### Security
- `soupsieve` 4.1 in the scraper's lock file, for GHSA-mmhr-3c5m-f64f (#57). The scraper never used the affected feature.

## [0.7.0] - 2026-11-13

### Added
- **My Sales, a journal of the reader's own sales** (D29), as a fourth tab, in EN, BM and 中文.
  - Each sale holds its date, region, weight, price, any transport the dealer took off, the OER on the receipt if there is one, and a letter for the dealer.
  - Each sale is set against MPOB's price for its region and day (the last trading day's, for a weekend): what was kept per tonne, the OER that price paid for, and the gap to the mill-gate value when the receipt names an OER. MPOB's price is kept with the sale, so it can still be compared after that day has left the app's history.
  - Totals for the whole journal and for each month.
- **Export and Import.** Export saves the journal as a CSV file that opens in Excel or Google Sheets; Import reads such a file back and adds the sales that aren't there already. The format is in the README.

### Privacy
- The journal is kept in the browser's storage on the reader's phone (`sawitsense.journal`) and nowhere else. SawitSense has no server and never receives it; it leaves the phone only as a file the reader exports.
- No dealer's name is kept: a sale may carry a letter, A to F, and anything else is dropped when a sale is read.
- `AGENTS.md` now lists the two things the app may keep in browser storage, the language and the journal, and the rules for the journal.

## [0.6.0] - 2026-11-13

### Added
- **Compare dealers' offers on equal terms** (D27). The calculator gains two things:
  - an optional field, "Transport taken off (RM/tonne)". Some dealers quote a price and then take transport off; others quote it with transport inside. When the field is filled, the verdict, the gap and the target use what the reader keeps, and the result shows the sum ("RM 790 less RM 25 transport = RM 765 a tonne");
  - a line that turns any price into one number: the OER it pays for at the price per 1% OER ("This price pays for 16.0% OER", with the sum beneath it). It doesn't depend on the OER a dealer names, so two offers can be compared by it. When a region is chosen, MPOB's average OER for mills there is shown beside it, with its month.
- **"Before you accept a price: 4 checks"** (D31), a short guide opened from the calculator, in EN, BM and 中文: whether transport is inside the price; that the OER a dealer names is an offer; asking a second dealer the same day; and watching whether MPOB's price has moved. It comes from one grower's receipts over a month and says so. It names no dealer and gives no figure for what a dealer should pay (D23).

## [0.5.0] - 2026-11-12

### Added
- **MPOB's price history, by region** (D26). The History tab now opens on MPOB's daily price per 1% OER for a region over the last 30 days, with a chip for each region, a chart, and a table of every trading day with its change from the day before. The CPO history is one tap away. Until now the tab showed MPOC's CPO price only, which ended days before the dashboard's prices whenever MPOC was behind.
- `history.json` gains `ffb_days`: MPOB's price for each region on each trading day, read from the same monthly PDF as the daily prices. A day MPOB adds or corrects later is picked up on the next run.

### Changed
- **A repeat failure is reported again** (D25). Each workflow's alert step skipped filing while an alert issue of its kind was open, so a later failure told nobody. On 10 Nov the scraper failed while the alert from 7 Nov was still open. Now the step adds a comment to the open issue, with the run's link, in all five workflows: scraper, deploy, freshness, feedback form and vulnerability.

### Fixed
- **MPOC can no longer hold back MPOB's prices** (K28). A run that couldn't read MPOC's CPO price published nothing, a rule from when the prices were made from CPO. Since v0.4.0 the prices are MPOB's own, but MPOC still decided whether they went out. On 10 Nov MPOC answered with a bot check at 12:04 MYT, and MPOB's prices for the day reached the site 8.5 hours after MPOB's update. Now:
  - a run that read MPOB's prices publishes them, beside the last CPO price and its date (`cpo.carried_forward` in the open data);
  - the run still raises its alert, so MPOC's trouble is reported;
  - a run that read neither MPOC nor MPOB publishes nothing, as before, and the last good prices stay up (K7).

## [0.4.2] - 2026-10-23

### Changed
- **When MPOB publishes** (D24). "Where do these prices come from?" now says that MPOB publishes at about noon on trading days, with no new price on Saturdays, Sundays or public holidays. On those days SawitSense shows the last trading day's price, with its date, so a reader on a Sunday knows why they see Friday's date.

### Fixed
- **MPOB's PDF link carries the date of the prices it backs** (K27). MPOB serves the whole month's summary at any day's address and names every day's file in a month the same. The link used the run's date, so in the morning, before MPOB's noon update, it already had the day's address and kept it after noon. A phone could then open an earlier copy, without the day MPOB had just added. Alton saw the PDF end on 22 Oct while the site showed 23 Oct.

## [0.4.1] - 2026-10-23

### Added
- **A target to negotiate towards** in the Fair Price calculator (D23). Smallholders mostly sell to licensed dealers, who pay below MPOB's mill-gate price. No dealer margin is published, so the target isn't a made-up margin:
  - it is the lowest offer within 5% of the mill-gate price (the verdict's green band), in whole ringgit, labelled as SawitSense's guide, not an MPOB figure;
  - with a price paid, the calculator says how much more a tonne would reach the target;
  - it also says what each 0.25% of OER is worth at the price, since grading is where an offer is often lost.
- With MPOB's price, the result is labelled "Mill-gate value of your fruit (MPOB)" instead of "Fair Price".

### Fixed
- The calculator showed a receipt's 17.25% OER as 17.3%; it now shows it as entered. 47.82 × 17.25 now gives RM 824.90, rounded as by hand, not RM 824.89.
- When MPOC serves its own bot check ("Please wait while your request is being verified") instead of prices, the scraper's log now says it "looks like a bot check", not only "0 tables". The page's text is still never logged (follow-up to K22, #43)
- **The start of each month.** MPOB's server answers HTTP 500 for a month it has no prices for yet, which the scraper took to mean MPOB was down. From 1 November every run would have raised a false alert until MPOB's first November price. Now (K26, #44):
  - in a month's first 7 days, the scraper uses last month's last prices;
  - later in a month, a month without prices still raises an alert;
  - a read older than the prices already shown never replaces them.

## [0.4.0] - 2026-10-23

### Changed
- **The prices are MPOB's own.** Each region's price per 1% OER is now MPOB's daily FFB reference price at the mill gate, read from MPOB's public daily PDF (D22, #40).
  - Until now SawitSense showed its own estimate, CPO × 0.01 × 0.93, the same for every region. Against MPOB's price over October it was 6–11% too low in Peninsular Malaysia and 1–6% too high in Sabah and Sarawak (K25).
  - The regions now differ, as MPOB's do, and choosing a region in the calculator changes the price.
- Each region card says "MPOB, at the mill gate" in the reader's language. Sarawak's adds MPOB's note that its price is for Miri and Bintulu. A region priced on an earlier day (a holiday there only) shows its own date
- "How is this calculated?" becomes "Where do these prices come from?", with MPOB's PDF and each region's MPOB average OER

### Added
- Under the prices, a dated link to MPOB's PDF, and a note that dealers usually pay less than the mill-gate price, for transport and their margin. The note also appears beside the Fair Price verdict
- "Latest from MPOB" links to MPOB's daily FFB reference prices (PDF), the one today's prices were read from (Alton's request)
- The scraper checks every figure it reads from MPOB. It warns when:
  - MPOB's latest price is over 6 days old;
  - a price is far from the CPO price;
  - MPOB's Sarawak note changes.

  If MPOB can't be read, the last prices stay up with their date

### Removed
- The CPO × 0.01 × 0.93 estimate (ADR-001's Track A). A snapshot from before the switch stays labelled indicative until MPOB's price replaces it

## [0.3.17] - 2026-10-23

### Added
- A weekly vulnerability watchdog for the 17 Python packages the scraper and CI install. Every Monday it checks each version pinned in `backend/requirements.lock` against the OSV database. On a hit it opens a `security-alert` issue with the advisory, its severity and the fixed version. It also runs on pull requests that change the lock file. Dependabot can't read that file (D17), so until now this check ran only in SS's sessions (D19, #36)

### Changed
- **Latest from MPOB** now only links to MPOB's news and press releases. It no longer says "These prices use MPOB's OER for Sep 2026, added on 12 Oct." Beside a fresh price that read as out of date, and the price per 1% OER doesn't use MPOB's OER. The OER month is still in "How is this calculated?", where it is used and can be checked. Raised by Alton (D20, K24, #38)

### Fixed
- When MPOB's servers don't answer, the scraper now finishes well within its 10-minute limit and still publishes MPOC's fresh price, with the last OER kept. On 21 Oct a run timed out and published nothing (K23, #35):
  - the OER lookup stops after the first month when the API doesn't answer, and gives up connecting in 10 s;
  - the legacy BEPI attempt waits 10 s at most.
- A scraper run that times out now raises an alert, like one that fails (K23, #35)
- When MPOC answers with a page that has no price table, the scraper fetches it again before giving up. A final miss logs the page's size, table count and kind, never its text (K22, #35)

### Security
- `certifi` 2026.10.19 for the scraper (GHSA-6q48-6c7w-9gw2, published 20 Oct 2026): older versions trusted a root CA whose intermediates' keys were compromised. Found by the OSV check; Dependabot can't read the hash-locked file (#34)

## [0.3.16] - 2026-10-17

### Added
- **Latest from MPOB** card on the dashboard, from the first reader feedback (D18, #31):
  - it says which MPOB OER month is in today's prices, and when it arrived, e.g. "These prices use MPOB's OER for Sep 2026, added on 12 Oct";
  - it links to MPOB's own pages: its daily palm oil news round-up and its press releases. SawitSense links to the news rather than copying it;
  - in EN, BM and 中文.
- The scraper records `oer.in_app_since`, the date each OER month first appeared in SawitSense, and keeps it until the next month arrives. September 2026 is dated 12 Oct, from its first data commit (#31)
- A daily feedback form watchdog. It opens the public form, without submitting, and checks that it is accepting responses, needs no sign-in, and still matches what the Feedback button sends (field IDs and option wording). If not, it opens a `feedback-alert` issue saying what to change. No change to the app (#30)

## [0.3.15] - 2026-10-09

### Fixed
- Region names on the price cards are no longer cut short on small phones ("Saraw…", "East …" at 360 px). The name now has its line to itself and the orange "Indicative" label sits beside the source below it (#28)

## [0.3.14] - 2026-10-09

### Added
- **Share** button beside Feedback, so readers can pass SawitSense on (#27):
  - on phones it opens the phone's own share sheet, with WhatsApp and whatever else the reader uses;
  - elsewhere it shows a panel: copy link, WhatsApp, Facebook, X, LinkedIn or email;
  - the shared link is the plain site address, with no tracking, and the message is in the reader's language;
  - there's no Telegram option, because SawitSense has no channel there.
- Link previews: the page now declares its preview image's size and alt text, its site name and a summary card, so chat apps show a reliable preview (#27)

## [0.3.13] - 2026-10-01

### Changed
- The workflows run on Ubuntu 24.04 instead of `ubuntu-latest`, which moves to Ubuntu 26 on 19 Oct 2026, and on the current versions of GitHub's actions. That ends the "Node.js 20 is deprecated" warning on every run. No change to the app (K20, #23)

## [0.3.12] - 2026-10-01

### Fixed
- The Feedback button now opens a short Google Form (owned by Alton), with the reader's choice selected and the app details filled in: version, language, and when the prices on screen were updated. No personal data is sent, and no sign-in is needed. It used to say "Thank you for your feedback!" while sending nothing (K17, D14, #22)

## [0.3.11] - 2026-10-01

### Changed
- Prices are checked every 2 hours, every day, instead of twice on weekdays. GitHub starts scheduled runs hours late, so mornings in Malaysia often showed out-of-date data. Weekends now stay up to date with the latest trading day's price (D13, #21)
- The freshness watchdog runs every 6 hours, every day. It alerts when no new data has arrived for a day; the limit was 4 days (#21)

### Added
- GitHub Discussions are open for ideas and questions, linked from the README (D16)

## [0.3.10] - 2026-10-01

### Fixed
- The page's language was reset to `en-US` as soon as the app started, so screen readers used English rules for BM and Chinese too. The app now tells Flutter the reader's language, and Flutter sets the page's `lang` (`en`, `ms`, `zh-Hans`) at start and on every change. The extra script from 0.3.9 is removed. Flutter's own built-in labels (Copy/Paste, menu tooltips) stay in English, as before (K19, #20)

### Added
- `docs/feedback-form.md`: the draft feedback form for D14. It has 3 questions with a star rating, asks for no personal data, and needs no sign-in (#20)

## [0.3.9] - 2026-10-01

### Fixed
- The page now declares its language: `en`, then the reader's language (`ms`, `zh-Hans`) at start and on every change, so screen readers use the right voice (K15, #19)

### Security
- The deploy workflow is read-only by default. Only the deploy job can write to GitHub Pages (K14, #19)
- The health monitor parses the failure count from `health.json` as a number before using or logging it, so a crafted file can't forge log lines (K16, #19)

## [0.3.8] - 2026-09-30

### Fixed
- The calculator's green verdict said "FAIR — within 5% of MPOB benchmark", in BM and 中文 too. While prices are indicative, the benchmark behind a region's price is SawitSense's estimate, not MPOB's (ADR-001). It now says "within 5% of benchmark", like the amber and red verdicts, and a test keeps verdicts from naming MPOB (K13, #17)

## [0.3.7] - 2026-09-30

### Added
- The app opens in the reader's language (D11, #16):
  - their last choice on that phone;
  - otherwise the phone's own language, if it's English, Malay or Chinese (any Chinese gets Simplified);
  - otherwise English.

  Before, every visit started in English. The choice is kept in the browser as `en`, `ms` or `zh`: that isn't personal data, and it never leaves the phone.

### Fixed
- At 360 px the dashboard title was cut off: "Daily Price Dash…" in English, "Papan Pemuka …" in BM. Long top-bar titles now shrink to fit, with no wording changes (#16)

## [0.3.6] - 2026-09-30

The Chinese strings were drafted by SS for review by a native reader (D10).

### Added
- Simplified Chinese (简体中文), the third language the ethical framework asks for. It uses the terms Malaysian Chinese readers see in the press: 原棕油 (CPO), 鲜果串 (FFB), 出油率 (OER), and 北马 / 中马 / 南马 for the regions. Dates read 2026年9月30日, and chart labels read 9月28日. Asides that are italic in English and BM stay upright, since Chinese has no italics. Characters load from Flutter's built-in Noto Sans SC fallback, about 400 KB the first time (#15)
- Language menu in the top bar (EN / BM / 中文) in place of the EN|BM toggle. It lists each language in its own script, so anyone can find theirs whichever language is showing (#15)

### Fixed
- The feedback dialog's "Close", the calculator's "Required" and "Invalid number", and the verdict badge's GREEN / AMBER / RED showed in English in every language. BM now shows Tutup, Wajib diisi, Nombor tidak sah and HIJAU / AMBAR / MERAH (#15)

## [0.3.5] - 2026-09-30

Checked on phone-sized screens (412 and 360 px) before merging, using the new CI preview build.

### Added
- Launch screen: the emblem, name, tagline and a loading bar show at once while the app loads, instead of a blank white page (#14)
- Right-sized icons: favicon (2 KB), iOS icon, PWA icons including a separate maskable icon that survives Android's circular crop, and an absolute share image for link previews. `frontend/tool/make_icons.py` derives them all from one master logo (#14)
- CI uploads each PR's web build as a 3-day preview artifact (#14)

### Fixed
- The top-bar logo was the whole 2048 px, 2.7 MB logo squeezed into a ~40 px white square. It is now the emblem alone on a rounded white badge, at 31 KB (#14)
- History chart:
  - Y-axis labels no longer collide ("5009" over "5000"); gridlines are round numbers (4600–5000)
  - Dates are spaced and read "28 Sep", with room for the latest one
  - The line no longer overshoots between days (#14)
- The History table shows every day in the window, not only the latest ten, with BM/EN headers (#14)

## [0.3.4] - 2026-09-30

### Changed
- The History tab loads one small `history.json` (about 4 KB, rewritten every run) instead of one request per day for 30 days. That was about 22 files plus 404s for weekends. It falls back to the per-day files if the index can't be read (#12)
- Scraper schedule moved from :30 to :13 past the hour to reduce GitHub's scheduling delays; runs had been starting 4–8 hours late (#12)

### Added
- CI builds the web app on every PR, so web-only compile errors are caught before merge (#12)

## [0.3.3] - 2026-09-30

### Fixed
- A failed data source no longer replaces the last good data (#11):
  - If there is no CPO price, nothing is published, and the last good snapshot stays live with its freshness badge ageing honestly.
  - If MPOB's OER is unavailable, the previous month's figures are carried forward, marked `carried_forward`, and an alert is raised.
- When legacy MPOB BEPI returns data, the log no longer claims it switched to the authoritative path; that isn't wired up yet (Track B) (#11)

## [0.3.2] - 2026-09-30

Every figure can now be checked against a public page, or recalculated by hand.

### Added
- Tappable source on the CPO card, opening MPOC's daily prices page, which shows the same settlement price (#10)
- "How is this calculated?" on the Dashboard and Calculator. It opens a panel with (#10):
  - the indicative price as a sum anyone can redo (e.g. RM 4664.00 × 0.01 × 0.93 = RM 43.38)
  - each region's MPOB OER, linked to MPOB's public OER page
  - a plain note that MPOB's official FFB Reference Price is licensee-only
- "Open data" link in the footer to every published price snapshot (#10)
- Data payload: `ffb.indicative_share_factor` and `oer.source_page_url`, so the figures can be checked (#10)

### Changed
- "Learn more (ADR-001)" opens the document instead of copying its link (#10)

### Fixed
- The six regional cards showed the same price per 1% OER with no explanation. The panel now explains that it comes from one national CPO price, and that regions differ by OER (#10)

## [0.3.1] - 2026-09-30

First release by SS (Claude Code). It makes the live site current, correct and honest about its data.

### Fixed
- Live site frozen on 21 May 2026 data: the scraper now dispatches the deploy after each data commit (#6)
- Failed data pushes are retried, then alert, instead of being dropped silently (#6)
- Sarawak's indicative OER was Sabah's: MPOB's state codes are 13 (Sabah) and 14 (Sarawak) (#7)
- The app no longer shows made-up prices when real data can't load. The History tab had been showing a synthetic series with no label (#9)
- A backend test that only passed while data was stale (#9)

### Added
- Data freshness badge on Dashboard and Calculator: GREEN/AMBER/RED with the age in words and the exact time (#9)
- Honest "prices can't be loaded" state with Try again; the Calculator asks for Price_1% instead of auto-filling (#9)
- Pull-request CI: backend tests + lint, Flutter analyze + tests, credential scan (#6)
- Deploy-failure alerts and a live-site freshness watchdog (#6)
- OER cross-check against MPOB's published totals, and a `warnings` list in the data payload (#7)
- `PROJECT_STATUS.md`, SS (Claude Code) Genesis, per-file handoffs and reasoning logs in `.macp/` (#8)
- Ethical framework v1.1: the Path C exception is recorded, and demo prices are banned (#9)

### Removed
- Firestore: never configured and never read by the app. Dependencies go from 46 to 17 hash-locked packages (#9)
- Demo data (`demoSnapshot`, `demoHistory`) (#9)

### Changed
- Footer disclaimer no longer says prices come from MPOB BEPI (#9)

## [0.3.0] - 2026-05-21

Path C recovery after MPOB moved the Daily FFB Reference Price behind a licensee login (see ADR-001). Built by QQ (Perplexity).

### Changed
- Data sources: MPOC daily CPO settlement and MPOB Prestasi Sawit monthly OER replace the MPOB BEPI scraper (#1)
- Regional Price_1% is now an **indicative** value (`CPO × 0.01 × 0.93`), labelled `is_indicative: true` (#1)

### Added
- Indicative-mode banner on Dashboard and Calculator, and an indicative chip on each region card, in EN and BM (#3)
- Auto-filed GitHub issue when a scheduled scrape fails (#1)
- ADR-001 and the QQ (Perplexity) Genesis Master Prompt v1.0 (#1, #2)

### Fixed
- Sarawak region card hidden behind the bottom navigation bar (#4)
- Attribution: Alton is the project's sole Human Orchestrator (#4)

## [0.2.1] - 2026-04-12

### Added
- SawitSense MY logo (palm frond + FFB + chart arrow) in Dashboard AppBar, browser favicon, PWA icon, OG share image, and README
- App version display in footer across all screens
- Social links: GitHub repo, X (@creator35lwb), LinkedIn (altonlee92)
- Visitor can report issues or give feedback via X DM or GitHub

### Fixed
- Deploy workflow now triggers on `backend/data/**` changes so real MPOB data auto-publishes to live site
- Flutter SDK version in CI matched to 3.41.6 (was 3.22.0, causing build failures)

## [0.2.0] - 2026-04-12

### Added
- **M1: Daily Price Dashboard** — CPO spot price card + 6 regional FFB Reference Prices (North, South, Central, East Coast, Sabah, Sarawak)
- **M2: Fair Price Calculator** — 3-input model (Region, OER%, optional Paid Price), GREEN/AMBER/RED verdict
- **M4: Price History Chart** — 30-day CPO spot price line chart (fl_chart)
- **BM/EN Language Toggle** — full Bahasa Malaysia + English (60+ strings)
- **Feedback Button** — 3 preset options (helpful / confusing / wrong price)
- Demo data fallback when real MPOB data unavailable
- GitHub Pages deployment workflow (auto-build on push)
- Riverpod state management + go_router navigation
- 15 unit tests for price models and verdict logic

### Tech Stack
- Flutter Web 3.41.6, Dart 3.11.4
- flutter_riverpod, go_router, fl_chart, google_fonts, http

## [0.1.0] - 2026-04-12

### Added
- **Backend MPOB BEPI Scraper** — Python scraper for CPO spot price + FFB regional prices
- **Commodities API Fallback** — backup data source when MPOB is unavailable
- **Firestore + JSON Writer** — dual-write to Firestore (primary) and local JSON (fallback)
- **Health Monitor** — consecutive failure tracking + Telegram alerts
- **GitHub Actions Cron** — 8:30am + 4:30pm MYT scraper schedule (Mon-Fri)
- **MACP v2.2 Protocol** — `.macp/` directory with agents, handoffs, validation, ethical framework
- **QQ Genesis Master Prompt v1.0** — CSO identity and session protocol
- 28 backend unit tests (all passing)
- Core formula: `Price/mt = Price_1% x Graded_OER%` (confirmed from PV-85935)

## [0.0.1] - 2026-04-12

### Added
- Initial repository setup
- README with Genesis Master Prompt v1.2
- LICENSE (MIT)

---

**Legend:**
- M1 = Daily Price Dashboard
- M2 = Fair Price Calculator
- M4 = Price History Chart
- M3 = My Sales Journal (planned)
- M5 = Dealer Transparency Map (planned)
