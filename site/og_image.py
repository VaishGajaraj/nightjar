"""Preview pictures for shared links: one 1200 x 630 PNG per page with its title, its short
answer and its label, so a link pasted into a chat or a social post shows what the page
found. Needs Pillow; the site builder skips the pictures (and their tags) without it.

Nothing here is drawn from data: the words are the page's own checked title and finding.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
PAD = 72
INK, INK2, INK3, PAPER, RULE = "#111418", "#3a4048", "#5b636d", "#f7f7f5", "#111418"


def _font(size: int, bold: bool = False) -> ImageFont.ImageFont:
    # A fixed system font when the machine has it, so pictures look the same between builds;
    # Pillow's own font otherwise.
    for path in (f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf",):
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def _wrap(draw: ImageDraw.ImageDraw, text: str, font, width: int, max_lines: int) -> list[str]:
    words, lines, line = text.split(), [], ""
    for word in words:
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=font) <= width:
            line = trial
            continue
        lines.append(line)
        line = word
        if len(lines) == max_lines:
            break
    else:
        lines.append(line)
        return lines
    # cut: end the last line with an ellipsis that fits
    last = lines[-1]
    while last and draw.textlength(last + " \u2026", font=font) > width:
        last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
    lines[-1] = last + " \u2026"
    return lines


def card(path: Path, *, site: str, title: str, text: str, label: str = "", as_of: str = "") -> None:
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 12, H], fill=RULE)
    y = PAD - 8
    d.text((PAD, y), site, font=_font(30, bold=True), fill=INK)
    y += 66
    tf = _font(50, bold=True)
    for line in _wrap(d, title, tf, W - 2 * PAD, 3):
        d.text((PAD, y), line, font=tf, fill=INK)
        y += 62
    y += 18
    bf = _font(32)
    room = max(1, (H - PAD - 70 - y) // 44)
    for line in _wrap(d, text, bf, W - 2 * PAD, min(room, 4)):
        d.text((PAD, y), line, font=bf, fill=INK2)
        y += 44
    foot = H - PAD - 10
    x = PAD
    if label:
        lf = _font(24, bold=True)
        word = label.upper()
        w = d.textlength(word, font=lf)
        d.rounded_rectangle([x, foot - 6, x + w + 28, foot + 32], radius=6, outline=INK, width=2,
                            fill=PAPER)
        d.text((x + 14, foot), word, font=lf, fill=INK)
        x += w + 52
    if as_of:
        d.text((x, foot), f"Data as of {as_of}", font=_font(24), fill=INK3)
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, "PNG", optimize=True)
