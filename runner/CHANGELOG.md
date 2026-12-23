# Changelog

All notable changes to kanso-runner are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Releases are tagged `runner-vX.Y.Z`.

## [Unreleased]

### Changed

- The README says how RetroSpeedLab's owner steers the plans with repo-steward: from Discord with `work on <name>`, `pause plans` and `resume plans`.
- The README opens with a plain introduction; the details follow under _How it works_.
- The README names Dr. Franke Datenwissenschaften OÜ as the copyright holder.

## [0.1.1] - 2026-12-03

### Changed

- The package names Dr. Franke Datenwissenschaften OÜ as its author.

## [0.1.0] - 2026-12-03

### Added

- `kanso-runner next` reads the `docs/*-implementation-plan.md` files at a git ref, oldest first, and prints the next open step with the one-step session prompt as JSON.
- Steps tagged `(owner)` and notes under `## Open` are never picked. The owner's chosen plan goes first, then the plan in work; paused plans wait.
- A plan with a `## Design` but no steps is first split into steps, and exit code 3 means nothing is open.
- The `kanso_runner.plans` API for agents that run the steps from Python.

[Unreleased]: https://github.com/datenwissenschaften/kanso/compare/runner-v0.1.1...HEAD
[0.1.1]: https://github.com/datenwissenschaften/kanso/compare/runner-v0.1.0...runner-v0.1.1
[0.1.0]: https://github.com/datenwissenschaften/kanso/releases/tag/runner-v0.1.0
