# Kanso (簡素)

![A robot rakes a zen garden into clean lines while stepping stones cross the pond, one step at a time, to a lantern with a ticked checklist](https://raw.githubusercontent.com/datenwissenschaften/kanso/main/assets/banner.webp)

**Minimal Code. Maximum Assurance.**

Coding agents write more code than anyone can review. Kanso gives them one engineering brief for software, analytics, data science and AI products: reuse what works, prove the behavior with a failing test first, and ship the smallest safe change.

- **One skill, every agent.** The same `SKILL.md` works in Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI and OpenCode, as a plugin or a plain folder.
- **Tests that prove the fix.** Behavior changes start as Gherkin scenarios that fail for the right reason before any code changes. In the agentic benchmark, Claude Code with Kanso proved 15 of 15 fixes with a failing test, against 8 of 15 without it.
- **Plans before risky work.** Cross-module or multi-step changes start as `docs/<task>-implementation-plan.md`, with each open step naming its next action.
- **Plans that work themselves.** [kanso-runner](runner.md) turns those plans into a queue: one step per agent session, one reviewable pull request per step.

It is how every agent works on [RetroSpeedLab](retrospeedlab.md), a game studio run by AI agents.

## Quickstart

In Claude Code:

```text
/plugin marketplace add datenwissenschaften/kanso
/plugin install kanso@kanso
```

Start a fresh session and give the agent a real problem, for example:

> RetroSpeedLab's leaderboard shows a run twice when the speedrun search submits the same movie again. Reproduce it, fix it where runs are stored, and show that new personal bests still appear.

Kanso asks for a failing test with representative data, a fix at the existing boundary, and evidence that the ordinary case still works.

To let an agent work a plan step by step, ask kanso-runner for the next step:

```bash
uvx kanso-runner next --repository . --ref main
```

Next: [Getting started](getting-started.md) installs Kanso in your agent and runs the first plan step, [The skill](skill.md) explains what Kanso asks of an agent, and [kanso-runner](runner.md) how plans become pull requests.
