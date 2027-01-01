# AGENTS.md — awesome-cities

Awesome Cities: a native macOS menu-bar app for pixel art.

## Structure

- `packages/apps/native/desktop/macos` — native macOS menu-bar app (Swift/Xcode)
- `packages/assets/arts` — pixel-art source assets
- `packages/data/csv` — canonical CSV corpus; `packages/data` — uv
  project/scripts/tests
- `packages/landing` — static landing site → GitHub Pages
- `docs` — product/engineering notes
- `scripts` — install / release helpers

## Commands

```sh
pnpm install         # installs husky hooks
pnpm lint            # turbo task fan-out (no-op until packages exist)
scripts/install-local.sh   # build + install the macOS app via xcodebuild

# data package
uv run --directory packages/data pytest
uv run --directory packages/data ruff check .
uv run --project packages/data python packages/data/scripts/export_readme.py
uv run --project packages/data python packages/data/scripts/generate_provinces_states.py
```

## Conventions

- pnpm workspace + Turborepo; packages scoped `@awesome-cities/*`.
- The macOS app is native Swift/AppKit — do not replace it with a webview or
  Electron shell.
- Pixel-art assets are source-of-truth in `packages/assets/arts`; keep them
  small and version-control friendly.
- Conventional Commits enforced by commitlint; no AI attribution in commits.
- Dependencies exact-pinned; prefer versions published more than 7 days ago.

## Validation

`pnpm format` clean; shell scripts pass `bash -n`; the Xcode project builds with
`xcodebuild` once scaffolded.
