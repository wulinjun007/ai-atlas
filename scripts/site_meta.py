"""Site identity, taxonomy, starter kits and the four-step atlas method."""

BRAND = "AI ATLAS"
BRAND_CN = "全球 AI 精品图鉴"
OWNER = "wulinjun007"
REPO_NAME = "ai-atlas"
GITHUB_REPO = f"https://github.com/{OWNER}/{REPO_NAME}"
SITE_URL = f"https://{OWNER}.github.io/{REPO_NAME}/"
REFERENCE_URL = "https://wulinjun007.github.io/linjun-blog/"
UPDATED = "2026-12-27"

TAGLINE = "把全球 AI 精品，收进一张可以逛的星图。"
DESCRIPTION = (
    "AI ATLAS 精选全球 302 个 AI 网站、模型、Skill、自动化工作流、MCP、CLI 与排行榜，"
    "每个条目都有真实截图、中文导语、亮点与使用建议。"
)

# Rotating words in the hero headline: 用 [一张星图] 探索 AI 世界
HERO_WORDS = [
    {"word": "一张星图", "material": "glass"},
    {"word": "模型", "material": "chrome"},
    {"word": "Skill", "material": "gold"},
    {"word": "工作流", "material": "prism"},
    {"word": "MCP", "material": "matrix"},
    {"word": "CLI", "material": "chrome"},
    {"word": "榜单", "material": "gold"},
    {"word": "宝藏", "material": "prism"},
]

CATS = [
    {
        "id": "nav",
        "num": "01",
        "name": "导航与发现",
        "en": "NAVIGATE",
        "accent": "#4F8BFF",
        "icon": "compass",
        "tagline": "先找到入口，再谈效率",
        "desc": "从综合目录、中文导航到每日通讯，把全球 AI 的新工具与新动态装进你的信息流。",
        "subs": ["综合目录", "中文导航", "新品与趋势", "资讯与通讯", "资讯与社区"],
    },
    {
        "id": "models",
        "num": "02",
        "name": "模型与实验室",
        "en": "MODELS",
        "accent": "#8B5CF6",
        "icon": "spark",
        "tagline": "看清谁在造大脑，谁在卖水电",
        "desc": "前沿实验室、国产力量、通用助手、模型社区与推理云，一张图看清大模型供给侧。",
        "subs": ["前沿实验室", "中国力量", "通用助手", "模型社区与枢纽", "推理与 API 云"],
    },
    {
        "id": "skills",
        "num": "03",
        "name": "AI Skill",
        "en": "SKILLS",
        "accent": "#E5A92B",
        "icon": "layers",
        "tagline": "给智能体装上一套可复用的手艺",
        "desc": "从技能市场、官方技能库到工程方法论与设计品味，让 Agent 按你的方式做事。",
        "subs": ["Skill 市场", "官方技能库", "方法论与工程", "设计与前端", "提示词与规范"],
    },
    {
        "id": "workflow",
        "num": "04",
        "name": "自动化工作流",
        "en": "WORKFLOWS",
        "accent": "#1F9D73",
        "icon": "flow",
        "tagline": "把重复的事交给画布和后台 Agent",
        "desc": "从 n8n、Dify、Coze 到 Temporal 与开发者编排器，覆盖无代码到生产级工作流。",
        "subs": ["可视化编排", "AI Agent 工作流", "开源自动化", "开发者工作流", "企业自动化"],
    },
    {
        "id": "mcp",
        "num": "05",
        "name": "MCP 生态",
        "en": "MCP",
        "accent": "#E14D86",
        "icon": "plug",
        "tagline": "让模型真正接上工具和数据",
        "desc": "官方规范、注册表与目录、高信号服务器、开发框架与调试工具，一次理清 MCP 全链路。",
        "subs": ["官方与规范", "注册表与目录", "官方与热门服务器", "开发框架与 SDK"],
    },
    {
        "id": "cli",
        "num": "06",
        "name": "CLI 与编程智能体",
        "en": "CLI & AGENTS",
        "accent": "#0EA5E9",
        "icon": "terminal",
        "tagline": "从终端到云端，把任务派给 Agent",
        "desc": "终端智能体、AI IDE、云端异步 Agent、多模型增强工具与开源 Agent 框架的完整图谱。",
        "subs": ["终端智能体", "AI IDE 与工作台", "云端与异步 Agent", "多模型与增强工具", "开源 Agent 与框架"],
    },
    {
        "id": "rank",
        "num": "07",
        "name": "排行榜与基准",
        "en": "LEADERBOARDS",
        "accent": "#F97316",
        "icon": "chart",
        "tagline": "别被单张榜单带节奏",
        "desc": "人类偏好、编程与终端、多模态、中文榜单、真实用量与评测机构，交叉验证再做决定。",
        "subs": ["综合与人类偏好", "编程与终端", "多模态与设计", "中文与区域榜单", "趋势与社区信号", "评测机构与研究"],
    },
    {
        "id": "more",
        "num": "08",
        "name": "隐藏宝藏",
        "en": "HIDDEN GEMS",
        "accent": "#C026D3",
        "icon": "gem",
        "tagline": "那些你还没想到，但会天天用到的",
        "desc": "视觉创作、搜索研究、浏览器 Agent、应用生成、RAG、评测、本地推理、办公、机器人与安全。",
        "subs": [
            "图像与设计", "视频与音频", "AI 搜索与研究", "浏览器与电脑操作", "应用生成",
            "数据与 RAG", "评测与可观测", "本地与推理", "学习与社区", "办公与效率",
            "机器人与硬件", "安全与检测",
        ],
    },
]

# 四条精选起步路线 — editor-curated stacks that mix categories.
KITS = [
    {
        "id": "coding",
        "name": "编程智能体工作台",
        "tagline": "把终端变成一支工程小队",
        "desc": "主 Agent + 模型切换 + 文档与浏览器 MCP + 方法论技能 + 用量统计，一套能直接开工的组合。",
        "accent": "#0EA5E9",
        "items": ["claude-code", "opencode", "cc-switch", "context7", "playwright-mcp", "skills-sh", "superpowers", "ccusage"],
    },
    {
        "id": "automation",
        "name": "自动化工作流",
        "tagline": "把重复流程交给画布和后台 Agent",
        "desc": "先用 n8n / Dify / Coze 把流程画出来，再用抓取、数据、评测与多模型路由补齐生产环节。",
        "accent": "#1F9D73",
        "items": ["n8n", "dify", "coze", "firecrawl", "sim", "supabase", "langfuse", "openrouter"],
    },
    {
        "id": "creative",
        "name": "多模态创作流",
        "tagline": "从一句提示词到可发布的图、视频与声音",
        "desc": "通用助手做策划，图像与视频模型出素材，语音与音乐模型补声音，再进节点工作台批量化。",
        "accent": "#E5A92B",
        "items": ["gemini", "midjourney", "jimeng", "kling", "runway", "suno", "elevenlabs", "comfyui"],
    },
    {
        "id": "research",
        "name": "选型与情报",
        "tagline": "不被单张榜单带节奏",
        "desc": "人类偏好、独立评测、真实编程任务、终端 Agent 与真实用量五个视角交叉，再决定押注哪个模型。",
        "accent": "#F97316",
        "items": ["arena", "artificial-analysis", "swe-bench", "terminal-bench", "openrouter-rankings", "aicpb"],
    },
]

# 四步方法 — echoes the reference blog's numbered hairline steps.
METHOD = [
    {
        "num": "01",
        "key": "discover",
        "title": "发现",
        "subtitle": "从信息流里找到线索",
        "desc": "先用目录和通讯知道“世界上有什么”，再决定哪些值得花时间。",
        "links": ["futurepedia", "tldr-ai", "producthunt"],
        "cat": "nav",
    },
    {
        "num": "02",
        "key": "choose",
        "title": "选型",
        "subtitle": "用多张榜单交叉验证",
        "desc": "人类偏好、真实任务与调用量各看一面，别让一张榜单替你做决定。",
        "links": ["arena", "artificial-analysis", "swe-bench"],
        "cat": "rank",
    },
    {
        "num": "03",
        "key": "assemble",
        "title": "组装",
        "subtitle": "把 Skill、MCP 与工作流接起来",
        "desc": "技能决定 Agent 怎么做，MCP 决定它能碰到什么，工作流决定何时触发。",
        "links": ["skills-sh", "mcp-registry", "n8n"],
        "cat": "mcp",
    },
    {
        "num": "04",
        "key": "ship",
        "title": "交付",
        "subtitle": "让 CLI 与创作工具把事做完",
        "desc": "把流程交给终端 Agent 或创作工具，验证结果、沉淀规范，再迭代下一轮。",
        "links": ["claude-code", "opencode", "jimeng"],
        "cat": "cli",
    },
]

# 编辑精选 — big bento on the homepage.
FEATURED = ["n8n", "claude-code", "skills-sh"]

# 首页“再逛逛”预览
HOME_PREVIEW = [
    "opencode", "huggingface", "mcp-registry", "arena",
    "dify", "midjourney", "openclaw", "playwright-mcp",
    "deepseek-harness", "elevenlabs", "firecrawl", "gemini-notebook",
]

# 首页“隐藏宝藏”横向轨道
HOME_GEMS = [
    "gemini-notebook", "browser-use", "screenpipe", "suno",
    "comfyui", "xiaozhi-esp32", "napkin-ai", "garak",
]


def cat_by_id(cid: str):
    return next((c for c in CATS if c["id"] == cid), None)
