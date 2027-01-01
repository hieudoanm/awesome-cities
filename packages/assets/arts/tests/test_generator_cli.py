"""CLI behavior and deterministic regeneration tests for the art generator."""

import subprocess
import sys
from pathlib import Path

ARTS = Path(__file__).resolve().parent.parent
CITIES = ARTS / "cities"
GENERATOR = ARTS / "scripts" / "generate_capitals.py"


def run_generator(*args):
    return subprocess.run(
        [sys.executable, str(GENERATOR), *args],
        capture_output=True,
        cwd=ARTS,
        text=True,
    )


def test_full_tree_deterministic_regeneration(tmp_path):
    """Rendering the whole corpus reproduces every committed byte exactly."""
    result = run_generator("--force", "--output-dir", str(tmp_path))
    assert result.returncode == 0, result.stderr

    mismatches = []
    for committed in sorted(CITIES.glob("*/*/*/*.png")):
        rel = committed.relative_to(CITIES)
        if (
            not (tmp_path / rel).exists()
            or committed.read_bytes() != (tmp_path / rel).read_bytes()
        ):
            mismatches.append(str(rel))
    assert not mismatches, f"non-deterministic scenes: {mismatches[:10]}"
    assert (tmp_path / "manifest.json").read_bytes() == (
        CITIES / "manifest.json"
    ).read_bytes()


def test_only_rejects_unknown_and_ambiguous_selectors(tmp_path):
    unknown = run_generator(
        "--only",
        "not-a-city",
        "--output-dir",
        str(tmp_path / "unknown"),
    )
    assert unknown.returncode != 0
    assert "unknown city selector" in unknown.stderr

    ambiguous = run_generator(
        "--only",
        "valencia",
        "--output-dir",
        str(tmp_path / "ambiguous"),
    )
    assert ambiguous.returncode != 0
    assert "ambiguous city selector" in ambiguous.stderr
    assert "Spain:Valencia" in ambiguous.stderr
    assert "Venezuela:Valencia" in ambiguous.stderr
