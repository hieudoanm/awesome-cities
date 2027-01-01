# 09 — Testing Strategy

## Asset pipeline: the testable core

The generator is where correctness lives, and it is eminently testable:

- **Determinism test** — render the complete corpus into a temp directory and
  assert every PNG plus `manifest.json` is byte-identical to the committed tree.
- **Invariant tests** — decode each output PNG and assert: dimensions 180×60,
  color type RGBA, alpha only 0 or 255, transparent background, no
  palette/indexed color.
- **Slug tests** — file names match `^[a-z0-9]+(-[a-z0-9]+)*\.png$`.

These run in CI on every push — they require only Python 3, no Xcode.

## Swift shell: thin and manually verified

The shell is intentionally thin (status item + popover + UserDefaults). Logic
worth unit testing in XCTest:

- slug → displayName transformation
- settings persistence round-trips
- catalog sorting and corrupt-file tolerance

Visual correctness — crispness, alignment, popover behavior — is verified
manually on real hardware at 1× and 2× scale factors; automated screenshot
testing of the menu bar itself is not worth the harness complexity for v1.

## What is not tested

- Actual `NSStatusItem` rendering (no reliable headless harness)
- Login-item registration (requires a real login session)

Both are accepted risks given the shell's thinness; regressions here are caught
by release smoke-testing (see `12`).
