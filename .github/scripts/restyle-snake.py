#!/usr/bin/env python3
"""Slow the contribution snake animation without changing its look."""

from pathlib import Path
import re

SPEED = 3  # 3x slower than Platane/snk default


def restyle(svg: str) -> str:
    match = re.search(r"animation:none (?:linear )?(\d+)ms", svg)
    if not match:
        return svg

    old_ms = match.group(1)
    new_ms = str(int(old_ms) * SPEED)
    return svg.replace(f"{old_ms}ms", f"{new_ms}ms")


def main() -> None:
    dist = Path("dist")
    files = list(dist.glob("*.svg"))
    if not files:
        raise SystemExit("No SVG files found in dist/")

    for path in files:
        original = path.read_text(encoding="utf-8")
        path.write_text(restyle(original), encoding="utf-8")
        print(f"Slowed {path}")


if __name__ == "__main__":
    main()
