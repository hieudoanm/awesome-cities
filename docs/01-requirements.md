# 01 — Requirements

## Functional requirements

| ID   | Requirement                                                                                                                          |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------ |
| FR-1 | The app renders a pixel-art scene in the menu bar as an `NSStatusItem` image, scaled with nearest-neighbor interpolation.            |
| FR-2 | The user can pick any bundled city scene from a popover grid; the selection persists across launches.                                |
| FR-3 | The collection ships bundled inside the `.app`; every asset in `packages/assets/arts/sprites/cities/` is available without download. |
| FR-4 | The asset pipeline regenerates any scene deterministically from its generator script — byte-identical output for identical inputs.   |
| FR-5 | The app can launch at login (opt-in, SMAppService).                                                                                  |
| FR-6 | A settings view exposes at minimum: launch at login, and scene selection.                                                            |

## Non-functional requirements

| ID    | Requirement                                                                                                      |
| ----- | ---------------------------------------------------------------------------------------------------------------- |
| NFR-1 | Idle memory footprint under 50 MB; no CPU usage while the menu-bar image is static.                              |
| NFR-2 | No network access in the app binary — verifiable by the absence of networking entitlements and URL loading code. |
| NFR-3 | Cold start to visible menu-bar image under 500 ms on Apple Silicon.                                              |
| NFR-4 | The asset generator requires only the Python 3 standard library — no Pillow, no numpy.                           |
| NFR-5 | Assets are compact: a single 180×60 scene PNG should be on the order of a few KB.                                |
