"""Builds the README panels (assets/banner.svg, h-*.svg, s-*.svg).

Edit the data lists below and rerun. The daily workflow also reruns it so release
versions stay current. Env: GITHUB_TOKEN (optional, only for release lookups).
Seal glyphs are drawn here (GLYPHS); tech logos in scripts/icons.json are from Simple Icons (CC0).
"""
import json
import os
import urllib.request
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")
with open(os.path.join(HERE, "icons.json"), encoding="utf-8") as fh:
    ICONS = json.load(fh)

RED, INK, LINE, TEXT, MUTED, DIM = "#E8112D", "#0b0b0d", "#232329", "#f4f4f5", "#a1a1aa", "#71717a"

PRODUCTS = [  # key, icon, category, name, description lines, tags, repo for latest release (or label)
    ("3bcad", "box", "CAD · Rust", "3BCAD",
     ["Open-source parametric 3D CAD in Rust, with assemblies", "and a built-in 3D-print studio."],
     "Rust  ·  Open source  ·  Product Hunt", "Three-Bugs-Studio/3bcad"),
    ("3binfra", "notebook", "Notebook", "3B Infrastructure",
     ["A hand-drawn notebook on system architecture,", "databases and software engineering courses."],
     "System design  ·  Databases", "Read"),
    ("pudo", "workflow", "AI workflow", "PUDO",
     ["Plan, Understand, Develop, Optimize. A four-step", "workflow for building software with AI agents."],
     "TypeScript  ·  AI agents", "DongDuong2001/pudo-code-system"),
    ("3beditor", "video", "Claude Code plugin", "3beditor",
     ["Edits raw clips into TikTok, Reels and", "Shorts videos."],
     "Python  ·  Video", "Three-Bugs-Studio/3beditor"),
    ("workspace", "grid", "Studio tools", "Workspace",
     ["An open-source workspace for software studios", "and their clients."],
     "TypeScript  ·  Open source", "Source"),
]
WORK = [  # key, icon, name, role, description lines, meta
    ("phitruong", "shirt", "random.phitruong", "Full-stack",
     ["Shop and order site for a Vietnamese sukajan", "jacket studio: catalogue, cart, order requests."], "Live"),
    ("h1t", "nutrition", "H1T MICRO", "Backend Developer",
     ["Nutrition and micronutrient platform.", "Next.js + Go, Supabase, PayOS."], "3,000+ users"),
    ("luvcraft", "spark", "Luvcraft", "Technical Team Lead",
     ["RMIT capstone with industry partner Project Pluto.", "AI fandom intelligence and brand-IP matching."], "RMIT capstone"),
]
LOG = [("2026-11-27", "H1T MICRO passes 2,800 users"),
       ("2026-11-17", "3BCAD v1.2.0 released"),
       ("2026-09-22", "Luvcraft final report submitted (Technical Team Lead, Team Nightswatch)")]
STACK = [("Daily", ["TypeScript", "Rust", "Go", "PostgreSQL", "Supabase", "Next.js", "Docker", "Linux"]),
         ("Also", ["Java", "Python", "Spring Boot", "FastAPI", "Flutter", "GitHub Actions"])]
RULES = ["Build the simple version before the scalable one.",
         "Design the API and the schema around how people actually use the thing.",
         "AI writes code with me, not instead of knowing how."]
HEADINGS = [("h-01-products", "package", "Products", "製品"), ("h-02-work", "work", "Work", "実績"),
            ("h-03-log", "log", "Log", "記録"), ("h-04-stack", "layers", "Stack", "技術"),
            ("h-05-protocol", "rules", "How I work", "信条")]
LINKS = [("site", "globe", "3bstudio.me", True), ("linkedin", "linkedin", "LinkedIn", False),
         ("email", "mail", "Email", False), ("portfolio", "person", "Portfolio", False)]

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def t(x, y, size, text, fill=TEXT, weight=400, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}"{extra}>'
            f'{escape(text)}</text>')


GLYPHS = {  # name: (stroked lines, filled shapes) on a 24x24 grid, straight edges only
    "box": ("M12 2L21 7V17L12 22L3 17V7Z M3 7L12 12L21 7 M12 12V22", ""),
    "notebook": ("M5 3H16L20 7V21H5Z M9 3V21 M12 11H17 M12 15H17", ""),
    "workflow": ("M9 6H18V15 M15 18H6V9", "M2 2H10V10H2Z M14 14H22V22H14Z"),
    "video": ("M3 9H21V20H3Z M3 9V4H21V9 M9 4L7 9 M15 4L13 9", "M10 12L16 14.5L10 17Z"),
    "grid": ("M3 6L6 3H10V10H3Z M14 3H21V10H14Z M3 14H10V21H3Z", "M13 13H22V18L18 22H13Z"),
    "shirt": ("M8 3H3L2 10L6 11V21H18V11L22 10L21 3H16L12 8Z", ""),
    "nutrition": ("M3 12H21L17 21H7Z M12 12V7", "M12 8L15 3H20V5L17 8Z M11 8L8 5H5V6L7 9H11Z"),
    "spark": ("", "M11 3L13.5 10.5L21 13L13.5 15.5L11 23L8.5 15.5L1 13L8.5 10.5Z M19 1L22 4L19 7L16 4Z"),
    "package": ("M3 7L12 2L21 7V17L12 22L3 17Z M3 7L12 12L21 7 M12 12V22 M7.5 4.5L16.5 9.5", ""),
    "work": ("M3 8H21V20H3Z M8 8V4H16V8 M3 13H9 M15 13H21", "M9 11H15V16H9Z"),
    "log": ("M8 3H16L21 8V16L16 21H8L3 16V8Z M12 7V12L16 15", ""),
    "layers": ("M12 2L22 7.5L12 13L2 7.5Z M2 12.5L12 18L22 12.5 M2 17L12 22.5L22 17", ""),
    "rules": ("M10 5H22 M10 12H22 M10 19H22", "M4 2L7 5L4 8L1 5Z M4 9L7 12L4 15L1 12Z M4 16L7 19L4 22L1 19Z"),
    "globe": ("M12 2L21 7V17L12 22L3 17V7Z M3 12H21 M12 2L8 7V17L12 22L16 17V7Z", ""),
    "linkedin": ("", "M3 3H8V8H3Z M3 10H8V21H3Z M10 10H15V12L17 10H20L22 12V21H17V14H15V21H10Z"),
    "mail": ("M2 5H22V19H2Z M2 6L12 14L22 6", ""),
    "person": ("M9 3H15L17 5V10L14 13H10L7 10V5Z", "M3 22V18L7 15H17L21 18V22Z"),
    "pin": ("M12 22L5 13V6L9 2H15L19 6V13Z", "M12 6L15 9L12 12L9 9Z"),
    "school": ("M1 9L12 4L23 9L12 14Z M6 12V17L9 20H15L18 17V12 M22 10V17", ""),
    "server": ("M3 3H21V10H3Z M3 14H21V21H3Z", "M6 5H9V8H6Z M6 16H9V19H6Z M12 6H18V8H12Z M12 17H18V19H12Z"),
}


def icon(name, x, y, size, color):
    """Our own glyphs; brand logos (icons.json) are one filled path."""
    lines, solid = ("", ICONS[name]) if name in ICONS else GLYPHS[name]
    out = f'<path fill="{color}" d="{solid}"/>' if solid else ""
    if lines:
        out += (f'<path fill="none" stroke="{color}" stroke-width="2" stroke-linecap="square" '
                f'stroke-linejoin="miter" d="{lines}"/>')
    return f'<g transform="translate({x} {y}) scale({size / 24:.3f})">{out}</g>'


def cut(x, y, w, h, c):
    """Outline with the top-left and bottom-right corners sliced off."""
    return f"M{x + c} {y}H{x + w}V{y + h - c}L{x + w - c} {y + h}H{x}V{y + c}Z"


def tile(x, y, name, size=48):
    """A company seal: solid red plate, black glyph, offset bracket."""
    c = size * .24
    return (f'<path d="{cut(x, y, size, size, c)}" fill="{RED}"/>'
            f'<path d="M{x - 4} {y + c}V{y - 4}H{x + c} M{x + size + 4} {y + size - c}V{y + size + 4}H{x + size - c}" '
            f'fill="none" stroke="{RED}" stroke-width="1.5"/>' + icon(name, x + size * .2, y + size * .2, size * .6, "#08080a"))


def card(w, h):
    return (f'<path d="{cut(1, 1, w - 2, h - 2, 22)}" fill="{INK}" stroke="{LINE}" stroke-width="1.5"/>'
            f'<path d="M1 76V23L23 1H150" fill="none" stroke="{RED}" stroke-width="2.5"/>'
            f'<path d="M{w - 70} 1H{w - 1}V18" fill="none" stroke="{RED}" stroke-width="2.5"/>')


def vertical(x, y, size, text, fill, step=1.15):
    """Stacked characters; SVG writing-mode support is uneven."""
    return "".join(t(x, round(y + i * size * step), size, ch, fill, 700, ' text-anchor="middle"') for i, ch in enumerate(text))


def write(name, w, h, label, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'role="img" aria-label="{escape(label)}" font-family="{SANS}">{body}</svg>\n')
    with open(os.path.join(OUT, f"{name}.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


def latest(repo_or_label):
    if "/" not in repo_or_label:
        return repo_or_label
    req = urllib.request.Request(f"https://api.github.com/repos/{repo_or_label}/releases/latest",
                                 headers={"User-Agent": "profile-sections", "Accept": "application/vnd.github+json"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)["tag_name"]
    except Exception:
        return "Repo"  # no release yet or API down; still a sensible label


def banner():
    w, h = 1200, 320

    def hexagon(cx, cy, r):
        dx = round(r * .866)
        return f"M{cx} {cy - r}L{cx + dx} {cy - r // 2}V{cy + r // 2}L{cx} {cy + r}L{cx - dx} {cy + r // 2}V{cy - r // 2}Z"

    b = [card(w, h)]
    b += [f'<path d="{hexagon(880, 160, r)}" fill="none" stroke="{RED}" stroke-opacity="{o}" stroke-width="{sw}"/>'
          for r, o, sw in ((150, .10, 18), (118, .22, 1.5), (182, .12, 1.5))]
    b += [f'<path d="M48 36H372L356 68H48Z" fill="{RED}"/>',
          t(62, 58, 15, "三虫工房  //  THREE BUGS STUDIO", "#08080a", 800, ' letter-spacing="1"'),
          t(46, 140, 66, "DUONG PHU DONG", TEXT, 900, ' letter-spacing="2"'),
          t(50, 176, 18, "ズオン・フー・ドン", RED, 700, ' letter-spacing="6"'),
          f'<path d="M48 198H588" stroke="{LINE}"/><path d="M48 198H120" stroke="{RED}" stroke-width="5"/>',
          t(48, 234, 19, "BACKEND DEVELOPER  //  FOUNDER", TEXT, 800, ' letter-spacing="3"'),
          t(48, 266, 17, "I build software that is fast, lean and safe for the people who rely on it.", MUTED)]
    facts = [("pin", "HO CHI MINH CITY"), ("school", "RMIT VIETNAM"),
             ("server", "BACKEND & INFRA"), ("globe", "3BSTUDIO.ME")]
    for i, (name, text) in enumerate(facts):
        y = 66 + i * 56
        b += [tile(792, y, name, 34), t(842, y + 23, 15, text, TEXT, 700, ' letter-spacing="2"')]
    b += [f'<path d="M1088 40H1160V258L1138 280H1088Z" fill="{RED}"/>',
          vertical(1124, 76, 25, "スリーバグズ", "#08080a", 1.3)]
    write("banner", w, h, "Duong Phu Dong, backend developer and founder of Three Bugs Studio", "".join(b))


def heading(key, name, title, kanji):
    w, h = 1200, 64
    end = 90 + len(title) * 22
    b = [tile(6, 14, name, 38), t(62, 42, 24, title.upper(), "#8b8b94", 900, ' letter-spacing="5"'),
         t(end, 41, 18, kanji, RED, 700, ' letter-spacing="3"'),
         f'<path d="M{end + 56} 34H{w - 90}" stroke="{RED}" stroke-opacity=".45" stroke-width="1.5"/>',
         f'<path d="M{w - 80} 28H{w - 4}L{w - 16} 40H{w - 92}Z" fill="{RED}"/>']
    write(key, w, h, title, "".join(b))


def product(p, wide, num):
    key, name, cat, title, lines, tags, rel = p
    w, h = (1200, 240) if wide else (600, 240)
    b = [card(w, h), tile(32, 30, name), t(100, 48, 13, f"P-0{num}  //  {cat.upper()}", RED, 700, ' letter-spacing="2"'),
         t(100, 76, 25, title.upper(), TEXT, 900, ' letter-spacing="1"')]
    b += [t(32, 120 + i * 27, 18, ln, MUTED) for i, ln in enumerate(lines)]
    b += [f'<path d="M32 182H{w - 32}" stroke="{LINE}"/>', t(32, 214, 13, tags.upper(), DIM, 600, ' letter-spacing="1"'),
          t(w - 36, 214, 14, f"{latest(rel)}  ▸", RED, 800, ' text-anchor="end"')]
    if wide:
        b.append(f'<g opacity=".18">{icon(name, 940, 28, 150, RED)}</g>')
        b.append(vertical(1150, 56, 18, "製品番号", "#5b5b63", 1.3))
    write(f"s-p-{key}", w, h, f"{title}: {' '.join(lines)}", "".join(b))


def work(wk):
    key, name, title, role, lines, meta = wk
    w, h = 1200, 140
    b = [card(w, h), tile(34, 42, name, 56), t(116, 68, 28, title.upper(), TEXT, 900, ' letter-spacing="1"'),
         t(116, 100, 13, role.upper(), RED, 700, ' letter-spacing="2"'),
         f'<path d="M580 28L560 112" stroke="{RED}" stroke-opacity=".5" stroke-width="1.5"/>']
    b += [t(608, 62 + i * 27, 18, ln, MUTED) for i, ln in enumerate(lines)]
    b.append(t(w - 36, 120, 12, meta.upper(), DIM, 700, ' text-anchor="end" letter-spacing="2"'))
    write(f"s-w-{key}", w, h, f"{title}, {role}: {' '.join(lines)}", "".join(b))


def log():
    w, h = 1200, 40 + len(LOG) * 48
    b = [card(w, h), f'<path d="M188 44V{h - 44}" stroke="{LINE}" stroke-width="2"/>']
    for i, (d, text) in enumerate(LOG):
        y = 44 + i * 48
        b += [t(40, y + 6, 15, d, RED if i == 0 else DIM, 700),
              f'<path d="M188 {y - 8}L196 {y}L188 {y + 8}L180 {y}Z" fill="{RED if i == 0 else INK}" stroke="{RED}" stroke-width="2"/>',
              t(220, y + 7, 19, text, TEXT if i == 0 else MUTED)]
    write("s-log", w, h, "Log: " + "; ".join(f"{d} {x}" for d, x in LOG), "".join(b))


def stack():
    w, h = 1200, 32 + len(STACK) * 68
    b = [card(w, h)]
    for i, (label, items) in enumerate(STACK):
        y = 28 + i * 68
        b.append(t(32, y + 29, 13, label.upper(), RED if i == 0 else DIM, 700, ' letter-spacing="1.5"'))
        x = 112
        for it in items:
            cw = int(len(it) * 7.6) + 48
            b += [f'<path d="{cut(x, y, cw, 46, 10)}" fill="#131316" stroke="{LINE}"/>',
                  icon(it, x + 12, y + 14, 18, RED), t(x + 37, y + 28, 14, it, TEXT, 600)]
            x += cw + 8
        assert x <= w, f"{label} row is {x}px wide; drop or move an item"
    write("s-stack", w, h, "Stack. " + ". ".join(f"{l}: {', '.join(it)}" for l, it in STACK), "".join(b))


def rules():
    w, h = 1200, 24 + len(RULES) * 56
    b = [card(w, h)]
    for i, text in enumerate(RULES):
        y = 40 + i * 56
        b += [t(36, y + 8, 22, "壱弐参肆伍"[i], RED, 800), t(88, y + 7, 20, text, TEXT)]
        if i < len(RULES) - 1:
            b.append(f'<path d="M36 {y + 28}H{w - 36}" stroke="{LINE}"/>')
    write("s-rules", w, h, "How I work. " + " ".join(RULES), "".join(b))


def button(key, name, label, primary):
    w, h = int(len(label) * 11.6) + 70, 44
    fill = RED if primary else INK
    ink = "#08080a" if primary else "#ffffff"
    body = (f'<path d="{cut(1, 1, w - 2, h - 2, 12)}" fill="{fill}" stroke="{RED}" stroke-width="1.5"/>'
            + icon(name, 18, 13, 18, ink if primary else RED)
            + t(46, 28, 14, label.upper(), ink, 800, ' letter-spacing="1.5"'))
    write(f"s-btn-{key}", w, h, label, body)


if __name__ == "__main__":
    banner()
    for h in HEADINGS:
        heading(*h)
    for i, p in enumerate(PRODUCTS):
        product(p, wide=(i == 0), num=i + 1)
    for wk in WORK:
        work(wk)
    log(), stack(), rules()
    for link in LINKS:
        button(*link)
    print("sections written")
