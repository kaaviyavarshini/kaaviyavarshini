"""Draw each tech stack icon on its own scrap of crumpled paper -> assets/tech-stack.svg

GitHub strips CSS backgrounds from READMEs, so the paper and the icons are
embedded in one self-contained SVG.

    python scripts/techstack/generate.py                    # redraw with the saved paper
    python scripts/techstack/generate.py --paper photo.jpg  # swap in another paper image

Needs Pillow (and numpy the first time, if no paper image is saved yet).
"""
import argparse
import base64
import io
import math
import random
from html import escape
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps

ROOT = Path(__file__).resolve().parents[2]
ICONS = ROOT / "assets/icons"
PAPER = ROOT / "assets/source/crumpled-paper.jpg"
OUT = ROOT / "assets/tech-stack.svg"

# (label, icon file); a file of None draws the label as a wordmark instead.
STACK = [
    ("Languages", [
        ("Python", "python.svg"), ("Java", "java.svg"), ("C", "c.svg"),
        ("TypeScript", "typescript.svg"), ("JavaScript", "javascript.svg"),
        ("SQL", None), ("HTML", "html5.svg"), ("CSS", "css3.svg"),
    ]),
    ("Backend, web & data", [
        ("FastAPI", "fastapi.svg"), ("Node.js", "nodejs.svg"), ("React", "react.svg"),
        ("Next.js", "nextjs.png"), ("PostgreSQL", "postgresql.svg"), ("Redis", "redis.svg"),
        ("SQLite", "sqlite.svg"), ("MQTT", "mqtt.svg"), ("Leaflet", "leaflet.svg"),
    ]),
    ("AI & machine learning", [
        ("PyTorch", "pytorch.svg"), ("TensorFlow", "tensorflow.svg"),
        ("scikit-learn", "scikitlearn.svg"), ("LangGraph", "langgraph.svg"),
        ("XGBoost", None), ("NumPy", "numpy.svg"),
    ]),
    ("Cloud & DevOps", [
        ("AWS", "aws.svg"), ("GCP", "googlecloud.svg"), ("Azure", "azure.svg"),
        ("Docker", "docker.svg"), ("Terraform", "terraform.svg"), ("Git", "git.svg"),
        ("CI/CD", "githubactions.svg"),
    ]),
]

W, TOP, ROW, ICON, STEP = 960, 26, 166, 50, 105
H = TOP + ROW * len(STACK)
SCRAP_W, SCRAP_H = 96, 108
PAPER_W, PAPER_H = 620, 420  # size the paper is drawn at; each scrap shows its own patch
HEADING = "#7d8590"  # readable on GitHub's light and dark themes
INK = "#2b2a28"
FONT = "'Segoe UI', -apple-system, Helvetica, Arial, sans-serif"


def make_paper(path):
    """Stand-in texture: random folds, lit from the top left."""
    import numpy as np
    from PIL import ImageFilter

    rng = np.random.default_rng(7)
    h, w = 1230, 1920
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    # Bend the coordinates slightly so creases are not ruler-straight.
    x2 = x + 16 * np.sin(y / 97) + 9 * np.sin((x + y) / 53)
    y2 = y + 16 * np.sin(x / 113) + 9 * np.sin((x - y) / 61)
    light = np.zeros((h, w), np.float32)
    for cells, weight in ((45, 1.0), (170, 0.75), (600, 0.4)):
        pts = rng.uniform((0, 0), (w, h), (cells, 2))
        tilt = rng.normal(0, 1, cells)
        slope = rng.normal(0, 1, (cells, 2)) / np.sqrt(w * h / cells)
        best = np.full((h, w), np.inf, np.float32)
        shade = np.zeros((h, w), np.float32)
        for (px, py), t, (sx, sy) in zip(pts, tilt, slope):
            dx, dy = x2 - px, y2 - py
            d = dx * dx + dy * dy
            near = d < best
            best = np.where(near, d, best)
            shade = np.where(near, t + sx * dx + sy * dy, shade)
        light += weight * shade
    light = (light - light.mean()) / light.std()
    img = Image.fromarray(np.clip(224 + 11 * light, 150, 252).astype("uint8"))
    img = img.filter(ImageFilter.GaussianBlur(2.2))
    grain = rng.normal(0, 2.2, (h, w))
    g = np.clip(np.asarray(img, np.float32) + grain, 0, 255)
    rgb = np.stack([g, g * 0.985, g * 0.955], axis=-1).astype("uint8")
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(rgb).save(path, quality=90)


def uri(data, mime):
    return f"data:{mime};base64,{base64.b64encode(data).decode()}"


def icon_uri(name):
    data = (ICONS / name).read_bytes()
    return uri(data, "image/svg+xml" if name.endswith(".svg") else "image/png")


def scrap_outline(rng):
    """Roughly rectangular outline with uneven, crumpled edges, centred on 0,0."""
    w, h = SCRAP_W / 2, SCRAP_H / 2
    pts = []
    for n in range(26):
        a = 2 * math.pi * (n + rng.uniform(-.3, .3)) / 26
        c, s = math.cos(a), math.sin(a)
        k = (abs(c) ** 7 + abs(s) ** 7) ** (-1 / 7) * rng.uniform(.92, 1)
        pts.append(f"{w * k * c:.1f} {h * k * s:.1f}")
    return "M" + "L".join(pts) + "Z"


def build():
    paper = ImageOps.fit(Image.open(PAPER).convert("RGB"), (PAPER_W * 2, PAPER_H * 2), Image.LANCZOS)
    paper = ImageEnhance.Contrast(paper).enhance(1.35)
    buf = io.BytesIO()
    paper.save(buf, "JPEG", quality=82, optimize=True)

    total = sum(len(items) for _, items in STACK)
    cols = math.ceil(math.sqrt(total * PAPER_W / PAPER_H))
    rows = math.ceil(total / cols)
    rng = random.Random(11)
    spots = [(c, r) for r in range(rows) for c in range(cols)]
    rng.shuffle(spots)

    names = ", ".join(label for _, items in STACK for label, _ in items)
    defs, out, n = [], [], 0
    for r, (title, items) in enumerate(STACK):
        y = TOP + r * ROW
        out.append(f'<text x="{W / 2}" y="{y}" font-size="19" font-weight="700" '
                   f'fill="{HEADING}">{escape(title)}</text>')
        x0 = W / 2 - STEP * (len(items) - 1) / 2
        for i, (label, icon) in enumerate(items):
            cx, cy = x0 + i * STEP, y + 16 + SCRAP_H / 2
            col, row = spots[n]
            # Centre of this scrap's patch of paper, kept clear of the paper's border.
            px = 66 + col * (PAPER_W - 132) / (cols - 1)
            py = 66 + row * (PAPER_H - 132) / (rows - 1)
            outline = scrap_outline(rng)
            defs.append(f'<clipPath id="c{n}"><path d="{outline}"/></clipPath>')
            out.append(
                f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rng.uniform(-5, 5):.1f})">'
                f'<path d="{outline}" transform="translate(1.5 3)" fill="#000" opacity=".28"/>'
                f'<g clip-path="url(#c{n})"><use href="#paper" x="{-px:.1f}" y="{-py:.1f}"/></g>'
                f'<path d="{outline}" fill="none" stroke="#a59f93" stroke-width=".8"/></g>')
            if icon:
                out.append(f'<image href="{icon_uri(icon)}" x="{cx - ICON / 2}" y="{cy - 39}" '
                           f'width="{ICON}" height="{ICON}"/>')
                out.append(f'<text x="{cx}" y="{cy + 33}" font-size="13.5" '
                           f'font-weight="600">{escape(label)}</text>')
            else:
                size = 26 if len(label) < 5 else 18
                out.append(f'<text x="{cx}" y="{cy + size * .36:.1f}" font-size="{size}" '
                           f'font-weight="800" fill="#1f5f8b">{label}</text>')
            n += 1

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="Tech stack: {escape(names)}">',
        f'<defs><image id="paper" href="{uri(buf.getvalue(), "image/jpeg")}" '
        f'width="{PAPER_W}" height="{PAPER_H}"/>', *defs, '</defs>',
        f'<g font-family="{FONT}" fill="{INK}" text-anchor="middle">', *out, "</g></svg>\n",
    ]
    OUT.write_text("\n".join(svg), encoding="utf-8", newline="\n")
    print(f"wrote {OUT.relative_to(ROOT)}: {n} icons on {n} scraps ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--paper", type=Path, help="image to use as the paper from now on")
    args = ap.parse_args()
    if args.paper:
        Image.open(args.paper).convert("RGB").save(PAPER, quality=92)
    elif not PAPER.exists():
        make_paper(PAPER)
    build()
