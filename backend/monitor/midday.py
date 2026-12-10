"""Midday price watch (D33, #61): MPOB's noon price on the live site by 16:00 MYT.

GitHub starts the scraper's scheduled runs late or not at all. From 14 Nov to
10 Dec 2026 it started 68 of the 320 slots, a median 8 h 49 min apart, and
MPOB's noon price was live by 16:00 on only 7 of 19 trading days, although
the first run after noon found the new price every time (#61). A dispatched
run starts at once: GitHub delays and drops scheduled runs, not dispatched
ones. So this watch needs only one start between late morning and 16:00. It
checks every 10 minutes and, as soon as MPOB's PDF has a newer price than the
site, dispatches the scraper, which stays the only writer.

Each check, in order:
  1. the live site already shows today's price              -> done for the day
  2. main has the newest price and the live site doesn't    -> its deploy is on the way: wait
  3. a scraper run is queued or running                     -> wait for it
  4. MPOB's PDF has a newer price than the site and main    -> dispatch the scraper
  5. MPOB marks today NT or PH in every region              -> done for the day
  6. otherwise MPOB hasn't published, or can't be read      -> check again later

Started after 16:00 or at a weekend, it checks once and stops. The job summary
records what happened each day, which is the measurement #61 asks for.

Exit code 0, or 1 when the scraper could not be dispatched.

Author: SS (Claude Code), Dec 2026
"""

import json
import logging
import os
import sys
import time as clock
import urllib.request
from dataclasses import dataclass, field
from datetime import date, datetime, time, timedelta
from typing import Callable, Optional

from monitor.live_freshness import fetch_live_snapshot
from scrapers.mpob_ffb import MYT, FFBParseError, MPOBFFBScraper, day_without_prices, parse_ffb_pdf

logger = logging.getLogger(__name__)

API = "https://api.github.com"
SCRAPER = "scraper_cron.yml"
LATEST_PATH = "backend/data/latest.json"
FIRST_CHECK = time(11, 55)    # MPOB updates its PDF at about noon
DEADLINE = time(16, 0)        # today's price on the site by 16:00 MYT (#61)
INTERVAL = timedelta(minutes=10)
AFTER_DISPATCH = timedelta(minutes=4)  # a scrape and its deploy take about 3 minutes
MAX_DISPATCHES = 3
ACTIVE = {"queued", "in_progress", "waiting", "requested", "pending"}


@dataclass
class Check:
    """What one look found. Dates are ISO days, e.g. "2026-12-10"; None when not known."""
    live: Optional[str] = None          # the live site's ffb.date
    main: Optional[str] = None          # main's ffb.date
    busy: bool = False                  # a scraper run is queued or running
    mpob: Optional[str] = None          # the newest priced day in MPOB's PDF
    mpob_status: str = "ok"             # ok | not-yet | no-prices-today | unreachable
    mpob_update: Optional[str] = None   # MPOB's "Last update" stamp


def decide(today: str, c: Check) -> str:
    """The next step: live, deploying, live-unknown, scraping, dispatch, holiday, unreachable or waiting."""
    if c.live == today:
        return "live"
    site = max((d for d in (c.live, c.main) if d), default="")
    newer_at_mpob = bool(c.mpob) and c.mpob > site
    if c.main and c.main > (c.live or "") and not newer_at_mpob:
        # main has the newest price: its deploy is on the way, or the live
        # site couldn't be read to tell.
        return "deploying" if c.live else "live-unknown"
    if c.busy:
        return "scraping"
    if newer_at_mpob:
        return "dispatch"
    if c.mpob_status == "no-prices-today":
        return "holiday"
    if c.mpob_status == "unreachable":
        return "unreachable"
    return "waiting"


@dataclass
class Record:
    """What the watch saw on one day, for the job summary."""
    day: str
    started: datetime
    watching: bool = True               # False: started after 16:00 or at a weekend, one check
    checks: int = 0
    mpob_failures: int = 0
    mpob_seen: Optional[datetime] = None
    mpob_update: Optional[str] = None
    dispatched: list = field(default_factory=list)
    dispatch_failed: bool = False
    live_at: Optional[datetime] = None
    outcome: str = ""


def _record_check(rec: Record, c: Check, t: datetime) -> str:
    """Count the check, note the first one at which MPOB's PDF had today's
    price, and log it. Returns the next step (see decide)."""
    rec.checks += 1
    rec.mpob_failures += c.mpob_status == "unreachable"
    if c.mpob == rec.day and rec.mpob_seen is None:
        rec.mpob_seen, rec.mpob_update = t, c.mpob_update
    step = decide(rec.day, c)
    logger.info(f"{t:%H:%M} MYT: live {c.live}, main {c.main}, scraper {'busy' if c.busy else 'idle'}, "
                f"MPOB {c.mpob} ({c.mpob_status}) -> {step}")
    return step


def _act(step: str, rec: Record, dispatch: Callable[[], bool], t: datetime) -> timedelta:
    """Dispatch the scraper if the step calls for it. Returns the wait before the next look."""
    if step == "dispatch":
        if len(rec.dispatched) >= MAX_DISPATCHES:
            logger.warning(f"The scraper was dispatched {MAX_DISPATCHES} times; not again today.")
        elif dispatch():
            rec.dispatched.append(t)
            return AFTER_DISPATCH
        else:
            rec.dispatch_failed = True
    # While a scrape or a deploy is under way, look again sooner.
    return AFTER_DISPATCH if step in ("scraping", "deploying") else INTERVAL


def watch(look: Callable[[date], Check], dispatch: Callable[[], bool],
          now: Callable[[], datetime], sleep: Callable[[float], None]) -> Record:
    """Check, act and wait until today's price is live, the day has none, or 16:00 passes."""
    start = now()
    today = start.date()
    rec = Record(day=today.isoformat(), started=start)
    deadline = datetime.combine(today, DEADLINE, MYT)
    first = datetime.combine(today, FIRST_CHECK, MYT)
    rec.watching = start < deadline and today.weekday() < 5
    while True:
        t = now()
        step = _record_check(rec, look(today), t)
        if step == "live":
            rec.live_at = t
        if step in ("live", "holiday"):
            rec.outcome = step
            return rec
        wait = _act(step, rec, dispatch, t)
        if not rec.watching or t >= deadline:
            rec.outcome = "not-published" if step == "waiting" else step
            return rec
        sleep(max((min(max(t + wait, first), deadline) - t).total_seconds(), 1.0))


def summary(rec: Record) -> str:
    """The day's record, in a few lines of Markdown."""
    def at(t: Optional[datetime]) -> str:
        return f"{t:%H:%M}" if t else "-"
    outcomes = {
        "live": (f"today's price was live at {at(rec.live_at)} MYT" if rec.checks > 1 or rec.dispatched
                 else f"today's price was already live at {at(rec.live_at)} MYT"),
        "holiday": "MPOB marks today NT or PH in every region, so there is no price to publish",
        "not-published": "MPOB had published no price for today by 16:00",
        "unreachable": f"MPOB couldn't be read ({rec.mpob_failures} of {rec.checks} checks failed)",
        "dispatch": "the scraper was dispatched, but today's price wasn't live yet",
        "scraping": "a scrape was still running, and today's price wasn't live yet",
        "deploying": "main had the price, but its deploy hadn't reached the site yet",
        "live-unknown": "the live site couldn't be read; main had the newest price",
    }
    when = "by 16:00" if rec.watching else "at a single check (started after 16:00 or at a weekend)"
    lines = [f"### Midday watch, {rec.day}", "",
             f"- Outcome {when}: {outcomes.get(rec.outcome, rec.outcome)}."]
    if rec.mpob_seen:
        stamp = f", stamped {rec.mpob_update[11:16]}" if rec.mpob_update else ""
        lines.append(f"- MPOB's PDF first had today's price at the {at(rec.mpob_seen)} check{stamp}.")
    if rec.dispatched:
        lines.append(f"- Scraper dispatched at {', '.join(at(t) for t in rec.dispatched)} MYT.")
    if rec.dispatch_failed:
        lines.append("- **The scraper could not be dispatched.**")
    lines.append(f"- Checks: {rec.checks}, from {at(rec.started)} MYT.")
    return "\n".join(lines) + "\n"


# ---- the checks, against the live site, GitHub and MPOB ----

def _github(method: str, path: str, token: str, body: Optional[dict] = None,
            accept: str = "application/vnd.github+json"):
    req = urllib.request.Request(
        f"{API}{path}", method=method,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Accept": accept, "Authorization": f"Bearer {token}",
                 "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "SawitSense-midday-watch"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.status, resp.read()


def mpob_state(scraper: MPOBFFBScraper, today: date):
    """(newest priced day, status, MPOB's update stamp) from this month's PDF."""
    url, pdf = scraper.fetch(today)
    if pdf is None:
        return None, "unreachable", None
    if not pdf:
        return None, "not-yet", None  # no prices this month yet
    try:
        prices = parse_ffb_pdf(pdf, today.year, today.month, url)
        holiday = day_without_prices(pdf, today)
    except FFBParseError:
        logger.exception("MPOB's PDF couldn't be read")
        return None, "unreachable", None
    status = "no-prices-today" if holiday else "not-yet"
    if prices is None:
        return None, status, None
    if prices.date_iso == today.isoformat():
        status = "ok"
    return prices.date_iso, status, prices.last_update


def make_look(repo: str, token: str, scraper: MPOBFFBScraper) -> Callable[[date], Check]:
    def look(today: date) -> Check:
        c = Check()
        try:
            c.live = fetch_live_snapshot()["ffb"]["date"]
        except (OSError, ValueError, KeyError, TypeError) as e:
            logger.warning(f"The live site couldn't be read: {e}")
        try:
            _, body = _github("GET", f"/repos/{repo}/contents/{LATEST_PATH}?ref=main", token,
                              accept="application/vnd.github.raw+json")
            c.main = json.loads(body)["ffb"]["date"]
        except (OSError, ValueError, KeyError, TypeError) as e:
            logger.warning(f"main's latest.json couldn't be read: {e}")
        try:
            _, body = _github("GET", f"/repos/{repo}/actions/workflows/{SCRAPER}/runs?per_page=10", token)
            c.busy = any(run.get("status") in ACTIVE for run in json.loads(body).get("workflow_runs", []))
        except (OSError, ValueError, AttributeError) as e:
            logger.warning(f"The scraper's runs couldn't be read: {e}")
        c.mpob, c.mpob_status, c.mpob_update = mpob_state(scraper, today)
        return c
    return look


def make_dispatch(repo: str, token: str) -> Callable[[], bool]:
    def dispatch() -> bool:
        try:
            status, _ = _github("POST", f"/repos/{repo}/actions/workflows/{SCRAPER}/dispatches", token,
                                body={"ref": "main"})
        except OSError as e:
            print(f"::error::The scraper could not be dispatched: {e}")
            return False
        logger.info(f"Dispatched the scraper (HTTP {status}).")
        return True
    return dispatch


def main() -> int:
    repo, token = os.environ.get("GITHUB_REPOSITORY"), os.environ.get("GH_TOKEN")
    if not repo or not token:
        print("::error::GITHUB_REPOSITORY and GH_TOKEN are needed.")
        return 2
    rec = watch(make_look(repo, token, MPOBFFBScraper(max_retries=1)), make_dispatch(repo, token),
                now=lambda: datetime.now(MYT), sleep=clock.sleep)
    text = summary(rec)
    print(text)
    report = os.environ.get("GITHUB_STEP_SUMMARY")
    if report:
        with open(report, "a", encoding="utf-8") as f:
            f.write(text)
    return 1 if rec.dispatch_failed else 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    sys.exit(main())
