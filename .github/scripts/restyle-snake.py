#!/usr/bin/env python3
"""Slow the contribution snake and restyle it as a round neon arcade snake."""

from pathlib import Path
import re

SPEED = 3  # 3x slower than Platane/snk default

GLOW_DEFS = """<defs>
  <filter id="snake-glow" x="-80%" y="-80%" width="260%" height="260%">
    <feGaussianBlur in="SourceGraphic" stdDeviation="1.4" result="blur"/>
    <feColorMatrix in="blur" type="matrix" values="0 0 0 0 0.22  0 0 0 0 1  0 0 0 0 0.71  0 0 0 0.85 0" result="glow"/>
    <feMerge>
      <feMergeNode in="glow"/>
      <feMergeNode in="SourceGraphic"/>
    </feMerge>
  </filter>
</defs>"""


def restyle(svg: str) -> str:
    match = re.search(r"animation:none (?:linear )?(\d+)ms", svg)
    if match:
        old_ms = match.group(1)
        new_ms = str(int(old_ms) * SPEED)
        svg = svg.replace(f"{old_ms}ms", f"{new_ms}ms")
    else:
        new_ms = "90000"

    svg = re.sub(
        r"<svg([^>]*)>",
        r"<svg\1>" + GLOW_DEFS,
        svg,
        count=1,
    )

    svg = re.sub(
        r"\.s\{[^}]+\}",
        (
            ".s{shape-rendering:geometricPrecision;"
            "fill:#39FFB4;stroke:#e6fff7;stroke-width:0.8;"
            "filter:url(#snake-glow);"
            f"animation:none linear {new_ms}ms infinite}}"
            ".s.s0{fill:#F8FF7A;stroke:#39FFB4;stroke-width:1.2}" + "}"
        ),
        svg,
        count=1,
    )

    svg = re.sub(r"--cs:#[0-9A-Fa-f]{3,8}", "--cs:#39FFB4", svg, count=1)

    def round_segment(rect: re.Match[str]) -> str:
        attrs = rect.group(0)
        width = re.search(r'width="([\d.]+)"', attrs)
        if not width:
            return attrs
        radius = float(width.group(1)) / 2
        attrs = re.sub(r'rx="[\d.]+"', f'rx="{radius:.1f}"', attrs)
        attrs = re.sub(r'ry="[\d.]+"', f'ry="{radius:.1f}"', attrs)
        return attrs

    return re.sub(r'<rect class="s[^"]*"[^/]*/>', round_segment, svg)


def main() -> None:
    dist = Path("dist")
    files = list(dist.glob("*.svg"))
    if not files:
        raise SystemExit("No SVG files found in dist/")

    for path in files:
        original = path.read_text(encoding="utf-8")
        path.write_text(restyle(original), encoding="utf-8")
        print(f"Restyled {path}")


if __name__ == "__main__":
    main()
