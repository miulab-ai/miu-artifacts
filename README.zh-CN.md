# Miu Artifacts

[English](README.md) | 简体中文

三套极简、零依赖的 Agent Skill（`artifact-page`、`artifact-game`、`artifact-video`），背后是我们跑完 15+ 题同模型实测后总结出的核心原则：

> **给前沿模型原子能力、平台硬事实和差的反例底线——永远不要用正向模板去限制它的上限。**

在 v1 版本里，我们写过 14 份正向参考 HTML 模板（约 192 KB），包含预设版式和固定色板。但同模型对比实测证明，**正向模板反而封死了上限**：不同题材容易撞衫，写死视频渲染路线甚至会让模型交出倾斜平面假 3D 地图和“会动的网页”。

在 v2 版本里，我们**直接删掉了全部 14 份正向模板 HTML（体量缩减 92%）**，新增 `artifact-video`，只留下三件事：
1. **原子能力与平台硬事实**（国内 GCJ-02 高德 vs 海外 WGS-84 Esri/OSRM 地图瓦片、Matter.js/Three.js、精灵图归一化脚本、免费多音色神经配音与词级时间戳、确定性 FFmpeg H.264/AAC 编码）。
2. **明确不可接受的差例底线**（含高频踩坑的“蓝色 SaaS 后台模板” AI slop 指纹、iOS 微信 WebView 15fps 陷阱、假 3D 地图/毛坯几何体视频红线）。
3. **交付前强制双端渲染目检**。

完整复盘文章、实测数据图、交互滑块对比与在线可玩/可播成品：**[怎么让 AI 做出能用的 Artifact](https://miulab.ai/artifacts/)**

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
cp -R miu-artifacts/skills/artifact-video ~/.agents/skills/
```

## 删掉正向模板之后：网页、游戏与 3D 视频三栖实测

松绑掉正向模板后，同一个模型在无模板约束下自主选出了最贴题材的技术路线：用 Metal GPU SDF 光线步进渲染 3D 硬件拆解、用真实连续 3D DEM 地形加 3D 站点标牌和晓伊配音做川西航拍、用自定义外滩霓虹屋顶美术做手机抓猫游戏：

![3D 硬件拆解视频、川西 3D 地形航拍视频、上海外滩深夜抓猫游戏](docs/showcase-v2-3modal.jpg)

- **在线播放 3D 视频与看完整复盘**：[miulab.ai/artifacts/#unshackled-zh](https://miulab.ai/artifacts/#unshackled-zh)
- **在线试玩游戏与互动页**：[《深夜抓猫猫》（外滩屋顶）↗](https://miulab.ai/artifacts/demos/zh/games/bund-cat/) · [《深夜聚会卡片局》↗](https://miulab.ai/artifacts/demos/zh/party-cards/) · [《合成大猫猫》↗](https://miulab.ai/artifacts/demos/zh/games/merge-cats/) · [《夜宵摊保卫战》↗](https://miulab.ai/artifacts/demos/zh/games/survivor/) · [《落日海岸公路》↗](https://miulab.ai/artifacts/demos/zh/games/coastal-drive/)

## 4 组真实网页改前 / 改后对比

下面每一组都是真实的页面对比，前后两版全部在线托管在 `miulab.ai`，可以直接点开操作和缩窄窗口对比：

### 1. 实物选购页（家用咖啡机）
- **改前**：首屏深色大封面、五个药丸导航、四个汇总框、两段铺垫废话，把实拍图挤到 1,191px 以下。
- **改后**：首屏直接出实拍图、价格、一优一缺、只看差异参数表与 3 年总成本计算器。
- **在线对比**：[打开改前版 ↗](https://miulab.ai/artifacts/demos/zh/espresso-before/) · [打开改后版 ↗](https://miulab.ai/artifacts/demos/zh/espresso-after/)

![咖啡机选购页改前与改后对比](docs/zh/compare-espresso.jpg)

### 2. 聚会请柬（30 岁冬夜小聚）
- **改前**：深绿底浮四张套娃圆角白卡、照片压角标、假红蜡封、按钮印着技术后缀 `(.ics)`。
- **改后**：一整张暖棉纸、细横线排版、无遮挡烛光晚餐图、直角「加入手机日历」按钮和下划线回执。
- **在线对比**：[打开改前版 ↗](https://miulab.ai/artifacts/demos/zh/invite-before/) · [打开改后版 ↗](https://miulab.ai/artifacts/demos/zh/invite-after/)

![冬夜请柬改前与改后对比](docs/zh/compare-invite.jpg)

### 3. 交互概念科普（Transformer Self-Attention）
- **改前**：顶栏假 macOS 三色圆点、彩色胶囊、嵌套实验室白框，滚一整屏还没见到图。
- **改后**：标题下两句话直接点词看注意力弧线，公式与矩阵计算收进默认折叠块。
- **在线对比**：[打开改前版 ↗](https://miulab.ai/artifacts/demos/zh/attention-before/) · [打开改后版 ↗](https://miulab.ai/artifacts/demos/zh/attention-after/)

![Self-Attention 交互科普改前与改后对比](docs/zh/compare-attention.jpg)

### 4. 交互财务模型（单 SKU 盈亏平衡沙盘）
- **改前**：黄色结论框与下方四张 KPI 卡把同一组数字念两遍，拖滑块时看不到下面的热力图。
- **改后**：KPI 只报一遍、左侧 10 个滑块与右侧瀑布图和敏感度热力矩阵同屏联动。
- **在线对比**：[打开改前版 ↗](https://miulab.ai/artifacts/demos/zh/pnl-before/) · [打开改后版 ↗](https://miulab.ai/artifacts/demos/zh/pnl-after/)

![单 SKU 财务模型改前与改后对比](docs/zh/compare-pnl.jpg)

## 文件一览

| Skill | 文件 | 内容 |
| --- | --- | --- |
| `artifact-page` | [`SKILL.md`](skills/artifact-page/SKILL.md) | 国内/海外双轨地图瓦片事实、WebP 压图、可选品牌色对比度规则、“蓝色 SaaS 后台模板”等差例底线、390px/1100px 渲染自检 |
| `artifact-game` | [`SKILL.md`](skills/artifact-game/SKILL.md) · [`sprite_normalize.py`](skills/artifact-game/scripts/sprite_normalize.py) | Matter.js 2D、Three.js 3D WebGL、精灵九宫格归一化与锚点锁定脚本、iOS WebView 60fps 与触控状态红线 |
| `artifact-video` | [`SKILL.md`](skills/artifact-video/SKILL.md) | 免费神经配音与词级时间戳（`edge-tts`）、确定性逐帧录制 + H.264/AAC/-16 LUFS 编码、自选渲染引擎（HTML/GSAP、Metal GPU、3D DEM）与差片底线 |

## 开源协议

[MIT](LICENSE)
