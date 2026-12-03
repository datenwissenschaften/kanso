import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from kanso_runner import cli
from kanso_runner.plans import SPLIT, Progress, chosen, open_steps, read_plans, request

scenarios("plans.feature")

SUITE_PLAN = """# retro-speedlab-suite: implementation plan

## Decisions (owner)
1. **History:** one squashed commit.

## Open work, in order
1. (owner) **Old folders into `_bak`:** move them.
2. **Media pipeline:** needs librosa.
   Next action: add a `media` extra.
3. **Phase 3 leftovers:**
   - **Typed backend:** pyright excludes the backend.

## Risks
- **One lock** over CUDA torch.
"""
MUSIC_PLAN = """# Music A/B tests: development plan

## Design

### Mute
The engine mutes.

## Open
- Two minutes is a first guess.
"""


def git(path: Path, *arguments: str, day: str) -> None:
    identity = ["-c", "user.name=RetroSpeedLab", "-c", "user.email=maintainer@retrospeedlab.com"]
    environment = {**os.environ, "GIT_COMMITTER_DATE": f"{day}T10:00:00"}
    subprocess.run(["git", *identity, *arguments], cwd=path, check=True, capture_output=True, env=environment)


def committed(path: Path, plans: dict[str, tuple[str, str]]) -> Path:
    (path / "docs").mkdir(parents=True)
    git(path, "init", "--quiet", "--initial-branch=main", day="2026-11-01")
    for name, (text, day) in plans.items():
        (path / "docs" / f"{name}-implementation-plan.md").write_text(text, encoding="utf-8")
        git(path, "add", ".", day=day)
        git(path, "commit", "--quiet", "-m", f"docs: {name}", "--date", f"{day}T10:00:00", day=day)
    return path


@given(
    parsers.parse('RetroSpeedLab\'s plans "suite" from November and "music-ab" from December on main'),
    target_fixture="texts",
)
def texts(tmp_path: Path) -> dict[str, str]:
    plans = {"music-ab": (MUSIC_PLAN, "2026-12-01"), "suite": (SUITE_PLAN, "2026-11-01")}
    return read_plans(committed(tmp_path / "suite", plans), "main")


@pytest.fixture
def progress() -> Progress:
    return Progress(None, None, [])


@given(parsers.parse('every step of "{name}" is tagged (owner)'))
def owner_only(texts: dict[str, str], name: str) -> None:
    texts[name] = texts[name].replace("2. **Media", "2. (owner) **Media").replace("3. **Phase", "3. (owner) **Phase")


@given(parsers.parse('"{name}" is the plan in work'))
def in_work(progress: Progress, name: str) -> None:
    progress.current = name


@given(parsers.parse('the owner asked for "{name}" first'))
def first(progress: Progress, name: str) -> None:
    progress.first = name


@given(parsers.parse('"{name}" stopped after failing steps'))
def stopped(progress: Progress, name: str) -> None:
    progress.stopped.append(name)


@when("the runner looks for the next step", target_fixture="picked")
def picked(texts: dict[str, str], progress: Progress) -> tuple[str, str] | None:
    return chosen(texts, progress)


@then(parsers.parse('it picks "{line}" of "{name}"'))
def picks(picked: tuple[str, str] | None, line: str, name: str) -> None:
    assert picked is not None
    assert (picked[0], picked[1].splitlines()[0]) == (name, line)


@then(parsers.parse('it picks the split request of "{name}"'))
def picks_split(picked: tuple[str, str] | None, name: str) -> None:
    assert picked == (name, SPLIT)


def test_a_step_keeps_its_indented_lines_and_other_sections_are_ignored() -> None:
    assert open_steps(SUITE_PLAN) == [
        "2. **Media pipeline:** needs librosa.\n   Next action: add a `media` extra.",
        "3. **Phase 3 leftovers:**\n   - **Typed backend:** pyright excludes the backend.",
    ]


def test_notes_under_open_are_never_work() -> None:
    assert open_steps("# Notes\n\n## Open\n- A question.\n") == []


def test_plans_are_read_from_the_ref_oldest_first_and_other_docs_are_skipped(tmp_path: Path) -> None:
    repository = committed(
        tmp_path / "suite", {"zeta": ("# zeta\n", "2026-11-01"), "alpha": ("# alpha\n", "2026-12-01")}
    )
    (repository / "docs" / "operations.md").write_text("# Ops\n", encoding="utf-8")
    git(repository, "add", ".", day="2026-12-02")
    git(repository, "commit", "--quiet", "-m", "docs: ops", day="2026-12-02")

    assert list(read_plans(repository, "main").items()) == [("zeta", "# zeta\n"), ("alpha", "# alpha\n")]


def test_the_request_names_the_plan_and_the_step() -> None:
    prompt = request("suite", "2. **Media pipeline:** needs librosa.")

    assert "docs/suite-implementation-plan.md" in prompt
    assert "\n\n2. **Media pipeline:** needs librosa.\n\n" in prompt


def test_next_prints_the_step_as_json_and_signals_when_nothing_is_open(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repository = committed(tmp_path / "suite", {"suite": (SUITE_PLAN, "2026-11-01")})
    monkeypatch.setattr(sys, "argv", ["kanso-runner", "next", "--repository", str(repository), "--ref", "main"])

    assert cli.main() == 0
    shown = json.loads(capsys.readouterr().out)
    assert (shown["plan"], shown["path"]) == ("suite", "docs/suite-implementation-plan.md")
    assert shown["step"].startswith("2. **Media pipeline:**")

    monkeypatch.setattr(sys, "argv", [*sys.argv, "--stopped", "suite"])
    assert cli.main() == cli.NOTHING_OPEN
