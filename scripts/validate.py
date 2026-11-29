"""Checks the CSV files in data/ before they are merged. Run: python scripts/validate.py"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREFIX = {"Soft & Collaboration": "S", "Legal": "L", "Technical": "T"}
LEVELS = {"Core", "Advanced", "Specialist"}
SOURCES = {"Original list (v1)", "Added in v2", "Community"}
REQUIRED = {
    "skills.csv": ["id", "pillar", "sub_category", "skill", "description", "level", "source"],
    "certifications.csv": ["credential", "provider", "focus_area", "type", "why_it_matters", "source"],
    "tools.csv": ["category", "what_it_does", "example_tools"],
    "roles.csv": ["role", "where_you_find_it", "core_focus", "signature_skills"],
}
errors = []
def rows(name):
    with open(os.path.join(ROOT, "data", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
for name, req in REQUIRED.items():
    for n, d in enumerate(rows(name), 2):
        if None in d or None in d.values():
            errors.append(f"{name} line {n}: wrong number of columns (check commas and quotes)")
            continue
        for k in req:
            if not (d.get(k) or "").strip():
                errors.append(f"{name} line {n}: '{k}' is empty")
seen, names = set(), set()
for n, d in enumerate(rows("skills.csv"), 2):
    if None in d or None in d.values():
        continue
    p = d["pillar"]
    if p not in PREFIX:
        errors.append(f"skills.csv line {n}: pillar must be one of {sorted(PREFIX)}")
    elif not re.fullmatch(PREFIX[p] + r"-\d{2,3}", d["id"]):
        errors.append(f"skills.csv line {n}: id '{d['id']}' should look like {PREFIX[p]}-01")
    if d["id"] in seen:
        errors.append(f"skills.csv line {n}: duplicate id {d['id']}")
    seen.add(d["id"])
    if d["skill"].strip().lower() in names:
        errors.append(f"skills.csv line {n}: duplicate skill name '{d['skill']}'")
    names.add(d["skill"].strip().lower())
    if d["level"] not in LEVELS:
        errors.append(f"skills.csv line {n}: level must be one of {sorted(LEVELS)}")
    if d["source"] not in SOURCES:
        errors.append(f"skills.csv line {n}: source must be one of {sorted(SOURCES)}")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("All data files are valid.")
