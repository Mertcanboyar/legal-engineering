# Contributing

Thank you for helping map the legal engineer role. Every suggestion is welcome, whether you are a practising legal engineer, a lawyer moving toward the role, or someone hiring for it.

## The easy way: open an issue

Go to **Issues > New issue** and choose a form. Fill it in and submit. A maintainer will review it and add it to the data.

## The direct way: edit the data

1. Open the right file in `data/`:
   - `skills.csv` for skills
   - `certifications.csv` for credentials and programmes
   - `tools.csv` for tool categories and examples
   - `roles.csv` for role archetypes
2. Click the pencil icon, add or change a row, and propose the change. GitHub creates the fork and pull request for you.
3. An automatic check runs on your pull request. If it fails, the log says which line to fix.

### Rules for `skills.csv`

| Column | Rule |
|---|---|
| `id` | Next free number in the pillar: `S-` Soft & Collaboration, `L-` Legal, `T-` Technical (for example `T-38`) |
| `pillar` | `Soft & Collaboration`, `Legal` or `Technical` |
| `sub_category` | Reuse an existing one where possible |
| `skill` | Short name, a few words |
| `description` | One sentence on what it looks like in practice |
| `level` | `Core`, `Advanced` or `Specialist` |
| `source` | `Community` for new contributions |
| `contributor` | Your name or LinkedIn URL, if you want credit |

If a value contains a comma, wrap it in double quotes.

## What makes a good addition

- It is a skill a legal engineer actually uses, not a general virtue.
- It is not already covered. Search `SKILLS.md` first.
- The description says what the person does, concretely.

## Please don't

- Edit `SKILLS.md`, the README table or anything in `dist/`. They are generated.
- Add vendor marketing. Tools are listed as neutral examples.

## Running the checks locally (optional)

```
pip install openpyxl
python scripts/validate.py
python scripts/build.py
```
