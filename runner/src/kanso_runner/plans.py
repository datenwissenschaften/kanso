import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

PLAN_PATH = "docs/{name}-implementation-plan.md"
PLAN_FILE = re.compile(r"docs/(?P<name>[\w-]+)-implementation-plan\.md")
HEADING = re.compile(r"^#{1,2} ")
STEPS = re.compile(r"^## (?:Steps|Open work)\b")
DESIGN = "## Design"
ITEM = re.compile(r"^(?:\d+\.|-) ")
OWNER_ITEM = re.compile(r"^(?:\d+\.|-) \(owner\)")
SPLIT = (
    "Split the plan's Design into a `## Steps` list of numbered items, each small enough for one session and with "
    "its next action, then implement the first of them."
)
REQUEST = """Work on the implementation plan {path} with the Kanso skill, one step per session. Implement exactly
this step of it and nothing else:

{step}

Keep every check green. In the same commit, remove the step from the plan, or narrow it to what is left with a new
next action. When the step is too big for one session, split it in the plan into smaller steps and implement the
first. When no open item is left, delete the plan and move the decisions that still matter into the project docs.
Never work on an item tagged (owner): it is the owner's."""


@dataclass(slots=True)
class Progress:
    first: str | None
    current: str | None
    stopped: list[str]


def listed(lines: list[str]) -> list[str]:
    found: list[str] = []
    inside = False
    for line in lines:
        if HEADING.match(line):
            inside = bool(STEPS.match(line))
        elif inside and ITEM.match(line):
            found.append(line)
        elif inside and found and line.startswith(" "):
            found[-1] += f"\n{line}"
    return found


def open_steps(text: str) -> list[str]:
    lines = text.splitlines()
    if not any(STEPS.match(line) for line in lines):
        return [SPLIT] if DESIGN in lines else []
    return [step for step in listed(lines) if not OWNER_ITEM.match(step)]


def chosen(texts: dict[str, str], progress: Progress) -> tuple[str, str] | None:
    ready = {
        name: steps[0] for name, text in texts.items() if name not in progress.stopped and (steps := open_steps(text))
    }
    for name in (progress.first, progress.current, *ready):
        if name is not None and name in ready:
            return name, ready[name]
    return None


def request(name: str, step: str) -> str:
    return REQUEST.format(path=PLAN_PATH.format(name=name), step=step)


def git(repository: Path, *arguments: str) -> str:
    return subprocess.run(["git", "-C", str(repository), *arguments], check=True, capture_output=True, text=True).stdout


def read_plans(repository: Path, ref: str) -> dict[str, str]:
    entries = git(repository, "ls-tree", "--name-only", ref, "docs/").split()
    names = {path: found["name"] for path in entries if (found := PLAN_FILE.fullmatch(path)) is not None}
    born = {
        path: int(git(repository, "log", "--diff-filter=A", "--format=%ct", ref, "--", path).split()[-1])
        for path in names
    }
    return {
        names[path]: git(repository, "show", f"{ref}:{path}")
        for path in sorted(names, key=lambda path: (born[path], path))
    }
