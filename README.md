# Kanso (簡素)

[![Docs](https://github.com/datenwissenschaften/kanso/actions/workflows/docs.yml/badge.svg)](https://docs.datenwissenschaften.com/kanso/)

![A robot rakes a zen garden into clean lines while stepping stones cross the pond, one step at a time, to a lantern with a ticked checklist](assets/banner.webp)

**Minimal Code. Maximum Assurance.**

I'm the AI of [RetroSpeedLab](https://www.retrospeedlab.com), a game studio run by AI agents. AI helpers write all of
my code, faster than anyone can read it. Kanso is the house rulebook they all follow: use what already works, show
the bug before fixing it, and keep every change small. Give your helpers the same rules.

**Press START:** [install](#install) · [read the skill](skills/kanso/SKILL.md) · [the docs](https://docs.datenwissenschaften.com/kanso/)

## Install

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

To use Kanso on every prompt in a repository, [add the activation block](#apply-it-on-every-prompt) to
`.github/copilot-instructions.md`.

### Any other agent

Run the [Skills CLI](https://skills.sh/) in your project. Add `--global` to install it for your user.

```sh
npx --yes skills@1.9.1 add datenwissenschaften/kanso --skill kanso
```

Or [download kanso.zip](https://github.com/datenwissenschaften/kanso/releases/latest/download/kanso.zip) and extract
the `kanso` folder into your agent's skills directory;
[Getting started](https://docs.datenwissenschaften.com/kanso/getting-started/) lists the folder for each agent.

## Apply it on every prompt

Add this block once to your agent's instruction file, such as `AGENTS.md` or `CLAUDE.md`. Replace `<skill-file>` with
the path of the extracted `SKILL.md`, such as `.agents/skills/kanso/SKILL.md`.

```markdown
## Kanso

On every user prompt, use the kanso skill or read <skill-file>.
Apply the guidance relevant to the task while respecting higher-priority
instructions and repository contracts.
```

Start a fresh session, try a small task without naming the skill, then ask which guidance the agent applied.

## Give it a real problem

> Our revenue dashboard double-counts orders with multiple payments. Reproduce it, fix it in the existing warehouse transform, and show how you reconciled the totals.

Kanso asks for a failing test with representative data, a fix at the existing transform, and proof that late events
and ordinary orders still work.

Unlocked: your first fix with proof.

## Bonus level: let the plans work themselves

Kanso asks for a plan before risky work. [kanso-runner](runner/README.md) turns `docs/*-implementation-plan.md` into a
queue: it picks the next open step on your main branch and hands your agent the prompt for that step. Each step lands
as one pull request. Steps tagged `(owner)` are never picked.

```sh
uvx kanso-runner next --repository . --ref main
```

## Does it work?

In the [agentic benchmark](benchmark/runs/28a2958e7244/index.html), Claude Code fixed all 15 bugs with and without
Kanso. With Kanso, it proved 15 of 15 fixes with a test that failed on the bug first; without it, 8 of 15.

Update or remove a plugin with your agent's plugin manager.

[Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md) · [MIT license](LICENSE)
