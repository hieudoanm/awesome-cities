# 12 — Operations

## What operations means for an offline menu-bar app

There is no server, no database, no uptime. Operations here is the small set of
recurring maintenance duties that keep the project healthy.

## Release smoke test

Before tagging any release, on a real machine:

1. fresh install from the DMG into `/Applications`
2. launch → skyline appears, crisp at the host scale factor
3. open the picker with Choose City…/⌘F; search and switch city; quit; relaunch
   → selection persists
4. toggle launch-at-login on/off and verify state is honored

## Dependency cadence

Renovate opens weekly PRs with a 7-day minimum release age. Repository tooling
(prettier, turbo, commitlint) updates are low-risk and merge after CI. The asset
pipeline has zero dependencies and needs no cadence at all — protect that
invariant.

## Asset maintenance

- New cities: authored through the generator (`06` contract), never hand-edited
  PNGs — a hand-edited file is unregenerable and will silently diverge.
- If a scene is visually revised, the generator changes and the PNG regenerates;
  both land in the same commit.

## Incident surface

Essentially one: a bad release artifact. Recovery is re-releasing — there is no
user data to protect or corrupt (settings are two UserDefaults keys).
