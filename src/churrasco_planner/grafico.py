"""Deterministic SVG chart: kg per cut from the demo plan."""
from .core import demo

ACC = "#f59e0b"


def grafico_svg():
    r = demo()
    cuts = r["cuts"]
    top = max(c["kg"] for c in cuts) or 1
    rows = []
    for i, c in enumerate(cuts):
        y = 84 + i * 52
        bw = round(430 * c["kg"] / top, 1)
        rows.append(
            f'<text x="36" y="{y + 22}" fill="#c6d2e4" font-size="16">{c["cut"]}</text>'
            f'<rect x="150" y="{y}" width="{bw}" height="30" rx="8" fill="{ACC}"/>'
            f'<text x="{158 + bw}" y="{y + 22}" fill="#e8edf5" font-size="16" font-weight="700">{c["kg"]} kg</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 380" role="img" '
            'aria-label="kg per cut">\n<rect width="720" height="380" rx="18" fill="#0b0f17"/>\n'
            '<text x="36" y="44" fill="#e8edf5" font-size="22" font-weight="800">'
            'ara1950 · kg per cut (demo, 12 guests)</text>\n' + "\n".join(rows) + "\n</svg>\n")
