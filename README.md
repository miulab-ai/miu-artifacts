# Miu Artifacts

English | [简体中文](README.zh-CN.md)

**Agent skills, anti-AI-slop visual contrasts, atomic HTML components, and 60fps HTML5 game-feel references — distilled from building real-world artifacts with AI agents at [Miu Lab](https://miulab.ai).**

[![License](https://img.shields.io/github/license/miulab-ai/miu-artifacts)](LICENSE)
![Zero Build](https://img.shields.io/badge/build-zero%20dependencies-111111)

Read the companion essay: **[How to Get AI to Build Great Artifacts](https://miulab.ai/artifacts/)**

## Why this exists

Asking an LLM to *"make a nice webpage, no AI slop"* still produces the same default output: nested high-radius white cards, purple-gradient buttons, badge pills over photos, empty slogan headlines, missing photos, broken narrow-screen layouts, and floaty hand-rolled game physics.

What actually works is giving the agent three concrete things instead of aesthetic adjectives:

1. **Rendered good-vs-bad contrasts & physical-medium visual worlds** (`anti-ai-slop.html`) so it knows what to avoid and which tactile aesthetic fits the subject.
2. **Domain-specific atomic references loaded on demand** (real maps, TCO calculators, multi-dimensional SVG charts, calendar/vCard exports, Matter.js/Three.js game-feel kernels) so it never improvises stripped-down stubs or leaks implementation jargon (`WGS-84`, `OSRM`, `localStorage`) into user-facing copy.
3. **Mandatory visual self-inspection** at mobile and desktop widths before delivery.

## What's inside

Two standalone, vendor-neutral [Agent Skills](https://agentskills.io) with 14 zero-build HTML reference files (open any `.html` directly in a browser to preview):

```text
skills/
├── artifact-page/
│   ├── SKILL.md                          # Core principles, dual-track maps, image speed, self-inspection
│   └── references/
│       ├── anti-ai-slop.html             # Rendered good-vs-bad UI contrasts & 5 physical-medium palettes
│       ├── components-travel.html        # MapLibre GL (Amap GCJ-02 + Esri/OSRM/Google Maps), weather, FX
│       ├── components-decision.html      # Photo verdict cards, diff-only comparison matrix, 3-yr TCO calc
│       ├── components-data.html          # Left-controls/right-chart sandbox, scatter/dumbbell/waterfall SVG
│       ├── components-utility.html       # RFC-5545 .ics calendar, .vcf contact card, interactive explainers
│       ├── charts.html                   # Pure HTML/CSS bar charts & data annotations
│       ├── layouts.html                  # Multi-section responsive reading layouts
│       ├── template.html                 # Minimal baseline reading page
│       ├── 3d.html                       # Three.js interactive 3D showcase baseline
│       ├── example-trip.html             # Complete multi-day travel guide reference
│       └── example-report.html           # Complete editorial data report reference
└── artifact-game/
    ├── SKILL.md                          # Engine selection, Juice, iOS WKWebView 60fps redlines, one-thumb UX
    └── references/
        ├── game-juice.html               # Fixed timestep, hitstop, trauma² shake, springs, pools, Web Audio
        ├── game-physics-2d.html          # Matter.js rigid-body physics, safe merge queue, aim guide
        └── game-3d-webgl.html            # Three.js 3D runner/driver, sky shader, FogExp2, pooled world
```

## Install

Works with any coding or personal agent that supports `SKILL.md` (Claude Code, Codex, Antigravity, Cursor, OpenClaw, etc.).

### Via `skills` CLI

```bash
npx skills add miulab-ai/miu-artifacts
```

### Manual install

```bash
git clone https://github.com/miulab-ai/miu-artifacts.git

# Claude Code / Codex / Antigravity (pick your agent's global skills folder)
cp -R miu-artifacts/skills/artifact-page ~/.agents/skills/
cp -R miu-artifacts/skills/artifact-game ~/.agents/skills/
```

Or copy `skills/artifact-page` and `skills/artifact-game` into `.claude/skills/` or `.agents/skills/` inside any project workspace.

## How an agent uses it

The skills follow progressive disclosure:

1. Keep only the short `SKILL.md` index loaded in the agent's skill catalog.
2. When building a page or game, the agent reads `references/anti-ai-slop.html` (or `references/game-juice.html`) plus only the reference file matching the current domain.
3. After generating the HTML, the agent checks inline JS syntax, renders mobile (`~390px`) and desktop (`~1100px`) screenshots in a headless browser, inspects them visually, and fixes defects before handing off.

## License

[MIT](LICENSE)
