"""Tests for the midday price watch (D33, #61).

Each case #61 asks for: a stale or current site, MPOB timing out, a holiday
or a partial holiday, overlapping runs, and a pending deploy. The day is run
on a fake clock, so nothing waits and nothing contacts MPOB or GitHub.

Author: SS (Claude Code), Dec 2026
"""

from datetime import date, datetime, timedelta

import pytest

from monitor.midday import (
    AFTER_DISPATCH,
    INTERVAL,
    MAX_DISPATCHES,
    Check,
    decide,
    mpob_state,
    summary,
    watch,
)
from scrapers.mpob_ffb import MYT, day_without_prices

from .test_mpob_ffb import OCTOBER, _pdf

TODAY = "2026-12-10"      # a Thursday
YESTERDAY = "2026-12-09"


class TestWhatToDo:
    def test_done_when_the_site_shows_todays_price(self):
        assert decide(TODAY, Check(live=TODAY, main=TODAY, mpob=TODAY)) == "live"

    def test_dispatch_when_mpob_has_todays_price_and_the_site_doesnt(self):
        assert decide(TODAY, Check(live=YESTERDAY, main=YESTERDAY, mpob=TODAY)) == "dispatch"

    def test_wait_while_mpob_hasnt_published(self):
        check = Check(live=YESTERDAY, main=YESTERDAY, mpob=YESTERDAY, mpob_status="not-yet")
        assert decide(TODAY, check) == "waiting"

    def test_wait_while_mpob_doesnt_answer(self):
        check = Check(live=YESTERDAY, main=YESTERDAY, mpob_status="unreachable")
        assert decide(TODAY, check) == "unreachable"

    def test_done_on_a_holiday_everywhere(self):
        check = Check(live=YESTERDAY, main=YESTERDAY, mpob=YESTERDAY, mpob_status="no-prices-today")
        assert decide(TODAY, check) == "holiday"

    def test_a_holiday_in_some_regions_still_has_a_price_to_publish(self):
        # MPOB's newest priced day is today when any region has a price.
        assert decide(TODAY, Check(live=YESTERDAY, main=YESTERDAY, mpob=TODAY)) == "dispatch"

    def test_no_second_scrape_while_one_is_queued_or_running(self):
        check = Check(live=YESTERDAY, main=YESTERDAY, busy=True, mpob=TODAY)
        assert decide(TODAY, check) == "scraping"

    def test_no_scrape_when_main_already_has_the_price(self):
        # The scraper committed it; the deploy it dispatched is on the way.
        assert decide(TODAY, Check(live=YESTERDAY, main=TODAY, mpob=TODAY)) == "deploying"

    def test_a_late_row_from_an_earlier_day_is_worth_a_scrape(self):
        # 9 Dec 2026: the site kept 8 Dec's price while MPOB had 9 Dec's.
        check = Check(live="2026-12-08", main="2026-12-08", mpob=YESTERDAY, mpob_status="not-yet")
        assert decide(TODAY, check) == "dispatch"

    def test_scrape_when_mpob_is_newer_than_main_too(self):
        check = Check(live="2026-12-08", main=YESTERDAY, mpob=TODAY)
        assert decide(TODAY, check) == "dispatch"

    def test_an_unreadable_live_site_is_judged_by_main(self):
        assert decide(TODAY, Check(live=None, main=TODAY, mpob=TODAY)) == "live-unknown"
        assert decide(TODAY, Check(live=None, main=YESTERDAY, mpob=TODAY)) == "dispatch"


class FakeDay:
    """A day on a fake clock: MPOB publishes at `published`, and a dispatched
    scrape puts the price on main at once and on the site 3 minutes later."""

    def __init__(self, start, published=None, holiday=False, unreachable=False,
                 dispatch_works=True, scrape_lands=True, deploy_works=True):
        self.t = start
        self.published, self.holiday, self.unreachable = published, holiday, unreachable
        self.dispatch_works, self.scrape_lands, self.deploy_works = dispatch_works, scrape_lands, deploy_works
        self.scraped_at = None
        self.dispatches = 0
        self.looks = []

    def now(self):
        return self.t

    def sleep(self, seconds):
        assert seconds > 0
        self.t += timedelta(seconds=seconds)

    def look(self, today: date) -> Check:
        self.looks.append(self.t)
        out = self.published is not None and self.t >= self.published
        on_main = self.scraped_at is not None
        live = on_main and self.deploy_works and self.t >= self.scraped_at + timedelta(minutes=3)
        if self.unreachable:
            mpob, status = None, "unreachable"
        elif out:
            mpob, status = TODAY, "ok"
        else:
            mpob, status = YESTERDAY, "no-prices-today" if self.holiday else "not-yet"
        return Check(live=TODAY if live else YESTERDAY, main=TODAY if on_main else YESTERDAY,
                     mpob=mpob, mpob_status=status, mpob_update=f"{TODAY}T12:00:00+08:00" if out else None)

    def dispatch(self):
        self.dispatches += 1
        if self.dispatch_works and self.scrape_lands:
            self.scraped_at = self.t
        return self.dispatch_works

    def run(self):
        return watch(self.look, self.dispatch, self.now, self.sleep)


def at(hour, minute=0, day=10):
    return datetime(2026, 12, day, hour, minute, tzinfo=MYT)


class TestADay:
    def test_an_early_start_waits_for_noon_and_dispatches_once(self):
        day = FakeDay(at(10, 40), published=at(12, 0))
        rec = day.run()
        assert rec.outcome == "live"
        assert day.dispatches == 1
        assert day.looks[:3] == [at(10, 40), at(11, 55), at(12, 5)]
        assert rec.mpob_seen == at(12, 5)
        assert rec.dispatched == [at(12, 5)]
        # Checked again sooner after the dispatch, and found it live.
        assert rec.live_at == at(12, 5) + AFTER_DISPATCH
        assert "today's price was live at 12:09 MYT" in summary(rec)
        assert "stamped 12:00" in summary(rec)

    def test_a_start_after_noon_dispatches_at_once(self):
        day = FakeDay(at(14, 10), published=at(12, 0))
        rec = day.run()
        assert rec.dispatched == [at(14, 10)]
        assert rec.live_at == at(14, 14)

    def test_a_price_already_live_ends_the_day_at_the_first_check(self):
        day = FakeDay(at(13, 0), published=at(12, 0))
        day.scraped_at = at(12, 20)
        rec = day.run()
        assert (rec.outcome, rec.checks, day.dispatches) == ("live", 1, 0)
        assert "already live at 13:00" in summary(rec)

    def test_no_price_by_16_00_is_recorded_as_such(self):
        day = FakeDay(at(11, 10))
        rec = day.run()
        assert rec.outcome == "not-published"
        assert day.looks[-1] == at(16, 0)
        assert all(b - a <= INTERVAL for a, b in zip(day.looks[1:], day.looks[2:]))
        assert day.dispatches == 0
        assert "MPOB had published no price for today by 16:00" in summary(rec)

    def test_a_holiday_ends_the_day_at_once(self):
        rec = FakeDay(at(12, 10), holiday=True).run()
        assert (rec.outcome, rec.checks) == ("holiday", 1)

    def test_mpob_timing_out_all_afternoon(self):
        rec = FakeDay(at(12, 10), unreachable=True).run()
        assert rec.outcome == "unreachable"
        assert rec.mpob_failures == rec.checks
        assert f"{rec.checks} of {rec.checks} checks failed" in summary(rec)

    def test_a_deploy_that_never_arrives(self):
        rec = FakeDay(at(12, 10), published=at(12, 0), deploy_works=False).run()
        assert rec.outcome == "deploying"
        assert len(rec.dispatched) == 1

    def test_a_failed_dispatch_is_retried_but_not_forever(self):
        day = FakeDay(at(12, 10), published=at(12, 0), dispatch_works=False)
        rec = day.run()
        assert rec.dispatch_failed
        assert day.dispatches > MAX_DISPATCHES  # failures don't count against the limit
        assert "could not be dispatched" in summary(rec)

    def test_a_scrape_that_never_lands_is_dispatched_at_most_three_times(self):
        day = FakeDay(at(12, 10), published=at(12, 0), scrape_lands=False)
        rec = day.run()
        assert day.dispatches == MAX_DISPATCHES
        assert rec.outcome == "dispatch"

    def test_after_16_00_it_checks_once(self):
        day = FakeDay(at(17, 30), published=at(12, 0))
        rec = day.run()
        assert rec.checks == 1
        assert not rec.watching
        assert rec.dispatched == [at(17, 30)]
        assert "single check" in summary(rec)

    def test_at_a_weekend_it_checks_once(self):
        rec = FakeDay(at(12, 10, day=12)).run()  # a Saturday
        assert rec.checks == 1
        assert not rec.watching


class TestReadingMpob:
    class FakeScraper:
        def __init__(self, pdf):
            self.pdf = pdf

        def fetch(self, day):
            return "https://price.mpob.gov.my/pdf/daily/ffb/x", self.pdf

    def test_todays_price(self):
        assert mpob_state(self.FakeScraper(_pdf()), date(2026, 10, 22)) == (
            "2026-10-22", "ok", "2026-10-22T12:00:00+08:00")

    def test_not_yet_published(self):
        newest, status, _ = mpob_state(self.FakeScraper(_pdf()), date(2026, 10, 23))
        assert (newest, status) == ("2026-10-22", "not-yet")

    def test_a_day_marked_ph_everywhere(self):
        table = OCTOBER[:2] + [["5", "PH", "PH", "PH", "PH", "PH", "PH"]]
        newest, status, _ = mpob_state(self.FakeScraper(_pdf(table=table)), date(2026, 10, 5))
        assert (newest, status) == ("2026-10-02", "no-prices-today")

    def test_mpob_not_answering(self):
        assert mpob_state(self.FakeScraper(None), date(2026, 10, 22))[1] == "unreachable"

    def test_a_month_without_a_document_yet(self):
        assert mpob_state(self.FakeScraper(b""), date(2026, 11, 2))[1] == "not-yet"

    def test_a_document_that_isnt_mpobs_summary(self):
        assert mpob_state(self.FakeScraper(b"<html>bot check</html>"), date(2026, 10, 22))[1] == "unreachable"


class TestDayWithoutPrices:
    @pytest.mark.parametrize("day, expected", [(3, True), (4, True), (22, False), (23, False)])
    def test_nt_or_ph_in_every_region(self, day, expected):
        # OCTOBER has NT on the 3rd, PH on the 4th, prices on the 22nd, no 23rd.
        assert day_without_prices(_pdf(), date(2026, 10, day)) is expected

    def test_a_holiday_in_some_regions_only(self):
        table = OCTOBER[:5] + [["22", "47.82", "48.20", "48.12", "48.08", "PH", "PH"]]
        assert day_without_prices(_pdf(table=table), date(2026, 10, 22)) is False
