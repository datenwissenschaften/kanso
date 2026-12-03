import argparse
import json
import sys
from pathlib import Path

from kanso_runner.plans import PLAN_PATH, Progress, chosen, read_plans, request

NOTHING_OPEN = 3


def parser() -> argparse.ArgumentParser:
    found = argparse.ArgumentParser(prog="kanso-runner", description="Work Kanso implementation plans step by step.")
    commands = found.add_subparsers(dest="command", required=True)
    step = commands.add_parser("next", help="print the next open step and its session prompt as JSON")
    step.add_argument("--repository", type=Path, required=True, help="a git repository or bare mirror")
    step.add_argument("--ref", required=True, help="the branch the plans are read from, such as main")
    step.add_argument("--first", help="a plan the owner asked to go first")
    step.add_argument("--current", help="the plan in work, which goes on before older ones")
    step.add_argument("--stopped", nargs="*", default=[], help="plans paused after failing steps")
    return found


def main() -> int:
    arguments = parser().parse_args()
    progress = Progress(arguments.first, arguments.current, arguments.stopped)
    found = chosen(read_plans(arguments.repository, arguments.ref), progress)
    if found is None:
        return NOTHING_OPEN
    name, step = found
    print(json.dumps({"plan": name, "path": PLAN_PATH.format(name=name), "step": step, "prompt": request(name, step)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
