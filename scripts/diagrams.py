"""Generates the SVG diagrams used in the README from the data files. Called by build.py."""
import os
from xml.sax.saxutils import escape as E

NAVY, INK, MUTED, LINE, BG = "#002060", "#1F2937", "#5B6472", "#D0D5DD", "#FFFFFF"
DARK = {"Soft & Collaboration": "#548235", "Legal": "#2E75B6", "Technical": "#7030A0"}
LIGHT = {"Soft & Collaboration": "#E2F0D9", "Legal": "#DDEBF7", "Technical": "#E4DFEC"}
FONT = "font-family=\"'Segoe UI', Helvetica, Arial, sans-serif\""

def svg(w, h, body, bg=BG):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" {FONT}>'
            f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="14" fill="{bg}" stroke="{LINE}"/>' + body + "</svg>")

def text(x, y, s, size=14, fill=INK, weight="400", anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{E(str(s))}</text>'

def wrap(s, n):
    out, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return out + [cur] if cur else out

def banner(stats):
    w, h = 1200, 300
    b = f'<rect x="0" y="0" width="{w}" height="{h}" rx="14" fill="{NAVY}"/>'
    for i, c in enumerate(DARK.values()):
        b += f'<rect x="{60+i*46}" y="52" width="36" height="6" rx="3" fill="{c}"/>'
    b += text(60, 118, "Legal Engineering Skills Map", 50, "#FFFFFF", "700")
    b += text(60, 160, "A community-driven map of the skills, certifications and tools behind the legal engineer role", 20, "#C9D3EA")
    x = 60
    for n, label in stats:
        cw = 44 + 11 * len(label) + 20 * len(str(n))
        b += f'<rect x="{x}" y="200" width="{cw}" height="52" rx="26" fill="#FFFFFF" fill-opacity="0.12" stroke="#FFFFFF" stroke-opacity="0.35"/>'
        b += text(x + 22, 234, n, 24, "#FFFFFF", "700")
        b += text(x + 30 + 14 * len(str(n)), 233, label, 17, "#E6ECF8")
        x += cw + 16
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" {FONT}>{b}</svg>'

def intersection(counts):
    w, h = 1200, 560
    cx, cy, r = 600, 290, 165
    pos = {"Legal": (cx, cy - 95), "Soft & Collaboration": (cx - 110, cy + 80), "Technical": (cx + 110, cy + 80)}
    b = text(60, 54, "Where the legal engineer sits", 26, NAVY, "700")
    for p, (x, y) in pos.items():
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{DARK[p]}" fill-opacity="0.16" stroke="{DARK[p]}" stroke-width="2"/>'
    b += f'<circle cx="{cx}" cy="{cy+18}" r="62" fill="{NAVY}"/>'
    b += text(cx, cy + 12, "Legal", 19, "#FFFFFF", "700", "middle") + text(cx, cy + 36, "Engineer", 19, "#FFFFFF", "700", "middle")
    b += text(cx, cy - 190, "Legal", 22, DARK["Legal"], "700", "middle") + text(cx, cy - 166, f"{counts['Legal']} skills", 15, MUTED, "400", "middle")
    b += text(cx - 150, cy + 118, "Soft &", 20, DARK["Soft & Collaboration"], "700", "middle") + text(cx - 150, cy + 142, "Collaboration", 20, DARK["Soft & Collaboration"], "700", "middle") + text(cx - 150, cy + 164, f"{counts['Soft & Collaboration']} skills", 15, MUTED, "400", "middle")
    b += text(cx + 150, cy + 130, "Technical", 20, DARK["Technical"], "700", "middle") + text(cx + 150, cy + 154, f"{counts['Technical']} skills", 15, MUTED, "400", "middle")
    notes = [(60, 150, "start", "Legal", ["Knows how lawyers think,", "how contracts and regulation work,", "and where the risk is."]),
             (60, 400, "start", "Soft & Collaboration", ["Translates between lawyers,", "engineers and the business,", "and gets new tools adopted."]),
             (1140, 400, "end", "Technical", ["Designs workflows, evaluates AI,", "configures and connects systems,", "and ships working solutions."])]
    for x, y, a, p, lines in notes:
        for i, l in enumerate(lines):
            b += text(x, y + i * 22, l, 15, INK if i == 0 else MUTED, "600" if i == 0 else "400", a)
    return svg(w, h, b)

def skills_map(SKILLS, SUBS):
    colw, gap, x0, top, rowh = 344, 24, 60, 96, 46
    rows = max(len(v) for v in SUBS.values())
    w, h = 1200, top + 62 + rows * rowh + 40
    b = text(60, 54, "The map at a glance", 26, NAVY, "700")
    for k, p in enumerate(SUBS):
        x = x0 + k * (colw + gap)
        b += f'<rect x="{x}" y="{top}" width="{colw}" height="50" rx="8" fill="{DARK[p]}"/>'
        b += text(x + 18, top + 32, p, 19, "#FFFFFF", "700") + text(x + colw - 18, top + 32, len(SKILLS[p]), 19, "#FFFFFF", "700", "end")
        for j, sb in enumerate(SUBS[p]):
            y = top + 62 + j * rowh
            n = sum(1 for d in SKILLS[p] if d["sub_category"] == sb)
            b += f'<rect x="{x}" y="{y}" width="{colw}" height="{rowh-8}" rx="6" fill="{LIGHT[p]}"/>'
            b += text(x + 18, y + 25, sb, 15, INK, "500")
            b += f'<circle cx="{x+colw-28}" cy="{y+19}" r="13" fill="#FFFFFF"/>' + text(x + colw - 28, y + 24, n, 14, DARK[p], "700", "middle")
    return svg(w, h, b)

def levels(SKILLS):
    lv = ["Core", "Advanced", "Specialist"]; op = {"Core": 1, "Advanced": 0.6, "Specialist": 0.3}
    w, h, x0, bw = 1200, 330, 300, 720
    mx = max(len(v) for v in SKILLS.values())
    b = text(60, 54, "Skills by level", 26, NAVY, "700")
    b += text(60, 82, "Core: expected in most roles.  Advanced: senior or lead roles.  Specialist: deep expertise for specific niches.", 15, MUTED)
    for k, p in enumerate(SKILLS):
        y = 118 + k * 62
        b += text(x0 - 20, y + 27, p, 16, INK, "600", "end")
        x = x0
        for l in lv:
            n = sum(1 for d in SKILLS[p] if d["level"] == l)
            if not n: continue
            seg = bw * n / mx
            b += f'<rect x="{x:.1f}" y="{y}" width="{seg-3:.1f}" height="40" rx="5" fill="{DARK[p]}" fill-opacity="{op[l]}"/>'
            if seg > 95:
                b += text(x + seg / 2 - 1.5, y + 26, f"{l} {n}", 14, "#FFFFFF" if l != "Specialist" else INK, "600", "middle")
            else:
                b += text(x + seg + 8, y + 26, f"{l} {n}", 14, MUTED, "600")
            x += seg
    return svg(w, h, b)

def flow():
    w, h = 1200, 300
    steps = [("1", "Suggest", ["Open an issue form", "or edit a CSV and", "open a pull request"]),
             ("2", "Automatic check", ["A GitHub Action", "validates the data", "and flags errors"]),
             ("3", "Review", ["A maintainer reviews,", "discusses and merges"]),
             ("4", "Rebuild", ["SKILLS.md, the workbook", "and these diagrams", "update themselves"])]
    bw, gap, x0, y = 240, 40, 60, 92
    b = text(60, 54, "How a contribution travels", 26, NAVY, "700")
    for i, (n, t, lines) in enumerate(steps):
        x = x0 + i * (bw + gap)
        b += f'<rect x="{x}" y="{y}" width="{bw}" height="160" rx="10" fill="#F5F7FB" stroke="{LINE}"/>'
        b += f'<circle cx="{x+32}" cy="{y+34}" r="16" fill="{NAVY}"/>' + text(x + 32, y + 40, n, 16, "#FFFFFF", "700", "middle")
        b += text(x + 58, y + 40, t, 18, NAVY, "700")
        for j, l in enumerate(lines):
            b += text(x + 20, y + 82 + j * 22, l, 15, MUTED)
        if i < len(steps) - 1:
            ax = x + bw + 6
            b += f'<path d="M{ax} {y+80} H{ax+22}" stroke="{NAVY}" stroke-width="2.5" fill="none"/><path d="M{ax+18} {y+73} L{ax+28} {y+80} L{ax+18} {y+87} Z" fill="{NAVY}"/>'
    return svg(w, h, b)

def roles(rows):
    cw, ch, gap, x0, top = 344, 150, 24, 60, 88
    n = len(rows); r = (n + 2) // 3
    w, h = 1200, top + r * (ch + gap) + 20
    b = text(60, 54, "Role archetypes", 26, NAVY, "700")
    for i, d in enumerate(rows):
        x, y = x0 + (i % 3) * (cw + gap), top + (i // 3) * (ch + gap)
        b += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="#F5F7FB" stroke="{LINE}"/><rect x="{x}" y="{y}" width="6" height="{ch}" rx="3" fill="{NAVY}"/>'
        yy = y + 32
        for l in wrap(d["role"], 34)[:2]:
            b += text(x + 22, yy, l, 17, NAVY, "700"); yy += 22
        b += text(x + 22, yy + 2, d["where_you_find_it"][:44], 13, MUTED, "600"); yy += 26
        for l in wrap(d["core_focus"], 44)[:4]:
            b += text(x + 22, yy, l, 14, INK); yy += 19
    return svg(w, h, b)

def build(root, SKILLS, SUBS, n_certs, n_tools, role_rows):
    out = os.path.join(root, "assets"); os.makedirs(out, exist_ok=True)
    counts = {p: len(v) for p, v in SKILLS.items()}
    files = {
        "banner.svg": banner([(sum(counts.values()), "skills"), (n_certs, "certifications"), (n_tools, "tool categories"), (len(role_rows), "role archetypes")]),
        "intersection.svg": intersection(counts),
        "skills-map.svg": skills_map(SKILLS, SUBS),
        "levels.svg": levels(SKILLS),
        "contribution-flow.svg": flow(),
        "roles.svg": roles(role_rows),
    }
    for name, content in files.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f: f.write(content)
