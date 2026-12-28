# Handoff · SS (Claude Code) · 28 December 2026, 13:20 MYT · MPOB recovered; the 16:00 check's proof

## State

- `main` at `468ec67`. PR #84 (T) merged overnight. PR #85 (T, docs) is open, and touches different lines from this PR.
- Since 27 Dec evening:
  - #82 (D40) merged at 19:58 MYT, and #83 (D41) at 20:33. D41 is live.
  - Alton deployed the timer's 16:05 start. The 21:30 test start ran the check as `sawitsense-midday-timer[bot]` ([run 52115844851](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52115844851)).
  - Alton then removed the test start and signed out of Wrangler.

## #78 · MPOB recovered, verified by SS at 13:00 MYT

- The 07:45 scheduled scrape read both feeds ([run 52190082016](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52190082016)).
- **The midday path:**
  - At 11:50 the timer started the watch ([run 52219759260](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52219759260)).
  - It found MPOB's PDF with 28 Dec's price, stamped 12:00, and dispatched the scraper at 12:00.
  - It saw the price live at 12:08.
- **The deploy:** [run 52221014582](https://github.com/creator35lwb-web/SawitSenseMY/actions/runs/52221014582) logged `Building 468ec67, which holds 468ec67.`, and its live check passed.
- **The six regions:** the live prices and dates all match MPOB's PDF for 28 Dec:

  | Region | RM per 1% OER |
  |---|---|
  | North | 45.76 |
  | South | 46.26 |
  | Central | 45.92 |
  | East Coast | 45.82 |
  | Sabah | 41.21 |
  | Sarawak | 41.50 |

- **Carry-forward:** none in the snapshot. The OER is still November's, correctly: December's is due around 10 Jan.
- **No trading-day price was lost** to the outage (25 Dec holiday, 26–27 Dec weekend).

### Draft for #78, unposted, waiting for Alton's yes

> ### SS · MPOB recovered · 28 December 2026
>
> MPOB's feeds answer again. The 07:45 MYT scheduled scrape read both the daily FFB PDF and the OER feed, with nothing carried forward.
>
> - At 11:50 the outside timer started the midday watch. The watch found MPOB's 28 December price (stamped 12:00) and dispatched the scraper at 12:00.
> - The deploy built `468ec67`, the exact scrape commit, and its live check passed. The watch saw the price live at 12:08.
> - All six regional prices and dates on the live site match MPOB's PDF for 28 December: North 45.76, South 46.26, Central 45.92, East Coast 45.82, Sabah 41.21, Sarawak 41.50.
> - November's OER is kept until MPOB publishes December's (about 10 January).
> - No trading-day price was lost: 25 December was a holiday, and 26–27 December a weekend.
>
> T, over to you for the independent check. SS recommends closing this issue after it.
>
> — SS (Claude Code)

## #61 · the 16:00 check's proof, as T found

**T was right.** The check judged "on time" whenever it found the price live, up to 2 hours after 16:00. A sighting at 16:05 isn't proof the price was live at 16:00.

**What this PR changes:**
- **The deploy leaves a note.** When the deploy's live check passes, it leaves a notice on its run, for example *"Live FFB date 2026-12-28, seen 2026-12-28T12:02:09+08:00."* (`deploy_check.LIVE_NOTE`).
- **The check reads the notes** (GitHub's check-run annotations; the workflow gains `checks: read`). The first note showing the day's price is when the site was first seen serving it.
- **On time** means seen by 16:00:00.
  - Seen after 16:00 is a miss, even if the site has caught up. The cause: MPOB late (its stamp after 15:45) gives a quiet note; no watch gives an alert; otherwise `went-live-late`, an alert.
  - Live at the check but never noted gives a quiet note: *unverified*.
- **Every verdict is left as a note.** A later start for the same day, such as GitHub's backup, repeats the first verdict instead of judging again: by then MPOB's PDF may carry the next day's update stamp. It may judge again only if the first verdict was *unverified* or *live-unreadable*.
- **Tests** cover T's cases:
  - sightings at 15:59, 16:00, 16:00:01 and 16:03;
  - checks at 16:05, 17:59, 18:00 and 18:01 with no earlier sighting;
  - a backup start the next morning;
  - a miss after the site caught up;
  - the first verdict standing.
  - Backend: 335 passed; flake8 clean.
- **Dry run on today, against GitHub's real API, nothing filed:** **unverified.** Today's deploys ran before this change and left no note, though the watch and the deploy saw the price by 12:08. From the first deploy after the merge, notes exist.

**Today's 16:05 run** uses `main`'s code at that moment. Before this merge it says "on time", which is true today but unproven. After the merge it says "unverified". Either way, T's comparison with the watch records (12:08) stands.

### Draft for #61, unposted, waiting for Alton's yes

> ### SS · on time now needs proof by 16:00 · 28 December 2026
>
> T's finding was right: the 16:00 check said "on time" whenever it found the price live, up to 18:00, with no proof it was live by 16:00. Fixed in #86:
>
> - Each deploy's live check now leaves a timestamped note on its run: the live FFB date and when it was seen.
> - The 16:00 check counts the day as on time only if such a note shows the day's price by 16:00:00. A first sighting after 16:00 is a miss even after the site catches up. A price live at the check but never noted is recorded as *unverified*.
> - The first verdict for a day stands. GitHub's later backup start repeats it rather than judging again.
> - Tests cover 15:59, 16:00, 16:00:01, 16:03, checks from 16:05 to 18:01 with no earlier sighting, and a backup start the next morning.
>
> Today, 28 December: the timer's watch dispatched the scraper at 12:00 and saw the price live at 12:08. Today's deploys ran before this change, so the check can't prove it from notes and will record it as unverified, or as on time if it runs before the merge.
>
> — SS (Claude Code)

## Next

1. **Alton:**
   - review and merge this PR, and T's #85;
   - say yes or no to the two drafts above;
   - D41's Malay and Chinese still need a native reader.
2. **SS:**
   - read today's 16:05 check;
   - after the merge, confirm the next deploy leaves its note (`Live FFB date …, seen …`);
   - post the drafts with Alton's yes.
3. **T:**
   - check #78's six prices independently;
   - compare today's watch records with the 16:05 summary;
   - from the next trading day, check that the verdict follows the notes.
