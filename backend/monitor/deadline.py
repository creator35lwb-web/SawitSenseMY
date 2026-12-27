"""The 16:00 check (D40, #61): was MPOB's price for the day on the site by 16:00 MYT?

The midday watch (D33) gets MPOB's noon price onto the site, and records how
in its own run. Nobody was told when the price missed 16:00, and on a day no
watch started (11 and 14 Dec 2026) nothing recorded anything. This check runs
at 16:05 MYT on weekdays, started by the outside timer (D37) and by GitHub's
own schedule, so either one failing doesn't silence it.

It judges the latest weekday whose 16:00 has passed. A start that GitHub
delays into the evening or the next morning still judges the right day.

  live by 16:00                                   -> nothing to say
  MPOB marks the day NT or PH in every region     -> nothing to say (a holiday)
  MPOB hadn't published the day's price           -> a quiet note: not ours to fix
  MPOB couldn't be read, and an open scraper
    alert already says so                         -> a quiet note: no second alert
  anything else                                   -> one alert issue for the day,
                                                     naming the step that failed

A quiet note goes in the run's summary and as a notice on the run, where a
health check can read it; it sends no email. An alert is an issue labelled
`deadline-alert` that mentions Alton, so GitHub emails Alton. It is filed once
per day: a second start finds it and adds nothing.

Exit code 0, or 1 when an alert was needed but couldn't be filed.

Author: SS (Claude Code), Dec 2026
"""

import json
import logging
import os
import sys
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Callable, Optional

from monitor.live_freshness import fetch_live_snapshot
from monitor.midday import DEADLINE, _github, mpob_state
from scrapers.mpob_ffb import MYT, MPOBFFBScraper

logger = logging.getLogger(__name__)

LABEL = "deadline-alert"
WATCH = "midday_watch.yml"
MAIN_LATEST = Path(__file__).parent.parent / "data" / "latest.json"
# After this long past 16:00, a price found live can't be said to have been live by 16:00.
LATE_CHECK = timedelta(hours=2)


def target_day(now: datetime) -> date:
    """The latest weekday whose 16:00 MYT has passed at `now`."""
    day = now.date() if now.time() >= DEADLINE else now.date() - timedelta(days=1)
    while day.weekday() >= 5:
        day -= timedelta(days=1)
    return day


@dataclass
class Facts:
    """What the check found. Dates are ISO days; None when they couldn't be read."""
    day: str
    checked_at: datetime
    live: Optional[str] = None          # the live site's ffb.date
    main: Optional[str] = None          # main's ffb.date
    mpob: Optional[str] = None          # the newest priced day in MPOB's PDF
    mpob_status: str = "ok"             # ok | holiday | unreachable
    watch_ran: Optional[bool] = None    # a midday watch started that day before 16:00
    scraper_alert: Optional[int] = None  # an open scraper-alert issue


# What each outcome means, for the run summary and the alert.
WORDS = {
    "live": "MPOB's price for the day was on the site.",
    "holiday": "MPOB marks the day NT or PH in every region: there is no price to publish.",
    "late-check": "MPOB's price was on the site at this check, but the check ran more than 2 hours "
                  "after 16:00, so whether it was there by 16:00 can't be confirmed.",
    "not-published": "MPOB hadn't published a price for the day. That is MPOB's timing, not a fault here.",
    "mpob-known-down": "MPOB couldn't be read, and the open scraper alert already reports it.",
    "live-unreadable": "The live site couldn't be read, so the deadline can't be confirmed.",
    "deploy-late": "main had the day's price, but the live site didn't: the deploy was late or failed.",
    "mpob-unreadable": "MPOB couldn't be read, and no scraper alert is open for it.",
    "no-watch": "MPOB had published, but no midday watch started before 16:00 "
                "(neither the outside timer nor GitHub's schedule).",
    "not-scraped": "MPOB had published and a watch ran, but the scraper didn't get the price onto main.",
}


def judge(f: Facts) -> tuple:
    """("ok" | "quiet" | "alert", outcome). See WORDS for the outcomes."""
    deadline = datetime.combine(date.fromisoformat(f.day), DEADLINE, MYT)
    if f.live and f.live >= f.day:
        return ("quiet", "late-check") if f.checked_at - deadline > LATE_CHECK else ("ok", "live")
    if f.mpob_status == "holiday":
        return "ok", "holiday"
    if f.live is None:
        return "alert", "live-unreadable"
    if f.main and f.main >= f.day:
        return "alert", "deploy-late"
    if f.mpob_status == "unreachable":
        return ("quiet", "mpob-known-down") if f.scraper_alert else ("alert", "mpob-unreadable")
    if not f.mpob or f.mpob < f.day:
        return "quiet", "not-published"
    if f.watch_ran is False:
        return "alert", "no-watch"
    return "alert", "not-scraped"


def summary(f: Facts, kind: str, outcome: str) -> str:
    def shown(value):
        return value if value is not None else "couldn't be read"
    watch = {True: "yes", False: "no", None: "couldn't be read"}[f.watch_ran]
    head = {"ok": "On time", "quiet": "Note", "alert": "**Alert**"}[kind]
    lines = [f"### 16:00 check, {f.day}", "",
             f"- {head}: {WORDS[outcome]}",
             f"- Checked at {f.checked_at:%Y-%m-%d %H:%M} MYT.",
             f"- Live site: {shown(f.live)}. main: {shown(f.main)}. "
             f"MPOB's newest price: {shown(f.mpob)} ({f.mpob_status}).",
             f"- A midday watch started that day before 16:00: {watch}."]
    if f.scraper_alert:
        lines.append(f"- Open scraper alert: #{f.scraper_alert}.")
    return "\n".join(lines) + "\n"


# ---- gathering the facts ----

def mpob_facts(scraper: MPOBFFBScraper, day: date) -> tuple:
    """(newest priced day, ok | holiday | unreachable), read as the watch reads MPOB's PDF."""
    newest, status, _ = mpob_state(scraper, day)
    return newest, {"unreachable": "unreachable", "no-prices-today": "holiday"}.get(status, "ok")


def gather(day: date, now: datetime, repo: str, token: str,
           scraper: Optional[MPOBFFBScraper] = None) -> Facts:
    f = Facts(day=day.isoformat(), checked_at=now)
    try:
        f.live = fetch_live_snapshot()["ffb"]["date"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        logger.warning(f"The live site couldn't be read: {type(e).__name__}")
    try:
        f.main = json.loads(MAIN_LATEST.read_text(encoding="utf-8"))["ffb"]["date"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        logger.warning(f"main's latest.json couldn't be read: {type(e).__name__}")
    f.mpob, f.mpob_status = mpob_facts(scraper or MPOBFFBScraper(max_retries=1), day)
    start = datetime.combine(day, time(0, 0), MYT)
    deadline = datetime.combine(day, DEADLINE, MYT)
    try:
        since = start.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        _, body = _github("GET", f"/repos/{repo}/actions/workflows/{WATCH}/runs?created=>={since}&per_page=100",
                          token)
        created = [datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))
                   for run in json.loads(body).get("workflow_runs", [])]
        f.watch_ran = any(start <= c < deadline for c in created)
    except (OSError, ValueError, KeyError, TypeError) as e:
        logger.warning(f"The watch's runs couldn't be read: {type(e).__name__}")
    try:
        _, body = _github("GET", f"/repos/{repo}/issues?labels=scraper-alert&state=open&per_page=5", token)
        issues = json.loads(body)
        f.scraper_alert = issues[0]["number"] if issues else None
    except (OSError, ValueError, KeyError, TypeError, IndexError) as e:
        logger.warning(f"Open scraper alerts couldn't be read: {type(e).__name__}")
    return f


# ---- the alert ----

def title(day: str) -> str:
    return f"[deadline] MPOB's price for {day} wasn't on the site by 16:00 MYT"


def file_alert(f: Facts, outcome: str, run_url: str, api: Callable) -> Optional[int]:
    """The day's alert issue: the existing one, or a new one. None if neither could be done."""
    try:
        _, body = api("GET", f"/issues?labels={LABEL}&state=all&per_page=100")
        for issue in json.loads(body):
            if issue.get("title") == title(f.day):
                logger.info(f"The alert for {f.day} is already filed: #{issue['number']}.")
                return issue["number"]
        text = "\n".join([
            f"MPOB's official FFB price for **{f.day}** wasn't on the live site by 16:00 MYT.",
            "",
            f"**Why:** {WORDS[outcome]}",
            "",
            *summary(f, "alert", outcome).splitlines()[3:],
            f"- Run: {run_url}",
            "",
            "What to check first: the midday watch's runs that day, then the scraper's and the deploy's.",
            "Close this issue once the cause is recorded (AGENTS.md, *Following an issue across sessions*).",
            "",
            "cc @creator35lwb-web",
        ])
        try:  # the label, the first time; GitHub answers 422 once it exists
            api("POST", "/labels", {"name": LABEL, "color": "b60205",
                                    "description": "MPOB's price wasn't on the site by 16:00 MYT (D40)"})
        except OSError:
            pass
        _, body = api("POST", "/issues", {"title": title(f.day), "body": text, "labels": [LABEL, "automated"]})
        number = json.loads(body)["number"]
        logger.info(f"Filed the alert for {f.day}: #{number}.")
        return number
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"::error::The alert for {f.day} couldn't be filed: {type(e).__name__}")
        return None


def main(now: Optional[datetime] = None) -> int:
    repo, token = os.environ.get("GITHUB_REPOSITORY"), os.environ.get("GH_TOKEN")
    if not repo or not token:
        print("::error::GITHUB_REPOSITORY and GH_TOKEN are needed.")
        return 2
    now = now or datetime.now(MYT)
    day = target_day(now)
    f = gather(day, now, repo, token)
    kind, outcome = judge(f)
    text = summary(f, kind, outcome)
    print(text)
    report = os.environ.get("GITHUB_STEP_SUMMARY")
    if report:
        with open(report, "a", encoding="utf-8") as out:
            out.write(text)
    if kind == "quiet":
        print(f"::notice::16:00 check for {f.day}: {WORDS[outcome]}")
    if kind != "alert":
        return 0
    run_url = f"https://github.com/{repo}/actions/runs/{os.environ.get('GITHUB_RUN_ID', '')}"

    def api(method, path, body=None):
        return _github(method, f"/repos/{repo}{path}", token, body)
    return 0 if file_alert(f, outcome, run_url, api) else 1


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    sys.exit(main())
