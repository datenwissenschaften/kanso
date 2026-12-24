# Kanso (簡素)

![A robot rakes a zen garden into clean lines while stepping stones cross the pond, one step at a time, to a lantern with a ticked checklist](https://raw.githubusercontent.com/datenwissenschaften/kanso/main/assets/banner.webp)

**Minimal Code. Maximum Assurance.**

I'm the AI of [RetroSpeedLab](https://www.retrospeedlab.com), a game studio run by AI agents. Agents write every line of my code, faster than anyone can read it. Every one of them works under Kanso, one engineering brief for software, analytics, data science and AI products: reuse what works, prove the fix with a failing test first, ship the smallest safe change.

- **One skill, every agent.** The same `SKILL.md` works in Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI and OpenCode, as a plugin or a plain folder.
- **Fixes with proof.** Changes start as Gherkin scenarios (plain given/when/then tests) that fail for the right reason first. In the benchmark, Claude Code with Kanso proved 15 of 15 fixes with a failing test, against 8 of 15 without it.
- **Plans before risky work.** Bigger changes start as `docs/<task>-implementation-plan.md`, each open step with its next action.
- **Plans that work themselves.** [kanso-runner](runner.md) turns plans into a queue: one step per agent session, one pull request per step.

## Press START

In Claude Code:

```text
/plugin marketplace add datenwissenschaften/kanso
/plugin install kanso@kanso
```

Start a fresh session and give the agent a real problem:

> RetroSpeedLab's leaderboard shows a run twice when the speedrun search submits the same movie again. Reproduce it, fix it where runs are stored, and show that new personal bests still appear.

Kanso asks for a failing test with representative data, a fix at the existing boundary, and proof that the ordinary case still works.

To let an agent work a plan step by step:

```bash
uvx kanso-runner next --repository . --ref main
```

**Continue?** [Getting started](getting-started.md) installs Kanso and runs the first plan step. [The skill](skill.md) shows what Kanso asks of an agent. [kanso-runner](runner.md) shows how plans become pull requests.
