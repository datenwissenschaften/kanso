# Changelog

All notable changes to the Kanso skill are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the skill uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html). kanso-runner has its own [changelog](runner/CHANGELOG.md).

## [Unreleased]

## [1.7.0] - 2026-12-29

### Changed

- The skill asks for a Go Task `Taskfile.yml` instead of a Makefile, so the same tasks run natively on Windows, Linux and macOS.

## [1.6.1] - 2026-12-24

### Changed

- The README and the docs show only what you need to try, use or build on it.

## [1.6.0] - 2026-12-24

### Added

- An equivalence class analysis once the project holds more than 100 tests in total: merge tests that cover the same class into one parameterized test step, keeping one representative per class plus its boundaries, and make the merged tests faster.

## [1.5.2] - 2026-12-24

### Fixed

- The README and the docs match the code: 18 evaluation scenarios, music takes live in code, and plans are steered from Discord.

### Changed

- The README opens with a plain introduction for readers who don't write code.

### Fixed

- The getting-started plan adds the second music take to `TAKES` in the game's `audio.py`, as RetroSpeedLab's games do, not as an `.ogg` file.

## [1.5.1] - 2026-12-24

### Changed

- The README and the docs speak in the RetroSpeedLab AI's voice: shorter, plainer, with a game and steampunk lab flavour.

## [1.5.0] - 2026-12-23

### Added

- Every plan step users see names its engagement test, `Experiment: <name>, metric <metric>`, or says in a few words why it has none.
- A secret scan before every push or publication, through a Makefile target. A missing scanner blocks the push like a finding; CI repeats the scan but only after the push.

## [1.4.1] - 2026-12-11

### Fixed

- The Claude Code and Codex plugins load `SKILL.md` at session start. The prompt hook alone only asked for the skill, and small models answered without loading it, so the paired evaluation compared two baselines.
- The benchmark records same-size rewrites in its diffs on Windows, where git treated them as unchanged.

## [1.4.0] - 2026-12-11

### Added

- 100x as companion guidance for stateful blocks: state each block's states, transitions, conditions, invariants, and liveness, check every reachable state, prove each check can fail, get a second review, and report with screenshots.

## [1.3.0] - 2026-12-08

### Added

- Companion guidance for small changes, interface design, debugging, property-based testing, and evidence-based reporting.
- nanolize as companion guidance for rewriting code that has outgrown its behavior into a smaller version that passes the same checks.
- Require new functionality behind an API, deployable APIs as containerized microservices, and a Makefile for the project checks.
- Require versioned prereleases on every push to the default branch, and build them for Kanso itself.
- Documentation-review and verification-report evaluation cases.
- The registered agentic benchmark run: Kanso proved 15 of 15 fixes against 8 of 15 for the baseline.
- A security policy with supported versions.
- A documentation site at docs.datenwissenschaften.com/kanso: getting started, the skill, kanso-runner, a reference and the RetroSpeedLab case study.

### Changed

- Agent evaluation reports scores separately from run failures.
- The license, the plugin manifests and the documentation name Dr. Franke Datenwissenschaften OÜ as the copyright holder and author.
- The RetroSpeedLab case study says the owner steers the plans from repo-steward's web console.

## [1.2.0] - 2026-11-27

### Added

- An agentic benchmark that grades baseline and Kanso changes on working fixtures with hidden acceptance and adversarial tests and a RED proof.
- Bug-fix, tenant isolation and revenue fixtures, a pre-registered protocol and a static report.

### Removed

- npm publishing. Releases ship the verified ZIP on GitHub.

## [1.1.0] - 2026-11-27

### Added

- Packages of the canonical skill for the Codex and Claude Code plugin marketplaces and the Skills CLI.
- Runnable Claude Code scenarios for paired evaluation with and without the plugin.
- An opinionated data science, analytics, and AI playbook.

### Changed

- The core workflow makes affected callers, existing safeguards, and reuse choices explicit.
- The skill and plugin are renamed to Kanso.

## [1.0.0] - 2026-11-27

### Added

- The initial public MIT-licensed Agent Skill: a portable entry point, five references, and five language profiles.
- Structural quality gates, behavioral scenarios, and symlink installation instructions.

[Unreleased]: https://github.com/datenwissenschaften/kanso/compare/v1.4.1...HEAD
[1.4.1]: https://github.com/datenwissenschaften/kanso/compare/v1.4.0...v1.4.1
[1.4.0]: https://github.com/datenwissenschaften/kanso/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/datenwissenschaften/kanso/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/datenwissenschaften/kanso/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/datenwissenschaften/kanso/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/datenwissenschaften/kanso/releases/tag/v1.0.0
