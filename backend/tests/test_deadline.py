"""The 16:00 check (D40, #61).

Author: SS (Claude Code), Dec 2026
"""

import json
from datetime import date, datetime

import pytest

from monitor import deadline
from monitor.deadline import Facts, file_alert, judge, mpob_facts, summary, target_day, title
from scrapers.mpob_ffb import MYT

from .test_mpob_ffb import OCTOBER, _pdf

DAY = "2026-12-28"
AT_1605 = datetime(2026, 12, 28, 16, 5, tzinfo=MYT)


def facts(**changes) -> Facts:
    """A Monday that went right: live by 16:00, a watch ran, MPOB published."""
    base = dict(day=DAY, checked_at=AT_1605, live=DAY, main=DAY, mpob=DAY, mpob_status="ok",
                watch_ran=True, scraper_alert=None)
    base.update(changes)
    return Facts(**base)


# ---- which day it judges ----

@pytest.mark.parametrize("now, day", [
    (datetime(2026, 12, 28, 16, 5, tzinfo=MYT), date(2026, 12, 28)),   # Monday, on time
    (datetime(2026, 12, 28, 15, 59, tzinfo=MYT), date(2026, 12, 25)),  # before Monday's deadline: Friday
    (datetime(2026, 12, 29, 3, 0, tzinfo=MYT), date(2026, 12, 28)),    # GitHub's start, 11 hours late
    (datetime(2026, 12, 26, 16, 5, tzinfo=MYT), date(2026, 12, 25)),   # Saturday: Friday
    (datetime(2026, 12, 27, 18, 0, tzinfo=MYT), date(2026, 12, 25)),   # Sunday: Friday
])
def test_it_judges_the_latest_weekday_whose_16_00_has_passed(now, day):
    assert target_day(now) == day


# ---- what it decides ----

def test_a_price_live_by_16_00_needs_nothing():
    assert judge(facts()) == ("ok", "live")


def test_a_newer_live_price_counts_as_live():
    assert judge(facts(live="2026-12-29")) == ("ok", "live")


def test_a_day_mpob_marks_as_a_holiday_needs_nothing():
    assert judge(facts(live="2026-12-24", main="2026-12-24", mpob="2026-12-24", mpob_status="holiday",
                       watch_ran=True)) == ("ok", "holiday")


def test_a_late_source_is_a_quiet_note_not_an_alert():
    # Alton (27 Dec): MPOB publishing late isn't ours to fix; note it for audits.
    assert judge(facts(live="2026-12-24", main="2026-12-24", mpob="2026-12-24")) == ("quiet", "not-published")


def test_a_missed_start_is_an_alert():
    # 11 and 14 Dec 2026: MPOB had published, and no watch was running.
    assert judge(facts(live="2026-12-24", main="2026-12-24", watch_ran=False)) == ("alert", "no-watch")


def test_a_watch_that_ran_without_getting_the_price_onto_main_is_an_alert():
    assert judge(facts(live="2026-12-24", main="2026-12-24")) == ("alert", "not-scraped")


def test_a_delayed_deployment_is_an_alert():
    # 21 Dec 2026, had it lasted past 16:00: main had the price, the site didn't (K33).
    assert judge(facts(live="2026-12-24")) == ("alert", "deploy-late")


def test_an_unreachable_site_is_an_alert():
    assert judge(facts(live=None)) == ("alert", "live-unreadable")


def test_mpob_down_with_an_open_scraper_alert_is_a_quiet_note():
    # #78: the scraper alert already tells Alton; no second alert for the same cause.
    f = facts(live="2026-12-24", main="2026-12-24", mpob=None, mpob_status="unreachable", scraper_alert=78)
    assert judge(f) == ("quiet", "mpob-known-down")


def test_mpob_down_with_no_alert_open_is_an_alert():
    f = facts(live="2026-12-24", main="2026-12-24", mpob=None, mpob_status="unreachable")
    assert judge(f) == ("alert", "mpob-unreadable")


def test_a_check_long_after_16_00_cant_vouch_for_the_deadline():
    late = datetime(2026, 12, 29, 3, 0, tzinfo=MYT)
    assert judge(facts(checked_at=late)) == ("quiet", "late-check")


def test_the_summary_names_the_outcome_and_what_was_seen():
    text = summary(facts(live=None, watch_ran=None), "alert", "live-unreadable")
    assert text.startswith(f"### 16:00 check, {DAY}")
    assert "**Alert**" in text
    assert "Live site: couldn't be read" in text
    assert "before 16:00: couldn't be read" in text


# ---- MPOB's PDF ----

class FakeScraper:
    def __init__(self, pdf):
        self.pdf = pdf

    def fetch(self, day):
        return "https://price.mpob.gov.my/pdf/daily/ffb/" + day.isoformat(), self.pdf


def test_mpob_unanswered_or_answering_with_a_web_page_is_unreachable():
    # #78: MPOB redirected every address to its home page, with HTTP 200.
    assert mpob_facts(FakeScraper(None), date(2026, 12, 28)) == (None, "unreachable")
    assert mpob_facts(FakeScraper(b"<!DOCTYPE html><title>Home</title>"), date(2026, 12, 28)) == \
        (None, "unreachable")


def test_a_month_without_prices_yet_is_not_published():
    assert mpob_facts(FakeScraper(b""), date(2027, 1, 1)) == (None, "ok")


def test_the_days_price_and_a_day_not_yet_published_are_read_from_the_pdf():
    assert mpob_facts(FakeScraper(_pdf()), date(2026, 10, 22)) == ("2026-10-22", "ok")
    assert mpob_facts(FakeScraper(_pdf()), date(2026, 10, 23)) == ("2026-10-22", "ok")


def test_a_day_marked_ph_in_every_region_is_a_holiday():
    table = OCTOBER[:2] + [["5", "PH", "PH", "PH", "PH", "PH", "PH"]]
    assert mpob_facts(FakeScraper(_pdf(table=table)), date(2026, 10, 5)) == ("2026-10-02", "holiday")


# ---- filing the alert once a day ----

class FakeGitHub:
    def __init__(self, existing=()):
        self.issues = [{"number": n, "title": t} for n, t in existing]
        self.created = []
        self.labels = None

    def __call__(self, method, path, body=None):
        if method == "GET":
            return 200, json.dumps(self.issues).encode()
        if path == "/labels":
            self.labels = body
            return 201, b"{}"
        self.created.append(body)
        self.issues.append({"number": 90 + len(self.created), "title": body["title"]})
        return 201, json.dumps({"number": self.issues[-1]["number"]}).encode()


def test_an_alert_is_filed_with_its_reason_and_mentions_alton():
    api = FakeGitHub()
    number = file_alert(facts(live="2026-12-24", main="2026-12-24", watch_ran=False), "no-watch",
                        "https://github.com/x/y/actions/runs/1", api)
    assert number == 91
    (issue,) = api.created
    assert issue["title"] == title(DAY)
    assert "deadline-alert" in issue["labels"]
    assert api.labels["name"] == "deadline-alert"
    assert "no midday watch started" in issue["body"]
    assert "@creator35lwb-web" in issue["body"]
    assert "/actions/runs/1" in issue["body"]


def test_the_second_start_of_the_day_files_nothing_more():
    # The timer and GitHub's schedule both start the check.
    api = FakeGitHub(existing=[(91, title(DAY))])
    assert file_alert(facts(live=None), "live-unreadable", "run", api) == 91
    assert api.created == []


def test_an_alert_that_cant_be_filed_is_reported(capsys):
    def broken(method, path, body=None):
        raise OSError("GitHub is down")
    assert file_alert(facts(live=None), "live-unreadable", "run", broken) is None
    assert "::error::" in capsys.readouterr().out


def test_a_quiet_outcome_files_nothing_and_leaves_a_notice(monkeypatch, capsys, tmp_path):
    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/repo")
    monkeypatch.setenv("GH_TOKEN", "test-token")
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(tmp_path / "summary.md"))
    monkeypatch.setattr(deadline, "gather", lambda day, now, repo, token: facts(
        live="2026-12-24", main="2026-12-24", mpob="2026-12-24"))
    monkeypatch.setattr(deadline, "file_alert", lambda *a: pytest.fail("a quiet note must not file an issue"))
    assert deadline.main(AT_1605) == 0
    assert "::notice::16:00 check for 2026-12-28" in capsys.readouterr().out
    assert "Note:" in (tmp_path / "summary.md").read_text(encoding="utf-8")
