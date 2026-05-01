# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Repository Is

A Claude Code **skills distribution package** — a collection of 16 advertising strategy skills and 5 parallel subagents. There is no compiled application, no build step, and no test runner. The deliverable is the skill files themselves, which users install into their local `~/.claude/` directory.

## Installation & Setup

```bash
# Install skills + agents to ~/.claude/
./install.sh

# Uninstall
./uninstall.sh

# Python dependency for PDF generation only
pip install reportlab>=4.0
```

After install, skills land at `~/.claude/skills/ads*/` and agents at `~/.claude/agents/`.

## Architecture

### Execution Flow

1. User invokes `/ads <subcommand> <url|product|campaign>` in Claude Code.
2. `ads/SKILL.md` (the main router) detects business type and dispatches to the relevant skill.
3. For `/ads strategy`, five subagents launch **in parallel**:
   - `agents/ads-audience.md` — Persona building + platform targeting (25% weight)
   - `agents/ads-creative.md` — Copy, hooks, creative briefs (20%)
   - `agents/ads-funnel.md` — TOFU/MOFU/BOFU funnel architecture (20%)
   - `agents/ads-budget.md` — Budget allocation + ROI projections (20%)
   - `agents/ads-competitive.md` — Competitor analysis + positioning gaps (15%)
4. Results are synthesized into a **composite Ad Readiness Score (0–100)** and written to a markdown report file.
5. Optionally, `/ads report-pdf` converts the markdown report into a PDF via `scripts/generate_ads_pdf.py`.

### Skill File Conventions

Each skill is a `SKILL.md` file. Skills contain:
- Step-by-step execution instructions for Claude to follow
- Scoring rubrics with explicit 0–20 or 0–100 criteria
- Platform-specific character limits and formatting specs
- Output format templates (markdown sections, JSON blocks)

Subagent files (`agents/*.md`) follow the same pattern but are invoked as parallel subagents by the strategy skill, not directly by the user.

### Business Type Detection

`ads/SKILL.md` classifies the target as one of: SaaS, E-commerce, Local Business, Agency, Creator, or Restaurant. This classification drives platform recommendations and benchmark selection throughout all skills.

### Scoring Model

Composite score = weighted sum of five agent scores (0–100 each). Grade thresholds: A+ ≥ 90, A ≥ 80, B ≥ 70, C ≥ 60, D ≥ 50, F < 50.

## Skill Index

| Command | File | Purpose |
|---|---|---|
| `/ads` | `ads/SKILL.md` | Main router |
| `/ads strategy` | `skills/ads-strategy/SKILL.md` | 5-agent parallel full strategy (flagship) |
| `/ads quick` | `skills/ads-quick/SKILL.md` | 60-second readiness snapshot, <40 lines output |
| `/ads audience` | `skills/ads-audience/SKILL.md` | Personas + targeting |
| `/ads creative` | `skills/ads-creative/SKILL.md` | Creative briefs + visual concepts |
| `/ads copy` | `skills/ads-copy/SKILL.md` | Platform-specific ad copy |
| `/ads hooks` | `skills/ads-hooks/SKILL.md` | 20+ scroll-stopping hooks |
| `/ads video` | `skills/ads-video/SKILL.md` | Video scripts (15s/30s/60s) |
| `/ads funnel` | `skills/ads-funnel/SKILL.md` | Full campaign funnel architecture |
| `/ads budget` | `skills/ads-budget/SKILL.md` | Budget allocation across platforms |
| `/ads competitors` | `skills/ads-competitors/SKILL.md` | Competitor ad analysis |
| `/ads keywords` | `skills/ads-keywords/SKILL.md` | Google Ads keyword strategy |
| `/ads audit` | `skills/ads-audit/SKILL.md` | Performance audit of existing campaigns |
| `/ads landing` | `skills/ads-landing/SKILL.md` | Landing page audit + rewrite |
| `/ads testing` | `skills/ads-testing/SKILL.md` | A/B testing plans |
| `/ads report-pdf` | `skills/ads-report-pdf/SKILL.md` | PDF generation via ReportLab |

## PDF Generator

`scripts/generate_ads_pdf.py` uses ReportLab to produce a multi-page, color-coded PDF. It reads from a previously generated markdown strategy report and renders score gauges, bar charts, audience personas, and campaign structures. Requires Python 3.8+ and `reportlab>=4.0`.

## Key Constraints When Editing Skills

- **`/ads quick`** must complete in under 60 seconds and output fewer than 40 lines — keep it minimal.
- **`/ads strategy`** agents run in parallel; each agent's output includes a JSON block that the synthesizer parses for numeric scores. Don't change that JSON schema without updating the synthesis step.
- All copy skills embed exact character limits per platform (e.g., Google Ads headline = 30 chars). Verify against current platform specs when updating.
- The `.gitignore` excludes generated PDFs, JSON output files, and `reports/` — these are runtime artifacts, not committed.
