"""The deploy builds what the scraper pushed, and the live site shows it (K33).

On 21 Dec 2026 the scraper pushed MPOB's new price at 12:01:12 MYT and
dispatched the deploy 3 seconds later. GitHub recorded that dispatch against
the previous head of main, and the checkout built the dispatch's own revision,
so the deploy succeeded with 18 Dec's prices. The site showed the new price at
13:29, after the next scheduled scrape. The same happened on 11 Nov: 2 of the
250 deploys the scraper dispatched from 15 Oct to 27 Dec.

Two checks, run by deploy_web.yml:

  revision  Before building: main's head must hold the commit the scraper
            pushed. If it doesn't yet, fetch main again, a bounded number of
            times. A newer commit on top is built as it is, never rolled back.
            Each fetch resets the checkout to main, so run it only in the
            workflow's own checkout, never in a working copy.
  live      After deploying: the live latest.json must be the snapshot just
            built, or a newer one. Checked a bounded number of times, since
            GitHub Pages takes a little while to serve a new deploy.

Exit code 0 when the check passes, 1 when a mismatch remains (the workflow's
alert step then files or comments on a deploy-alert issue).

Standard library only, so the deploy installs nothing for it.

Author: SS (Claude Code), Dec 2026
"""

import argparse
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from typing import Callable

from monitor.live_freshness import LIVE_LATEST_URL, fetch_live_snapshot

REVISION_TRIES = 6
REVISION_WAIT = 10  # seconds between fetches of main
LIVE_TRIES = 12
LIVE_WAIT = 30      # seconds between looks at the live site: up to 6 minutes in all
MYT = timezone(timedelta(hours=8))
# Left on the run as a notice once the live check passes: the 16:00 check
# (deadline.py, D40) reads it as timestamped proof of what the site served.
LIVE_NOTE = "Live FFB date {date}, seen {seen}."


def wait_for_revision(contains: Callable[[], bool], refresh: Callable[[], None],
                      tries: int = REVISION_TRIES, wait: float = REVISION_WAIT,
                      sleep: Callable[[float], None] = time.sleep) -> bool:
    """True once the checkout holds the expected commit; False after `tries` fetches."""
    for attempt in range(tries + 1):
        if contains():
            return True
        if attempt < tries:
            sleep(wait)
            refresh()
    return False


def _when(scraped_at: str) -> datetime:
    return datetime.fromisoformat(scraped_at)


def verify_live(built: str, fetch: Callable[[], dict], tries: int = LIVE_TRIES,
                wait: float = LIVE_WAIT, sleep: Callable[[float], None] = time.sleep,
                report: Callable[[str], None] = print,
                now: Callable[[], datetime] = lambda: datetime.now(MYT)) -> bool:
    """True once the live snapshot was scraped at `built` or later; False after `tries` looks.
    On success it also notes the live FFB date and when it was seen (LIVE_NOTE)."""
    target = _when(built)
    seen = "nothing"
    for attempt in range(tries):
        if attempt:
            sleep(wait)
        try:
            snapshot = fetch()
            seen_at = now()
            live = snapshot.get("scraped_at", "")
            if _when(live) >= target:
                report(f"The live site serves the snapshot scraped at {live} (built: {built}).")
                ffb_date = (snapshot.get("ffb") or {}).get("date")
                if isinstance(ffb_date, str) and len(ffb_date) == 10:
                    note = LIVE_NOTE.format(date=ffb_date, seen=seen_at.isoformat(timespec="seconds"))
                    report(f"::notice title=Live check::{note}")
                return True
            seen = live
        except (OSError, ValueError, TypeError) as e:  # unreachable, bad JSON, or no scraped_at
            seen = f"no readable snapshot ({type(e).__name__})"
    report(f"::error::After {tries} looks the live site still serves {seen}, "
           f"not the snapshot this deploy built ({built}).")
    return False


# ---- the git side, against the workflow's checkout ----

def _git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, text=True)


def _holds(revision: str) -> Callable[[], bool]:
    return lambda: _git("merge-base", "--is-ancestor", revision, "HEAD").returncode == 0


def _refetch_main() -> None:
    if _git("fetch", "--quiet", "--depth=50", "origin", "main").returncode == 0:
        _git("reset", "--quiet", "--hard", "FETCH_HEAD")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    sub = parser.add_subparsers(dest="check", required=True)
    rev = sub.add_parser("revision", help="the checkout holds the commit the scraper pushed")
    rev.add_argument("expected", help="the commit the scraper pushed")
    live = sub.add_parser("live", help="the live site serves the snapshot just built, or a newer one")
    live.add_argument("built", help="scraped_at of the latest.json this deploy built")
    args = parser.parse_args(argv)

    if args.check == "revision":
        if wait_for_revision(_holds(args.expected), _refetch_main, REVISION_TRIES, REVISION_WAIT):
            head = _git("rev-parse", "HEAD").stdout.strip()
            print(f"Building {head[:7]}, which holds {args.expected[:7]}.")
            return 0
        print(f"::error::main still doesn't hold {args.expected[:7]} after {REVISION_TRIES} fetches; "
              "not deploying an older revision.")
        return 1
    print(f"Checking {LIVE_LATEST_URL}")
    return 0 if verify_live(args.built, fetch_live_snapshot, LIVE_TRIES, LIVE_WAIT) else 1


if __name__ == "__main__":
    sys.exit(main())
