# Changelog

All notable changes to ROAM are recorded here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- `pyproject.toml` with project metadata, pytest and ruff configuration (replaces `pytest.ini`).
- Ruff linting and formatting; a Claude Code hook formats edited Python files.
- Project permissions in `.claude/settings.json` (deny secrets and force-push).
- `CLAUDE.md` and subagents `reviewer` and `test-runner`.
- `docs/`: vision draft, roadmap, ADRs 0001–0002, spec and plan templates.

### Changed
- Code reformatted with ruff (no behaviour change).

## [0.1.0] - 2026-12-11

### Added
- Hourly Pyomo LP: wind farm delivering a fixed-volume PPA with spot purchases, spot export and
  curtailment, solved with HiGHS.
- Demo run (`python -m roam`) and six hand-checkable tests.
