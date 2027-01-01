# `apps` — applications

End-user applications built on the Awesome Cities corpus: the pixel-art scene
collection in `packages/assets/arts/` and the country/city/administrative
metadata in `packages/data/`.

## Platform families

| Path                            | Contents                                                           |
| ------------------------------- | ------------------------------------------------------------------ |
| [`native/`](./native/README.md) | Compiled native applications — desktop macOS today, more over time |

## Contract

Every application in this tree, regardless of platform, shares the rules in
[`native/README.md`](./native/README.md): assets bundled at build time,
offline-complete binaries, native platform UI only, thin shells over the shared
corpus. Product logic that is genuinely shared belongs in the data files or the
asset pipeline — never forked per shell.

Applications are distribution endpoints: they consume the corpus read-only. If a
feature requires new data or new artwork, the change starts in `packages/data`
or `packages/assets/arts` and flows downward.
