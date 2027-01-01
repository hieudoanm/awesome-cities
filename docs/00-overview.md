# 00 — Overview

## Vision

Open Pixel Bar puts pixel art in the macOS menu bar: small animated scenes —
weather, time-of-day, idle companions — rendered crisply at menu-bar scale.

## Scope

- Native macOS menu-bar (`NSStatusItem`) app written in Swift/AppKit
- Pixel-art scenes sourced from `packages/assets/arts`
- No network dependency for core rendering; no telemetry

## Non-goals

- Not an image editor — assets are authored elsewhere and bundled
- Not a cross-platform app; the menu-bar integration is macOS-specific
