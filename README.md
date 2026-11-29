<p align="center">
  <img src="assets/banner.svg" alt="Legal Engineering Skills Map: a community-driven map of the skills, certifications and tools behind the legal engineer role" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-CC%20BY%204.0-002060" alt="Licence: CC BY 4.0"></a>
  <a href="https://github.com/Mertcanboyar/legal-engineering/issues/new/choose"><img src="https://img.shields.io/badge/contributions-welcome-548235" alt="Contributions welcome"></a>
  <a href="https://github.com/Mertcanboyar/legal-engineering/actions/workflows/build.yml"><img src="https://github.com/Mertcanboyar/legal-engineering/actions/workflows/build.yml/badge.svg" alt="Build status"></a>
</p>

<p align="center">
  <a href="SKILLS.md"><b>Browse the full map</b></a> ·
  <a href="dist/Legal_Engineering_Skills_Map.xlsx"><b>Download the workbook</b></a> ·
  <a href="https://github.com/Mertcanboyar/legal-engineering/issues/new/choose"><b>Suggest a skill</b></a>
</p>

---

## Why this exists

"Legal engineer" is one of the fastest-growing job titles in law, and one of the least defined. Job descriptions ask for a lawyer who can prompt, a product manager who understands privilege, an operations lead who can configure a CLM, and a trainer who can win over sceptical partners. Often in the same posting.

This project turns that noise into a map. It started as a spreadsheet of requirements collected from real legal engineering job descriptions, then got cleaned up, de-duplicated and extended with the skills that postings tend to miss. It is now open so the people actually doing the work can correct it, argue with it and grow it.

Use it to:

- **Plan your own development** if you are a lawyer or legal ops professional moving toward the role
- **Write a better job description** if you are hiring a legal engineer
- **Design training** if you run an innovation team, a law school programme or a community
- **Benchmark yourself** if you already do the job and want to see what you are missing

## Where the legal engineer sits

A legal engineer is not a lawyer who codes or an engineer who reads contracts. The role lives where three skill sets overlap, and most of the value comes from the overlap itself: knowing enough law to spot the risk, enough technology to build the fix, and enough about people to get it used.

<p align="center">
  <img src="assets/intersection.svg" alt="Venn diagram showing the legal engineer at the intersection of legal, technical, and soft and collaboration skills" width="100%">
</p>

## The map

Every skill belongs to one of three pillars and one sub-category. Each has a one-line description of what it looks like in practice, so the map describes behaviour, not buzzwords.

<p align="center">
  <img src="assets/skills-map.svg" alt="The three pillars of the skills map with their sub-categories and the number of skills in each" width="100%">
</p>

<details>
<summary>Text version of the map</summary>
<br>

<!-- STATS:START -->
**91 skills · 17 certifications and programmes · 12 tool categories · 6 role archetypes**

| Soft & Collaboration (26) | Legal (28) | Technical (37) |
|---|---|---|
| Communication & Translation · 5 | Legal Foundations · 6 | AI & LLM Skills · 8 |
| Stakeholder & Change Management · 6 | Contracts & Knowledge · 6 | Workflow & Automation · 8 |
| Product & Commercial Mindset · 5 | Legal Process & Operations · 6 | Systems & Integration · 7 |
| Ways of Working · 6 | Risk, Privacy & AI Governance · 10 | Data & Analytics · 4 |
| Leadership & Community · 4 |  | Product & Delivery · 6 |
|  |  | Security & Privacy Engineering · 4 |
<!-- STATS:END -->

</details>

**[Read all skills with descriptions in SKILLS.md](SKILLS.md)**

### A taste of what's inside

| Pillar | Example skill | What it looks like in practice |
|---|---|---|
| Soft & Collaboration | Managing expectations about AI | Is honest about what AI can and cannot do; counters both hype and fear with evidence. |
| Legal | Negotiation playbooks | Turns the team's positions into playbooks: what is required, what can be accepted, what is never agreed. |
| Legal | AI agent governance | Defines authority, accountability, human oversight and audit trails for autonomous AI agents. |
| Technical | AI evaluation and structured testing | Builds test sets, reviews model outputs against a gold standard and flags errors systematically. |
| Technical | Rules as code and decision logic | Encodes legal rules as decision trees, tables or code that machines can execute and lawyers can audit. |

## Levels

Not every skill is needed on day one. Each one is tagged with the level at which it typically becomes expected.

<p align="center">
  <img src="assets/levels.svg" alt="Stacked bars showing how many skills in each pillar are core, advanced or specialist" width="100%">
</p>

Levels are judgement calls and a good place to disagree. If you think a skill is tagged wrong, [open a correction](https://github.com/Mertcanboyar/legal-engineering/issues/new/choose).

## One title, several jobs

"Legal engineer" means different things at a legal AI vendor, a law firm and an in-house team. The map includes six archetypes with their signature skills and typical backgrounds, so you can see which version of the role you are aiming at.

<p align="center">
  <img src="assets/roles.svg" alt="Six role archetypes: vendor-side legal engineer, law firm legal engineer, in-house legal operations engineer, legal product manager, privacy and AI governance engineer, and legal knowledge and AI evaluation specialist" width="100%">
</p>

## Beyond skills

| | What you'll find | Where |
|---|---|---|
| **Certifications and programmes** | Credentials worth knowing, from vendor certifications to AI governance and privacy | [data/certifications.csv](data/certifications.csv) |
| **Tools and stack** | Tool categories a legal engineer works with, with neutral examples | [data/tools.csv](data/tools.csv) |
| **Role archetypes** | Where each role is found, its focus, signature skills and typical background | [data/roles.csv](data/roles.csv) |

All three are also rendered at the bottom of [SKILLS.md](SKILLS.md) and as tabs in the [workbook](dist/Legal_Engineering_Skills_Map.xlsx).

## Contribute

This map is only as good as the people who correct it. You do not need to know Git.

<p align="center">
  <img src="assets/contribution-flow.svg" alt="Contribution flow: suggest, automatic check, maintainer review, automatic rebuild" width="100%">
</p>

| I want to... | Do this |
|---|---|
| Suggest a missing skill | [Fill in the new skill form](https://github.com/Mertcanboyar/legal-engineering/issues/new?template=new-skill.yml) |
| Suggest a certification, tool or role | [Fill in the new entry form](https://github.com/Mertcanboyar/legal-engineering/issues/new?template=new-entry.yml) |
| Fix something wrong, outdated or misplaced | [Open a correction](https://github.com/Mertcanboyar/legal-engineering/issues/new?template=correction.yml) |
| Edit the data myself | Change a CSV in [data/](data) with the pencil icon and open a pull request |

Accepted contributors are credited by name in the `contributor` column of the data and the workbook. The full guide is in [CONTRIBUTING.md](CONTRIBUTING.md).

**Especially wanted right now**

- Verification of certifications marked "Community to verify"
- Skills from practitioners outside the US and UK, where the role looks different
- Litigation, disputes and regulatory-side legal engineering, which job postings under-represent
- Disagreements about levels

## How it works

The CSV files in `data/` are the single source of truth. On every merge, a GitHub Action validates them and regenerates everything else: `SKILLS.md`, the Excel workbook in `dist/`, the diagrams on this page and the counts in them. Please do not edit generated files by hand.

```
data/        skills.csv, certifications.csv, tools.csv, roles.csv   <- edit these
scripts/     validate.py, build.py, diagrams.py                     <- checks and generators
SKILLS.md    readable view of the whole map                         <- generated
assets/      diagrams used on this page                             <- generated
dist/        formatted workbook for Excel and Google Sheets         <- generated
```

## FAQ

<details>
<summary><b>Do I need to be a lawyer to be a legal engineer?</b></summary>
<br>
Not always. Many roles ask for legal practice experience, but legal operations professionals, knowledge specialists and technologists move into the role too. The Role Archetypes data lists typical backgrounds for each flavour of the job.
</details>

<details>
<summary><b>Do I need to code?</b></summary>
<br>
Rarely as a core requirement. Most of the technical pillar is about workflow design, AI evaluation, no-code tools and system configuration. Scripting is tagged Advanced.
</details>

<details>
<summary><b>Where did the original list come from?</b></summary>
<br>
From requirements in published legal engineering job descriptions, consolidated into consistent skills. The <code>source</code> column shows which skills came from that list, which were added in version 2, and which came from the community.
</details>

<details>
<summary><b>Can I use this in my firm, course or article?</b></summary>
<br>
Yes. The content is licensed under CC BY 4.0, so you can share and adapt it, including commercially, as long as you give credit and link back here.
</details>

<details>
<summary><b>Why are some tools and vendors named?</b></summary>
<br>
As neutral examples so the categories are concrete. Listing is not endorsement, and details change, so check with the provider.
</details>

## Licence and credit

Content is licensed under [CC BY 4.0](LICENSE). Suggested credit: *Legal Engineering Skills Map, github.com/Mertcanboyar/legal-engineering*.

Maintained by [@Mertcanboyar](https://github.com/Mertcanboyar). See the [changelog](CHANGELOG.md) for version history.
