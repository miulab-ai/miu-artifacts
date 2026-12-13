# Miu Artifacts

[English](README.md) | 简体中文

两套零依赖的 Agent Skill（`artifact-page` 和 `artifact-game`）加 14 份可直接用浏览器打开的 HTML 参考文件，解决 AI 默认只画白卡模板页和手机掉帧小游戏的问题。

完整文章与实测复盘：**[怎么让 AI 做出能用的 Artifact](https://miulab.ai/artifacts/)**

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

## 4 组真实案例改前 / 改后对比

下面每一组都是真实的页面对比，前后两版全部在线托管在 `miulab.ai`，可以直接点开拖动滑块、操作表单、缩小窗口对比效果。

### 1. 实物选购页（家用咖啡机）
- **改前**：首屏深色大封面、五个药丸导航、四个汇总框、两段铺垫废话，两张推荐卡连机器照片都没有。
- **改后**：首屏直接出 5 款实拍图、价格、一优一缺、官网链接、只看差异参数表与 3 年总成本计算器。
- **在线对比**：[打开改前版 ↗](https://miulab.ai/artifacts/demos/zh/espresso-before/) · [打开改后版 ↗](https://miulab.ai/artifacts/demos/zh/espresso-after/)

![咖啡机选购页改前与改后对比](docs/zh/compare-espresso.jpg)

### 2. 聚会请柬（30 岁冬夜小聚）
- **改前**：深绿底浮四张套娃圆角白卡、照片角落贴胶囊、假红蜡封、按钮上印技术后缀 `(.ics)`。
- **改后**：一整张暖棉纸、细横线排版、无遮挡烛光晚餐图、直角「加入手机日历」按钮和下划线回执。
- **在线对比**：[打开改前版 ↗](https://miulab.ai/artifacts/demos/zh/invite-before/) · [打开改后版 ↗](https://miulab.ai/artifacts/demos/zh/invite-after/)

![冬夜请柬改前与改后对比](docs/zh/compare-invite.jpg)

### 3. 交互概念科普（Transformer Self-Attention）
- **改前**：顶栏假 macOS 三色圆点、彩色胶囊、嵌套实验室白框，滚一整屏还没见到图，同一份注意力权重画了三遍。
- **改后**：标题下两句话直接进入可点句子和注意力弧线，公式与矩阵计算收进默认折叠块。
- **在线对比**：[打开改前版 ↗](https://miulab.ai/artifacts/demos/zh/attention-before/) · [打开改后版 ↗](https://miulab.ai/artifacts/demos/zh/attention-after/)

![Self-Attention 交互科普改前与改后对比](docs/zh/compare-attention.jpg)

### 4. 交互财务模型（单 SKU 盈亏平衡沙盘）
- **改前**：满屏英文 kicker、黄色结论框与下方四张 KPI 卡把同一组数字念两遍，拖滑块时看不到下面的热力图。
- **改后**：一行标题加场景预设、KPI 只报一遍、左侧 10 个滑块与右侧瀑布图和敏感度热力矩阵同屏联动。
- **在线对比**：[打开改前版 ↗](https://miulab.ai/artifacts/demos/zh/pnl-before/) · [打开改后版 ↗](https://miulab.ai/artifacts/demos/zh/pnl-after/)

![单 SKU 财务模型改前与改后对比](docs/zh/compare-pnl.jpg)

## 可直接试玩的手机小游戏（`artifact-game`）

Matter.js 2D 物理、Canvas 2D 对象池与 Three.js 3D WebGL，配齐顿帧、震屏、挤压回弹、五声音阶合成音效、单手操作与面向 iOS 微信 WebView 的离屏预渲染 60fps 规矩。

- **在线试玩**：[《合成大猫猫》↗](https://miulab.ai/artifacts/demos/zh/games/merge-cats/) · [《夜宵摊保卫战》↗](https://miulab.ai/artifacts/demos/zh/games/survivor/) · [《落日海岸公路》↗](https://miulab.ai/artifacts/demos/zh/games/coastal-drive/)

![三款可直接试玩的手机竖屏小游戏](docs/zh/showcase-games.jpg)

## 文件一览

`references/` 下每个 `.html` 文件都可以直接拖进浏览器预览。

| Skill | 文件 | 内容 |
| --- | --- | --- |
| `artifact-page` | [`SKILL.md`](skills/artifact-page/SKILL.md) | 网页原则、国内/海外双轨地图、WebP 压图与截屏自检 |
| | [`anti-ai-slop.html`](skills/artifact-page/references/anti-ai-slop.html) | 正反例对照与 5 套表面色板 |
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
