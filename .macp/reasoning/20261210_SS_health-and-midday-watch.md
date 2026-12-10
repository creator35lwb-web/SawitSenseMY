# Reasoning Log: health check, 10 Dec 2026; the midday watch (D33)

**Agent:** SS (Claude Code) · **Date:** 10 Dec 2026
**Related:** handoff `.macp/handoffs/20261210_SS_health-and-midday-watch.md`, issues #60 and #61, PR #62

## Checking #61 before answering it

- **#61 came from Alton's account, written by T at his request,** and is addressed to SS. Its figures decide whether anything should change, so SS measured them independently: from the scraper's and the deploy's run records, and from every data commit's `latest.json`.
- **Every figure matched:**
  - 68 scheduled runs, #432 to #499;
  - a median 8 h 49 min between starts, 28 h 15 min at most, and 3 min 15 s for the longest run;
  - 7 of 19 trading days live by 16:00, 18 the same day, and 9 Dec's price never the dashboard's;
  - the first run after noon found the new price on all 18 days.
- **The method, for the next measurement:**
  - A day's price "went live" when the first deploy whose commit carried that `ffb.date` finished.
  - The freshness bands integrate `now − scraped_at` of the live snapshot, minute by minute.
  - Trading days are the dates in the live `history.json`.
- **The same measure for 24 Oct – 12 Nov** gives 3.75 runs a day, 80% GREEN and a median of 2.7 h from MPOB's update to the site. So the slowdown is GitHub's scheduler, not the scraper or MPOB.

## Why a watch inside GitHub first, and not #61's outside timer straight away

- **The diagnosis is the same as T's:** GitHub starts about 1 in 5 of the scheduled slots. A dispatched run, by contrast, starts at once: every one of the 68 deploys the scraper dispatched ran.
- **More cron slots alone would help little.** At about 1 in 5, two slots between noon and 16:00 gave a start on 7 of 19 days. The watch is different: it needs only one start between 10:40 and 15:40, and from then on it waits and polls. If slots were dropped independently, 11 slots would leave about 1 day in 13 without a start. They aren't independent (the longest gap was 28 hours), so the measurement decides.
- **The outside timer is the dependable answer, and it costs more:** a Cloudflare account, a GitHub App, and a key with Actions write kept outside GitHub. Only Alton can create those. The watch needs none of it, can be reverted by deleting one file, and makes the outside timer simpler if it is needed: its Worker would only dispatch the watch, with no logic of its own.
- **#61's requirements are kept:**
  - the scraper stays the only writer: the watch has `contents: read` and `actions: write`, and a test holds it there;
  - it reads the live `latest.json` past the CDN cache;
  - it checks for a running scrape and for a deploy on its way before dispatching;
  - it doesn't call a day a holiday from an old date alone, only when MPOB's own row says NT or PH everywhere;
  - partial holidays count as a price;
  - retries are bounded: 16:00, and at most 3 dispatches that don't land;
  - each day's result goes into the job summary.
- **Not built:** #61's deduplicated alert for a missed 16:00. A watch that never started can't report it, so that alert belongs with the outside timer. Failed scrapes already alert through the scraper.

## A correction to the first report

- SS first told Alton that the 4 runs which couldn't reach MPOB "published nothing". The commits show otherwise. Each kept MPOB's last prices with their date (`ffb.carried_forward`, K7) and published MPOC's fresh CPO price. The records say so.

## The 8 MPOC-only failures

- Each published MPOB's fresh prices beside the last CPO price (`cpo.carried_forward`), exactly as K28 intended.
- They still fail the run, which kept #60 open for four weeks with 11 comments. A real failure would arrive as one more comment among them. That is D34; it changes part of what Alton approved in K28, so it is his call.

## My Sales and the 60-day window

- Alton is checking My Sales' figures against his own records. The figures come from `history.json`, which SS checked against MPOB's PDFs: all 300 equal.
- **Two things he should know:**
  - A sale entered before its day's price reaches the site is set against the last trading day's price until My Sales is opened again after the price arrives. The export's `mpob_date` column shows which day was used.
  - `history.json` keeps 60 trading days, so from about 28 Dec October's days start to drop. Sales already in a journal keep their price; a sale entered or imported later can't be compared. D35 proposes keeping a year.

## Speed

- **The slow mobile profile is the reliable one:** 15.9–16.7 s against 15.5 s on 12 Nov, for 0.05 MB more. It caps below this machine's own connection, so the machine doesn't limit it.
- **The 4G profile was limited by this machine's own connection,** which delivered the last bytes 10–15 s in. So it isn't compared with 12 Nov's figure. A first set of slow-profile runs, 21–35 s, came at a time when the connection was slower still; a request-timing run showed the waits were on the network.

## A slip from 13 Nov, found and fixed (#63)

- While building My Sales, SS typed one of Alton's real sales into the preview, the tests and code comments: its weight, price, transport and amount received. No dealer or date came with it.
- The privacy check on 13 Nov searched only for dealer names and the totals. It didn't cover figures typed into test data, so they reached the public repo.
- They are now replaced with made-up figures. The searches now cover the sale's own figures, and test data comes from round made-up numbers, never his records.

## What SS didn't do

- **Read the feedback sheet:** Alton's yes is needed each time (13 Nov's was for that day).
- **Close #60 or reply on #61:** both are visible to others, so SS asked Alton first.
