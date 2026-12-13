# Miu Artifacts

English | [简体中文](README.zh-CN.md)

Two agent skills (`artifact-page` and `artifact-game`) plus 14 zero-build HTML references that stop AI agents from outputting generic white-card webpages and laggy mini-games.

Write-up: **[How to Get AI to Build Good Artifacts](https://miulab.ai/artifacts/)**

![Before and after comparison of an espresso machine buying guide](docs/before-after-espresso.jpg)
*Same one-line prompt ("home espresso machines in the ¥3,000–6,000 range"). Left: default AI output—dark banner, pill links, text-only cards, no product photos. Right: with `artifact-page`—real machine photos, prices, one pro and one con each, store links, and a 3-year total-cost calculator.*

## Install

Works with Claude Code, Codex, Antigravity, Cursor, OpenClaw, and any agent that reads `SKILL.md`.

```bash
npx skills add miulab-ai/miu-artifacts
```

Or copy manually:

```bash
git clone https://github.com/miulab-ai/miu-artifacts.git
cp -R miu-artifacts/skills/artifact-page ~/.agents/skills/
cp -R miu-artifacts/skills/artifact-game ~/.agents/skills/
```

## Rendered anti-AI-slop contrasts

Instead of telling the model "avoid AI slop," `artifact-page` has it read `references/anti-ai-slop.html` first—showing concrete bad-vs-good patterns side by side (invitations, buying guides, interactive demos, data briefs, plus 5 physical-surface palettes):

![Rendered bad vs good UI contrasts from anti-ai-slop.html](docs/before-after-ui.jpg)

## Pages built with `artifact-page`

Real maps (Amap GCJ-02 for China, Esri + OSRM + Google Maps for overseas), real inspected photos compressed to WebP, and synchronized SVG charts loaded on demand per domain:

![Chengdu travel guide with interactive map and unit-economics financial sandbox](docs/showcase-pages.jpg)

## Games built with `artifact-game`

Matter.js 2D rigid bodies, Canvas 2D with object pools, and Three.js 3D WebGL—with hitstop, `trauma²` screen shake, squash-and-stretch springs, pentatonic Web Audio synth, one-thumb controls, and offscreen pre-rendering for locked 60fps in mobile WebViews:

![Three mobile portrait games: 2D cat merge, one-thumb survivor, and 3D sunset driving](docs/showcase-games.jpg)

## Files

Open any `.html` file in `references/` directly in a browser to preview it.

| Skill | File | What it covers |
| --- | --- | --- |
| `artifact-page` | [`SKILL.md`](skills/artifact-page/SKILL.md) | Core rules, dual-track maps, WebP compression, visual self-inspection |
| | [`anti-ai-slop.html`](skills/artifact-page/references/anti-ai-slop.html) | Rendered bad-vs-good UI contrasts & 5 surface palettes |
| | [`components-travel.html`](skills/artifact-page/references/components-travel.html) | MapLibre GL (Amap + Esri/OSRM/Google Maps), weather, FX |
| | [`components-decision.html`](skills/artifact-page/references/components-decision.html) | Photo verdict cards, diff-only comparison matrix, 3-year TCO calc |
| | [`components-data.html`](skills/artifact-page/references/components-data.html) | Left-controls/right-chart sandbox, scatter/dumbbell/waterfall SVG |
| | [`components-utility.html`](skills/artifact-page/references/components-utility.html) | `.ics` calendar export, `.vcf` contact card, interactive explainers |
| | [`charts.html`](skills/artifact-page/references/charts.html) · [`layouts.html`](skills/artifact-page/references/layouts.html) · [`3d.html`](skills/artifact-page/references/3d.html) · [`template.html`](skills/artifact-page/references/template.html) | Pure CSS charts, reading layouts, Three.js showcase, baseline page |
| | [`example-trip.html`](skills/artifact-page/references/example-trip.html) · [`example-report.html`](skills/artifact-page/references/example-report.html) | Complete multi-day itinerary & data report examples |
| `artifact-game` | [`SKILL.md`](skills/artifact-game/SKILL.md) | Engine choice, game feel, mobile WebView 60fps rules, one-thumb UX |
| | [`game-juice.html`](skills/artifact-game/references/game-juice.html) | Fixed step, hitstop, `trauma²` shake, springs, pools, Web Audio |
| | [`game-physics-2d.html`](skills/artifact-game/references/game-physics-2d.html) | Matter.js physics, safe merge queue, aim guide, danger line |
| | [`game-3d-webgl.html`](skills/artifact-game/references/game-3d-webgl.html) | Three.js runner/driver, sunset sky shader, `FogExp2`, pooled track |

## License

[MIT](LICENSE)
