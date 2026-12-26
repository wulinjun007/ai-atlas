# AI ATLAS · 全球 AI 精品图鉴

一张可以逛、可以筛、可以收藏的 AI 全景星图：聚合全球 **302 个** AI 导航、模型、Skill、自动化工作流、MCP、CLI、排行榜与隐藏宝藏网站，每个坐标都有**预览图、中文导语、三个亮点、适合人群与一条上手建议**。

**线上地址**：[https://wulinjun007.github.io/ai-atlas/](https://wulinjun007.github.io/ai-atlas/)

![AI ATLAS 预览](assets/img/og.png)

## 八大星区

| 星区 | 数量 | 子类 | 代表坐标 |
| --- | ---: | --- | --- |
| 01 导航与发现 | 24 | 综合目录 / 中文导航 / 新品与趋势 / 资讯与通讯 / 资讯与社区 | Futurepedia、Product Hunt、TLDR AI、AI 工具集、WaytoAGI |
| 02 模型与实验室 | 40 | 前沿实验室 / 中国力量 / 通用助手 / 模型社区与枢纽 / 推理与 API 云 | OpenAI、Anthropic、DeepSeek、Qwen、Kimi、ChatGPT、Claude、Hugging Face、OpenRouter |
| 03 AI Skill | 31 | Skill 市场 / 官方技能库 / 方法论与工程 / 设计与前端 / 提示词与规范 | skills.sh、Agent Skills 规范、Claude Plugins、Superpowers、Matt Pocock Skills、UI/UX Pro Max |
| 04 自动化工作流 | 29 | 可视化编排 / AI Agent 工作流 / 开源自动化 / 开发者工作流 / 企业自动化 | n8n、Dify、扣子 Coze、Make、Zapier、Langflow、Activepieces、Temporal、Workato |
| 05 MCP 生态 | 34 | 官方与规范 / 注册表与目录 / 官方与热门服务器 / 开发框架与 SDK | MCP 官网、Official MCP Registry、Glama、GitHub MCP Server、Playwright MCP、Context7、FastMCP |
| 06 CLI 与编程智能体 | 40 | 终端智能体 / AI IDE 与工作台 / 云端与异步 Agent / 多模型与增强工具 / 开源 Agent 与框架 | Claude Code、OpenAI Codex、OpenCode、Google Antigravity、Cursor、Cline、Devin、CC Switch、OpenClaw、DeepSeek Harness |
| 07 排行榜与基准 | 24 | 综合与人类偏好 / 编程与终端 / 多模态与设计 / 中文与区域榜单 / 趋势与社区信号 / 评测机构与研究 | Arena、Artificial Analysis、SWE-bench、Terminal-Bench、LiveBench、AICPB、OpenCompass、Epoch AI |
| 08 隐藏宝藏 | 80 | 图像与设计 / 视频与音频 / AI 搜索与研究 / 浏览器与电脑操作 / 应用生成 / 数据与 RAG / 评测与可观测 / 本地与推理 / 学习与社区 / 办公与效率 / 机器人与硬件 / 安全与检测 | Midjourney、Runway、可灵、Suno、Gemini Notebook、Browser Use、Lovable、Firecrawl、Langfuse、Ollama、小智 AI、garak |

合计 **302 个坐标 / 8 大星区 / 47 个子类 / 285 张实拍截图或官方预览图**。

## 页面与功能

- **首页 `index.html`**：深空星野 + 点阵地平线画布首屏、轮换关键词、八大星区星图卡片、四步使用法（发现 → 选型 → 组装 → 交付）、四条精选起步路线、编辑精选 Bento、图鉴预览与“隐藏宝藏”横向轨道。
- **全部图鉴 `explore.html`**：关键词搜索、按星区 / 子类 / 类型 / 价格 / 地区筛选、Star / 名称排序、网格与列表视图切换、分页加载、只看收藏；所有筛选条件写入 URL，可直接分享深链（如 `explore.html?cat=mcp&sub=官方与热门服务器`）。
- **图鉴详情 `item.html?id=<slug>`**：浏览器窗口式大图、为什么收录、三个亮点、适合人群、上手建议、快速信息卡、直达官网 / GitHub / 收藏 / 复制链接、同星区推荐、上一个 / 下一个。
- **关于 `about.html`**：分类逻辑、整理与核验方法、图片与数据来源、已知局限、设计致谢与提交入口。
- **站内搜索 `⌘K / Ctrl+K / /`**：按名称、场景、子类、星区、英文别名与说明加权检索，支持键盘上下选择与回车打开。
- **收藏**：卡片与详情页均可收藏，`localStorage` 本地保存；`explore.html?fav=1` 查看收藏夹。
- **深 / 浅主题**：默认深色，可切换跟随系统 / 浅色 / 深色，导航、图鉴卡片、详情页与页脚完整适配。
- **响应式与可访问性**：桌面 / 平板 / 390px 手机端实测，无横向溢出；支持 `prefers-reduced-motion`、键盘操作与跳转到主内容。
- **零第三方请求**：字体、样式、脚本与图片全部本地化；无统计脚本、无外部字体、无账号系统。

## 视觉素材说明

| 类型 | 数量 | 来源 |
| --- | ---: | --- |
| 真实首页截图 | 214 | 2026-12 本机 Chrome 无头浏览器采集（1280×800 裁切 16:10）；其中 114 张沿用同作者 [ai-top1000](https://github.com/wulinjun007/ai-top1000) 项目的实拍并重新核对了地址与产品现状 |
| GitHub 仓库卡片 | 62 | GitHub 官方 Open Graph 社交预览图 |
| 官网社交预览图 | 9 | 官网公开的 `og:image` / `twitter:image`，以及 1 张 Hugging Face 官方预览图 |
| 原创 SVG 封面 | 17 | 被 Cloudflare / 登录墙拦截的站点使用按星区配色脚本生成的星图封面，不冒充实拍 |
| **合计** | **302** | 其中 285 张为实拍截图或官方预览图，17 张为明确标注的原创封面 |

每张图片的具体来源、类型与采集日期都写在 `data/assets.json` 与详情页截图下方。所有截图、标识与预览图版权归原站所有，仅用于索引、介绍与评论；如权利人希望移除，请提 Issue。

## 技术

纯静态 HTML / CSS / JS，无构建步骤、无运行时依赖，直接由 GitHub Pages 从 `main` 分支根目录提供（`.nojekyll` 已就位，所有资源使用相对路径，可部署在任意子路径）。

- 设计系统沿用 [wulinjun007/linjun-blog](https://github.com/wulinjun007/linjun-blog)（MIT）：`assets/css/base.css`、`v2.css`、`hero.css` 与自托管 Roboto Variable 字体；`assets/css/atlas.css` 为本站新增的星区卡片、路线、图鉴、详情与关于页样式。
- `assets/js/atlas.js`：主题、收藏、数据加载、卡片渲染、⌘K 搜索、导航 / 星区菜单 / 抽屉、滚动标尺与悬浮按钮；`hero.js`：首屏 Canvas 星野与点阵地平线；`home.js` / `explore.js` / `item.js` 为页面渲染器。
- `data/items.json`：全站唯一内容源（302 条，每条含简介、为什么收录、3 个亮点、3 个适合人群、上手建议、价格、地区、Star 等）。
- `data/assets.json`：图片清单（类型、来源、版权说明）；`data/stars.json`：GitHub Star 快照。
- `scripts/`：内容与页面生成脚本（见下）。

## 目录结构

```text
ai-atlas/
├── index.html / explore.html / item.html / about.html / 404.html
├── data/
│   ├── items.json          # 302 个坐标的结构化数据
│   ├── assets.json         # 图片类型、来源与版权标注
│   └── stars.json          # GitHub Star 快照（2026-12-27）
├── assets/
│   ├── css/                # base.css + v2.css + hero.css（博客设计系统）+ atlas.css
│   ├── js/                 # atlas.js / hero.js / home.js / explore.js / item.js
│   ├── fonts/              # Roboto Variable（自托管）
│   ├── img/                # logo、favicon、og.png
│   ├── shots/              # 800×500 + 400×250 WebP 截图 / 官方卡片
│   └── covers/             # 原创 SVG 封面（17 张）
├── scripts/
│   ├── catalog_parts/      # 按星区拆分的内容源（Python）
│   ├── site_meta.py        # 站名、星区、路线、四步法、首页精选
│   ├── build_data.py       # 内容源 + Star → data/items.json
│   ├── fetch_stars.py      # 通过 gh api 刷新 data/stars.json
│   ├── build_assets.py     # 图片采集 / 裁切 / 封面生成 → data/assets.json
│   ├── capture_shots.mjs   # Playwright 截图脚本
│   ├── build_pages.py      # 生成 HTML、sitemap.xml、robots.txt、llms.txt
│   └── og.html             # 社交分享图源文件（1200×630）
├── sitemap.xml / robots.txt / llms.txt / .nojekyll
├── README.md / LICENSE / .gitignore
```

## 本地预览

无需安装依赖，直接起一个静态服务器：

```sh
python3 -m http.server 8080
# 打开 http://127.0.0.1:8080/
```

## 修改内容

1. 在 `scripts/catalog_parts/<星区>.py` 中增删条目（`slug` 唯一，字段说明见 `_base.py`）。
2. 运行：

```sh
python3 scripts/build_data.py     # 重新生成 data/items.json（会校验引用与重复）
python3 scripts/fetch_stars.py    # 可选：刷新 GitHub Star（需要 gh CLI 已登录）
python3 scripts/build_data.py
python3 scripts/build_pages.py    # 重新生成所有 HTML / sitemap / llms.txt
```

3. 新增条目需要配图时，把截图放进 `data/` 流程或直接修改 `data/assets.json` 指向 `assets/shots/<slug>.webp` 与 `.400.webp`（800×500 / 400×250）；未配图的条目会自动回退到 `assets/covers/<slug>.svg`。重新运行 `FORCE_ASSETS=1 python3 scripts/build_assets.py` 可按优先级（既有截图 → 实拍截图 → GitHub 卡片 → 官网社交图 → 原创封面）重建全部图片。

## 部署

GitHub Pages 从 `main` 分支根目录直接发布。更新内容后推送即可：

```sh
git add -A && git commit -m "content: ..." && git push
```

## 已知局限

- AI 产品变化很快：价格、额度、收购与停服可能变化，链接与截图核验于 **2026-12-27**，请以官网为准。
- 榜单只收录入口与阅读方法，不固化名次。
- “精选”是编辑判断，不是官方排名；Star 只作热度参考。
- 被 Cloudflare、登录墙或地区限制拦截的 17 个条目使用原创封面并明确标注。

## 许可与致谢

- 代码与原创内容：[MIT](LICENSE)
- 设计语言：[wulinjun007/linjun-blog](https://github.com/wulinjun007/linjun-blog)（MIT）· [在线预览](https://wulinjun007.github.io/linjun-blog/)
- 部分截图沿用同作者 [wulinjun007/ai-top1000](https://github.com/wulinjun007/ai-top1000) 并重新核验
- 字体：Roboto Variable（SIL Open Font License 1.1），本地自托管
