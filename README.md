# Miu Artifacts

English | [简体中文](README.zh-CN.md)

Two zero-dependency Agent Skills (`artifact-page` and `artifact-game`) plus 14 zero-build HTML references that turn generic AI webpages and laggy canvas toys into real, usable artifacts.

Full write-up with interactive comparisons: **[How to Get AI to Build Good Artifacts](https://miulab.ai/artifacts/)**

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

## Real Before vs. After Comparisons

Every comparison below is a real page pair hosted live on `miulab.ai`—click both links to test the layout, sliders, and forms yourself.

### 1. Product Buying Guide (Home Espresso Machines)
- **Before**: dark hero banner, 5 pill nav links, 4 summary boxes, preamble copy, text-only cards with zero product photos.
- **After**: real machine photos right inside above-the-fold verdict cards, prices, one pro and one con each, diff-only spec table, 3-year cost calculator.
- **Live demos**: [Open Before ↗](https://miulab.ai/artifacts/demos/en/espresso-before/) · [Open After ↗](https://miulab.ai/artifacts/demos/en/espresso-after/)

![Before and after: Home Espresso Machine Buying Guide](docs/en/compare-espresso.jpg)

### 2. Event Invitation (30th Birthday Winter Supper)
- **Before**: dark pine bg, four nested high-radius white cards, translucent badge over the photo, fake CSS red wax seal, raw `.ics` jargon on the button.
- **After**: one continuous sheet of warm cotton paper, hairline dividers, unobstructed candlelit photo, crisp 2px button and underline RSVP form.
- **Live demos**: [Open Before ↗](https://miulab.ai/artifacts/demos/en/invite-before/) · [Open After ↗](https://miulab.ai/artifacts/demos/en/invite-after/)

![Before and after: Winter Supper Invitation](docs/en/compare-invite.jpg)

### 3. Interactive Concept Explainer (Transformer Self-Attention)
- **Before**: fake macOS three-color dots, colorful Q/K/V pill chips, nested lab card pushing the diagram off-screen, same attention weights drawn three times.
- **After**: clean Distill-style typography, interactive attention arcs immediately above the fold, matrix math collapsed in `<details>`.
- **Live demos**: [Open Before ↗](https://miulab.ai/artifacts/demos/en/attention-before/) · [Open After ↗](https://miulab.ai/artifacts/demos/en/attention-after/)

![Before and after: Transformer Self-Attention Explainer](docs/en/compare-attention.jpg)

### 4. Financial Sensitivity Sandbox (Single-SKU P&L Model)
- **Before**: stacked kickers (`UNIT ECONOMICS`, `CHART 1`), amber summary box repeating the same 4 KPIs shown below it, heatmap pushed off-screen.
- **After**: single header row with presets, zero KPI duplication, all 10 sliders pinned beside both the live GMV waterfall and sensitivity heatmap.
- **Live demos**: [Open Before ↗](https://miulab.ai/artifacts/demos/en/pnl-before/) · [Open After ↗](https://miulab.ai/artifacts/demos/en/pnl-after/)

![Before and after: Single-SKU P&L Sensitivity Model](docs/en/compare-pnl.jpg)

## Playable Mobile Games (`artifact-game`)

Matter.js 2D rigid bodies, Canvas 2D with object pools, and Three.js 3D WebGL—built with hitstop, `trauma²` screen shake, squash-and-stretch springs, pentatonic Web Audio synth, one-thumb controls, and offscreen pre-rendering for locked 60fps in mobile WebViews.

- **Play live**: [Merge Cats ↗](https://miulab.ai/artifacts/demos/en/games/merge-cats/) · [Midnight Ramen Stand ↗](https://miulab.ai/artifacts/demos/en/games/survivor/) · [Golden Hour Coastal Run ↗](https://miulab.ai/artifacts/demos/en/games/coastal-drive/)

![Three playable mobile portrait games](docs/en/showcase-games.jpg)

## Files

Open any `.html` file in `references/` directly in a browser to preview it.

| Skill | File | What it covers |
| --- | --- | --- |
| `artifact-page` | [`SKILL.md`](skills/artifact-page/SKILL.md) | Core rules, dual-track maps, WebP compression, visual self-inspection |
| | [`anti-ai-slop.html`](skills/artifact-page/references/anti-ai-slop.html) | Bad-vs-good UI contrasts & 5 physical-surface palettes |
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
