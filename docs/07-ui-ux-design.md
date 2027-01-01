# 07 — UI/UX Design

## The menu bar is the product

The scene in the menu bar is not an icon for the app — it **is** the app. Design
decisions follow:

- The scene renders at native pixel crispness: nearest-neighbor scaling only,
  sized so the artwork's pixels align to physical pixels at the host scale
  factor. Blurry is a defect, not a style choice.
- No text label beside the scene by default; the artwork carries identity.

## Picker popover

- Opens on click of the status item; closes on selection or click-away.
- Grid of thumbnails, each labelled with the city's display name underneath.
- Thumbnails are nearest-neighbor renders at integer multiples of the source
  aspect (e.g. 180×60 shown at 90×30 or 180×60, never 93×31).
- The currently selected scene carries a visible selection ring.
- Keyboard navigable: arrows move selection, return confirms, escape closes.

## Settings

A single settings pane (or popover section) with:

- **Launch at Login** toggle
- Scene count and generator version footer (informational)

No other preferences exist; resist adding any without a requirement in `01`.

## Themes

None. The scenes are the color. The popover chrome follows the system appearance
— no custom theme tokens.
