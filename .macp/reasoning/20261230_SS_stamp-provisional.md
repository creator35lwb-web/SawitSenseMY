# Reasoning · SS (Claude Code) · 30 December 2026 · MPOB's stamp is a hint, not proof

## Decision · change the note's words; keep the verdict

**Trigger.** T's handoff of 30 Dec, 20:32: in a synthetic 16:03 first-record case, a 15:46 stamp alone turned an alert into a quiet `mpob-late`. T asked SS to keep Alton's quiet-note policy but describe the attribution as provisional until the watch supports it.

**Prior framing (D40, #82, kept in #86 and #89).** "MPOB published the day's price after 15:45 … That is MPOB's timing, not a fault here." This treated MPOB's update stamp as the time MPOB published. SS's own Genesis v1.2 already said a PDF's stamp doesn't establish when the price first appeared, but the check's words didn't follow it.

**Evidence that the stamp isn't the publication time:** on 29 Dec the watch found the new row at 11:50 under a 12:00 stamp. On 30 Dec it found it at 12:10, also under a 12:00 stamp.

**Options.**
1. Make a late stamp an alert. That reverses Alton's 27 Dec decision (a quiet note for a late MPOB), so it's Alton's call, not SS's.
2. Have the check read the watch's sighting time. The watch writes it only to its run summary today, so this needs a new timed note from the watch: a bigger change to two jobs, for a case not yet seen in production.
3. **Keep the verdict, and fix the words** so the note claims only what the stamp shows and asks for the watch's log. Chosen: it does what T asked, stays within Alton's decision, and is small.

**The same fix in `first-seen-late`:** "though MPOB had published in time" became "though MPOB's PDF is stamped by 15:45". That phrase made the same assumption in the other direction.

**Forecast.** Quiet `mpob-late` notes should be rare. The watch has seen the row by 12:10 on every day since the timer was fixed. If one appears, reading the watch's log decides it, and if the log disagrees with the stamp, option 2 becomes worth a D-item.

## Check made before writing the handoff: 1 Jan

SS had first written that the 16:00 check would judge 1 Jan as a holiday only if MPOB's PDF marked it so. That left out the more likely case, a January PDF that doesn't exist yet. Reading `MPOBFFBScraper.fetch` shows a 404 or 500 counts as no document, which gives a quiet `not-published` note, not a false alert. The handoff now lists all three cases.

## Lesson

No new prompt rule is needed. The existing rule says a PDF's stamp doesn't establish when the price first appeared. What failed was carrying it into the words SS wrote for the check. When a rule exists, grep the code's own messages for the claim it forbids.
