---
name: ai-agent-skills-directory
description: Query, filter, export, and audit curated AI agent skill protocols, platform skill ecosystems, marketplaces, and creative skill catalogs via a pure-stdlib Python CLI.
---

# AI Agent Skills & Extensions Directory Skill

Use this skill when comparing open agent skill protocols (`SKILL.md`, MCP, A2A), platform skill systems, skill marketplaces, or companion creative design and motion skill indices using a zero-dependency Python CLI.

## Deterministic CLI Workflow

```bash
# Inspect summary statistics and category distribution
python3 main.py stats
python3 main.py categories

# List all entries or filter by open-source status and category
python3 main.py list
python3 main.py list --open-source
python3 main.py list --category skill_protocol
python3 main.py list --category platform_skills

# Search across name, organization, license, notes, and tags
python3 main.py search mcp
python3 main.py search org-brain

# Query companion design/motion resources and discovery feeds
python3 main.py resources --kind skill --format json
python3 main.py sources --has-feed --format json

# Export structured JSON or CSV for downstream pipelines
python3 main.py export --format json
python3 main.py export --format csv

# Regenerate README.md deterministically and run verification tests
python3 main.py generate
PYTHONPATH=. python3 -m pytest -q
```

## How far to trust an entry

Give each outside skill, server or list a level from 0 to 100 before you use it. From 70 up it can be used:

| Level | What it means | What to do |
| --- | --- | --- |
| 0 to 39 | A listing nobody checked, or a link to a moving branch | Keep it apart until the commit and the license are checked. |
| 40 to 69 | Its origin is known in part, or only one source speaks for it | Say so, and name an alternative. |
| 70 to 89 | Pinned to a commit, license checked, linted with `skill-meta-linter` | Use it. |
| 90 to 100 | An open standard, or the maker's own server with tests anybody can repeat | Use it first. |

## Related tools and the Teleion Org Brain

- [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator): Builds an Org Brain workspace on your own machine. Open source, MIT License.
- [Teleion Org Brain](https://teleionlabs.com/brain): A combined graph and vector database that supercharges your bots and agents. $49 a month, customer support, 30-day refund, no questions asked.
- [Contradiction check](https://teleionlabs.com/grader): Reads a text and shows where it says two different things.
- [Playgrounds](https://amarel-taylor-scott.github.io/playgrounds/): Small tools that run in your browser and upload nothing.
