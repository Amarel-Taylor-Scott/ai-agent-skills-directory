"""AI Agent Skills & Extensions Directory - curated registry.

A catalog of the **skill / extension ecosystems** that extend what an AI agent or
assistant can *do*: the open protocols for wiring up tools/skills, the platform
"skill systems" (custom assistants + actions) from the major AI providers, and
the marketplaces where skills/agents are shared.

This is distinct from a list of individual tools/libraries (see "agent tools")
or code SDKs (see "agent frameworks"): here we catalog the *systems, protocols,
and marketplaces* themselves. Each entry records: name, org, category, whether it
is open source, its license (or "Proprietary"), a short note, and a canonical
link. This space is new and fast-moving; uncertain entries/URLs are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    skill_protocol = "skill_protocol"
    platform_skills = "platform_skills"
    marketplace = "marketplace"

    @property
    def label(self) -> str:
        return {
            "skill_protocol": "Skill & Tool Protocols",
            "platform_skills": "Platform Skill Systems",
            "marketplace": "Skill / Agent Marketplaces",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # canonical homepage / spec
    open_source: bool
    license: str           # SPDX-ish id, or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry - curated, public agent-skill systems/protocols/marketplaces.
# Curated conservatively; uncertain entries/URLs omitted.
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Skill & tool protocols ---
    Tool("Agent Skills specification", "Agent Skills", Category.skill_protocol,
         "https://agentskills.io/specification", True, "CC-BY-4.0 (spec), Apache-2.0 (code)",
         note="Defines how to package reusable instructions, scripts, and references around a SKILL.md file.",
         tags=("skills", "specification", "portable", "skill.md")),
    Tool("Agent2Agent (A2A)", "A2A Project", Category.skill_protocol,
         "https://a2a-protocol.org/latest/specification/", True, "Apache-2.0",
         note="Agents publish skills in an Agent Card so other agents can discover them and delegate tasks.",
         tags=("agent-card", "discovery", "delegation", "protocol")),
    Tool("Model Context Protocol (MCP)", "Anthropic (open standard)", Category.skill_protocol,
         "https://modelcontextprotocol.io", True, "MIT",
         note="Open standard for connecting agents to tools, data sources, and skills.",
         tags=("protocol", "open", "popular")),
    Tool("skill-meta-linter", "Amarel-Taylor-Scott", Category.skill_protocol,
         "https://github.com/Amarel-Taylor-Scott/skill-meta-linter", True, "MIT",
         note="Pure-stdlib static linter for SKILL.md packs, 40-char commit-SHA GitHub/Action refs, license parity, manifest checks, and token budgets (JSON + SARIF 2.1.0).",
         tags=("skill.md", "linter", "sarif", "static-analysis", "stdlib")),

    # --- Platform skill systems ---
    Tool("Gemini CLI extensions", "Google", Category.platform_skills,
         "https://geminicli.com/docs/extensions/", True, "Apache-2.0",
         note="Packages skills, commands, and MCP servers as shareable extensions for Gemini CLI.",
         tags=("gemini-cli", "extensions", "skills")),
    Tool("OpenCode skills", "Anomaly", Category.platform_skills,
         "https://opencode.ai/docs/skills/", True, "MIT",
         note="Discovers SKILL.md instructions in project and user directories and loads them on demand.",
         tags=("opencode", "skills", "skill.md")),
    Tool("Anthropic Agent Skills", "Anthropic", Category.platform_skills,
         "https://www.anthropic.com", False, "Proprietary",
         note="Composable Skills (instructions + optional scripts) that extend Claude for tasks.",
         tags=("claude", "skills")),
    Tool("OpenAI GPTs & GPT Store", "OpenAI", Category.platform_skills,
         "https://chatgpt.com/gpts", False, "Proprietary",
         note="Custom GPTs (assistants + actions) built and shared via the GPT Store.",
         tags=("gpts", "actions")),
    Tool("Google Gemini Gems", "Google", Category.platform_skills,
         "https://gemini.google.com", False, "Proprietary",
         note="Custom 'Gems' that tailor Gemini for specific, repeatable tasks.",
         tags=("gemini", "gems")),
    Tool("Microsoft Copilot Studio", "Microsoft", Category.platform_skills,
         "https://copilotstudio.microsoft.com", False, "Proprietary",
         note="Build custom copilots/agents with skills, topics, and connectors.",
         tags=("copilot", "low-code")),
    Tool("Amazon Bedrock Agents", "AWS", Category.platform_skills,
         "https://aws.amazon.com/bedrock/agents/", False, "Proprietary",
         note="Agents with action groups (skills) backed by Lambda/APIs.",
         tags=("bedrock", "action-groups")),
    Tool("Salesforce Agentforce", "Salesforce", Category.platform_skills,
         "https://www.salesforce.com/agentforce/", False, "Proprietary",
         note="Platform for building agents with reusable actions/skills.",
         tags=("enterprise", "actions")),
    Tool("BulkPublish Social Media Content Skills", "BulkPublish", Category.platform_skills,
         "https://github.com/azeemkafridi/bulkpublish-api/tree/6211d91bbf42ff5a9ea41648458a6a4cae430263/skills/social-media-content-skills",
         True, "MIT",
         note="MIT-licensed skills that call the hosted BulkPublish API and MCP server to adapt, schedule, and publish posts on 15 social networks; a BulkPublish account is required, and BulkPublish's paid plans, pricing, and terms apply.",
         tags=("social-media", "marketing", "mcp", "api")),

    Tool("Teleion Org Brain", "Teleion Labs", Category.platform_skills,
         "https://github.com/Amarel-Taylor-Scott/medallion-org-brain-kit/tree/d3647c9566618c9593268f371a9f0f9ec5ae2805/plugins/teleion-org-brain",
         True, "MIT",
         note="MIT-licensed skill and connection for a Teleion Org Brain, a combined graph and vector database that supercharges your bots and agents. It needs an Org Brain, $49 a month.",
         tags=("mcp", "grok-bot", "org-brain", "skills", "oauth")),
    Tool("org-brain-generator", "Teleion Labs", Category.platform_skills,
         "https://github.com/Amarel-Taylor-Scott/org-brain-generator",
         True, "MIT",
         note="Builds an Org Brain workspace on your own machine, with a SKILL.md and its own MCP server (stdio and HTTP).",
         tags=("org-brain", "mcp", "skill.md", "hybrid-vector")),
    Tool("startup-credits-and-application-skills", "Amarel-Taylor-Scott", Category.platform_skills,
         "https://github.com/Amarel-Taylor-Scott/startup-credits-and-application-skills",
         True, "MIT",
         note="Reusable SKILL.md workflow packs for startup credits discovery, cited application packets, free-tier tracking, and SCD2 deadline ledgers.",
         tags=("skill.md", "startup-credits", "grants", "playbooks")),

    # --- Skill / agent marketplaces ---
    Tool("Poe", "Quora", Category.marketplace,
         "https://poe.com", False, "Proprietary",
         note="Build and share custom AI bots across many models in a marketplace.",
         tags=("bots", "marketplace")),
    Tool("Alexa Skills", "Amazon", Category.marketplace,
         "https://developer.amazon.com/alexa/alexa-skills-kit", False, "Proprietary",
         note="Voice-assistant skills: the foundational consumer 'skills' ecosystem.",
         tags=("voice", "skills-kit")),
]
