# Miu Artifacts

[English](README.md) | 简体中文

两套零依赖的 Agent Skill（`artifact-page` 和 `artifact-game`）加 14 份可直接用浏览器打开的 HTML 参考文件，解决 AI 默认只画白卡模板页和手机掉帧小游戏的问题。

配套文章：**[怎么让 AI 做出能用的 Artifact](https://miulab.ai/artifacts/)**

![咖啡机选购页修改前后对比](docs/before-after-espresso.jpg)
*同一句需求（“3000–6000 元家用咖啡机选购页”）。左：模型默认输出，上半屏全是深色封面、药丸按钮和纯文字卡，看不到机器。右：启用 `artifact-page` 后，首屏直接出实拍图、价格、一优一缺、官网链接与 3 年成本计算器。*

## 安装

适用于 Claude Code、Codex、Antigravity、Cursor、OpenClaw 等支持 `SKILL.md` 的 Agent。

```bash
npx skills add miulab-ai/miu-artifacts
```

或手动复制：

```bash
git clone https://github.com/miulab-ai/miu-artifacts.git
cp -R miu-artifacts/skills/artifact-page ~/.agents/skills/
cp -R miu-artifacts/skills/artifact-game ~/.agents/skills/
```

## 反 AI 味渲染对照

不在 prompt 里空喊“别有 AI 味”，动手前先让模型读 `references/anti-ai-slop.html`，直接看请柬、选购页、交互演示与数据简报的正反例和 5 套不同纸感/底色方案：

![anti-ai-slop.html 中的正反例渲染对照](docs/before-after-ui.jpg)

## `artifact-page` 做出来的页面

按题材按需加载真地图（国内高德 GCJ-02 / 海外 Esri + OSRM + Google Maps）、压成 WebP 的实景图和交互式 SVG 图表：

![成都四日游真地图攻略与单 SKU 财务模型](docs/showcase-pages.jpg)

## `artifact-game` 做出来的手机小游戏

Matter.js 2D 物理、Canvas 2D 对象池与 Three.js 3D WebGL，配齐顿帧、震屏、弹簧形变、五声音阶合成音效、单拇指操作，以及面向 iOS 微信 WebView 的离屏预渲染 60fps 规矩：

![三款手机竖屏小游戏：合成大猫猫、夜宵摊保卫战、落日海岸公路](docs/showcase-games.jpg)

## 文件一览

`references/` 下每个 `.html` 文件都可以直接拖进浏览器预览。

| Skill | 文件 | 内容 |
| --- | --- | --- |
| `artifact-page` | [`SKILL.md`](skills/artifact-page/SKILL.md) | 网页原则、国内/海外双轨地图、WebP 压图与截屏自检 |
| | [`anti-ai-slop.html`](skills/artifact-page/references/anti-ai-slop.html) | 渲染级正反例对照与 5 套表面色板 |
| | [`components-travel.html`](skills/artifact-page/references/components-travel.html) | MapLibre GL（高德 + Esri/OSRM/Google Maps）、天气、汇率 |
| | [`components-decision.html`](skills/artifact-page/references/components-decision.html) | 首屏带图决策卡、只看差异矩阵、3 年 TCO 计算器 |
| | [`components-data.html`](skills/artifact-page/references/components-data.html) | 左控右图财务沙盘、四象限散点/哑铃/瀑布 SVG 图表 |
| | [`components-utility.html`](skills/artifact-page/references/components-utility.html) | `.ics` 日历导出、`.vcf` 联系人名片、交互概念演示 |
| | [`charts.html`](skills/artifact-page/references/charts.html) · [`layouts.html`](skills/artifact-page/references/layouts.html) · [`3d.html`](skills/artifact-page/references/3d.html) · [`template.html`](skills/artifact-page/references/template.html) | 纯 CSS 条形图、响应式排版、Three.js 3D 展示、基线模板 |
| | [`example-trip.html`](skills/artifact-page/references/example-trip.html) · [`example-report.html`](skills/artifact-page/references/example-report.html) | 完整多日旅行攻略与数据研报示例 |
| `artifact-game` | [`SKILL.md`](skills/artifact-game/SKILL.md) | 引擎选型、手感、iOS WebView 60fps 规矩与单手竖屏适配 |
| | [`game-juice.html`](skills/artifact-game/references/game-juice.html) | 固定步长、顿帧、`trauma²` 震屏、弹簧形变、对象池、Web Audio 音效 |
| | [`game-physics-2d.html`](skills/artifact-game/references/game-physics-2d.html) | Matter.js 2D 物理、安全合体队列、预瞄虚线与危险线 |
| | [`game-3d-webgl.html`](skills/artifact-game/references/game-3d-webgl.html) | Three.js 3D 驾驶/跑酷、日落天空 Shader、景深雾与无限赛道 |

## 开源协议

[MIT](LICENSE)
