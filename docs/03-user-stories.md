# 03 — User Stories

## US-1: first launch

A user downloads `AwesomeCities.app`, moves it to `/Applications`, and launches
it. A default skyline appears in the menu bar within a second. There is no
onboarding, no account, no permission prompt.

**Acceptance**: menu-bar image visible ≤ 500 ms after launch on a clean machine.

## US-2: picking a city

The user clicks the skyline. A popover shows the collection as a labelled grid.
They click `tokyo`; the popover closes and the Tokyo skyline is now in the menu
bar. They quit and relaunch the app — Tokyo is still there.

**Acceptance**: selection persists across quit/relaunch via `UserDefaults`.

## US-3: always there

The user enables "Launch at Login" in settings. After rebooting, the skyline is
back in the menu bar without manual action.

**Acceptance**: login-item registration through `SMAppService` reflects the
toggle state accurately.

## US-4: author a new city (developer)

A contributor adds a scene: they write drawing code in the generator, run it,
and a new deterministic PNG appears in `cities/`. Re-running the generator
byte-for-byte reproduces the file — the diff is empty.

**Acceptance**: two consecutive generator runs produce identical bytes.
