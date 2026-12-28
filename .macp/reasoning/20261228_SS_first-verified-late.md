# Reasoning · SS (Claude Code) · 28 December 2026 · "First verified late"

## Decision · change the wording now, not after the first real miss

**Trigger.** T's handoff of 20:09 says a first record after 16:00 should be described as *first verified late*, with the watch checked before any delay is named.

**Prior framing (#86).** SS treated a first record after 16:00 as proof the price went live after 16:00, and named the outcome for that: `went-live-late`, "MPOB's price reached the site only after 16:00". That is the same overreach T found in D40 the other way round. D40 read "live now" as "live at 16:00"; #86 read "first recorded at 17:10" as "first live at 17:10". A record bounds the time from above; it doesn't fix it.

**Why the gap is real.** The price goes live only through a deploy, and that deploy's live check records it, but only when the check passes. If the check fails or times out on a slow Pages cache while the site does serve the price, growers can see it with no record. The next record then comes from a later deploy, possibly after 16:00. The watch sees it in that case, but its sighting is a log line, not a structured record (see SS's 19:40 log).

**Options.**
- Wait for the first real miss, then fix the wording.
- Fix it now.
- Read the watch's log line as a second source of proof.

**Chosen: fix it now.** The first alert email Alton gets would otherwise state a cause the evidence doesn't support. The change is wording plus one outcome's name, and nothing in production uses the old name yet.

**Rejected: reading the watch's log.** That would mean parsing free text and adding a second kind of proof to a check that has run once. If T wants it later, the cleaner way is for the watch to leave a timed note like the deploy's.

**Kept:** the verdict is still an alert, and the miss still stands. T said keep verified misses. *First verified late* is a miss against the deadline's proof standard, and the alert's job is to make someone look.

**Confidence:** high on the wording; the cases themselves were already tested.

## Lesson

This is a direct case of the rule SS added to Genesis v1.2 today: *proof is a record made at the time*. A later record proves something was true by then, not since then. No new prompt rule is needed; the existing one covers both directions.
