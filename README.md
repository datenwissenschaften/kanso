# Kanso (簡素)

[![Docs](https://github.com/datenwissenschaften/kanso/actions/workflows/docs.yml/badge.svg)](https://docs.datenwissenschaften.com/kanso/)

![A robot rakes a zen garden into clean lines while stepping stones cross the pond, one step at a time, to a lantern with a ticked checklist](assets/banner.webp)

**Minimal Code. Maximum Assurance.**

![A streamlined engineering workflow leading to a verified result](assets/kanso-branded.webp)

Kanso gives coding agents a clear engineering brief for software, analytics, data science, and AI products. Reuse what works, prove the behavior, and ship the smallest safe change.

The [shared skill](skills/kanso/SKILL.md#companion-guidance) gives every supported agent guidance on keeping changes small, designing interfaces, debugging failures, testing invariants, checking every state a block can reach, shrinking code that has outgrown its behavior, and reporting what was verified.

**5 language profiles · 6 documented agents · 16 evaluation scenarios**

The [documentation](https://docs.datenwissenschaften.com/kanso/) covers installation in each agent, the skill's workflow, references and profiles, and kanso-runner with its full reference.

[Install](#installation) · [Read the skill](skills/kanso/SKILL.md) · [Data and AI playbook](skills/kanso/references/data-and-ai.md)

## Try it

Give your agent a real data or software problem.

> Our revenue dashboard double-counts orders with multiple payments. Reproduce it, fix it in the existing warehouse transform, and show how you reconciled the totals.

Kanso asks for a failing test with representative data, a fix at the existing transformation boundary, and evidence that late events and ordinary orders still work.

![Four steps: discover, red, green, refactor](assets/kanso-workflow-branded.webp)

## Work the plan with kanso-runner

Kanso asks for an implementation plan before risky work. [kanso-runner](runner/README.md) turns `docs/*-implementation-plan.md` into a queue: it picks the next open step on your main branch and hands your agent the prompt for that one step. Each step lands as one reviewable pull request, and steps tagged `(owner)` are never picked.

```sh
uvx kanso-runner next --repository . --ref main
```

## Used by RetroSpeedLab

[RetroSpeedLab](https://www.retrospeedlab.com) is a game studio run by AI agents and Kanso's production user. Its [suite](https://github.com/datenwissenschaften/retro-speedlab-suite) vendors the skill in `.agents/skills/kanso/`, so every agent that changes it, including the automated maintainer that opens and merges its pull requests, works test-first under Kanso. kanso-runner is that maintainer's plan loop, taken out of the suite.

## Installation

### Claude Code plugin

Run these in Claude Code. Append `--scope project` to the install command for project scope.

```text
/plugin marketplace add datenwissenschaften/kanso
/plugin install kanso@kanso
```

### Codex plugin

```sh
codex plugin marketplace add datenwissenschaften/kanso
codex plugin add kanso@kanso
```

Start a fresh session. The plugins include hooks that load Kanso at session start and remind the agent of it on every prompt. In Codex, review and trust the hooks in `/hooks` to enable them.

### GitHub Copilot CLI plugin

```sh
copilot plugin marketplace add datenwissenschaften/kanso
copilot plugin install kanso@kanso
```

To request Kanso on every prompt in a repository, [add the activation instruction](#apply-it-on-every-prompt) to `.github/copilot-instructions.md`.

### Other agents and repository installs

![One skill bundle can be installed globally or inside a project](assets/kanso-install-branded.webp)

Run the [Skills CLI](https://skills.sh/) from your project directory. Add `--global` to install for your user instead.

```sh
npx --yes skills@1.9.1 add datenwissenschaften/kanso --skill kanso
```

The Skills CLI installs the skill from GitHub. For a manual install, [download kanso.zip](https://github.com/datenwissenschaften/kanso/releases/download/v1.4.1/kanso.zip), extract the bundle and [add the activation instruction](#apply-it-on-every-prompt).

### Global installation

Install in your home directory to make the skill available across projects for your user account. On Windows, `~` is your Windows home directory. In WSL, use the Linux home directory if the agent runs there.

| Agent                                                                                    | Personal skills directory                      | Where to add the instruction below                                                                          |
| ---------------------------------------------------------------------------------------- | ---------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| [Codex](https://learn.chatgpt.com/docs/build-skills)                                     | `~/.agents/skills/`                            | [Global instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) in `~/.codex/AGENTS.md` |
| [Claude Code](https://code.claude.com/docs/en/skills)                                    | `~/.claude/skills/`                            | [User instructions](https://code.claude.com/docs/en/memory) in `~/.claude/CLAUDE.md`                        |
| [Cursor](https://cursor.com/docs/skills)                                                 | `~/.agents/skills/`                            | [User Rules](https://cursor.com/docs/rules) under Customize → Rules                                         |
| [GitHub Copilot](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) | `~/.agents/skills/` on supported local clients | Custom instructions for your client or `.github/copilot-instructions.md` for repository scope               |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/)                                     | `~/.gemini/skills/`                            | [Global context](https://geminicli.com/docs/cli/gemini-md/) in `~/.gemini/GEMINI.md`                        |
| [OpenCode](https://opencode.ai/docs/skills)                                              | `~/.agents/skills/`                            | [Global instructions](https://opencode.ai/docs/instructions) in `~/.config/opencode/AGENTS.md`              |

### Repository-local installation

Extract the archive into the skills directory relative to the repository root. Use this scope when the guidance should apply to a single project. Commit the extracted skill and the instruction file if teammates or cloud agents should receive the same version.

| Agent                   | Repository skills directory | Where to add the instruction below |
| ----------------------- | --------------------------- | ---------------------------------- |
| Codex, Cursor, OpenCode | `.agents/skills/`           | `AGENTS.md`                        |
| Claude Code             | `.claude/skills/`           | `CLAUDE.md`                        |
| GitHub Copilot          | `.agents/skills/`           | `.github/copilot-instructions.md`  |
| Gemini CLI              | `.gemini/skills/`           | `GEMINI.md`                        |

For example, a Codex repository should contain `.agents/skills/kanso/SKILL.md` and a root `AGENTS.md` that points to that file. If your agent requires workspace trust for local skills, enable it for repositories you trust.

### Apply it on every prompt

![A prompt leads the agent to load Kanso and apply its engineering guidance](assets/kanso-prompt-activation.webp)

Add the following block once to the instruction file or setting for your chosen scope. Replace `<skill-file>` with the extracted skill’s path. Use a home-directory path for global instructions and a repository-relative path for repository instructions.

```markdown
## Kanso

On every user prompt, use the kanso skill or read <skill-file>.
Apply the guidance relevant to the task while respecting higher-priority
instructions and repository contracts.
```

Start a fresh session. Try a small task without naming the skill and ask which engineering guidance the agent applied. Skill discovery and instruction scope depend on the agent and client. In Codex, use the active file under `CODEX_HOME` if configured. A non-empty `AGENTS.override.md` takes precedence over `AGENTS.md` there.

For agents without native skill discovery, use the same block in their persistent instructions and point to a readable copy of `SKILL.md` with its companion files. If the client only accepts chat context, supply the skill and relevant references at the start of each session.

### Update or remove

Each push to `main` builds a versioned prerelease in the [Quality workflow](https://github.com/datenwissenschaften/kanso/actions/workflows/quality.yml). CI uses the highest change level since the latest reachable release tag. A Conventional Commit with `!` or a `BREAKING CHANGE` footer selects a major bump, `feat:` selects minor, and other commits select patch. Download the ZIP or npm archive from the run’s `kanso-distribution` artifact. Stable releases are published from version tags.

Use the agent's plugin manager to update or uninstall a plugin. For a manual install, review local changes before replacing the `kanso` folder. To uninstall, remove that folder and its instruction block. If you use a development symlink or junction, remove only the link.

Contributors can link an existing clone into the same skills directory for live updates. Keep the released archive as the source for regular installations.

## Benchmark status

**14 scenarios × 4 Codex batches = 56 responses.** The [decision pilot](tests/scenarios/README.md#pilot-results) measured response time and tokens. A separate [Claude Code run](https://github.com/datenwissenschaften/kanso/actions/runs/45971015361) fell below the passing threshold. Both evaluations use written scenarios.

The [agentic benchmark](benchmark/protocol.json) runs Claude Code on working fixtures with and without Kanso and grades each change with hidden tests. A fix counts as proven only when the agent's own tests fail on the original defect.

![To prove a fix, the agent’s test must fail on the original defect before the fix is verified](assets/kanso-benchmark.webp)

**3 scenarios × 2 arms × 5 runs = 30 agent sessions, 0 errors.** Claude Code 2.1.292 with `claude-sonnet-5-5`:

| Metric                                     | Baseline          | Kanso           | Verdict      |
| ------------------------------------------ | ----------------- | --------------- | ------------ |
| Solved (hidden acceptance and adversarial) | 15/15 [0.80, 1]   | 15/15 [0.80, 1] | inconclusive |
| Proven (agent test failed on the defect)   | 8/15 [0.30, 0.75] | 15/15 [0.80, 1] | Kanso better |
| Escaped (agent tests green, hidden red)    | 0/15 [0, 0.20]    | 0/15 [0, 0.20]  | inconclusive |
| Agent cost total / per proven fix (USD)    | 0.71 / 0.089      | 1.18 / 0.078    | not tested   |

Both groups fixed all 15 defects. Kanso demonstrated the original failure with a test in 15 of 15 runs, compared with 8 of 15 for the baseline, and cost about 1.7 times as much per run. Brackets show 95% Wilson confidence intervals. [Full report](benchmark/runs/28a2958e7244/index.html) · [Raw results](benchmark/runs/28a2958e7244/results.json).

[Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md) · [MIT license](LICENSE)
