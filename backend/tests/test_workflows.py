"""Checks on the GitHub workflows, so a failure can't go unnoticed.

Author: SS (Claude Code), Oct 2026
"""

import json
import re
import runpy
import textwrap
import tomllib
from datetime import time
from pathlib import Path

import pytest

from monitor.midday import DEADLINE, FIRST_CHECK

WORKFLOWS = Path(__file__).parent.parent.parent / ".github" / "workflows"


def _run_quality_check(tmp_path, monkeypatch, latest: dict) -> int:
    """Run the scraper workflow's own data-quality step against `latest`. Returns its exit code."""
    workflow = (WORKFLOWS / "scraper_cron.yml").read_text(encoding="utf-8")
    script = textwrap.dedent(workflow.split("python - <<'EOF'\n", 1)[1].split("\n          EOF", 1)[0])
    (tmp_path / "check.py").write_text(script, encoding="utf-8")
    data = tmp_path / "backend" / "data"
    data.mkdir(parents=True)
    (data / "latest.json").write_text(json.dumps(latest), encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    with pytest.raises(SystemExit) as stop:
        runpy.run_path(str(tmp_path / "check.py"))
    return stop.value.code


def test_a_kept_cpo_price_alone_is_noted_and_the_run_passes(tmp_path, monkeypatch, capsys):
    # D34: MPOC's bot check failed 8 runs from 14 Nov to 10 Dec 2026, though
    # each published MPOB's prices.
    latest = {"cpo": {"date": "2026-12-07", "carried_forward": True}, "warnings": []}
    assert _run_quality_check(tmp_path, monkeypatch, latest) == 0
    assert "::warning::MPOC's CPO price couldn't be read this run" in capsys.readouterr().out


def test_a_warning_fails_the_run_so_the_alert_is_raised(tmp_path, monkeypatch, capsys):
    warning = "MPOB daily FFB reference price unavailable this run; kept the previous prices (2026-12-09)"
    assert _run_quality_check(tmp_path, monkeypatch, {"cpo": {"date": "2026-12-09"}, "warnings": [warning]}) == 1
    assert f"::error::{warning}" in capsys.readouterr().out


def test_a_clean_run_passes_without_a_note(tmp_path, monkeypatch, capsys):
    assert _run_quality_check(tmp_path, monkeypatch, {"cpo": {"date": "2026-12-09"}, "warnings": []}) == 0
    assert capsys.readouterr().out == ""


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


TIMER = WORKFLOWS.parent.parent / "timer" / "wrangler.toml"


def test_the_outside_timer_starts_the_watch_on_weekdays_in_time_for_noon():
    # D37: Cloudflare runs crons in UTC and numbers weekdays from 1 = Sunday,
    # so "1-5" there would mean Sunday to Thursday. The days must be named.
    config = tomllib.loads(TIMER.read_text(encoding="utf-8"))
    cron = config["triggers"]["crons"][0]
    minute, hours, day, month, weekdays = cron.split()
    assert (day, month, weekdays) == ("*", "*", "MON-FRI")
    starts = [time(int(hour) + 8, int(minute)) for hour in hours.split(",")]  # UTC to MYT
    assert starts[0] <= FIRST_CHECK  # running when MPOB updates at about noon
    assert len(starts) >= 2  # a second start covers a missed first one
    assert max(starts) < DEADLINE


def test_the_outside_timer_has_no_web_address_and_keeps_its_key_out_of_its_file():
    config = tomllib.loads(TIMER.read_text(encoding="utf-8"))
    assert config["workers_dev"] is False
    assert config["preview_urls"] is False
    assert config["main"] == "worker.mjs"
    assert "vars" not in config  # its two settings are Cloudflare secrets (timer/README.md)


DEADLINE_CHECK = WORKFLOWS / "deadline_check.yml"


def test_the_timer_and_github_both_start_the_16_00_check_at_16_05_on_weekdays():
    # D40: either starter failing mustn't silence the check. The Worker starts
    # the check, not the watch, for a start from 16:00 MYT (start_watch.mjs).
    config = tomllib.loads(TIMER.read_text(encoding="utf-8"))
    assert config["triggers"]["crons"][1:] == ["5 8 * * MON-FRI"]  # Cloudflare: 08:05 UTC, named days
    assert re.findall(r"cron: '([^']+)'", DEADLINE_CHECK.read_text(encoding="utf-8")) == ["5 8 * * 1-5"]
    assert time(8 + 8, 5) > DEADLINE
    assert "workflow_dispatch:" in DEADLINE_CHECK.read_text(encoding="utf-8")


def test_the_16_00_check_only_reads_and_files_its_issue():
    workflow = DEADLINE_CHECK.read_text(encoding="utf-8")
    permissions = workflow.split("permissions:", 1)[1].split("concurrency:", 1)[0]
    assert "contents: read" in permissions
    assert "actions: read" in permissions
    assert "checks: read" in permissions  # the deploys' live-check notes
    assert "issues: write" in permissions
    assert "contents: write" not in workflow
    assert "actions: write" not in workflow
    assert "python -m monitor.deadline" in workflow
    # Its own group: it never waits behind, or holds up, a watch or a scrape.
    assert "group: deadline-check" in workflow


def _machines(name: str) -> list:
    workflow = (WORKFLOWS / f"{name}.yml").read_text(encoding="utf-8")
    return re.findall(r"^    runs-on: (\S+)", workflow, re.MULTILINE)


@pytest.mark.parametrize("name", ("scraper_cron", "midday_watch", "deadline_check"))
def test_the_jobs_that_read_mpob_stay_off_amazons_cloud(name):
    # D38: MPOB refuses connections from AWS. Since 28 Oct 2026 GitHub runs its
    # ordinary Linux machines (ubuntu-24.04) on AWS or Azure. From 9 Dec evening
    # to 16 Dec, MPOB refused 8 of 8 scraper runs on AWS and 0 of 10 on Azure.
    assert _machines(name) == ["ubuntu-24.04-arm"]


def test_ci_tests_the_backend_on_the_scrapers_machine_type():
    # The scraper's hash-locked packages must install there, or it can't run.
    assert _machines("ci")[0] == _machines("scraper_cron")[0]


def test_the_scraper_tells_the_deploy_which_commit_it_pushed():
    # K33: on 21 Dec 2026 a dispatch made 3 s after the push was recorded
    # against the previous head of main, and the deploy published older data.
    workflow = (WORKFLOWS / "scraper_cron.yml").read_text(encoding="utf-8")
    assert 'echo "sha=$(git rev-parse HEAD)" >> "$GITHUB_OUTPUT"' in workflow
    assert "PUSHED: ${{ steps.commit.outputs.sha }}" in workflow
    assert '--ref main -f revision="$PUSHED"' in workflow


def test_the_deploy_builds_the_pushed_commit_and_checks_the_live_site():
    workflow = (WORKFLOWS / "deploy_web.yml").read_text(encoding="utf-8")
    build = workflow.split("\n  build:\n", 1)[1].split("\n  deploy:\n", 1)[0]
    # The branch's newest commit, with enough history to see the pushed one in it.
    assert "ref: ${{ github.ref }}" in build
    assert "fetch-depth: 50" in build
    assert build.index('monitor.deploy_check revision "$REVISION"') < build.index("flutter build web")
    verify = workflow.split("\n  verify:\n", 1)[1].split("\n  alert:\n", 1)[0]
    assert "needs: [build, deploy]" in verify
    assert 'monitor.deploy_check live "$BUILT"' in verify
    # A mismatch that remains reaches the deploy-alert issue.
    alert = workflow.split("\n  alert:\n", 1)[1]
    assert "needs: [build, deploy, verify]" in alert
    assert "if: failure()" in alert
