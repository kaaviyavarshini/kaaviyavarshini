import os
import re

base_dir = r"c:\Users\HEMA\Downloads\Portfolio-Website"

# 1. Update index.html
html_path = os.path.join(base_dir, "index.html")
with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

html = html.replace('class="bg-[#08090E] text-slate-100 selection:bg-brand-500 selection:text-white', 'class="bg-black text-slate-100 selection:bg-white selection:text-black')
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)
print("Updated index.html")

# 2. Update Navbar.tsx
nav_path = os.path.join(base_dir, "src", "components", "Navbar.tsx")
with open(nav_path, "r", encoding="utf-8") as f:
    nav = f.read()

# Replace progress bar
nav = re.sub(
    r'className="absolute bottom-0 left-0 right-0 h-\[2px\] bg-gradient-to-r from-[^"]+"',
    'className="absolute bottom-0 left-0 right-0 h-[2px] bg-gradient-to-r from-white via-neutral-300 to-white origin-left shadow-[0_0_8px_rgba(255,255,255,0.7)]"',
    nav
)

# Replace KV logo gradients
nav = nav.replace('bg-gradient-to-tr from-brand-600 via-cyber-indigo to-cyber-cyan', 'bg-gradient-to-tr from-white via-neutral-400 to-neutral-700')
nav = nav.replace('bg-gradient-to-r from-purple-400 to-cyan-400', 'bg-gradient-to-r from-white to-neutral-300')
nav = nav.replace('bg-gradient-to-r from-brand-500 to-cyber-cyan', 'bg-gradient-to-r from-white/30 to-white/10')

# Replace Moments highlight link
nav = nav.replace(
    "text-brand-300 bg-brand-500/10 border border-brand-500/20 hover:bg-brand-500/20 shadow-sm shadow-brand-500/10 flex items-center gap-1",
    "text-white bg-white/[0.08] border border-white/25 hover:bg-white/[0.14] shadow-sm shadow-white/10 flex items-center gap-1"
)
nav = nav.replace(
    'text-brand-300 bg-brand-500/10 border border-brand-500/20',
    'text-white bg-white/[0.08] border border-white/25'
)
nav = nav.replace(
    '<Sparkles className="w-3 h-3 text-brand-400 animate-spin"',
    '<Sparkles className="w-3 h-3 text-white animate-spin"'
)

# Mobile CTA button
nav = nav.replace(
    'bg-gradient-to-r from-brand-600 to-cyber-cyan',
    'bg-white text-black font-semibold'
)

with open(nav_path, "w", encoding="utf-8") as f:
    f.write(nav)
print("Updated Navbar.tsx")

# 3. Update Footer.tsx
footer_path = os.path.join(base_dir, "src", "components", "Footer.tsx")
with open(footer_path, "r", encoding="utf-8") as f:
    foot = f.read()

foot = foot.replace('bg-gradient-to-tr from-brand-600 to-cyan-400', 'bg-gradient-to-tr from-white via-neutral-400 to-neutral-700')
foot = foot.replace('text-brand-300', 'text-white')
foot = foot.replace('text-cyan-400', 'text-neutral-300')

with open(footer_path, "w", encoding="utf-8") as f:
    f.write(foot)
print("Updated Footer.tsx")

# 4. Update PinterestVideoBackground.tsx
pvid_path = os.path.join(base_dir, "src", "components", "PinterestVideoBackground.tsx")
with open(pvid_path, "r", encoding="utf-8") as f:
    pvid = f.read()

# Make all videoFilter grayscale so particles become monochrome
pvid = re.sub(
    r"videoFilter:\s*'[^']+'",
    "videoFilter: 'grayscale(1) brightness(0.7) contrast(1.2)'",
    pvid
)
# Make all vignette and overlays pitch black
pvid = re.sub(
    r"bgColor:\s*'#[0-9a-fA-F]+'",
    "bgColor: '#000000'",
    pvid
)
with open(pvid_path, "w", encoding="utf-8") as f:
    f.write(pvid)
print("Updated PinterestVideoBackground.tsx")

# 5. Update HackathonTimeline.tsx
hack_path = os.path.join(base_dir, "src", "components", "HackathonTimeline.tsx")
with open(hack_path, "r", encoding="utf-8") as f:
    hack = f.read()

hack = re.sub(
    r'bg-gradient-to-b from-brand-500 via-cyan-400 to-emerald-400[^"]*',
    'bg-gradient-to-b from-white via-neutral-400 to-neutral-600 shadow-[0_0_8px_rgba(255,255,255,0.4)] pointer-events-none',
    hack
)
hack = hack.replace('border-cyan-400 beam-glow', 'border-white')
hack = hack.replace('bg-cyan-400/80', 'bg-white/80')
hack = hack.replace('group-hover:border-cyan-400', 'group-hover:border-white')
hack = hack.replace('group-hover:bg-cyan-400', 'group-hover:bg-white')
hack = hack.replace('border-brand-500', 'border-white/60')
hack = hack.replace('bg-brand-400', 'bg-white/60')
hack = hack.replace('text-cyan-400', 'text-neutral-300')

with open(hack_path, "w", encoding="utf-8") as f:
    f.write(hack)
print("Updated HackathonTimeline.tsx")
