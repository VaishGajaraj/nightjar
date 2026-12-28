"""The ledger's one-page chart: share of land without free radar, quarter by quarter.

A fixed, repeatable data page: one
series, read from `global.csv`, drawn as a static SVG with no map and no place on it.
"""

from __future__ import annotations

import csv
from pathlib import Path
from xml.sax.saxutils import escape

# Light chart surface and text inks from a validated reference palette; one series.
SURFACE, TEXT, TEXT_2, GRID, BAND, SERIES = "#ffffff", "#191919", "#666666", "#e6e6e6", "#f2f2f2", "#257de0"
FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"


def percent(value: float) -> str:
    return "under 1%" if value < 0.01 else f"{value * 100:.0f}%"


def read_global(path: Path) -> list[tuple[str, float]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return [(f"{r['year']} Q{r['quarter']}", float(r["share_dark"])) for r in csv.DictReader(handle)]


def dark_run(points: list[tuple[str, float]], threshold: float) -> tuple[int, int] | None:
    """The longest run of quarters at or above the threshold, as first and last index."""

    best, start = None, None
    for i, (_, value) in enumerate(points + [("", -1.0)]):
        if value >= threshold and start is None:
            start = i
        elif value < threshold and start is not None:
            if best is None or i - 1 - start > best[1] - best[0]:
                best = (start, i - 1)
            start = None
    return best


def share_svg(points: list[tuple[str, float]], *, title: str, subtitle: str, source: str,
              band_note: str = "", threshold: float = 0.10, width: int = 760, height: int = 430) -> str:
    """A line of the dark share by quarter, the dark run shaded and labelled, and three
    direct labels: the quarter before the run, its first quarter and the quarter after."""

    left, right, top, bottom = 56, 24, 92, 66
    plot_w, plot_h = width - left - right, height - top - bottom
    top_value = max(0.05, max(v for _, v in points))
    y_max = next(t for t in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.75, 1.0) if t >= top_value)
    step = next(t for t in (0.01, 0.02, 0.05, 0.1, 0.2, 0.25) if y_max / t <= 6)
    n = len(points)

    def x(i):
        return left + plot_w * (i / (n - 1) if n > 1 else 0.5)

    def y(v):
        return top + plot_h * (1 - v / y_max)

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}" font-family="{FONT}">',
           f'<rect width="{width}" height="{height}" fill="{SURFACE}"/>',
           f'<text x="{left}" y="34" font-size="19" font-weight="600" fill="{TEXT}">{escape(title)}</text>',
           f'<text x="{left}" y="58" font-size="13" fill="{TEXT_2}">{escape(subtitle)}</text>']
    run, notes = dark_run(points, threshold), []
    if run:
        x0, x1 = x(run[0]) - plot_w / (2 * (n - 1)), x(run[1]) + plot_w / (2 * (n - 1))
        out.append(f'<rect x="{x0:.1f}" y="{top}" width="{x1 - x0:.1f}" height="{plot_h}" fill="{BAND}"/>')
        if band_note:
            # Centred under the line inside the band, one line per "; " part, where a dark
            # run leaves the line high above the axis.
            low = min(v for _, v in points[run[0]:run[1] + 1])
            parts = band_note.split("; ")
            mid = (y(low) + top + plot_h) / 2 - 8 * (len(parts) - 1)
            for k, part in enumerate(parts):
                # A band-coloured backing (about 6.6 px a character at 12 px) hides gridlines.
                w = 6.6 * len(part) + 8
                notes.append(f'<rect x="{(x0 + x1) / 2 - w / 2:.1f}" y="{mid + 16 * k - 12:.1f}" width="{w:.1f}" '
                             f'height="16" fill="{BAND}"/>')
                notes.append(f'<text x="{(x0 + x1) / 2:.1f}" y="{mid + 16 * k:.1f}" font-size="12" '
                             f'fill="{TEXT_2}" text-anchor="middle">{escape(part)}</text>')
    tick = 0.0
    while tick <= y_max + 1e-9:
        out.append(f'<line x1="{left}" x2="{width - right}" y1="{y(tick):.1f}" y2="{y(tick):.1f}" '
                   f'stroke="{GRID}" stroke-width="1"/>')
        out.append(f'<text x="{left - 8}" y="{y(tick) + 4:.1f}" font-size="12" fill="{TEXT_2}" '
                   f'text-anchor="end">{round(tick * 100)}%</text>')
        tick += step
    out += notes  # after the gridlines, so no line runs through the note
    for i, (label, _) in enumerate(points):
        if label.endswith("Q1"):
            out.append(f'<text x="{x(i):.1f}" y="{top + plot_h + 20}" font-size="12" fill="{TEXT_2}" '
                       f'text-anchor="middle">{label[:4]}</text>')
    path = " ".join(f"{'M' if i == 0 else 'L'}{x(i):.1f},{y(v):.1f}" for i, (_, v) in enumerate(points))
    out.append(f'<path d="{path}" fill="none" stroke="{SERIES}" stroke-width="2" stroke-linejoin="round" '
               f'stroke-linecap="round"/>')
    if run:
        for i, anchor, dy in ((run[0] - 1, "end", -10), (run[0], "start", -12), (run[1] + 1, "start", -10)):
            if 0 <= i < n:
                label, value = points[i]
                out.append(f'<circle cx="{x(i):.1f}" cy="{y(value):.1f}" r="4" fill="{SERIES}" '
                           f'stroke="{SURFACE}" stroke-width="2"/>')
                dx = -8 if anchor == "end" else 8
                out.append(f'<text x="{x(i) + dx:.1f}" y="{y(value) + dy:.1f}" font-size="12" fill="{TEXT}" '
                           f'text-anchor="{anchor}">{label}: {percent(value)}</text>')
    out.append(f'<text x="{left}" y="{height - 16}" font-size="11" fill="{TEXT_2}">{escape(source)}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
