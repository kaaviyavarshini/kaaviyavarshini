"""Draw the tech stack icons on a crumpled-paper background -> assets/tech-stack.svg

GitHub strips CSS backgrounds from READMEs, so the paper and the icons are
embedded in one self-contained SVG.

    python scripts/techstack/generate.py                    # redraw with the saved paper
    python scripts/techstack/generate.py --paper photo.jpg  # swap in another paper image

Needs Pillow (and numpy the first time, if no paper image is saved yet).
"""
import argparse
import base64
import io
from html import escape
from pathlib import Path

from PIL import Image, ImageOps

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

W, TOP, ROW, ICON, STEP = 960, 34, 148, 56, 100
H = TOP + ROW * len(STACK) + 8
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


def build():
    paper = Image.open(PAPER).convert("RGB")
    paper = ImageOps.fit(paper, (W * 2, H * 2), Image.LANCZOS)  # cover-crop at 2x
    buf = io.BytesIO()
    paper.save(buf, "JPEG", quality=80, optimize=True)

    names = ", ".join(label for _, items in STACK for label, _ in items)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="Tech stack: {escape(names)}">',
        f'<clipPath id="r"><rect width="{W}" height="{H}" rx="14"/></clipPath>',
        f'<image href="{uri(buf.getvalue(), "image/jpeg")}" width="{W}" height="{H}" '
        f'clip-path="url(#r)"/>',
        f'<g font-family="{FONT}" fill="{INK}" text-anchor="middle">',
    ]
    for r, (title, items) in enumerate(STACK):
        y = TOP + r * ROW
        out.append(f'<text x="{W / 2}" y="{y + 8}" font-size="19" font-weight="700">'
                   f'{escape(title)}</text>')
        x0 = W / 2 - STEP * (len(items) - 1) / 2
        for i, (label, icon) in enumerate(items):
            cx, top = x0 + i * STEP, y + 26
            if icon:
                out.append(f'<image href="{icon_uri(icon)}" x="{cx - ICON / 2}" y="{top}" '
                           f'width="{ICON}" height="{ICON}"/>')
            else:
                size = 24 if len(label) < 5 else 19
                out.append(f'<text x="{cx}" y="{top + ICON / 2 + size * .36:.1f}" '
                           f'font-size="{size}" font-weight="800" fill="#1f5f8b">{label}</text>')
            if icon:
                out.append(f'<text x="{cx}" y="{top + ICON + 21}" font-size="15" '
                           f'font-weight="600">{escape(label)}</text>')
    out.append("</g></svg>\n")
    OUT.write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--paper", type=Path, help="image to use as the paper from now on")
    args = ap.parse_args()
    if args.paper:
        Image.open(args.paper).convert("RGB").save(PAPER, quality=92)
    elif not PAPER.exists():
        make_paper(PAPER)
    build()
