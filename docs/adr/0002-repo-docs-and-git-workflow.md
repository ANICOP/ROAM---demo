# ADR 0002: Plans and tracking in the repo; git workflow

Status: accepted · Date: 2026-12-11

## Context
ROAM is developed with Claude Code. Claude can read anything in the repo, but nothing outside
it (chats, ticket systems without a connector). We want an aligned vision, a clear plan and a
record of every change during development.

## Options considered
- **Markdown in the repo** (VISION, ROADMAP, specs, plans, ADRs, CHANGELOG) — versioned with the
  code, readable by Claude and humans, no extra tools.
- **External tracker** (Jira, Linear, GitHub Issues) — better for larger teams, but Claude only
  sees it through a connector, and it drifts from the code.

## Decision
- Keep vision, roadmap, specs, plans, decisions and the changelog as Markdown under `docs/` and
  at the repo root.
- Host the code in a private GitHub repository (`ANICOP/ROAM---demo`) as `origin`.
- Until CI exists: small, conventional commits directly on `main`.
- Once CI runs tests and lint: one branch and one pull request per feature, merged after review.

## Consequences
- Every change to plans or decisions shows up in git history next to the code it affects.
- Docs must be kept current as part of each task (the working loop in CLAUDE.md includes it).
- Moving to an external tracker later means migrating ROADMAP items, which is cheap while small.
