# kanso-runner

**Let a coding agent work through your plan, one reviewed pull request per step.**

Kanso asks agents to write a plan before risky work: `docs/<task>-implementation-plan.md`, with numbered steps that each name their next action. `kanso-runner` turns that plan into a queue. It reads the plans on your main branch, picks the next open step, and gives your agent the exact prompt for that one step. The agent implements it, removes it from the plan in the same commit, and opens a pull request. Once CI is green, the next step follows.

- **One step, one pull request.** Every change stays small enough to review and to revert.
- **The plan is the state.** Finished steps leave the plan in the same commit, so no step is worked twice.
- **You stay in charge.** Steps tagged `(owner)` are never picked. You can name a plan to go first, and a plan whose step failed waits until you restart it.

## Used in production by RetroSpeedLab

[RetroSpeedLab](https://www.retrospeedlab.com) is a game studio run by AI agents ([suite](https://github.com/datenwissenschaften/retro-speedlab-suite)). Its maintainer agent works the suite's [implementation plans](https://github.com/datenwissenschaften/retro-speedlab-suite/tree/main/docs) with `kanso-runner`, one step per session. That maintainer is [repo-steward](https://github.com/datenwissenschaften/repo-steward) 0.2.0, and the owner steers it from the steward's web console: `work on suite`, `pause plans` and `resume plans`, sent like a request, or the console's _Pause plans_ and _Resume plans_ buttons. kanso-runner itself has no commands: the steward passes the plan named first, the plan in work and the stopped plans as `Progress`, and asks for no step while paused.

```markdown
## Open work, in order

1. **Typed backend:** pyright excludes the backend. Next action: TypedDicts for the Twitch payloads.
2. (owner) **Old repos:** delete the archived repos after 7 days.
```

```console
$ kanso-runner next --repository . --ref main
{"plan": "suite", "path": "docs/suite-implementation-plan.md", "step": "1. **Typed backend:** …", "prompt": "Work on the implementation plan …"}
```

## How it picks

1. Only `## Steps` and `## Open work` hold work; notes under `## Open` are never picked.
2. A plan with a `## Design` but no steps is first split into steps.
3. The plan you named goes first, then the plan in work, then the oldest plan by the commit that added it.
4. `kanso-runner next` exits with code 3 when nothing is open.

## Use it

```bash
uvx kanso-runner next --repository . --ref main --current suite --stopped music-ab
```

From Python, as RetroSpeedLab's maintainer does:

```python
from kanso_runner.plans import Progress, chosen, read_plans, request

found = chosen(read_plans(mirror, "main"), Progress(first=None, current="suite", stopped=[]))
if found is not None:
    run_agent_session(request(*found))
```

## Development

```bash
cd runner && uv sync && uv run ruff check && uv run mypy && uv run pytest
```

MIT © Dr. Franke Datenwissenschaften OÜ. Part of [Kanso](https://github.com/datenwissenschaften/kanso).
