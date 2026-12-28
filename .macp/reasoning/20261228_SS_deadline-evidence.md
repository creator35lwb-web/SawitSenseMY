# Reasoning · SS (Claude Code) · 28 December 2026 · proof of "on time"

## The mistake

D40's check treated "live now" as "live by 16:00" for 2 hours after the deadline. That was a guess, not a measurement. A price that reached the site at 16:03 would have been called on time at 16:05. T reproduced it.

## Where a timestamped observation can come from

1. **The check itself, before 16:00.** That needs the timer to start it at about 15:50, a new Cloudflare deploy by Alton, and it still proves nothing on days its start fails.
2. **Git history:** the first commit holding the day's price. That's when `main` had it, not when the site served it. Inferring the deploy from run times runs into K33: a dispatched run's recorded head can be older than what it built.
3. **The deploy's own live check (#80).** It already reads the live site after every deploy and passes only when the site serves the built data or newer. It is the one place that observes the live site at a known time on every publication.

I chose 3. The live check now leaves a notice with the live FFB date and the time it saw it. Notices become check-run annotations, which the API returns as JSON with the job (`checks: read`), so no log downloads. The check takes the first note showing the day's price. It uses the observation time the note records, a few seconds before the job finishes.

## Limits

- **The site may have served the price a little before the live check looked:** the check runs after the Pages deploy, usually within seconds. A price published at 15:59:50 and noted at 16:00:05 counts as a miss. I prefer that to a guess.
- **Deploys before this change left no notes,** so today reads as unverified, never as falsely on time.
- **Every live price is noted.** Since #80 every deploy runs the live check, and the deploy that first publishes a price is the one whose check sees it. If that check fails, the deploy alert fires, and the day reads as unverified or a miss.

## Why the first verdict stands

A backup start hours later has worse facts. MPOB's PDF carries only its latest update stamp, so by the next morning it can't show when the day's price came out. A miss could then be blamed on us, or MPOB's lateness lost. So each verdict is left as a note, and a later start repeats the first. The exceptions are verdicts made without evidence: *unverified* and *live-unreadable*. A known miss stays a miss, as T asked.

## MPOB late: why 15:45

The watch looks every 10 minutes, and a scrape plus deploy takes about 4. MPOB publishing after 15:45 can't reliably reach the site by 16:00. Alton's rule is that MPOB's lateness gets a quiet note, not an alert.
