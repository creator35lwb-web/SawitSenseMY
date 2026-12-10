"""Checks on the GitHub workflows, so a failure can't go unnoticed.

Author: SS (Claude Code), Oct 2026
"""

import re
from pathlib import Path

import pytest

WORKFLOWS = Path(__file__).parent.parent.parent / ".github" / "workflows"


def test_scraper_alert_also_fires_when_a_run_runs_out_of_time():
    # A run that hits timeout-minutes is cancelled, not failed. On 21 Oct
    # 2026 one did, published nothing, and raised no alert (K23).
    workflow = (WORKFLOWS / "scraper_cron.yml").read_text(encoding="utf-8")
    alert_step = workflow.split("- name: Open alert issue on failure", 1)[1]
    assert "if: failure() || cancelled()" in alert_step.split("uses:", 1)[0]


def test_vulnerability_alert_fires_on_a_scheduled_run_but_not_on_a_pull_request():
    # D19: a hit in the weekly check files an alert issue, also when the run
    # runs out of time (K23). On a pull request the failed check is the alert.
    workflow = (WORKFLOWS / "vulnerability_watchdog.yml").read_text(encoding="utf-8")
    alert_step = workflow.split("- name: Open alert issue on a known vulnerability", 1)[1]
    condition = "if: (failure() || cancelled()) && github.event_name != 'pull_request'"
    assert condition in alert_step.split("uses:", 1)[0]
    # The check writes its findings where the alert step reads them.
    assert workflow.count("VULN_REPORT: ${{ runner.temp }}/vulnerabilities.md") == 2


def test_a_change_to_the_pinned_versions_is_checked_before_it_merges():
    workflow = (WORKFLOWS / "vulnerability_watchdog.yml").read_text(encoding="utf-8")
    pull_request = workflow.split("pull_request:", 1)[1].split("workflow_dispatch:", 1)[0]
    assert "- 'backend/requirements.lock'" in pull_request


ALERTING_WORKFLOWS = ("scraper_cron", "deploy_web", "freshness_watchdog", "feedback_watchdog",
                      "vulnerability_watchdog")


@pytest.mark.parametrize("name", ALERTING_WORKFLOWS)
def test_a_repeat_failure_comments_on_the_open_alert(name):
    # D25: on 10 Nov 2026 the scraper failed while its alert from 7 Nov was
    # still open. The step skipped filing, so the failure told nobody.
    workflow = (WORKFLOWS / f"{name}.yml").read_text(encoding="utf-8")
    already_open = workflow.split("if (existing.data.length > 0) {", 1)[1].split("return;", 1)[0]
    assert "github.rest.issues.createComment(" in already_open
    assert "issue_number: existing.data[0].number" in already_open


@pytest.mark.parametrize("name", ALERTING_WORKFLOWS)
def test_an_alert_step_may_write_to_issues(name):
    workflow = (WORKFLOWS / f"{name}.yml").read_text(encoding="utf-8")
    assert "issues: write" in workflow


MIDDAY = WORKFLOWS / "midday_watch.yml"


def test_the_midday_watch_can_start_a_scrape_but_not_write():
    # D33: the scraper stays the only writer (#61). The watch only reads and dispatches.
    workflow = MIDDAY.read_text(encoding="utf-8")
    permissions = workflow.split("permissions:", 1)[1].split("concurrency:", 1)[0]
    assert "contents: read" in permissions
    assert "actions: write" in permissions
    assert "contents: write" not in workflow
    assert "issues: write" not in workflow
    # Its own group: a watch waiting for noon must never hold up a scrape.
    assert "group: midday-watch" in workflow
    assert "python -m monitor.midday" in workflow


def test_the_midday_watch_starts_on_weekdays_from_10_40_to_15_40_myt():
    crons = re.findall(r"cron: '([^']+)'", MIDDAY.read_text(encoding="utf-8"))
    assert crons
    for cron in crons:
        minutes, hours, _, _, weekdays = cron.split()
        assert weekdays == "1-5"
        utc = [int(h) for h in re.split(r"[,-]", hours)]
        assert min(utc) >= 2  # 10:00 MYT
        assert max(utc) <= 7  # 15:59 MYT


def test_the_midday_watch_may_wait_until_16_00():
    # A start at 10:40 MYT may wait 320 minutes; GitHub stops a job at 360.
    timeout = int(re.search(r"timeout-minutes: (\d+)", MIDDAY.read_text(encoding="utf-8")).group(1))
    assert 320 <= timeout <= 360
