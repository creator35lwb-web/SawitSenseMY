"""The deploy builds what the scraper pushed, and the live site shows it (K33).

Author: SS (Claude Code), Dec 2026
"""

import subprocess

import pytest

from monitor import deploy_check
from monitor.deploy_check import main, verify_live, wait_for_revision

BUILT = "2026-12-21T12:01:12.000000+08:00"


# ---- the revision check, with stand-ins ----

def test_a_checkout_that_already_holds_the_commit_builds_at_once():
    refreshed = []
    assert wait_for_revision(lambda: True, lambda: refreshed.append(1), tries=3, wait=0, sleep=lambda s: None)
    assert refreshed == []


def test_a_commit_that_arrives_late_is_fetched_and_built():
    holds = iter([False, False, True])
    refreshed = []
    assert wait_for_revision(lambda: next(holds), lambda: refreshed.append(1), tries=6, wait=0,
                             sleep=lambda s: None)
    assert len(refreshed) == 2


def test_the_wait_for_the_commit_is_bounded():
    refreshed, slept = [], []
    assert not wait_for_revision(lambda: False, lambda: refreshed.append(1), tries=6, wait=10,
                                 sleep=slept.append)
    assert len(refreshed) == 6
    assert sum(slept) == 60


# ---- the revision check, against real git repositories ----

def _git(cwd, *args) -> str:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


def _commit(repo, scraped_at: str) -> str:
    (repo / "latest.json").write_text(f'{{"scraped_at": "{scraped_at}"}}\n', encoding="utf-8")
    _git(repo, "add", "latest.json")
    _git(repo, "commit", "--quiet", "-m", f"data: update prices {scraped_at}")
    return _git(repo, "rev-parse", "HEAD")


@pytest.fixture
def repos(tmp_path, monkeypatch):
    """The scraper's clone, GitHub's copy of main, and a deploy's checkout of an older main."""
    for key, value in (("GIT_AUTHOR_NAME", "Test"), ("GIT_AUTHOR_EMAIL", "test@example.invalid"),
                       ("GIT_COMMITTER_NAME", "Test"), ("GIT_COMMITTER_EMAIL", "test@example.invalid")):
        monkeypatch.setenv(key, value)
    origin, scraper, deploy = tmp_path / "origin.git", tmp_path / "scraper", tmp_path / "deploy"
    _git(tmp_path, "init", "--quiet", "--bare", "--initial-branch=main", str(origin))
    _git(tmp_path, "clone", "--quiet", origin.as_uri(), str(scraper))
    _git(scraper, "checkout", "--quiet", "-b", "main")
    _commit(scraper, "2026-12-18T12:00:00+08:00")
    _git(scraper, "push", "--quiet", "origin", "main")
    # The deploy checked out main before the scraper's next push reached it.
    _git(tmp_path, "clone", "--quiet", "--branch", "main", origin.as_uri(), str(deploy))
    monkeypatch.setattr(deploy_check, "REVISION_WAIT", 0)
    monkeypatch.chdir(deploy)
    return scraper, deploy


def test_a_deploy_started_on_the_older_main_builds_the_pushed_commit(repos, capsys):
    # 21 Dec: the dispatch was recorded against the previous head of main.
    scraper, deploy = repos
    pushed = _commit(scraper, BUILT)
    _git(scraper, "push", "--quiet", "origin", "main")
    assert main(["revision", pushed]) == 0
    assert _git(deploy, "rev-parse", "HEAD") == pushed
    assert "holds" in capsys.readouterr().out


def test_a_newer_commit_on_top_is_kept_not_rolled_back(repos):
    scraper, deploy = repos
    pushed = _commit(scraper, BUILT)
    newer = _commit(scraper, "2026-12-21T13:24:38+08:00")
    _git(scraper, "push", "--quiet", "origin", "main")
    assert main(["revision", pushed]) == 0
    assert _git(deploy, "rev-parse", "HEAD") == newer


def test_a_commit_that_never_reaches_main_stops_the_deploy(repos, capsys):
    scraper, deploy = repos
    before = _git(deploy, "rev-parse", "HEAD")
    never_pushed = _commit(scraper, BUILT)
    assert main(["revision", never_pushed]) == 1
    assert "::error::" in capsys.readouterr().out
    assert _git(deploy, "rev-parse", "HEAD") == before


# ---- the live check ----

def _looks(*answers):
    answers = iter(answers)

    def fetch():
        answer = next(answers)
        if isinstance(answer, Exception):
            raise answer
        return {"scraped_at": answer}
    return fetch


def test_the_live_site_serving_the_built_snapshot_passes():
    assert verify_live(BUILT, _looks(BUILT), tries=3, wait=0, sleep=lambda s: None, report=lambda m: None)


def test_a_passing_live_check_notes_the_live_ffb_date_and_when_it_was_seen():
    # D40: the 16:00 check reads this note as proof of what the site served, and when.
    from datetime import datetime, timedelta, timezone
    from monitor.deploy_check import LIVE_NOTE
    seen = datetime(2026, 12, 28, 12, 2, 9, tzinfo=timezone(timedelta(hours=8)))
    lines = []
    fetch = lambda: {"scraped_at": BUILT, "ffb": {"date": "2026-12-28"}}  # noqa: E731
    assert verify_live(BUILT, fetch, tries=1, wait=0, sleep=lambda s: None, report=lines.append, now=lambda: seen)
    assert lines[-1] == "::notice title=Live check::" + LIVE_NOTE.format(
        date="2026-12-28", seen="2026-12-28T12:02:09+08:00")


def test_no_note_without_a_live_ffb_date_or_when_the_check_fails():
    lines = []
    assert verify_live(BUILT, _looks(BUILT), tries=1, wait=0, sleep=lambda s: None, report=lines.append)
    assert not any("::notice" in line for line in lines)
    lines.clear()
    assert not verify_live(BUILT, _looks("2026-12-18T12:00:00+08:00"), tries=1, wait=0,
                           sleep=lambda s: None, report=lines.append)
    assert not any("::notice" in line for line in lines)


def test_a_newer_live_snapshot_passes():
    # A later scrape's deploy may already have replaced this one.
    assert verify_live(BUILT, _looks("2026-12-21T13:24:38+08:00"), tries=3, wait=0,
                       sleep=lambda s: None, report=lambda m: None)


def test_the_live_site_catching_up_passes():
    older = "2026-12-21T07:27:49+08:00"
    assert verify_live(BUILT, _looks(older, OSError("timed out"), BUILT), tries=5, wait=0,
                       sleep=lambda s: None, report=lambda m: None)


def test_an_older_live_snapshot_after_every_look_fails_with_what_it_saw():
    # What the 21 Dec deploy would have shown: a successful build of older data.
    older = "2026-12-21T07:27:49+08:00"
    messages, slept = [], []
    assert not verify_live(BUILT, _looks(*[older] * 12), tries=12, wait=30, sleep=slept.append,
                           report=messages.append)
    assert sum(slept) == 330
    assert messages[-1].startswith("::error::")
    assert older in messages[-1]
    assert BUILT in messages[-1]


def test_an_unreadable_live_site_fails_after_every_look():
    messages = []
    assert not verify_live(BUILT, _looks(*[ValueError("not JSON")] * 3), tries=3, wait=0,
                           sleep=lambda s: None, report=messages.append)
    assert "no readable snapshot" in messages[-1]
