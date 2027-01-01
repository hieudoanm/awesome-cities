"""Discovery and validation for per-city bespoke landmark modules."""

import re
from importlib import import_module
from pathlib import Path

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CITY_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SKIP = {"__init__", "landmark_kit", "registry"}


def load_bespoke_landmarks():
    """Merge CITY_ID/LANDMARKS exports from every generate/*.py city module.

    Empty placeholder modules are ignored. A module-level failure is raised
    immediately rather than silently dropping a city's portraits.
    """
    registry = {}
    package_dir = Path(__file__).resolve().parent
    for path in sorted(package_dir.glob("*.py")):
        name = path.stem
        if name in SKIP:
            continue
        module = import_module(f"generate.{name}")
        city_id = getattr(module, "CITY_ID", None)
        landmarks = getattr(module, "LANDMARKS", None)
        if city_id is None and landmarks is None:
            continue
        if not isinstance(city_id, str) or not CITY_RE.fullmatch(city_id):
            raise ValueError(f"{path.name}: invalid or missing CITY_ID")
        if not isinstance(landmarks, list) or not landmarks:
            raise ValueError(f"{path.name}: LANDMARKS must be a non-empty list")
        for item in landmarks:
            if len(item) != 3:
                raise ValueError(f"{path.name}: landmark entries must be triples")
            slug, draw, x = item
            if not isinstance(slug, str) or not SLUG_RE.fullmatch(slug):
                raise ValueError(f"{path.name}: invalid landmark slug {slug!r}")
            if not callable(draw):
                raise ValueError(f"{path.name}: {slug} draw is not callable")
            if not isinstance(x, int) or not 0 <= x < 180:
                raise ValueError(f"{path.name}: {slug} x slot outside canvas")
        if city_id in registry:
            raise ValueError(f"duplicate modular city registry: {city_id}")
        registry[city_id] = landmarks
    return registry
