"""Profil README'si için terminal görünümlü kart (koyu + açık tema), içinde gerçek profil fotoğrafı.

Kullanım: python3 tools/profile_card.py AVATAR.png docs/media
Çıktı: profile-card-dark.svg, profile-card-light.svg
"""
import base64
import io
import sys
from html import escape

from PIL import Image, ImageDraw

AVATAR, OUTDIR = sys.argv[1], sys.argv[2]

# Fotoğrafı daire içine al (avatarın kendi açık mavi çerçevesinin içinden kes)
img = Image.open(AVATAR).convert("RGB")
w, h = img.size
pad = int(w * 0.035)
img = img.crop((pad, pad, w - pad, h - pad)).resize((440, 440), Image.LANCZOS)
buf = io.BytesIO()
img.save(buf, "JPEG", quality=86)
photo = base64.b64encode(buf.getvalue()).decode()

THEMES = {
    "dark": dict(bg="#0d1117", border="#30363d", title="#8b949e", user="#7ee787",
                 key="#ff7b72", dot="#484f58", val="#e6edf3", ring="#58a6ff", accent="#79c0ff"),
    "light": dict(bg="#f6f8fa", border="#d0d7de", title="#57606a", user="#1a7f37",
                  key="#cf222e", dot="#afb8c1", val="#1f2328", ring="#0969da", accent="#0550ae"),
}

ROWS = [
    "user",
    "rule",
    "Role|Computer science student",
    "Location|Türkiye",
    "Builds|small tools that do one real job",
    "Method|measure if it works, then ship",
    None,
    "Code|Python · Swift · JavaScript",
    "Models|Qwen 3, Llama 3.2 (fine-tuned)",
    "Shipped|4 projects · 3 open online",
    "Web|biontra.github.io",
]

W, H, FS, LH = 740, 340, 16, 22
AX, AY, AR = 34, 86, 104          # avatar: sol üst köşe ve yarıçap
XI, Y0 = 274, 78                  # yazı sütunu


def card(t):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
         f'width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         f'font-family="SFMono-Regular,Consolas,Liberation Mono,Menlo,monospace" font-size="{FS}">',
         f'<defs><clipPath id="c"><circle cx="{AX + AR}" cy="{AY + AR}" r="{AR}"/></clipPath></defs>',
         f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>',
         '<circle cx="24" cy="22" r="6" fill="#ff5f56"/><circle cx="44" cy="22" r="6" fill="#ffbd2e"/>'
         '<circle cx="64" cy="22" r="6" fill="#27c93f"/>',
         f'<text x="{W // 2}" y="27" fill="{t["title"]}" font-size="13" text-anchor="middle">kaan@biontra: ~</text>',
         f'<line x1="0" y1="42" x2="{W}" y2="42" stroke="{t["border"]}"/>',
         f'<image x="{AX}" y="{AY}" width="{2 * AR}" height="{2 * AR}" clip-path="url(#c)" '
         f'xlink:href="data:image/jpeg;base64,{photo}" href="data:image/jpeg;base64,{photo}"/>',
         f'<circle cx="{AX + AR}" cy="{AY + AR}" r="{AR}" fill="none" stroke="{t["ring"]}" stroke-width="2.5"/>']
    for i, row in enumerate(ROWS):
        y = Y0 + i * LH
        if row is None:
            continue
        if row == "user":
            spans = [("kaan", t["user"]), ("@", t["val"]), ("biontra", t["user"])]
        elif row == "rule":
            spans = [("─" * 42, t["dot"])]
        else:
            k, v = row.split("|")
            spans = [(k + " ", t["key"]), ("." * (10 - len(k)) + " ", t["dot"]),
                     (v, t["accent"] if k == "Web" else t["val"])]
        s = "".join(f'<tspan fill="{c}">{escape(x)}</tspan>' for x, c in spans)
        o.append(f'<text x="{XI}" y="{y}" xml:space="preserve">{s}</text>')
    # yanıp sönen imleç (GitHub SVG içi CSS animasyonunu oynatır)
    cy = Y0 + len(ROWS) * LH + 4
    o.append(f'<text x="{XI}" y="{cy}" fill="{t["user"]}">$ <tspan fill="{t["val"]}">▌<animate attributeName="opacity" '
             f'values="1;1;0;0" dur="1.1s" repeatCount="indefinite"/></tspan></text>')
    o.append("</svg>")
    return "\n".join(o)


for name, t in THEMES.items():
    with open(f"{OUTDIR}/profile-card-{name}.svg", "w") as f:
        f.write(card(t))
print("ok")
