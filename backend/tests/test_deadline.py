"""The 16:00 check (D40, #61).

Author: SS (Claude Code), Dec 2026
"""

import json
from datetime import date, datetime

import pytest

from monitor import deadline
from monitor.deadline import (LIVE_SEEN, VERDICT, VERDICT_SEEN, Facts, earlier_verdict, file_alert,
                              first_seen_live, judge, mpob_facts, summary, target_day, title)
from monitor.deploy_check import LIVE_NOTE
from scrapers.mpob_ffb import MYT

from .test_mpob_ffb import OCTOBER, _pdf

DAY = "2026-12-28"
AT_1605 = datetime(2026, 12, 28, 16, 5, tzinfo=MYT)


def at(hour, minute=0, second=0, day=28):
    return datetime(2026, 12, day, hour, minute, second, tzinfo=MYT)


def facts(**changes) -> Facts:
    """A Monday that went right: MPOB published at noon, a live check saw it at 12:02."""
    base = dict(day=DAY, checked_at=AT_1605, live=DAY, first_live=at(12, 2, 9), main=DAY, mpob=DAY,
                mpob_status="ok", mpob_update="2026-12-28T12:00:00+08:00", watch_ran=True, scraper_alert=None)
    base.update(changes)
    return Facts(**base)


def missed(**changes) -> Facts:
    """The site still on Thursday's price, never seen live with Monday's."""
    return facts(**{"live": "2026-12-24", "first_live": None, "main": "2026-12-24", **changes})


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


# ---- on time needs a timestamped observation by 16:00 (T, 28 Dec) ----

@pytest.mark.parametrize("seen, verdict", [
    (at(12, 2, 9), ("ok", "live")),
    (at(15, 59), ("ok", "live")),
    (at(16, 0), ("ok", "live")),
    (at(16, 0, 1), ("alert", "first-seen-late")),
    (at(16, 3), ("alert", "first-seen-late")),
])
def test_on_time_means_a_live_check_saw_the_price_by_16_00(seen, verdict):
    assert judge(facts(first_live=seen)) == verdict


def test_seen_live_only_at_this_check_is_unverified_not_on_time():
    # T reproduced "On time" at 16:05 to 18:00 with no earlier observation.
    for hour, minute in ((16, 5), (17, 59), (18, 0), (18, 1)):
        assert judge(facts(first_live=None, checked_at=at(hour, minute))) == ("quiet", "unverified")


def test_a_miss_stays_a_miss_after_the_site_catches_up():
    # Live at 17:10, and the backup check at 18:30 finds it live: still a miss.
    f = facts(first_live=at(17, 10), checked_at=at(18, 30))
    assert judge(f) == ("alert", "first-seen-late")


def test_a_backup_check_the_next_morning_still_counts_a_noon_observation():
    assert judge(facts(checked_at=at(3, 0, day=29))) == ("ok", "live")


def test_late_with_no_watch_names_the_missed_start():
    assert judge(facts(first_live=at(17, 10), watch_ran=False)) == ("alert", "no-watch")


def test_mpob_publishing_after_15_45_is_a_quiet_note_live_or_not():
    late = "2026-12-28T15:58:00+08:00"
    assert judge(facts(first_live=at(16, 3), mpob_update=late)) == ("quiet", "mpob-late")
    assert judge(missed(main=DAY, mpob_update=late)) == ("quiet", "mpob-late")
    # 15:45 itself left time enough.
    assert judge(facts(first_live=at(16, 3), mpob_update="2026-12-28T15:45:00+08:00")) == \
        ("alert", "first-seen-late")


def test_a_late_stamp_is_a_quiet_note_that_asks_the_watch_to_confirm_it():
    # T, 30 Dec: the stamp alone turned a 16:03 first record from an alert into a
    # quiet note. It stays quiet (Alton's policy), but says the stamp isn't proof.
    f = facts(first_live=at(16, 3), mpob_update="2026-12-28T15:46:00+08:00")
    kind, outcome = judge(f)
    assert (kind, outcome) == ("quiet", "mpob-late")
    text = summary(f, kind, outcome)
    assert "stamped after 15:45" in text
    assert "midday watch's log" in text
    assert "That is MPOB's timing, not a fault here" not in text


def test_an_update_stamp_from_another_day_says_nothing_about_this_one():
    assert judge(facts(first_live=at(16, 3), mpob_update="2026-12-29T12:00:00+08:00")) == \
        ("alert", "first-seen-late")


# ---- the causes when it never went live ----

def test_a_day_mpob_marks_as_a_holiday_needs_nothing():
    assert judge(missed(mpob="2026-12-24", mpob_status="holiday")) == ("ok", "holiday")


def test_a_late_source_is_a_quiet_note_not_an_alert():
    # Alton (27 Dec): MPOB publishing late isn't ours to fix; note it for audits.
    assert judge(missed(mpob="2026-12-24", mpob_update="2026-12-24T12:00:00+08:00")) == \
        ("quiet", "not-published")


def test_a_missed_start_is_an_alert():
    # 11 and 14 Dec 2026: MPOB had published, and no watch was running.
    assert judge(missed(watch_ran=False)) == ("alert", "no-watch")


def test_a_watch_that_ran_without_getting_the_price_onto_main_is_an_alert():
    assert judge(missed()) == ("alert", "not-scraped")


def test_a_delayed_deployment_is_an_alert():
    # 21 Dec 2026, had it lasted past 16:00: main had the price, the site didn't (K33).
    assert judge(missed(main=DAY)) == ("alert", "deploy-late")


def test_an_unreachable_site_is_an_alert():
    assert judge(missed(live=None)) == ("alert", "live-unreadable")


def test_mpob_down_with_an_open_scraper_alert_is_a_quiet_note():
    # #78: the scraper alert already tells Alton; no second alert for the same cause.
    f = missed(mpob=None, mpob_status="unreachable", mpob_update=None, scraper_alert=78)
    assert judge(f) == ("quiet", "mpob-known-down")


def test_mpob_down_with_no_alert_open_is_an_alert():
    f = missed(mpob=None, mpob_status="unreachable", mpob_update=None)
    assert judge(f) == ("alert", "mpob-unreadable")


def test_the_summary_names_the_outcome_and_what_was_seen():
    text = summary(missed(live=None, watch_ran=None), "alert", "live-unreadable")
    assert text.startswith(f"### 16:00 check, {DAY}")
    assert "**Alert**" in text
    assert "no live check recorded it" in text
    assert "Live site then: couldn't be read" in text
    assert "before 16:00: couldn't be read" in text
    assert "First seen live with the day's price: 2026-12-28 12:02:09 MYT" in summary(facts(), "ok", "live")


# ---- MPOB's PDF ----

class FakeScraper:
    def __init__(self, pdf):
        self.pdf = pdf

    def fetch(self, day):
        return "https://price.mpob.gov.my/pdf/daily/ffb/" + day.isoformat(), self.pdf


def test_mpob_unanswered_or_answering_with_a_web_page_is_unreachable():
    # #78: MPOB redirected every address to its home page, with HTTP 200.
    assert mpob_facts(FakeScraper(None), date(2026, 12, 28))[:2] == (None, "unreachable")
    assert mpob_facts(FakeScraper(b"<!DOCTYPE html><title>Home</title>"), date(2026, 12, 28))[:2] == \
        (None, "unreachable")


def test_a_month_without_prices_yet_is_not_published():
    assert mpob_facts(FakeScraper(b""), date(2027, 1, 1))[:2] == (None, "ok")


def test_the_days_price_its_stamp_and_a_day_not_yet_published_are_read_from_the_pdf():
    assert mpob_facts(FakeScraper(_pdf()), date(2026, 10, 22)) == ("2026-10-22", "ok", "2026-10-22T12:00:00+08:00")
    assert mpob_facts(FakeScraper(_pdf()), date(2026, 10, 23))[:2] == ("2026-10-22", "ok")


def test_a_day_marked_ph_in_every_region_is_a_holiday():
    table = OCTOBER[:2] + [["5", "PH", "PH", "PH", "PH", "PH", "PH"]]
    assert mpob_facts(FakeScraper(_pdf(table=table)), date(2026, 10, 5))[:2] == ("2026-10-02", "holiday")


# ---- notes left on runs ----

class FakeRuns:
    """GitHub's runs, jobs and annotations. `runs` maps workflow file -> [(run id, created, job, [notes])]."""

    def __init__(self, runs):
        self.runs = runs
        self.paths = []

    def __call__(self, method, path, body=None):
        self.paths.append(path)
        for workflow, runs in self.runs.items():
            if path.startswith(f"/actions/workflows/{workflow}/runs"):
                assert "status=success" in path
                listed = [{"id": rid, "created_at": created} for rid, created, _, _ in runs]
                return 200, json.dumps({"workflow_runs": listed[::-1]}).encode()  # GitHub lists newest first
            for rid, _, job, notes in runs:
                if path == f"/actions/runs/{rid}/jobs":
                    return 200, json.dumps({"jobs": [{"id": rid * 10, "name": "build"},
                                                     {"id": rid * 10 + 1, "name": job}]}).encode()
                if path == f"/check-runs/{rid * 10 + 1}/annotations":
                    return 200, json.dumps([{"message": n} for n in notes]).encode()
        raise AssertionError(f"unexpected call {path}")


LIVE_JOB = "Check the live site serves this build's data"


def seen(day, when):
    return LIVE_NOTE.format(date=day, seen=when)


def test_the_note_the_deploy_leaves_is_the_note_the_check_reads():
    assert LIVE_SEEN.fullmatch(seen(DAY, "2026-12-28T12:02:09+08:00"))
    assert VERDICT_SEEN.fullmatch(VERDICT.format(day=DAY, kind="ok", outcome="first-seen-late"))


def test_the_first_live_check_to_see_the_days_price_is_when_it_was_first_seen():
    api = FakeRuns({"deploy_web.yml": [
        (1, "2026-12-27T23:45:00Z", LIVE_JOB, [seen("2026-12-24", "2026-12-28T07:46:00+08:00")]),
        (2, "2026-12-28T04:01:00Z", LIVE_JOB, [seen(DAY, "2026-12-28T12:02:09+08:00")]),
        (3, "2026-12-28T06:00:00Z", LIVE_JOB, [seen(DAY, "2026-12-28T14:01:00+08:00")]),
    ]})
    assert first_seen_live(api, date(2026, 12, 28)) == at(12, 2, 9)
    assert "/check-runs/31/annotations" not in api.paths  # it stops at the first


def test_no_live_check_with_the_days_price_is_none():
    api = FakeRuns({"deploy_web.yml": [
        (1, "2026-12-28T04:01:00Z", LIVE_JOB, ["The live site serves something else"]),
        (2, "2026-12-28T06:00:00Z", "build", []),
    ]})
    assert first_seen_live(api, date(2026, 12, 28)) is None


def test_a_later_start_finds_the_first_verdict_and_skips_its_own_run():
    verdict = VERDICT.format(day=DAY, kind="alert", outcome="no-watch") + " MPOB had published, ..."
    api = FakeRuns({"deadline_check.yml": [
        (7, "2026-12-28T08:05:30Z", "check", [verdict]),
        (8, "2026-12-28T09:42:00Z", "check", ["16:00 check for 2026-12-28: being judged"]),
    ]})
    assert earlier_verdict(api, date(2026, 12, 28), own_run="8") == ("alert", "no-watch", 7)
    assert earlier_verdict(api, date(2026, 12, 29), own_run="8") is None


def test_a_verdict_that_couldnt_see_the_evidence_may_be_judged_again():
    api = FakeRuns({"deadline_check.yml": [
        (7, "2026-12-28T08:05:30Z", "check", [VERDICT.format(day=DAY, kind="quiet", outcome="unverified")]),
    ]})
    assert earlier_verdict(api, date(2026, 12, 28), own_run="8") is None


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
    number = file_alert(missed(watch_ran=False), "no-watch", "https://github.com/x/y/actions/runs/1", api)
    assert number == 91
    (issue,) = api.created
    assert issue["title"] == title(DAY)
    assert "deadline-alert" in issue["labels"]
    assert api.labels["name"] == "deadline-alert"
    assert "no midday watch started" in issue["body"]
    assert "@creator35lwb-web" in issue["body"]
    assert "/actions/runs/1" in issue["body"]


def test_a_late_first_record_is_reported_as_first_verified_late_not_as_a_delay():
    # T, 28 Dec: a record after 16:00 bounds when the price was live; it doesn't
    # show it went live late. The alert sends the reader to the watch's log first.
    api = FakeGitHub()
    file_alert(facts(first_live=at(17, 10), checked_at=at(18, 30)), "first-seen-late", "run", api)
    (issue,) = api.created
    assert "wasn't verified on the site by 16:00" in issue["title"]
    assert issue["body"].startswith("No live check saw MPOB's official FFB price")
    assert "first recorded" in issue["body"]
    assert "midday watch's log" in issue["body"]
    assert "2026-12-28 17:10:00 MYT" in issue["body"]
    for overclaim in ("reached the site only after", "wasn't on the live site"):
        assert overclaim not in issue["body"]


def test_the_second_start_of_the_day_files_nothing_more():
    # The timer and GitHub's schedule both start the check.
    api = FakeGitHub(existing=[(91, title(DAY))])
    assert file_alert(missed(live=None), "live-unreadable", "run", api) == 91
    assert api.created == []


def test_an_alert_that_cant_be_filed_is_reported(capsys):
    def broken(method, path, body=None):
        raise OSError("GitHub is down")
    assert file_alert(missed(live=None), "live-unreadable", "run", broken) is None
    assert "::error::" in capsys.readouterr().out


# ---- the run ----

@pytest.fixture
def run_env(monkeypatch, tmp_path):
    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/repo")
    monkeypatch.setenv("GH_TOKEN", "test-token")
    monkeypatch.setenv("GITHUB_RUN_ID", "8")
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(tmp_path / "summary.md"))
    monkeypatch.setattr(deadline, "earlier_verdict", lambda api, day, own: None)
    return tmp_path / "summary.md"


def test_every_verdict_is_left_as_a_note_and_a_quiet_one_files_nothing(monkeypatch, capsys, run_env):
    monkeypatch.setattr(deadline, "gather", lambda day, now, api: missed(mpob="2026-12-24"))
    monkeypatch.setattr(deadline, "file_alert", lambda *a: pytest.fail("a quiet note must not file an issue"))
    assert deadline.main(AT_1605) == 0
    out = capsys.readouterr().out
    assert "::notice::16:00 check for 2026-12-28: quiet/not-published." in out
    assert "Note:" in run_env.read_text(encoding="utf-8")


def test_on_time_is_noted_too(monkeypatch, capsys, run_env):
    monkeypatch.setattr(deadline, "gather", lambda day, now, api: facts())
    assert deadline.main(AT_1605) == 0
    assert "::notice::16:00 check for 2026-12-28: ok/live." in capsys.readouterr().out


def test_a_later_start_repeats_the_first_verdict_and_judges_nothing(monkeypatch, capsys, run_env):
    monkeypatch.setattr(deadline, "earlier_verdict", lambda api, day, own: ("alert", "no-watch", 7))
    monkeypatch.setattr(deadline, "gather", lambda *a: pytest.fail("the day is already judged"))
    assert deadline.main(at(18, 30)) == 0
    assert "already judged by run 7 (alert/no-watch)" in capsys.readouterr().out
    assert "Already judged by run 7" in run_env.read_text(encoding="utf-8")
