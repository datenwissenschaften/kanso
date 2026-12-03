# Contributing

Issues and pull requests are welcome.

## Conventions

Kanso holds itself to its own rules:

- Small pull requests, one change each.
- Tests first: specify the change as failing Given/When/Then criteria, for kanso-runner as a [pytest-bdd scenario](runner/tests/features), then make it pass and refactor.
- [Conventional Commits](https://www.conventionalcommits.org/). CI derives the prerelease version from them: `!` or a `BREAKING CHANGE` footer bumps the major version, `feat:` the minor, anything else the patch.
- Note user-facing changes under Unreleased in the [changelog](CHANGELOG.md) or the [kanso-runner changelog](runner/CHANGELOG.md).

## Changing the skill

Integrate a new principle into its existing section and remove redundant or conflicting guidance. Match the profile headings for detection, conventions, tool candidates and library candidates. Keep the canonical skill under [skills/kanso](skills/kanso/SKILL.md) and link its resources from SKILL.md.

Write observable Given/When/Then criteria for a changed instruction. Run the relevant [scenarios](tests/scenarios/README.md) against the baseline and against the revised skill using the same fixture and settings. Record the model, agent version, skill revision, commands, results, and limitations. Review evaluation logs for private information before sharing them.

## Checks

Run what the [quality workflow](.github/workflows/quality.yml) runs before you open a pull request, and run behavioral scenarios separately for affected instructions:

```bash
npx --yes prettier@3.8.1 --check '**/*.md' '.github/*.md' '.github/**/*.yml' '.github/plugin/*.json' '.agents/plugins/*.json' '.claude-plugin/*.json' '.codex-plugin/*.json' 'hooks/*.json' package.json tests/*.mjs benchmark/*.mjs benchmark/protocol.json
uvx --python 3.13 --from 'git+https://github.com/agentskills/agentskills.git@83021e2be457a9b6679148719c1f6074f0ad975e#subdirectory=skills-ref' skills-ref validate skills/kanso
node --test tests/distribution.test.mjs tests/benchmark.test.mjs
lychee --offline '*.md' '.github/*.md' 'docs/*.md' 'skills/**/*.md' 'tests/scenarios/**/*.md'
actionlint
gitleaks dir --redact .
```

The [runner workflow](.github/workflows/runner.yml) checks kanso-runner:

```bash
cd runner
uv sync --locked
uv run --locked ruff check
uv run --locked ruff format --check
uv run --locked mypy
uv run --locked pytest --cov
```

## Releases

Use [Semantic Versioning](https://semver.org/). Use patch releases for compatible corrections, minor releases for compatible principles or profiles, and major releases for breaking changes to the engineering contract. Update the [changelog](CHANGELOG.md) and create a v-prefixed release tag after verification.

Update the version in `package.json` and the Claude Code, Codex, and Copilot manifests together. The [quality workflow](.github/workflows/quality.yml) builds and inspects the ZIP and npm tarball. Pushing a matching `vX.Y.Z` tag starts the [publish workflow](.github/workflows/publish.yml). It reruns quality checks and attaches the verified ZIP to the GitHub release.

Run **Actions → Publish → Run workflow** to rehearse the build and artifact handoff without publishing.

Kanso is not published to npm. The tarball check only confirms that the package metadata ships the canonical skill.

kanso-runner is versioned separately. Update the version in `runner/pyproject.toml` and the [kanso-runner changelog](runner/CHANGELOG.md), then push a matching `runner-vX.Y.Z` tag. The [runner workflow](.github/workflows/runner.yml) checks that the tag names the project version and publishes the package to PyPI.

## Agentic benchmark

The [benchmark](benchmark/protocol.json) runs a coding agent on working fixtures with and without Kanso. Hidden acceptance and adversarial tests decide whether a fix is correct. A fix counts as proven only when the agent's own tests fail on the original defect and pass on its change. Commit protocol changes before a paid run. The runner refuses an uncommitted tree so the report can cite the revision. Run **Actions → Agentic benchmark → Run workflow** on `main` with the evaluation setup below. The [workflow](.github/workflows/benchmark.yml) uploads results, diffs, transcripts and the static explorer as an artifact.

To run locally, put `ANTHROPIC_API_KEY` in an ignored `.env` file and run `node --env-file=.env benchmark/run.mjs`, then `node benchmark/report.mjs benchmark/results/<revision>`. Add `--smoke <scenario>` to check the pipeline with one run per arm. Smoke reports are labelled and are not results.

## Agent evaluation setup

1. Create an API key in the [Claude Console](https://platform.claude.com/settings/keys) for a workspace with API credits or billing configured.
2. In GitHub, open **Settings → Environments → evaluation** and add an environment secret named `ANTHROPIC_API_KEY`.
3. Under **Settings → Secrets and variables → Actions → Variables**, set the repository variable `KANSO_EVAL_ENABLED` to `true`.
4. Open **Actions → Agent evaluation → Run workflow** and select `main`.

The [workflow](.github/workflows/evaluate.yml) uses synthetic scenarios and saves JSON and HTML reports as run artifacts. The evaluator checks a USD 3 budget before each run. Concurrent runs already underway can exceed it.
