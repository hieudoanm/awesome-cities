# Awesome Cities

A native macOS menu-bar app for pixel art — tiny animated pixel-art scenes
living in your menu bar.

## Status

Early scaffold. The repository layout is in place:

```
packages/
├── apps/native/desktop/macos/   # native macOS menu-bar app (Swift)
├── assets/arts/                 # pixel-art source assets
└── landing/                     # static landing site → GitHub Pages
docs/                            # product and engineering notes
scripts/                         # install / release helpers
```

## Development

```sh
pnpm install        # workspace tooling (hooks, formatting)
```

The native app is built with Xcode — see
`packages/apps/native/desktop/macos/README.md` and `scripts/install-local.sh`.

## License

[MIT](./LICENSE)
