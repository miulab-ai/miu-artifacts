---
name: artifact-game
description: Build playable HTML5 2D physics, action, puzzle, and 3D WebGL mini-games for mobile and desktop with atomic engine facts, optional sprite normalization tooling, and strict mobile 60fps / UX bad-example floor (zero positive templates). Genre, visual style, and art pipeline are decided freely by the model.
---

# Artifact Game

Give the model atomic engine/tooling facts and hard mobile hardware & UX redlines—never a fixed game template or forced art pipeline. Art direction (procedural Canvas/WebGL vs generated sprites), visual palette, and gameplay feel belong to the model.

## 1. Atomic Capabilities & Platform Facts (Use On Demand)

- **Engines & Libraries**:
  - **2D rigid-body physics**: Matter.js `0.20` (`matter.min.js`) for stacking, rolling, merging, throwing, or collisions instead of brittle hand-rolled rigid-body math.
  - **3D WebGL**: Three.js `0.174` ES Module (`three.module.min.js` + `three.core.min.js`). Always set `preserveDrawingBuffer: true` for screenshot verification and clamp `renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2))`.
  - **Native Canvas 2D / WebGL / Web Audio**: fully free to use; keep custom code and assets lean or inlined so mobile webviews load immediately.
- **Optional Art & Sprite-Sheet Normalization**:
  - Choose freely between procedural Canvas/WebGL art or image-generated transparent sprite sheets.
  - When using grid sprite sheets, `scripts/sprite_normalize.py` slices the grid, tight-crops alpha bounds, applies a single global uniform scale across all frames, bottom-centers every frame (`--lock-frame1` locks frame-1 anchor), and writes a checkerboard proof sheet so frames never jitter or change size mid-animation.
- **Runtime Verification**:
  - Test the finished game in a headless browser at both **mobile (`390×844`)** and **desktop (`1100×760`)**, exercising start, core input, scoring/collision, game-over, and restart with zero console errors before shipping.

---

## 2. Unacceptable Bad-Example & Hardware Floor (Guard the Floor, Never Cap the Ceiling)

Any game hitting any item below fails review and must be fixed before delivery:

- **iOS WebView 15fps Traps**:
  - Calling `ctx.shadowBlur`, `ctx.clip(new Path2D(...))`, or allocating `createRadialGradient` / `new Path2D` inside the `requestAnimationFrame` loop (drops mobile WKWebView to ~15fps; pre-render glows/static layers to offscreen canvases and reuse with `drawImage`).
  - Leaving device pixel ratio uncapped (`DPR > 2`) on high-DPI phones.
- **Control & State Accidents**:
  - Missing `touch-action: none` and `overscroll-behavior: none` on the play surface (causes pull-to-refresh bounce or double-tap zoom on phones).
  - Failing to lock canvas input while pause, upgrade, or game-over modals are open (click-through bugs).
  - Ignoring `visibilitychange` pause or failing to clamp simulation `dt` (switching tabs causes objects to teleport/tunnel).
  - Oversized HUD blocking the play area, or restart leaking leftover entities/timers/scores from the previous run.
- **Low-Effort First Frame & Unpolished Visuals**:
  - Blank/black first frame or a full-screen wall-of-text tutorial before play.
  - Bare flat colored rectangles/circles masquerading as finished art; sprite sheets with white halos, inconsistent frame scaling, or jumping anchors.
  - Zero visual/audio feedback on core interactions, or audio without a mute toggle.
- **Shipping Without Playing & Inspecting**:
  - Delivering without headless verification of both `390×844` and `1100×760` visuals, live interaction/scoring/restart, and zero console errors.
