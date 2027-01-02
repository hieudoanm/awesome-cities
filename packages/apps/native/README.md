# `native` — compiled application family

Compiled native applications for the Awesome Cities corpus, grouped by form
factor. Apps in this tree are platform binaries built from committed source and
bundled data — no runtime network access, accounts, telemetry, or hotlinked
assets.

## Families

| Path                              | Contents                                                 |
| --------------------------------- | -------------------------------------------------------- |
| [`desktop/`](./desktop/README.md) | Desktop applications — currently macOS (`AwesomeCities`) |

## Shared contract

- **Bundle at build time**: pixel-art scenes come from
  `packages/assets/arts/sprites/cities/`; country, capital, city, and
  administrative metadata comes from `packages/data/*.csv`.
- **Offline-complete binaries**: once built, apps render local pixel art and
  query local metadata only. Refreshing artwork or data is a repository/build
  pipeline concern, never an app-runtime responsibility.
- **Native platform integration**: use the platform's native UI and system APIs.
  Do not replace native shells with Electron, webviews, or embedded browser
  runtimes.
- **Thin shells**: platform code owns presentation, navigation, persistence, and
  OS integration. Corpus semantics belong in the shared data files so new shells
  do not fork the dataset.
- **Reproducible assets**: generated art must remain deterministic,
  version-control friendly, and compliant with the pixel-art invariants in
  `packages/assets/arts`.

New form-factor families — mobile, watch, TV, or others — belong in a sibling
subdirectory here with the same bundling contract and a row in the table above.
