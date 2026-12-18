"""Draw keymap.svg and keymaps_corne.pdf from keymap_drawer.yaml.

The PDF uses one diagram per combo and lays the drawing out on A4 pages
without cutting a layer or a combo row; each section starts a new page.
"""

import functools
import re
import subprocess
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

KEYMAP_DIR = Path(sys.argv[1])
SVG_NS = "http://www.w3.org/2000/svg"
# svg units per page: fits 4 layers or 7 combo rows, like the original PDF
PAGE_H = 1350
PAGE_W = round(PAGE_H / 2**0.5)
TOP_MARGIN = 8
# rsvg cannot draw vector emoji fonts, so emoji labels become Noto SVGs
EMOJI = re.compile("^[\u2600-\u27bf\U0001f000-\U0001faff\ufe0f\u200d]+$")
EMOJI_SIZE = 20
NOTO_SVG = (
    "https://raw.githubusercontent.com/googlefonts/noto-emoji/"
    "8998f5dd683424a73e2314a8c1f1e359c19e8742/svg/emoji_u{}.svg"  # v2.051
)

ET.register_namespace("", SVG_NS)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")


def draw(keymap: Path) -> bytes:
    return subprocess.run(
        ["keymap", "draw", str(keymap)], check=True, capture_output=True
    ).stdout


@functools.cache
def emoji_svg(emoji: str) -> str:
    name = "_".join(f"{ord(c):x}" for c in emoji if c != "\ufe0f")
    with urllib.request.urlopen(NOTO_SVG.format(name)) as response:
        svg = response.read().decode()
    # ids become page-wide once inlined: prefix them per emoji
    return re.sub(r'(id="|url\(#|href="#)', rf"\1e{name}-", svg)


def replace_emoji(page: ET.Element) -> None:
    """Inline Noto SVGs for emoji-only labels: <image> would be rasterized."""
    for parent in page.iter():
        for i, text in enumerate(parent):
            if text.tag != f"{{{SVG_NS}}}text" or not EMOJI.match(text.text or ""):
                continue
            emoji = ET.fromstring(emoji_svg(text.text))
            half = EMOJI_SIZE / 2
            emoji.attrib.update({
                "x": str(float(text.get("x")) - half),
                "y": str(float(text.get("y")) - half),
                "width": str(EMOJI_SIZE), "height": str(EMOJI_SIZE),
                # the keymap css sets "svg path { fill: inherit }"
                "style": "fill: #000",
            })
            parent[i] = emoji


def blocks(root: ET.Element) -> list[tuple[str, float, list[ET.Element]]]:
    """Group top-level elements into (section, top y, elements) rows."""
    rows: dict[float, tuple[str, list[ET.Element]]] = {}
    pending: list[ET.Element] = []
    for el in root:
        if el.tag == f"{{{SVG_NS}}}style":
            continue
        if el.tag == f"{{{SVG_NS}}}text":  # section label, e.g. "Combos:"
            pending.append(el)
            continue
        y = float(re.search(r"translate\([\d.]+, ([\d.]+)\)", el.get("transform")).group(1))
        section = "combos" if "combopos" in el.get("class", "") else "layers"
        rows.setdefault(y, (section, []))[1].extend(pending + [el])
        pending = []
    return [(s, y, els) for y, (s, els) in sorted(rows.items())]


def paginate(svg: bytes, out_dir: Path) -> list[Path]:
    root = ET.fromstring(svg)
    style = root.find(f"{{{SVG_NS}}}style")
    rows = blocks(root)
    bottoms = [y for _, y, _ in rows[1:]] + [float(root.get("height"))]

    pages: list[tuple[float, list[ET.Element]]] = []
    section = None
    for (sec, top, els), bottom in zip(rows, bottoms):
        if sec != section or bottom - pages[-1][0] > PAGE_H - TOP_MARGIN:
            pages.append((top, []))
            section = sec
        pages[-1][1].extend(els)

    width = float(root.get("width"))
    paths = []
    for i, (top, els) in enumerate(pages):
        page = ET.Element(f"{{{SVG_NS}}}svg", {
            "width": "210mm", "height": "297mm", "class": root.get("class"),
            "viewBox": f"{(width - PAGE_W) / 2} {top - TOP_MARGIN} {PAGE_W} {PAGE_H}",
        })
        page.extend([style, *els])
        replace_emoji(page)
        path = out_dir / f"page{i}.svg"
        ET.ElementTree(page).write(path, encoding="utf-8", xml_declaration=False)
        paths.append(path)
    return paths


def main() -> None:
    source = KEYMAP_DIR / "keymap_drawer.yaml"
    (KEYMAP_DIR / "keymap.svg").write_bytes(draw(source))

    keymap = yaml.safe_load(source.read_text())
    keymap["draw_config"].update(separate_combo_diagrams=True, dark_mode=False)
    work = Path("/tmp/keymap-pdf")
    work.mkdir(exist_ok=True)
    (work / "keymap.yaml").write_text(yaml.safe_dump(keymap, allow_unicode=True, sort_keys=False))

    pages = paginate(draw(work / "keymap.yaml"), work)
    subprocess.run(
        ["rsvg-convert", "-f", "pdf", "-o", str(KEYMAP_DIR / "keymaps_corne.pdf"), *map(str, pages)],
        check=True,
    )


if __name__ == "__main__":
    main()
