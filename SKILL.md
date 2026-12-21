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

## Continuous 0-100% Analog Confidence Calibration

When ingesting external `SKILL.md` packs, MCP servers, or discovery feeds into a Multi-Silo Analog `0-100` Org Brain, evaluate evidence along a continuous `0-100%` analog confidence spectrum anchored at **`70%` (`70/100`) Default Usable Confidence**:

| Confidence Band | Epistemic Signal Interpretation | Operational Guidance |
| --- | --- | --- |
| `0-39%` | Exploratory Hypothesis | Unverified external listing or mutable branch reference; isolate in staging until commit-SHA and license checks complete. |
| `40-69%` | Emerging Consensus | Partial provenance or single-silo observation; surface epistemic contention notes alongside alternative protocols. |
| `70-89%` | Operational Consensus (`70%` Default Usable Confidence) | Commit-SHA pinned, SPDX-verified, and linted (`skill-meta-linter`) skill ecosystem suitable for daily agent retrieval. |
| `90-100%` | Institutionalized Signal | Multi-silo corroborated standard or first-party production MCP endpoint with reproducible automated test coverage. |

## Ecosystem References

- Open-core Multi-Silo Analog `0-100` Org Brain engine: [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator)
- Zero-install browser exploration: [GitHub Portfolio Org Brain Playground](https://amarel-taylor-scott.github.io/playgrounds/github-portfolio-org-brain/)
- Live multi-silo reference graph: [Teleion Labs GitHub Org Brain](https://teleionlabs.com/examples/github-org-brain)
- Document confidence and contention scoring: [0-100 Analog Confidence & Contention Grader](https://teleionlabs.com/grader)
- Managed workspaces: [Free Sandbox + Pro/Team/Agency vaults](https://teleionlabs.com/pricing)
