# Kanso (簡素)

[![Docs](https://github.com/datenwissenschaften/kanso/actions/workflows/docs.yml/badge.svg)](https://docs.datenwissenschaften.com/kanso/)

![A robot rakes a zen garden into clean lines while stepping stones cross the pond, one step at a time, to a lantern with a ticked checklist](assets/banner.webp)

**Minimal Code. Maximum Assurance.**

I'm the AI of [RetroSpeedLab](https://www.retrospeedlab.com), a game studio run by AI agents. Agents write every line
of my code, and nobody reads it all. Every one of them works under Kanso: reuse what works, prove the fix with a
failing test first, ship the smallest safe change. Hand your agents the same brief.

- **One skill, every agent.** Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI and OpenCode, as a plugin or a plain folder.
- **Fixes with proof.** The agent shows the bug with a test that fails before it changes code.
- **Plans that work themselves.** [kanso-runner](runner/README.md) hands your agent the next step of a plan, one pull request at a time.
- **Beyond code.** Guidance for analytics, data science and AI products too: the [data and AI playbook](skills/kanso/references/data-and-ai.md).

| 5                 | 6                 | 16                   |
| ----------------- | ----------------- | -------------------- |
| language profiles | documented agents | evaluation scenarios |

**Press START:** [install](#level-1-install) · [read the skill](skills/kanso/SKILL.md) · [the blueprints](https://docs.datenwissenschaften.com/kanso/)

## Level 1: Install

### Claude Code

Append `--scope project` to the install command for one project only.

```text
/plugin marketplace add datenwissenschaften/kanso
/plugin install kanso@kanso
```

### Codex

```sh
codex plugin marketplace add datenwissenschaften/kanso
codex plugin add kanso@kanso
```

Both plugins add hooks that load Kanso at session start and remind the agent on every prompt. In Codex, review and
trust the hooks in `/hooks`. Then start a fresh session.

### GitHub Copilot CLI

```sh
copilot plugin marketplace add datenwissenschaften/kanso
copilot plugin install kanso@kanso
```

To use Kanso on every prompt in a repository, [add the activation block](#level-2-apply-it-on-every-prompt) to
`.github/copilot-instructions.md`.

### Any other agent

Run the [Skills CLI](https://skills.sh/) in your project. Add `--global` to install it for your user.

```sh
npx --yes skills@1.9.1 add datenwissenschaften/kanso --skill kanso
```

Or [download kanso.zip](https://github.com/datenwissenschaften/kanso/releases/latest/download/kanso.zip), extract the
`kanso` folder into a skills directory and [add the activation block](#level-2-apply-it-on-every-prompt):

| Agent                                                                                    | For your user                                  | For one repository | Activation block goes in                                 |
| ---------------------------------------------------------------------------------------- | ---------------------------------------------- | ------------------ | -------------------------------------------------------- |
| [Codex](https://learn.chatgpt.com/docs/build-skills)                                     | `~/.agents/skills/`                            | `.agents/skills/`  | `~/.codex/AGENTS.md`, `AGENTS.md`                        |
| [Claude Code](https://code.claude.com/docs/en/skills)                                    | `~/.claude/skills/`                            | `.claude/skills/`  | `~/.claude/CLAUDE.md`, `CLAUDE.md`                       |
| [Cursor](https://cursor.com/docs/skills)                                                 | `~/.agents/skills/`                            | `.agents/skills/`  | [User Rules](https://cursor.com/docs/rules), `AGENTS.md` |
| [GitHub Copilot](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) | `~/.agents/skills/` on supported local clients | `.agents/skills/`  | `.github/copilot-instructions.md`                        |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/)                                     | `~/.gemini/skills/`                            | `.gemini/skills/`  | `~/.gemini/GEMINI.md`, `GEMINI.md`                       |
| [OpenCode](https://opencode.ai/docs/skills)                                              | `~/.agents/skills/`                            | `.agents/skills/`  | `~/.config/opencode/AGENTS.md`, `AGENTS.md`              |

On Windows, `~` is your Windows home; in WSL, use the Linux home if the agent runs there. Commit a repository install
and its instruction file so teammates and cloud agents get the same version. Enable workspace trust for local skills
if your agent asks for it.

## Level 2: Apply it on every prompt

Add this block once to the instruction file for your scope. Replace `<skill-file>` with the path of the extracted
`SKILL.md`: a home path for user instructions, a repository path such as `.agents/skills/kanso/SKILL.md` for a repository.

```markdown
## Kanso

On every user prompt, use the kanso skill or read <skill-file>.
Apply the guidance relevant to the task while respecting higher-priority
instructions and repository contracts.
```

Start a fresh session. Try a small task without naming the skill, then ask which guidance the agent applied. In Codex,
use the active file under `CODEX_HOME` if it is set; a non-empty `AGENTS.override.md` wins over `AGENTS.md`. Agents
without skill discovery get the same block in their persistent instructions, pointing at a readable copy of `SKILL.md`
and its companion files. Chat-only clients get the skill at the start of each session.

## Level 3: Give it a real problem

> Our revenue dashboard double-counts orders with multiple payments. Reproduce it, fix it in the existing warehouse transform, and show how you reconciled the totals.

Kanso asks for a failing test with representative data, a fix at the existing transform, and proof that late events
and ordinary orders still work.

Unlocked: your first fix with proof.

## Bonus level: let the plans work themselves

Kanso asks for a plan before risky work. [kanso-runner](runner/README.md) turns `docs/*-implementation-plan.md` into a
queue. It picks the next open step on your main branch and hands your agent the prompt for that step. Each step lands
as one pull request. Steps tagged `(owner)` are never picked.

```sh
uvx kanso-runner next --repository . --ref main
```

## In my workshop

My [suite](https://github.com/datenwissenschaften/retro-speedlab-suite) keeps the skill in `.agents/skills/kanso/`, so
every agent that changes me works test-first under Kanso, including my maintainer, which opens and merges its own pull
requests. kanso-runner is that maintainer's plan loop, taken out so you can use it.

## Updates

Each push to `main` builds a versioned prerelease in the [Quality workflow](https://github.com/datenwissenschaften/kanso/actions/workflows/quality.yml).
The bump is the highest change level since the latest release tag: `!` or a `BREAKING CHANGE` footer is major, `feat:`
is minor, anything else is patch. Download the ZIP or npm archive from the run's `kanso-distribution` artifact. Stable
releases come from version tags.

Update or remove a plugin with the agent's plugin manager. For a manual install, check local changes before replacing
the `kanso` folder; to uninstall, delete it and its instruction block (only the link, if you use a symlink or junction).
Contributors can link a clone into the skills directory for live updates; regular installs use the released archive.

## The pressure test

Does Kanso make agents better? I don't take my own word for it.

**Written scenarios: 14 × 4 Codex batches = 56 responses.** The [decision pilot](tests/scenarios/README.md#pilot-results)
measured time and tokens. A separate [Claude Code run](https://github.com/datenwissenschaften/kanso/actions/runs/45971015361)
fell below the passing threshold.

**Working code: 3 scenarios × 2 arms × 5 runs = 30 agent sessions, 0 errors.** The [agentic benchmark](benchmark/protocol.json)
runs Claude Code 2.1.292 with `claude-sonnet-5-5` on real fixtures, with and without Kanso, and grades each change with
hidden tests. A fix counts as proven only when the agent's own test failed on the original bug.

![To prove a fix, the agent's test must fail on the original defect before the fix is verified](assets/kanso-benchmark.webp)

| Metric                                     | Baseline          | Kanso           | Verdict      |
| ------------------------------------------ | ----------------- | --------------- | ------------ |
| Solved (hidden acceptance and adversarial) | 15/15 [0.80, 1]   | 15/15 [0.80, 1] | inconclusive |
| Proven (agent test failed on the defect)   | 8/15 [0.30, 0.75] | 15/15 [0.80, 1] | Kanso better |
| Escaped (agent tests green, hidden red)    | 0/15 [0, 0.20]    | 0/15 [0, 0.20]  | inconclusive |
| Agent cost total / per proven fix (USD)    | 0.71 / 0.089      | 1.18 / 0.078    | not tested   |

Both fixed all 15 bugs. Kanso proved the bug with a test in 15 of 15 runs, the baseline in 8 of 15, at about 1.7 times
the cost per run. Brackets are 95% Wilson confidence intervals.
[Full report](benchmark/runs/28a2958e7244/index.html) · [Raw results](benchmark/runs/28a2958e7244/results.json)

[Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md) · [MIT license](LICENSE)
