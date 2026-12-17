"""Draw the featured projects as jigsaw cards -> assets/puzzle-<slug>.svg

Each card is two interlocking pieces: the project screenshot and its write-up.
Colours are Plum & Olive; fonts follow https://kaaviyav.vercel.app.

    python scripts/projects/generate.py

Needs Pillow, numpy and a network connection (fonts come from Google Fonts and are
embedded, because GitHub blocks external fonts inside images).
"""
import base64
import io
import re
import urllib.parse
import urllib.request
from html import escape
from pathlib import Path

import numpy as np
from PIL import Image, ImageFont

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"

# crop = (left, top, width) of the screenshot area that fills the image piece.
PROJECTS = [
    dict(slug="pranrakshak", name="PranRakshak", date="2026", crop=(1072, 0, 420),
         kind="Smart safety helmet for mine workers",
         points=["Vishwakarma Awards '26 Round 3 qualifier",
                 "Designed to detect CH4, CO and H2S, with panic and man-down alerts",
                 "0-error KiCad schematic, CAD enclosure and lid FEA study"],
         tech="ESP32-C3, Raspberry Pi, MQTT, KiCad, CAD, FEA",
         link="View code"),
    dict(slug="yara", name="YARA", date="2026", crop=(418, 14, 444),
         kind="Real-time distributed transit intelligence",
         points=["1 Hz bus telemetry with Kalman-filtered positioning and live ETAs",
                 "Under 2 s from event to dashboard",
                 "Route visibility, occupancy bands and delay detection views"],
         tech="Python, FastAPI, NumPy, MQTT, React, Leaflet, SSE, Docker",
         link="See portfolio"),
    dict(slug="gigshield", name="GigShield", date="Mar-Apr 2026", crop=(0, 150, 1000),
         kind="Parametric income protection for gig workers",
         points=["Guidewire DEVTrails Stage 3, 18,200+ participants",
                 "Checks weather, AQI, alert and health signals every 5 minutes",
                 "Anomaly detection with 0.30 / 0.60 fraud thresholds"],
         tech="TypeScript, React, Node.js, Python, FastAPI, XGBoost, scikit-learn, PostgreSQL",
         link="View code"),
    dict(slug="nexus-solo", name="Nexus Solo", date="Feb 2026", crop=(365, 0, 710),
         kind="Multi-agent cloud platform for creators",
         points=["AWS AI for Bharat Semi-Finalist, 19,000+ registrations",
                 "5 specialized agents over PostgreSQL and Redis",
                 "Personalizes Creator DNA across 10 Indian languages"],
         tech="Python, LangGraph, FastAPI, PostgreSQL, Redis",
         link="See portfolio"),
]

IVORY, OUTLINE = "#f3ecdc", "#a3965a"
PLUM = ("#4b1c30", "#cfc37f")   # (piece, accent text)
OLIVE = ("#625a30", "#f3d9e0")
W, H, TAB = 520, 410, 24
X0, X1, X2, Y0, Y1 = 8, 224, 492, 8, 380  # piece edges; tabs stick out past them

FONTS = {
    "Bodoni Moda": "Bodoni+Moda:opsz,wght@11,700",
    "Hanken Grotesk": "Hanken+Grotesk:wght@500",
    "Hanken Bold": "Hanken+Grotesk:wght@700",
    "DM Mono": "DM+Mono:wght@500",
}


def edge(x, y, dx, dy, length, side):
    """One edge from (x, y) along (dx, dy); side=+1/-1 bulges left/right, 0 is flat."""
    def p(along, out):
        return f"{x + dx * along + dy * out * side:.1f} {y + dy * along - dx * out * side:.1f}"
    if not side:
        return f"L{p(length, 0)}"
    m, t = length / 2, TAB
    return (f"L{p(m - t * .95, 0)}"
            f"C{p(m - t * .25, 0)} {p(m - t * .35, t * .25)} {p(m - t * .5, t * .45)}"
            f"C{p(m - t * .85, t * 1.05)} {p(m + t * .85, t * 1.05)} {p(m + t * .5, t * .45)}"
            f"C{p(m + t * .35, t * .25)} {p(m + t * .25, 0)} {p(m + t * .95, 0)}"
            f"L{p(length, 0)}")


def piece(l, t, r, b, top, right, bottom, left):
    """Closed outline, clockwise. +1 = tab sticking out, -1 = socket, 0 = flat."""
    return (f"M{l} {t}" + edge(l, t, 1, 0, r - l, top) + edge(r, t, 0, 1, b - t, right)
            + edge(r, b, -1, 0, r - l, bottom) + edge(l, b, 0, -1, b - t, left) + "Z")


def load_font(spec, text):
    url = ("https://fonts.googleapis.com/css2?family=" + spec
           + "&text=" + urllib.parse.quote("".join(sorted(set(text)))))
    css = urllib.request.urlopen(url, timeout=30).read().decode()
    return urllib.request.urlopen(re.search(r"url\((https:[^)]+)\)", css)[1], timeout=30).read()


def wrap(text, font, width):
    lines = [""]
    for word in text.split():
        trial = f"{lines[-1]} {word}".strip()
        if font.getlength(trial) <= width or not lines[-1]:
            lines[-1] = trial
        else:
            lines.append(word)
    return lines


def b64(data):
    return base64.b64encode(data).decode()


def screenshot(project):
    """Crop so the chosen area fills the piece, with spare image behind the tabs."""
    src = Image.open(ASSETS / f"project-{project['slug']}-app.webp").convert("RGB")
    left, top, width = project["crop"]
    k = width / (X1 - X0)
    pad = TAB * k
    box = [round(v) for v in (left - pad, top - pad, left + width + pad, top + (Y1 - Y0) * k + pad)]
    # Where the box runs past the screenshot, repeat its edge pixels.
    inner = (max(box[0], 0), max(box[1], 0), min(box[2], src.width), min(box[3], src.height))
    over = [(inner[1] - box[1], box[3] - inner[3]), (inner[0] - box[0], box[2] - inner[2]), (0, 0)]
    canvas = Image.fromarray(np.pad(np.asarray(src.crop(inner)), over, mode="edge"))
    canvas = canvas.resize((2 * (X1 - X0 + 2 * TAB), 2 * (Y1 - Y0 + 2 * TAB)), Image.LANCZOS)
    buf = io.BytesIO()
    canvas.save(buf, "JPEG", quality=86, optimize=True)
    return b64(buf.getvalue())


def card(i, p):
    tech = p["tech"].replace(", ", " · ")
    used = {
        "Bodoni Moda": p["name"],
        "Hanken Grotesk": " ".join(p["points"]),
        "Hanken Bold": p["kind"],
        "DM Mono": f"0{i} / {p['date']}{tech}{p['link']}",
    }
    fonts = {n: load_font(FONTS[n], used[n] + " ") for n in FONTS}
    size = lambda name, px: ImageFont.truetype(io.BytesIO(fonts[name]), px)

    img = piece(X0, Y0, X1, Y1, top=-1, right=-1, bottom=1, left=-1)
    txt = piece(X1, Y0, X2, Y1, top=-1, right=1, bottom=1, left=1)
    fill, accent = PLUM if i in (1, 4) else OLIVE
    x, width = X1 + 20, X2 - X1 - 38

    body, y = [], Y0 + 30

    def line(text, font, px, gap, color=IVORY):
        nonlocal y
        body.append(f'<text x="{x}" y="{y:.0f}" font-family="{font}" font-size="{px}" '
                    f'fill="{color}">{escape(text)}</text>')
        y += gap

    line(f"0{i}", "DM Mono", 14, 0, accent)
    body.append(f'<text x="{X2 - 18}" y="{y}" font-family="DM Mono" font-size="12" '
                f'fill="{accent}" text-anchor="end">{p["date"]}</text>')
    y += 36
    line(p["name"], "Bodoni Moda", 33, 25)
    for s in wrap(p["kind"], size("Hanken Bold", 15), width):
        line(s, "Hanken Bold", 15, 18, accent)
    y += 7
    for point in p["points"]:
        body.append(f'<rect x="{x}" y="{y - 8:.0f}" width="5" height="5" fill="{accent}"/>')
        x += 13
        for s in wrap(point, size("Hanken Grotesk", 14.5), width - 13):
            line(s, "Hanken Grotesk", 14.5, 17.5)
        x -= 13
        y += 5
    y += 5
    for s in wrap(tech, size("DM Mono", 11.5), width):
        line(s.strip(" ·"), "DM Mono", 11.5, 15)
    end = y
    y = Y1 - 16
    line(p["link"], "DM Mono", 13, 0, accent)
    ax = x + size("DM Mono", 13).getlength(p["link"]) + 8
    body.append(f'<path d="M{ax:.0f} {y}l8 -8m-6 0h6v6" fill="none" stroke="{accent}" stroke-width="1.6"/>')
    if end > Y1 - 28:
        print(f"  warning: {p['slug']} text runs {end - Y1 + 28:.0f}px into the link line")

    faces = "".join(f"@font-face{{font-family:'{n}';src:url(data:font/ttf;base64,{b64(d)})}}"
                    for n, d in fonts.items())
    label = f"{p['name']}: {p['kind']}. {'. '.join(p['points'])}. Built with {p['tech']}."
    svg = "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="{escape(label)}">',
        f"<style>{faces}</style>",
        f'<clipPath id="c"><path d="{img}"/></clipPath>',
        f'<image href="data:image/jpeg;base64,{screenshot(p)}" x="{X0 - TAB}" y="{Y0 - TAB}" '
        f'width="{X1 - X0 + 2 * TAB}" height="{Y1 - Y0 + 2 * TAB}" clip-path="url(#c)"/>',
        f'<path d="{txt}" fill="{fill}"/>',
        f'<path d="{img}{txt}" fill="none" stroke="{OUTLINE}" stroke-width="2" stroke-linejoin="round"/>',
        *body, "</svg>\n"])
    out = ASSETS / f"puzzle-{p['slug']}.svg"
    out.write_text(svg, encoding="utf-8", newline="\n")
    print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    for i, project in enumerate(PROJECTS, 1):
        card(i, project)
