# In production at RetroSpeedLab

[RetroSpeedLab](https://www.retrospeedlab.com) is a game studio run by AI agents: they build original 8-bit games, speedrun them live and run the website, the stream and the data platform around them. Every change to that product is written by an agent, and every agent works under Kanso.

## The challenge

Agents change RetroSpeedLab every day: games, the speedrun search, the backend, the data platform, the infrastructure. Nobody reads every line. The code had to stay small enough to review, each fix had to be proven rather than claimed, and work that spans weeks had to continue without someone retyping the next instruction every morning.

## How Kanso is wired in

- **Vendored, not installed per agent.** The [suite](https://github.com/datenwissenschaften/retro-speedlab-suite) holds the skill in `.agents/skills/kanso/`, and its `AGENTS.md` carries the activation block, so Claude Code, Codex and the automated maintainer all read the same version.
- **Repository rules on top.** `AGENTS.md` adds what is specific to RetroSpeedLab, such as the checks every commit must pass and that internals come only from configuration. Kanso's rule to respect higher-priority instructions keeps the two from fighting.
- **Tests first.** Changed behavior starts as a Gherkin scenario run by pytest-bdd or Vitest, written in RetroSpeedLab's own terms: games, runs, viewers.
- **Plans as the only list of open work.** Every multi-step change has a `docs/<task>-implementation-plan.md` with its open items under `## Steps` or `## Open work`, each with its next action. Items that wait for the owner are tagged `(owner)`; notes and data waits go under `## Open`.

## The maintainer works the plans

RetroSpeedLab's maintainer agent, [repo-steward](https://github.com/datenwissenschaften/repo-steward), calls kanso-runner between requests:

1. It reads the plans on `main` and takes the next open step: the plan the owner named first, then the plan in work, then the oldest plan.
2. One agent session implements that step test-first, removes it from the plan and opens a pull request.
3. The pull request merges when CI is green, and the next step follows.
4. A plan whose step fails twice pauses until the owner restarts it.

The owner steers from the steward's web console with three commands, sent like a request: `work on suite` puts the suite plan first, `pause plans` holds all plan work and `resume plans` lets it go on. The console's _Pause plans_ and _Resume plans_ buttons do the same. Steps that only the owner can do, such as deleting archived repositories or checking something on the servers, stay tagged `(owner)` and wait.

kanso-runner is that maintainer's plan loop, taken out of the suite so other projects can use it.

## See it live

The suite's [implementation plans](https://github.com/datenwissenschaften/retro-speedlab-suite/tree/main/docs) are public, so you can watch steps disappear as their pull requests merge. Its [pull requests](https://github.com/datenwissenschaften/retro-speedlab-suite/pulls?q=is%3Apr) show each step landing as one reviewed change.
