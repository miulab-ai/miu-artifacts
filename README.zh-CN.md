# Miu Artifacts

[English](README.md) | 简体中文

**让 AI 稳定做出“拿得出手”的网页与小游戏：一套零依赖、无后端绑定的 Agent Skill、反 AI 味可视化正反例、场景原子组件库与 60fps 游戏手感参考，沉淀自 [Miu Lab](https://miulab.ai) 的真实实践。**

[![License](https://img.shields.io/github/license/miulab-ai/miu-artifacts)](LICENSE)
![Zero Build](https://img.shields.io/badge/build-zero%20dependencies-111111)

配套长文：**[如何让 AI 做出好的 Artifact](https://miulab.ai/artifacts/)**

## 为什么要做这个仓库

只靠一句“做个高级一点的网页、不要有 AI 味”，大模型依然会默认吐出套娃大圆角白卡、紫色渐变按钮、遮挡图片的药丸角标、空洞口号标题、缺图缺真数据的文字墙，以及物理穿模、在手机 WebView 里掉帧到 15fps 的小游戏。

真正管用的不是堆砌审美形容词，而是给 Agent 三件具体的东西：

1. **渲染级正反对照与实体世界观色板**（`anti-ai-slop.html`）：把“什么是 AI 味”和“对应现实物理物件的 5 套视觉基调”直接摆给模型看。
2. **按题材按需读取的原子组件与游戏手感内核**：国内高德 / 海外 Esri + OSRM + Google Maps 双轨真地图、3 年 TCO 比价计算器、多维 SVG 信息图、日历/名片导出，以及 Matter.js / Three.js / Web Audio 手感内核。不写死固定模板，也不让模型每次从零手写阉割版。
3. **交付前的渲染目检闭环**：同时在手机窄屏与桌面宽屏渲染截屏，让模型自己看图修完问题再交付。

## 仓库内容

包含两套标准 [Agent Skills](https://agentskills.io) 和 14 份零构建 HTML 参考文件（每个 `.html` 均可直接拖进浏览器打开预览）：

```text
skills/
├── artifact-page/
│   ├── SKILL.md                          # 网页/简报/攻略核心原则、双轨地图、压图提速与目检清单
│   └── references/
│       ├── anti-ai-slop.html             # 去 AI 味渲染级正反对照 + 5 套实体世界观色板
│       ├── components-travel.html        # MapLibre GL（国内高德 + 海外 Esri/OSRM/Google Maps）、天气、汇率
│       ├── components-decision.html      # 首屏真机图决策卡、只看差异矩阵、3 年 TCO/回本计算器
│       ├── components-data.html          # 左控右图财务沙盘、四象限散点/哑铃/瀑布/趋势 SVG 信息图
│       ├── components-utility.html       # 一键加日历 .ics、存名片 .vcf、交互原理演示与多页预览
│       ├── charts.html                   # 纯 HTML/CSS 条形图与口径标注
│       ├── layouts.html                  # 多种响应式图文排版范式
│       ├── template.html                 # 极简基线页面模板
│       ├── 3d.html                       # Three.js 交互 3D 展示基线
│       ├── example-trip.html             # 完整多日城市攻略整页参考
│       └── example-report.html           # 完整行业/数据简报整页参考
└── artifact-game/
    ├── SKILL.md                          # 引擎选型、手感 Juice、iOS 微信 60fps 红线、单拇指竖屏适配
    └── references/
        ├── game-juice.html               # 固定步长、顿帧、trauma² 震屏、弹簧形变、对象池、五声音阶音效
        ├── game-physics-2d.html          # Matter.js 2D 刚体物理、安全合体队列、预瞄虚线与危险线
        └── game-3d-webgl.html            # Three.js 3D 驾驶/跑酷、日落天空 Shader、景深雾与无限赛道对象池
```

## 安装使用

兼容所有支持 `SKILL.md` 的 Agent（Claude Code、Codex、Antigravity、Cursor、OpenClaw 等）。

### 使用 `skills` CLI

```bash
npx skills add miulab-ai/miu-artifacts
```

### 手动复制

```bash
git clone https://github.com/miulab-ai/miu-artifacts.git

# 复制到你所用 Agent 的全局 skills 目录（如 ~/.agents/skills/ 或 ~/.claude/skills/）
cp -R miu-artifacts/skills/artifact-page ~/.agents/skills/
cp -R miu-artifacts/skills/artifact-game ~/.agents/skills/
```

也可以直接复制到任意项目的 `.agents/skills/` 或 `.claude/skills/` 目录下按项目启用。

## 开源协议

[MIT](LICENSE)
