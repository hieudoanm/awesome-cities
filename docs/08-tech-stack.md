# 08 — Tech Stack

## Native app

- Swift + AppKit (`NSStatusItem` / menu-bar extra), built with `xcodebuild`
- No third-party runtime dependencies for the core app

## Repository tooling

- pnpm workspace + Turborepo for task fan-out
- Prettier + lint-staged + husky + commitlint (Conventional Commits)
- GitHub Actions for CI and release packaging

## Dependency policy

Exact-pinned versions; prefer versions published more than 7 days ago; Renovate
(`renovate.json`) manages update PRs on a weekly schedule with a 7-day minimum
release age.
