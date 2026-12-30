"""The 16:00 check (D40, #61): was MPOB's price for the day on the site by 16:00 MYT?

The midday watch (D33) gets MPOB's noon price onto the site, and records how
in its own run. Nobody was told when the price missed 16:00, and on a day no
watch started (11 and 14 Dec 2026) nothing recorded anything. This check runs
at 16:05 MYT on weekdays, started by the outside timer (D37) and by GitHub's
own schedule, so either one failing doesn't silence it.

It judges the latest weekday whose 16:00 has passed. A start that GitHub
delays into the evening or the next morning still judges the right day.

Seeing the price live at 16:05 doesn't prove it was live by 16:00 (T, 28 Dec
2026). The proof is a timestamped observation: every deploy's live check
(deploy_check.py) leaves a note on its run, "Live FFB date <day>, seen
<time>". The first such note for the day's price is when the site was first
seen serving it.

  first seen live by 16:00                        -> on time
  MPOB marks the day NT or PH in every region     -> nothing to say (a holiday)
  first seen live after 16:00                     -> a miss, even if the site has
                                                     caught up: why, as below. It is
                                                     "first verified late": the price
                                                     may have been live earlier with
                                                     no record, so the alert points to
                                                     the watch's log before any delay
                                                     is named
  live now, but no live check ever recorded it    -> a quiet note: unverified
  MPOB published late (after 15:45) or not at all -> a quiet note: not ours to fix.
                                                     "Late" is read from the PDF's
                                                     stamp, which isn't when the row
                                                     appeared, so the note asks for
                                                     the watch's log to confirm it
  MPOB couldn't be read, and an open scraper
    alert already says so                         -> a quiet note: no second alert
  anything else                                   -> one alert issue for the day,
                                                     naming the step that failed

Every verdict is left as a note on the run. A later start for the same day,
such as GitHub's backup, finds the first verdict and repeats it rather than
judging again: by then MPOB's PDF may carry the next day's update stamp, and
the first verdict was made nearest the facts.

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
import re
import sys
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Callable, Iterator, Optional

from monitor.live_freshness import fetch_live_snapshot
from monitor.midday import DEADLINE, _github, mpob_state
from scrapers.mpob_ffb import MYT, MPOBFFBScraper

logger = logging.getLogger(__name__)

LABEL = "deadline-alert"
WATCH = "midday_watch.yml"
DEPLOY = "deploy_web.yml"
DEPLOY_LIVE_JOB = "Check the live site serves this build's data"
CHECK = "deadline_check.yml"
CHECK_JOB = "check"
MAIN_LATEST = Path(__file__).parent.parent / "data" / "latest.json"
# MPOB publishing after this leaves too little time: the watch looks every
# 10 minutes, and a scrape and its deploy take about 4 (midday.py).
MPOB_LATE = time(15, 45)

# deploy_check.LIVE_NOTE, as left on the run; tests/test_deadline.py keeps the two in step.
LIVE_SEEN = re.compile(r"Live FFB date (\d{4}-\d{2}-\d{2}), seen (\S+)\.")
VERDICT = "16:00 check for {day}: {kind}/{outcome}."
VERDICT_SEEN = re.compile(r"16:00 check for (\d{4}-\d{2}-\d{2}): (ok|quiet|alert)/([a-z-]+)\.")
# Verdicts a later start may improve on: the evidence couldn't be read.
OPEN_VERDICTS = {"unverified", "live-unreadable"}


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
    live: Optional[str] = None          # the live site's ffb.date at this check
    first_live: Optional[datetime] = None  # when a live check first saw the day's price
    main: Optional[str] = None          # main's ffb.date
    mpob: Optional[str] = None          # the newest priced day in MPOB's PDF
    mpob_status: str = "ok"             # ok | holiday | unreachable
    mpob_update: Optional[str] = None   # MPOB's update stamp on its PDF (ISO, MYT)
    watch_ran: Optional[bool] = None    # a midday watch started that day before 16:00
    scraper_alert: Optional[int] = None  # an open scraper-alert issue

    @property
    def deadline(self) -> datetime:
        return datetime.combine(date.fromisoformat(self.day), DEADLINE, MYT)


# What each outcome means, for the run summary and the alert.
WORDS = {
    "live": "A live check saw MPOB's price for the day on the site by 16:00.",
    "holiday": "MPOB marks the day NT or PH in every region: there is no price to publish.",
    "unverified": "MPOB's price was on the site at this check, but no live check recorded it by 16:00, "
                  "so the deadline can't be confirmed.",
    # A PDF's stamp is MPOB's metadata, not when the row appeared (T, 30 Dec: on 29 Dec the row was
    # there at 11:50 under a 12:00 stamp). Quiet, as Alton decided, but provisional until the watch agrees.
    "mpob-late": "MPOB's PDF is stamped after 15:45, so MPOB probably published too late for the site "
                 "to have it by 16:00. The stamp doesn't show when the row appeared: check the midday "
                 "watch's log for when it first saw the row before calling this MPOB's delay.",
    "not-published": "MPOB hadn't published a price for the day. That is MPOB's timing, not a fault here.",
    "mpob-known-down": "MPOB couldn't be read, and the open scraper alert already reports it.",
    "live-unreadable": "The live site couldn't be read, so the deadline can't be confirmed.",
    # A record after 16:00 bounds when the price was live; it doesn't show when it went live (T, 28 Dec).
    "first-seen-late": "A live check first recorded MPOB's price on the site only after 16:00, though "
                       "MPOB's PDF is stamped by 15:45. It may have been live earlier without a record: check the "
                       "midday watch's log for an earlier sighting before calling it a delay.",
    "deploy-late": "main had the day's price, but the live site didn't: the deploy was late or failed.",
    "mpob-unreadable": "MPOB couldn't be read, and no scraper alert is open for it.",
    "no-watch": "MPOB had published, but no midday watch started before 16:00 "
                "(neither the outside timer nor GitHub's schedule).",
    "not-scraped": "MPOB had published and a watch ran, but the scraper didn't get the price onto main.",
}


def _mpob_late(f: Facts) -> bool:
    """MPOB's PDF for the day is stamped after 15:45 (a hint of a late publication, not proof)."""
    try:
        stamp = datetime.fromisoformat(f.mpob_update).astimezone(MYT)
    except (TypeError, ValueError):
        return False
    return stamp.date().isoformat() == f.day and stamp.time() > MPOB_LATE and (f.mpob or "") >= f.day


def judge(f: Facts) -> tuple:
    """("ok" | "quiet" | "alert", outcome). See WORDS for the outcomes."""
    if f.first_live and f.first_live <= f.deadline:
        return "ok", "live"
    if f.mpob_status == "holiday":
        return "ok", "holiday"
    if f.first_live:  # seen live, but only after 16:00: a miss, whatever the site shows now
        return _why_late(f)
    if f.live and f.live >= f.day:
        return "quiet", "unverified"
    if f.live is None:
        return "alert", "live-unreadable"
    return _why_not_live(f)


def _why_late(f: Facts) -> tuple:
    """Why a price was first seen live only after 16:00."""
    if _mpob_late(f):
        return "quiet", "mpob-late"
    return ("alert", "no-watch") if f.watch_ran is False else ("alert", "first-seen-late")


def _why_not_live(f: Facts) -> tuple:
    """Why the live site still lacks the day's price."""
    if _mpob_late(f):
        return "quiet", "mpob-late"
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
    seen = (f"{f.first_live.astimezone(MYT):%Y-%m-%d %H:%M:%S} MYT" if f.first_live
            else "no live check recorded it")
    lines = [f"### 16:00 check, {f.day}", "",
             f"- {head}: {WORDS[outcome]}",
             f"- First seen live with the day's price: {seen}.",
             f"- Checked at {f.checked_at:%Y-%m-%d %H:%M} MYT. Live site then: {shown(f.live)}. "
             f"main: {shown(f.main)}.",
             f"- MPOB's newest price: {shown(f.mpob)} ({f.mpob_status}), stamped {shown(f.mpob_update)}.",
             f"- A midday watch started that day before 16:00: {watch}."]
    if f.scraper_alert:
        lines.append(f"- Open scraper alert: #{f.scraper_alert}.")
    return "\n".join(lines) + "\n"


# ---- notes left on runs ----

def _since(day: date, at: time = time(0, 0)) -> str:
    return datetime.combine(day, at, MYT).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def run_notes(api: Callable, workflow: str, job_name: str, since: str,
              skip_run: Optional[str] = None) -> Iterator[tuple]:
    """(message, run ID) of each note on `job_name` in `workflow`'s successful runs
    created since `since` (UTC), oldest run first."""
    _, body = api("GET", f"/actions/workflows/{workflow}/runs?created=>={since}&status=success&per_page=100")
    runs = sorted(json.loads(body).get("workflow_runs", []), key=lambda run: run["created_at"])
    for run in runs:
        if str(run["id"]) == str(skip_run):
            continue
        _, body = api("GET", f"/actions/runs/{run['id']}/jobs")
        for job in json.loads(body).get("jobs", []):
            if job.get("name") != job_name:
                continue
            _, body = api("GET", f"/check-runs/{job['id']}/annotations")
            for note in json.loads(body):
                yield note.get("message", ""), run["id"]


def first_seen_live(api: Callable, day: date) -> Optional[datetime]:
    """When a deploy's live check first saw the site serve `day`'s price, or a newer one."""
    for message, _ in run_notes(api, DEPLOY, DEPLOY_LIVE_JOB, _since(day)):
        seen = LIVE_SEEN.search(message)
        if seen and seen.group(1) >= day.isoformat():
            return datetime.fromisoformat(seen.group(2))
    return None


def earlier_verdict(api: Callable, day: date, own_run: Optional[str]) -> Optional[tuple]:
    """(kind, outcome, run ID) of an earlier check's verdict on `day`, or None."""
    for message, run_id in run_notes(api, CHECK, CHECK_JOB, _since(day, DEADLINE), skip_run=own_run):
        verdict = VERDICT_SEEN.search(message)
        if verdict and verdict.group(1) == day.isoformat() and verdict.group(3) not in OPEN_VERDICTS:
            return verdict.group(2), verdict.group(3), run_id
    return None


# ---- gathering the facts ----

def mpob_facts(scraper: MPOBFFBScraper, day: date) -> tuple:
    """(newest priced day, ok | holiday | unreachable, MPOB's update stamp), read as the watch reads it."""
    newest, status, stamp = mpob_state(scraper, day)
    return newest, {"unreachable": "unreachable", "no-prices-today": "holiday"}.get(status, "ok"), stamp


def gather(day: date, now: datetime, api: Callable,
           scraper: Optional[MPOBFFBScraper] = None) -> Facts:
    f = Facts(day=day.isoformat(), checked_at=now)
    try:
        f.live = fetch_live_snapshot()["ffb"]["date"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        logger.warning(f"The live site couldn't be read: {type(e).__name__}")
    try:
        f.first_live = first_seen_live(api, day)
    except (OSError, ValueError, KeyError, TypeError) as e:
        logger.warning(f"The deploys' live checks couldn't be read: {type(e).__name__}")
    try:
        f.main = json.loads(MAIN_LATEST.read_text(encoding="utf-8"))["ffb"]["date"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        logger.warning(f"main's latest.json couldn't be read: {type(e).__name__}")
    f.mpob, f.mpob_status, f.mpob_update = mpob_facts(scraper or MPOBFFBScraper(max_retries=1), day)
    start = datetime.combine(day, time(0, 0), MYT)
    try:
        _, body = api("GET", f"/actions/workflows/{WATCH}/runs?created=>={_since(day)}&per_page=100")
        created = [datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))
                   for run in json.loads(body).get("workflow_runs", [])]
        f.watch_ran = any(start <= c < f.deadline for c in created)
    except (OSError, ValueError, KeyError, TypeError) as e:
        logger.warning(f"The watch's runs couldn't be read: {type(e).__name__}")
    try:
        _, body = api("GET", "/issues?labels=scraper-alert&state=open&per_page=5")
        issues = json.loads(body)
        f.scraper_alert = issues[0]["number"] if issues else None
    except (OSError, ValueError, KeyError, TypeError, IndexError) as e:
        logger.warning(f"Open scraper alerts couldn't be read: {type(e).__name__}")
    return f


# ---- the alert ----

def title(day: str) -> str:
    return f"[deadline] MPOB's price for {day} wasn't verified on the site by 16:00 MYT"


def file_alert(f: Facts, outcome: str, run_url: str, api: Callable) -> Optional[int]:
    """The day's alert issue: the existing one, or a new one. None if neither could be done."""
    try:
        _, body = api("GET", f"/issues?labels={LABEL}&state=all&per_page=100")
        for issue in json.loads(body):
            if issue.get("title") == title(f.day):
                logger.info(f"The alert for {f.day} is already filed: #{issue['number']}.")
                return issue["number"]
        text = "\n".join([
            f"No live check saw MPOB's official FFB price for **{f.day}** on the site by 16:00 MYT.",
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
                                    "description": "MPOB's price wasn't verified on the site by 16:00 MYT (D40)"})
        except OSError:
            pass
        _, body = api("POST", "/issues", {"title": title(f.day), "body": text, "labels": [LABEL, "automated"]})
        number = json.loads(body)["number"]
        logger.info(f"Filed the alert for {f.day}: #{number}.")
        return number
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"::error::The alert for {f.day} couldn't be filed: {type(e).__name__}")
        return None


def _write_summary(text: str) -> None:
    print(text)
    report = os.environ.get("GITHUB_STEP_SUMMARY")
    if report:
        with open(report, "a", encoding="utf-8") as out:
            out.write(text)


def main(now: Optional[datetime] = None) -> int:
    repo, token = os.environ.get("GITHUB_REPOSITORY"), os.environ.get("GH_TOKEN")
    if not repo or not token:
        print("::error::GITHUB_REPOSITORY and GH_TOKEN are needed.")
        return 2
    own_run = os.environ.get("GITHUB_RUN_ID", "")

    def api(method, path, body=None):
        return _github(method, f"/repos/{repo}{path}", token, body)

    now = now or datetime.now(MYT)
    day = target_day(now)
    try:
        earlier = earlier_verdict(api, day, own_run)
    except (OSError, ValueError, KeyError, TypeError) as e:
        logger.warning(f"Earlier checks couldn't be read: {type(e).__name__}")
        earlier = None
    if earlier:
        kind, outcome, run_id = earlier
        _write_summary(f"### 16:00 check, {day}\n\n- Already judged by run {run_id}: {kind}/{outcome}. "
                       f"{WORDS.get(outcome, '')}\n- This later start judges nothing again.\n")
        print(f"::notice::16:00 check for {day}: already judged by run {run_id} ({kind}/{outcome}).")
        return 0

    f = gather(day, now, api)
    kind, outcome = judge(f)
    _write_summary(summary(f, kind, outcome))
    print("::notice::" + VERDICT.format(day=f.day, kind=kind, outcome=outcome) + " " + WORDS[outcome])
    if kind != "alert":
        return 0
    run_url = f"https://github.com/{repo}/actions/runs/{own_run}"
    return 0 if file_alert(f, outcome, run_url, api) else 1


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    sys.exit(main())
