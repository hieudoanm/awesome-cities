# AGENTS.md — open.pixel.bar

Open Pixel Bar: a native macOS menu-bar app for pixel art.

## Structure

- `packages/apps/native/desktop/macos` — native macOS menu-bar app (Swift/Xcode)
- `packages/assets/arts` — pixel-art source assets
- `packages/landing` — static landing site → GitHub Pages
- `docs` — product/engineering notes
- `scripts` — install / release helpers

## Commands

```sh
pnpm install         # installs husky hooks
pnpm lint            # turbo task fan-out (no-op until packages exist)
scripts/install-local.sh   # build + install the macOS app via xcodebuild
```

## Conventions

- pnpm workspace + Turborepo; packages scoped `@open.pixel.bar/*`.
- The macOS app is native Swift/AppKit — do not replace it with a webview or
  Electron shell.
- Pixel-art assets are source-of-truth in `packages/assets/arts`; keep them
  small and version-control friendly.
- Conventional Commits enforced by commitlint; no AI attribution in commits.
- Dependencies exact-pinned; prefer versions published more than 7 days ago.

## Validation

`pnpm format` clean; shell scripts pass `bash -n`; the Xcode project builds with
`xcodebuild` once scaffolded.
