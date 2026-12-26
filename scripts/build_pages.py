#!/usr/bin/env python3
"""Generate every static HTML page, sitemap, robots.txt and llms.txt for AI ATLAS."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import site_meta as meta  # noqa: E402

DATA = json.loads((ROOT / "data" / "items.json").read_text(encoding="utf-8"))
STATS = DATA["stats"]
CATS = DATA["cats"]
SITE = meta.SITE_URL.rstrip("/")
TOTAL = STATS["total"]

THEME_BOOT = """<script>(function(){try{var t=localStorage.getItem("atlas_theme")||"dark";var d=t==="system"?(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"):t;var r=document.documentElement;r.setAttribute("data-theme-pref",t);r.setAttribute("data-v2-theme",d);}catch(e){}})();</script>"""

THEME_SEGMENTED = """<div class="v2-segmented v2-theme-segmented-control" data-theme-control role="group" aria-label="切换外观主题">
  <span class="v2-segmented__indicator" aria-hidden="true"></span>
  <button type="button" class="v2-segmented__btn" data-value="system" data-selected="false" aria-label="跟随系统" title="跟随系统"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4" stroke-linecap="round"/></svg></button>
  <button type="button" class="v2-segmented__btn" data-value="light" data-selected="false" aria-label="浅色模式" title="浅色模式"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2.5M12 19.5V22M4.93 4.93l1.77 1.77M17.3 17.3l1.77 1.77M2 12h2.5M19.5 12H22M4.93 19.07l1.77-1.77M17.3 6.7l1.77-1.77" stroke-linecap="round"/></svg></button>
  <button type="button" class="v2-segmented__btn" data-value="dark" data-selected="true" aria-label="深色模式" title="深色模式"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a6.8 6.8 0 0 0 10.5 10.5Z" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
</div>"""


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;").replace("'", "&#39;"))


def head(title, desc, page_slug="", scripts=(), jsonld=None):
    canonical = SITE + "/" + (page_slug.lstrip("/") if page_slug else "")
    og_img = SITE + "/assets/img/og.png"
    ld = ""
    if jsonld is not None:
        ld = '\n<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    script_tags = "\n".join(f'<script src="{s}" defer></script>' for s in scripts)
    return f"""<!DOCTYPE html>
<html lang="zh-CN" data-scheme="v2" data-v2-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#090a0e">
<meta name="author" content="{meta.OWNER}">
<link rel="canonical" href="{esc(canonical)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AI ATLAS · 全球 AI 精品图鉴">
<meta property="og:locale" content="zh_CN">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{esc(og_img)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{esc(og_img)}">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/logo.svg">
<link rel="preload" href="assets/fonts/roboto-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/base.css">
<link rel="stylesheet" href="assets/css/v2.css">
<link rel="stylesheet" href="assets/css/hero.css">
<link rel="stylesheet" href="assets/css/atlas.css">
{THEME_BOOT}{ld}
{script_tags}
</head>"""


def header(active=""):
    def cur(page):
        return " v2-nav__item--current" if active == page else ""

    mega_blocks = []
    for cat in CATS:
        links = "".join(
            f'<a href="explore.html?cat={cat["id"]}&amp;sub={quote(s["name"])}" tabindex="-1"><span>{esc(s["name"])}</span><span>{s["count"]}</span></a>'
            for s in cat["subs"][:5]
        )
        mega_blocks.append(
            f'<div class="atlas-mega-block" style="--accent:{cat["accent"]}">'
            f'<div class="atlas-mega-block__head"><a href="explore.html?cat={cat["id"]}" class="atlas-mega-block__title" tabindex="-1"><i></i>{esc(cat["name"])}</a><span class="atlas-mega-block__count">{cat["num"]} · {cat["count"]}</span></div>'
            f'<div class="atlas-mega-block__links">{links}</div>'
            f'<a class="atlas-mega-block__all" href="explore.html?cat={cat["id"]}" tabindex="-1">全部 {cat["count"]} 个坐标 <span aria-hidden="true">→</span></a>'
            f'</div>'
        )
    drawer_cats = "".join(
        f'<a href="explore.html?cat={cat["id"]}" style="--link-i:{i + 3}"><span><i class="a-dot" style="display:inline-block;margin-right:8px;--accent:{cat["accent"]}"></i>{esc(cat["name"])} · {cat["count"]}</span><span class="v2-drawer__link-arrow" aria-hidden="true">→</span></a>'
        for i, cat in enumerate(CATS)
    )
    return f"""<a class="v2-sr-only" href="#main">跳到主要内容</a>
<header id="siteHeader" class="v2-nav">
  <nav class="v2-nav__content" aria-label="主导航">
    <div class="v2-nav__brand">
      <a href="index.html" class="v2-nav__logo" aria-label="AI ATLAS 首页">
        <span class="v2-nav__logo-mark" aria-hidden="true"><img src="assets/img/logo.svg" width="30" height="30" alt=""></span>
        <span class="v2-nav__logo-wordmark">AI ATLAS</span>
      </a>
    </div>
    <div class="v2-nav__menu" id="navMenu">
      <span class="v2-nav__hover-pill" aria-hidden="true" data-visible="false"></span>
      <a href="index.html" class="v2-nav__item{cur("home")}">首页</a>
      <a href="explore.html" class="v2-nav__item{cur("explore")}">图鉴</a>
      <div class="v2-nav__menu-item">
        <button type="button" class="v2-nav__item" id="megaTrigger" aria-expanded="false" aria-controls="navMega">
          <span>星区</span>
          <span class="v2-nav__chevron" aria-hidden="true"><svg width="8" height="5" viewBox="0 0 8 5" fill="none"><path d="M1 1L4 4L7 1" stroke="currentColor" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
        </button>
      </div>
      <a href="index.html#routes" class="v2-nav__item">路线</a>
      <a href="about.html" class="v2-nav__item{cur("about")}">关于</a>
    </div>
    <div class="v2-nav__controls">
      <a href="explore.html?fav=1" class="v2-nav__search-btn v2-nav__fav-btn" aria-label="我的收藏" title="我的收藏">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" aria-hidden="true"><path d="M12 20.3 4.7 13a4.7 4.7 0 0 1 6.7-6.6l.6.6.6-.6A4.7 4.7 0 0 1 19.3 13L12 20.3Z" stroke-linejoin="round"/></svg>
        <span data-fav-count hidden>0</span>
      </a>
      <button type="button" class="v2-nav__search-btn" data-search-open aria-label="搜索全部图鉴">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5" stroke-linecap="round"/></svg>
        <span class="v2-nav__search-kbd">⌘K</span>
      </button>
      <button type="button" class="v2-nav__mobile-toggle" id="mobileToggle" aria-label="打开导航菜单" aria-expanded="false"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke-linecap="round"/></svg></button>
    </div>
  </nav>
</header>

<button type="button" class="v2-mega-backdrop" id="megaBackdrop" data-open="false" tabindex="-1" aria-hidden="true" aria-label="关闭星区菜单"></button>
<div id="navMega" class="v2-mega-popover" data-open="false" aria-hidden="true" role="region" aria-label="星区导航">
  <div class="v2-mega-popover__inner">
    <div class="atlas-mega-grid">{"".join(mega_blocks)}</div>
    <div class="v2-mega-footer">
      <a href="explore.html" class="v2-mega-footer__link" tabindex="-1"><span>浏览全部 {TOTAL} 个坐标（带截图与筛选）</span><span aria-hidden="true">→</span></a>
      <a href="{meta.GITHUB_REPO}" target="_blank" rel="noopener noreferrer" class="v2-mega-footer__link" tabindex="-1"><span>GitHub</span><span aria-hidden="true">↗</span></a>
    </div>
  </div>
</div>

<button type="button" class="v2-drawer-backdrop" id="drawerBackdrop" data-open="false" tabindex="-1" aria-hidden="true" aria-label="关闭导航抽屉"></button>
<div class="v2-drawer" id="navDrawer" data-open="false" aria-hidden="true" role="dialog" aria-modal="true" aria-label="移动端导航">
  <div class="v2-drawer__header">
    <div class="v2-drawer__brand"><span class="v2-nav__logo-mark" aria-hidden="true"><img src="assets/img/logo.svg" width="30" height="30" alt=""></span><strong>AI ATLAS</strong></div>
    <button type="button" class="v2-drawer__close" id="drawerClose" aria-label="关闭菜单"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18" stroke-linecap="round"/></svg></button>
  </div>
  <button type="button" class="v2-drawer__search" data-search-open><span>搜索全部 {TOTAL} 个坐标</span><kbd>⌘K</kbd></button>
  <nav class="v2-drawer__links" aria-label="页面导航">
    <a href="index.html" style="--link-i:0"><span>首页</span><span class="v2-drawer__link-arrow" aria-hidden="true">→</span></a>
    <a href="explore.html" style="--link-i:1"><span>全部图鉴 · {TOTAL}</span><span class="v2-drawer__link-arrow" aria-hidden="true">→</span></a>
    <a href="index.html#routes" style="--link-i:2"><span>四条精选路线</span><span class="v2-drawer__link-arrow" aria-hidden="true">→</span></a>
    {drawer_cats}
    <a href="explore.html?fav=1" style="--link-i:12"><span>我的收藏</span><span class="v2-drawer__link-arrow" aria-hidden="true">→</span></a>
    <a href="about.html" style="--link-i:13"><span>关于这份图鉴</span><span class="v2-drawer__link-arrow" aria-hidden="true">→</span></a>
  </nav>
  <div class="v2-drawer__footer">
    <span class="v2-drawer__footer-label">外观主题</span>
    {THEME_SEGMENTED}
  </div>
</div>"""


def overlays():
    return f"""<div class="v2-scroll-indicator" data-visible="false" data-interactive="false" style="--v2-scroll-progress:0">
  <div class="v2-scroll-indicator__track" role="slider" aria-label="页面滚动位置" aria-orientation="vertical" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" tabindex="0"></div>
  <span class="v2-scroll-indicator__pct" aria-hidden="true">0%</span>
</div>
<div class="v2-floating-actions">
  <button type="button" class="v2-float-btn" id="floatSearch" aria-label="搜索全站" title="搜索（⌘K）">
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5" stroke-linecap="round"/></svg>
    <span class="v2-float-btn__label">搜索</span>
  </button>
  <button type="button" class="v2-float-btn v2-float-btn--top" id="floatTop" data-visible="false" aria-label="回到顶部">
    <svg class="v2-float-btn__ring" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="21" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round"/></svg>
    <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" aria-hidden="true"><path d="M12 18V6M6.5 11.5 12 6l5.5 5.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <span class="v2-float-btn__label">回到顶部</span>
  </button>
</div>
<div class="search-backdrop" id="searchModal" hidden>
  <div class="search-modal" role="dialog" aria-modal="true" aria-label="站内搜索">
    <div class="search-input-row">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" class="search-input-icon" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5" stroke-linecap="round"/></svg>
      <input id="searchInput" type="search" aria-label="搜索全部 AI 坐标" placeholder="搜索名称、场景、星区或关键词，例如 MCP、工作流、视频…" autocomplete="off" spellcheck="false">
      <button type="button" class="search-clear-btn" id="searchClear" aria-label="清空搜索词">×</button>
      <button type="button" class="search-esc-btn" id="searchEsc">ESC</button>
    </div>
    <div class="search-results" id="searchResults" aria-live="polite"></div>
    <div class="search-modal-foot" aria-hidden="true">
      <span id="searchFootCount">编辑精选 · 输入关键词开始搜索</span>
      <span>↑↓ 选择 · ↵ 打开 · ESC 关闭</span>
    </div>
  </div>
</div>"""


def footer():
    cat_links = "".join(
        f'<li><a href="explore.html?cat={c["id"]}" class="v2-footer__link">{esc(c["name"])} · {c["count"]}</a></li>'
        for c in CATS[:5]
    )
    return f"""<footer class="v2-footer">
  <div class="v2-footer__content">
    <div class="v2-footer__main">
      <div class="v2-footer__brand">
        <div class="v2-footer__brand-copy">
          <a href="index.html" class="v2-footer__logo" aria-label="AI ATLAS 首页">
            <span class="v2-nav__logo-mark" aria-hidden="true"><img src="assets/img/logo.svg" width="30" height="30" alt=""></span>
            <span class="v2-footer__logo-text">AI ATLAS</span>
          </a>
          <p>把全球 AI 精品，收进一张可以逛的星图。</p>
          <span class="v2-footer__copy-note">© 2026 AI ATLAS · 数据核验于 {meta.UPDATED} · 设计语言沿用自 <a href="{meta.REFERENCE_URL}" target="_blank" rel="noopener noreferrer">LINJUN 的博客</a></span>
        </div>
      </div>
      <div class="v2-footer__navigation">
        <div class="v2-footer__link-group">
          <h2>浏览</h2>
          <ul>
            <li><a href="index.html" class="v2-footer__link">首页</a></li>
            <li><a href="explore.html" class="v2-footer__link">全部图鉴 · {TOTAL}</a></li>
            <li><a href="index.html#routes" class="v2-footer__link">四条精选路线</a></li>
            {cat_links}
            <li><a href="explore.html?fav=1" class="v2-footer__link">我的收藏</a></li>
          </ul>
        </div>
        <div class="v2-footer__link-group">
          <h2>关于</h2>
          <ul>
            <li><a href="about.html" class="v2-footer__link">关于这份图鉴</a></li>
            <li><a href="about.html#method" class="v2-footer__link">整理方法</a></li>
            <li><a href="{meta.GITHUB_REPO}/issues/new" target="_blank" rel="noopener noreferrer" class="v2-footer__link">提交遗漏或纠错 ↗</a></li>
            <li><a href="{meta.GITHUB_REPO}" target="_blank" rel="noopener noreferrer" class="v2-footer__link">GitHub 仓库 ↗</a></li>
            <li><a href="{meta.REFERENCE_URL}" target="_blank" rel="noopener noreferrer" class="v2-footer__link">吴林骏的博客 ↗</a></li>
          </ul>
        </div>
        <div class="v2-footer__link-group">
          <h2>索引</h2>
          <ul>
            <li><a href="data/items.json" class="v2-footer__link">items.json</a></li>
            <li><a href="llms.txt" class="v2-footer__link">llms.txt</a></li>
            <li><a href="sitemap.xml" class="v2-footer__link">sitemap.xml</a></li>
            <li><a href="explore.html?cat=rank" class="v2-footer__link">排行榜与基准</a></li>
            <li><a href="explore.html?cat=more" class="v2-footer__link">隐藏宝藏</a></li>
            <li><a href="{meta.SITE_URL}" class="v2-footer__link">本站永久地址</a></li>
          </ul>
        </div>
      </div>
    </div>
    <div class="v2-footer__bottom">
      {THEME_SEGMENTED}
      <div class="v2-footer__socials">
        <a href="{meta.GITHUB_REPO}" target="_blank" rel="noopener noreferrer" class="v2-footer__social-link" aria-label="GitHub 仓库" title="GitHub 仓库"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C6.48 2 2 6.58 2 12.26c0 4.54 2.87 8.39 6.84 9.75.5.09.68-.22.68-.49 0-.24-.01-.88-.01-1.72-2.78.62-3.37-1.37-3.37-1.37-.45-1.18-1.11-1.5-1.11-1.5-.91-.64.07-.63.07-.63 1 .07 1.53 1.06 1.53 1.06.89 1.56 2.34 1.11 2.91.85.09-.66.35-1.11.63-1.37-2.22-.26-4.55-1.14-4.55-5.08 0-1.12.39-2.04 1.03-2.76-.1-.26-.45-1.3.1-2.71 0 0 .84-.28 2.75 1.05A9.38 9.38 0 0 1 12 6.84c.85 0 1.71.12 2.51.35 1.91-1.33 2.75-1.05 2.75-1.05.55 1.41.2 2.45.1 2.71.64.72 1.03 1.64 1.03 2.76 0 3.95-2.34 4.82-4.57 5.07.36.32.68.94.68 1.9 0 1.37-.01 2.48-.01 2.82 0 .27.18.59.69.49A10.02 10.02 0 0 0 22 12.26C22 6.58 17.52 2 12 2Z"/></svg></a>
        <a href="{meta.REFERENCE_URL}" target="_blank" rel="noopener noreferrer" class="v2-footer__social-link" aria-label="吴林骏的博客" title="吴林骏的博客"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true"><path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 0-3 3V4Z" stroke-linejoin="round"/><path d="M8 9h7M8 13h5" stroke-linecap="round"/></svg></a>
        <a href="explore.html" class="v2-footer__social-link" aria-label="全部图鉴" title="全部图鉴"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true"><rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/></svg></a>
      </div>
    </div>
    <div class="v2-footer__wordmark-banner" aria-hidden="true">
      <svg viewBox="0 0 1200 190" class="v2-footer__wordmark-svg" preserveAspectRatio="xMidYMid meet">
        <text class="v2-footer__wordmark-path" x="600" y="152" text-anchor="middle" textLength="1080" lengthAdjust="spacingAndGlyphs">AI ATLAS</text>
        <circle class="v2-footer__wordmark-dot" cx="1168" cy="158" r="14"></circle>
      </svg>
    </div>
  </div>
</footer>"""


def skeleton_cards(n, cls="a-skel"):
    return "".join(f'<div class="{cls}" aria-hidden="true"></div>' for _ in range(n))


# ---------------------------------------------------------------------------
# index.html
# ---------------------------------------------------------------------------
def build_index():
    title = f"AI ATLAS · 全球 AI 精品图鉴 — {TOTAL} 个值得打开的 AI 网站、模型、Skill、工作流、MCP 与 CLI"
    desc = meta.DESCRIPTION
    words = meta.HERO_WORDS
    keyword_spans = "".join(
        f'<span aria-hidden="{"false" if i == 0 else "true"}" data-position="{"current" if i == 0 else "next"}" data-material="{w["material"]}" data-word="{esc(w["word"])}">{esc(w["word"])}</span>'
        for i, w in enumerate(words)
    )
    jsonld = {
        "@context": "https://schema.org", "@type": "WebSite",
        "name": "AI ATLAS · 全球 AI 精品图鉴", "url": meta.SITE_URL,
        "description": desc, "inLanguage": "zh-CN",
        "potentialAction": {"@type": "SearchAction", "target": SITE + "/explore.html?q={search_term_string}", "query-input": "required name=search_term_string"},
    }
    cat_sorted = sorted(CATS, key=lambda c: -c["count"])
    body = f"""{header("home")}
<main id="main" class="v2-main atlas-main">
  <section class="v2-hero atlas-hero" aria-labelledby="hero-title">
    <div class="v2-hero__content v2-section-inner">
      <span class="atlas-edition"><span class="atlas-edition__dot" aria-hidden="true"></span><span id="heroEditionText">2026.12 更新 · {TOTAL} 个坐标 · {STATS["cats"]} 大星区</span></span>
      <h1 id="hero-title" lang="zh" aria-label="用一张星图探索 AI 世界">
        <span>用</span>
        <span class="v2-hero__phrase">
          <button type="button" class="v2-hero__keyword" aria-label="切换关键词，当前为一张星图">
            {keyword_spans}
          </button>
        </span>
        <span>探索 AI 世界</span>
      </h1>
      <p class="v2-hero__description">精选全球 {TOTAL} 个 AI 网站、模型、Skill、自动化工作流、MCP、CLI 与排行榜。每个坐标都有真实截图、中文导语与上手建议，帮你把“听说过”变成“用起来”。</p>
      <div class="v2-hero__actions">
        <a href="#atlas" class="v2-btn v2-btn--main v2-btn--lg v2-btn--capsule"><span>开始探索</span><span class="v2-btn__arrow" aria-hidden="true">↓</span></a>
        <a href="explore.html" class="v2-btn v2-btn--ghost v2-btn--lg v2-btn--capsule"><span>打开全部图鉴</span><span class="v2-btn__arrow" aria-hidden="true">→</span></a>
      </div>
      <div class="atlas-hero-stats" aria-label="图鉴概览">
        <span><b>{TOTAL}</b> 个精选坐标</span>
        <span><b>{STATS["cats"]}</b> 大星区</span>
        <span><b>{STATS["subs"]}</b> 个子类</span>
        <span><b>{STATS["screenshots"]}</b> 张真实截图 / 卡片</span>
      </div>
    </div>
    <div class="v2-hero__shader" data-ready="false" aria-hidden="true">
      <canvas class="v2-hero__canvas" id="heroCanvas"></canvas>
      <div class="v2-hero__top-scrim"></div>
      <div class="v2-hero__horizon-veil"></div>
    </div>
    <a href="#atlas" class="v2-hero__scroll-cue" aria-label="向下滚动探索"><span class="v2-hero__scroll-line" aria-hidden="true"></span></a>
  </section>

  <section id="atlas" class="atlas-section" aria-labelledby="atlas-title">
    <div class="v2-section-inner">
      <div class="atlas-head v2-reveal">
        <div class="atlas-head__copy">
          <p class="atlas-kicker">01 / ATLAS MAP</p>
          <h2 class="atlas-h2" id="atlas-title">八大星区，<em>一张 AI 全景图</em></h2>
          <p class="atlas-lead">从“去哪找”到“怎么用”，按真实工作流而不是按厂商新闻来分区。每个星区都给出入口、代表坐标与子类导航。</p>
        </div>
        <div class="atlas-head__aside">
          <a class="atlas-link" href="explore.html">打开完整图鉴 <span aria-hidden="true">→</span></a>
          <p class="atlas-head__note">点击任意星区卡片，直接进入该分类的筛选视图。</p>
        </div>
      </div>
      <div class="atlas-grid" id="atlasGrid" aria-live="polite">{skeleton_cards(8, "a-skel")}</div>
    </div>
  </section>

  <section id="method" class="atlas-section atlas-method-band" aria-labelledby="method-title">
    <div class="v2-section-inner">
      <div class="atlas-head v2-reveal">
        <div class="atlas-head__copy">
          <p class="atlas-kicker">02 / HOW IT WORKS</p>
          <h2 class="atlas-h2" id="method-title">从一个想法，<em>到真正用起来</em></h2>
          <p class="atlas-lead">不用一次学完所有工具。沿着“发现 → 选型 → 组装 → 交付”四步走，每一步只解决一个问题。</p>
        </div>
        <div class="atlas-head__aside">
          <p class="atlas-head__note">每一步都配了 3 个可以直接点开的坐标，先跑通一条最小路径。</p>
        </div>
      </div>
      <div class="atlas-steps" id="methodSteps">{skeleton_cards(4, "a-skel")}</div>
    </div>
  </section>

  <section id="routes" class="atlas-section" aria-labelledby="routes-title">
    <div class="v2-section-inner">
      <div class="atlas-head v2-reveal">
        <div class="atlas-head__copy">
          <p class="atlas-kicker">03 / STARTER KITS</p>
          <h2 class="atlas-h2" id="routes-title">四条路线，<em>照着用就行</em></h2>
          <p class="atlas-lead">编辑从 {TOTAL} 个坐标里挑出的四套组合：分别面向编程、自动化、视觉创作与模型选型，每一站都能单独打开。</p>
        </div>
        <div class="atlas-head__aside">
          <a class="atlas-link" href="explore.html?sort=stars">按 Star 热度浏览 <span aria-hidden="true">→</span></a>
        </div>
      </div>
      <div class="atlas-kits" id="kitGrid">{skeleton_cards(4, "a-skel")}</div>
    </div>
  </section>

  <section id="featured" class="atlas-section atlas-section--tight" aria-labelledby="featured-title">
    <div class="v2-section-inner">
      <div class="atlas-head v2-reveal">
        <div class="atlas-head__copy">
          <p class="atlas-kicker">04 / EDITOR'S PICKS</p>
          <h2 class="atlas-h2" id="featured-title">先点开这三个，<em>感受一下水位</em></h2>
          <p class="atlas-lead">如果你只想先逛三个地方：一个把流程画出来，一个把代码交给终端，一个给智能体装上手艺。</p>
        </div>
        <div class="atlas-head__aside">
          <a class="atlas-link" href="explore.html?fav=1">看看我的收藏 <span aria-hidden="true">→</span></a>
        </div>
      </div>
      <div class="atlas-featured" id="featuredGrid">{skeleton_cards(3, "a-skel")}</div>
    </div>
  </section>

  <section id="gallery" class="atlas-section" aria-labelledby="gallery-title">
    <div class="v2-section-inner">
      <div class="atlas-head v2-reveal">
        <div class="atlas-head__copy">
          <p class="atlas-kicker">05 / GALLERY</p>
          <h2 class="atlas-h2" id="gallery-title">再逛逛，<em>这张星图的其他坐标</em></h2>
          <p class="atlas-lead">模型、Skill、工作流、MCP、CLI 与榜单混排，每一张卡片都有截图、类型、价格与地区标注。</p>
        </div>
        <div class="atlas-head__aside">
          <a class="atlas-link" href="explore.html">查看全部 {TOTAL} 个坐标 <span aria-hidden="true">→</span></a>
        </div>
      </div>
      <div class="a-grid" id="homePreviewGrid">{skeleton_cards(8, "a-skel")}</div>
    </div>
  </section>

  <section id="gems" class="atlas-section atlas-method-band" aria-labelledby="gems-title">
    <div class="v2-section-inner">
      <div class="atlas-head v2-reveal">
        <div class="atlas-head__copy">
          <p class="atlas-kicker">06 / HIDDEN GEMS</p>
          <h2 class="atlas-h2" id="gems-title">你可能还没想到，<em>但会天天用到的</em></h2>
          <p class="atlas-lead">资料库变播客、屏幕自动发现可自动化流程、用 HTML 做视频、给 ESP32 装上实时语音——这些都在“隐藏宝藏”星区。</p>
        </div>
        <div class="atlas-head__aside">
          <div class="atlas-rail__nav">
            <button type="button" class="atlas-rail__btn" id="gemsPrev" aria-label="向左滚动隐藏宝藏"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m14 6-6 6 6 6"/></svg></button>
            <button type="button" class="atlas-rail__btn" id="gemsNext" aria-label="向右滚动隐藏宝藏"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m10 6 6 6-6 6"/></svg></button>
          </div>
          <a class="atlas-link" href="explore.html?cat=more">进入隐藏宝藏星区 <span aria-hidden="true">→</span></a>
        </div>
      </div>
      <div class="atlas-rail-wrap">
        <div class="atlas-rail" id="gemsRail" aria-label="隐藏宝藏精选">{skeleton_cards(4, "a-skel")}</div>
      </div>
    </div>
  </section>

  <section class="atlas-cta" aria-labelledby="cta-title">
    <div class="atlas-cta__inner">
      <div class="atlas-cta__copy">
        <p class="atlas-cta__kicker">READY TO EXPLORE</p>
        <h2 class="atlas-cta__title" id="cta-title">把这张星图，分享给下一位探索者</h2>
        <p class="atlas-cta__desc">全部数据公开在 GitHub：{TOTAL} 个坐标、{STATS["subs"]} 个子类、截图来源与整理脚本都能查看。发现遗漏或失效链接，欢迎提 Issue。</p>
        <div class="atlas-cta__actions">
          <a class="v2-btn v2-btn--main v2-btn--lg v2-btn--capsule" href="explore.html"><span>打开全部图鉴</span><span class="v2-btn__arrow" aria-hidden="true">→</span></a>
          <a class="v2-btn v2-btn--ghost v2-btn--lg v2-btn--capsule" href="{meta.GITHUB_REPO}" target="_blank" rel="noopener noreferrer"><span>去 GitHub 点个 Star</span><span class="v2-btn__arrow" aria-hidden="true">↗</span></a>
        </div>
      </div>
      <div class="atlas-cta__badge" aria-hidden="true"><div><strong>{TOTAL}</strong><span>CURATED COORDINATES</span></div></div>
    </div>
  </section>
</main>
{overlays()}
{footer()}"""
    return head(title, desc, "", ["assets/js/atlas.js", "assets/js/hero.js", "assets/js/home.js"], jsonld) + "\n<body>\n" + body + "\n</body>\n</html>\n"


# ---------------------------------------------------------------------------
# explore.html
# ---------------------------------------------------------------------------
def build_explore():
    title = f"全部图鉴 · 筛选 {TOTAL} 个 AI 坐标 · AI ATLAS"
    desc = f"按星区、子类、类型、价格与地区筛选 {TOTAL} 个全球 AI 网站、模型、Skill、工作流、MCP、CLI 与排行榜；支持关键词搜索、收藏与网格 / 列表切换。"
    body = f"""{header("explore")}
<main id="main" class="atlas-main">
  <section class="explore-hero" aria-labelledby="explore-title">
    <div class="explore-hero__inner">
      <p class="atlas-kicker">THE ATLAS · ALL COORDINATES</p>
      <h1 class="explore-title" id="explore-title">全部图鉴，<em>一张可以筛的星图</em></h1>
      <p class="explore-lead">按星区、子类、类型、价格与地区筛选 {TOTAL} 个全球 AI 坐标。所有筛选条件都会写进链接，复制地址就能把同一份清单分享给同事。</p>
      <div class="explore-quickstats">
        <span><b data-fill="total">{TOTAL}</b> 个坐标</span>
        <span><b data-fill="cats">{STATS["cats"]}</b> 大星区</span>
        <span><b data-fill="subs">{STATS["subs"]}</b> 个子类</span>
        <span><b data-fill="screenshots">{STATS["screenshots"]}</b> 张截图 / 卡片</span>
        <span><b data-fill="china">{STATS["china"]}</b> 个中国团队坐标</span>
      </div>
    </div>
  </section>

  <section class="explore-bar" aria-label="搜索、筛选与排序">
    <div class="explore-bar__inner">
      <div class="explore-bar__row">
        <label class="explore-search">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5" stroke-linecap="round"/></svg>
          <input id="exploreSearch" type="search" placeholder="搜索名称、场景、子类或关键词…（按 / 聚焦）" aria-label="搜索图鉴" autocomplete="off" spellcheck="false">
          <button type="button" class="explore-search__clear" id="exploreClear" aria-label="清空搜索" hidden>×</button>
        </label>
        <label class="explore-select"><select id="kindFilter" aria-label="按类型筛选"></select></label>
        <label class="explore-select"><select id="priceFilter" aria-label="按价格筛选"></select></label>
        <label class="explore-select"><select id="regionFilter" aria-label="按地区筛选"></select></label>
        <label class="explore-select"><select id="sortFilter" aria-label="排序方式">
          <option value="curated">编辑推荐</option>
          <option value="stars">Star 最多</option>
          <option value="name">名称 A–Z</option>
        </select></label>
        <button type="button" class="explore-fav-toggle" id="favToggle" aria-pressed="false">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.3 4.7 13a4.7 4.7 0 0 1 6.7-6.6l.6.6.6-.6A4.7 4.7 0 0 1 19.3 13L12 20.3Z" stroke-linejoin="round"/></svg>
          <span data-fav-label-count>只看收藏</span><b data-fav-count hidden>0</b>
        </button>
        <div class="explore-view" role="group" aria-label="切换视图">
          <button type="button" id="viewGrid" class="is-active" aria-label="网格视图" title="网格视图"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true"><rect x="4" y="4" width="6.5" height="6.5" rx="1.4"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.4"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.4"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.4"/></svg></button>
          <button type="button" id="viewList" aria-label="列表视图" title="列表视图"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg></button>
        </div>
      </div>
      <div class="explore-cats" id="exploreCats" role="group" aria-label="按星区筛选"></div>
      <div class="explore-subs" id="exploreSubs" role="group" aria-label="按子类筛选" hidden></div>
    </div>
  </section>

  <section class="explore-content" aria-live="polite">
    <div class="explore-meta">
      <p class="explore-count" id="exploreCount">正在加载图鉴…</p>
      <div class="explore-active" id="exploreActive"></div>
    </div>
    <div class="a-grid" id="exploreGrid"></div>
    <div class="explore-more" id="exploreMore" hidden>
      <button type="button" class="v2-btn v2-btn--ghost v2-btn--lg v2-btn--capsule" id="exploreMoreBtn">加载更多坐标</button>
      <span class="explore-more__text" id="exploreMoreText"></span>
    </div>
  </section>
</main>
{overlays()}
{footer()}"""
    return head(title, desc, "explore.html", ["assets/js/atlas.js", "assets/js/explore.js"]) + "\n<body>\n" + body + "\n</body>\n</html>\n"


# ---------------------------------------------------------------------------
# item.html
# ---------------------------------------------------------------------------
def build_item():
    title = "图鉴详情 · AI ATLAS"
    desc = "查看 AI ATLAS 收录条目的真实截图、中文导语、亮点、上手建议与直达入口。"
    body = f"""{header("")}
<main id="main" class="atlas-main">
  <div class="detail-shell">
    <nav class="detail-crumbs" id="detailCrumbs" aria-label="面包屑导航"></nav>
    <div id="detailRoot"></div>
  </div>
</main>
{overlays()}
{footer()}"""
    return head(title, desc, "item.html", ["assets/js/atlas.js", "assets/js/item.js"]) + "\n<body>\n" + body + "\n</body>\n</html>\n"


# ---------------------------------------------------------------------------
# about.html
# ---------------------------------------------------------------------------
def build_about():
    title = "关于这份图鉴 · AI ATLAS"
    desc = "AI ATLAS 的整理方法、星区划分、截图与数据来源、核验口径、已知局限与设计致谢。"
    body = f"""{header("about")}
<main id="main" class="atlas-main">
  <section class="about-hero">
    <div class="about-hero__inner">
      <p class="atlas-kicker">ABOUT THIS ATLAS</p>
      <h1 class="about-title">不是又一个导航站，<br><em>而是一张被整理过的 AI 星图</em></h1>
      <p class="about-lead">AI ATLAS 把全球 AI 生态拆成 8 个星区、{STATS["subs"]} 个子类与 {TOTAL} 个坐标。每个条目都配一张图、一段中文导语、三个亮点、适合人群与一条上手建议——让你在点开之前就知道它值不值得打开。</p>
      <div class="about-stats">
        <div class="about-stat"><b data-fill="total">{TOTAL}</b><span>精选坐标</span></div>
        <div class="about-stat"><b data-fill="cats">{STATS["cats"]}</b><span>一级星区</span></div>
        <div class="about-stat"><b data-fill="subs">{STATS["subs"]}</b><span>细分子类</span></div>
        <div class="about-stat"><b data-fill="screenshots">{STATS["screenshots"]}</b><span>截图 / 官方卡片</span></div>
      </div>
    </div>
  </section>

  <div class="about-body">
    <section class="about-section" id="what">
      <h2>这是什么</h2>
      <p>它是一份<strong>可搜索、可筛选、可收藏的 AI 精品图鉴</strong>。和按流量排序的工具导航不同，这里先按“你现在要解决什么问题”分区：找入口看「导航与发现」，选模型看「模型与实验室」与「排行榜与基准」，让 Agent 干活看「AI Skill」「MCP 生态」「CLI 与编程智能体」，把流程跑起来看「自动化工作流」，剩下的惊喜都在「隐藏宝藏」。</p>
      <p>每个条目不是只放一条链接，而是回答四个问题：<strong>它是什么、为什么值得收录、适合谁、第一次该怎么用</strong>。所有内容都整理成结构化数据（<a href="data/items.json">data/items.json</a>），页面只是它的一种视图。</p>
      <p>本站是纯静态网站，不加载第三方统计、不请求外部字体、不需要登录；主题偏好与收藏只保存在你自己的浏览器里。</p>
    </section>

    <section class="about-section" id="taxonomy">
      <h2>八大星区怎么分</h2>
      <div class="about-cards">
        {"".join(f'<div class="about-card" style="border-left:2px solid {c["accent"]}"><h3>{c["num"]} · {esc(c["name"])} <span style="font-family:var(--atlas-mono);font-size:10px;color:var(--v2-text-subtlest);letter-spacing:.12em">{c["en"]}</span></h3><p>{esc(c["desc"])} 共 {c["count"]} 个坐标、{len(c["subs"])} 个子类。</p></div>' for c in CATS)}
      </div>
    </section>

    <section class="about-section" id="method">
      <h2>整理与核验方法</h2>
      <p>整理流程分四步，每一步都尽量留下可复查的痕迹：</p>
      <ul class="about-list">
        <li><strong>先建分类，再收条目：</strong>先确定 8 个星区与 47 个子类，避免把“工具清单”写成按公司罗列的新闻稿。</li>
        <li><strong>链接逐条核验：</strong>在 {meta.UPDATED} 对全部 {TOTAL} 个入口做 HTTP 检查，并打开页面确认品牌、定位与 URL 一致；重定向到新域名的条目使用最终地址，已停止服务的产品直接移除或注明现状。</li>
        <li><strong>截图与视觉素材：</strong>{STATS["screenshots"]} 个条目使用真实首页截图、GitHub 官方仓库卡片或官网社交预览图；被反爬虫或登录墙拦截的条目使用按星区配色生成的 AI ATLAS 原创封面，不伪装成截图。</li>
        <li><strong>中文导语人工撰写：</strong>简介、为什么收录、亮点、适合人群与上手建议均为编辑撰写，不使用机器批量翻译的套话；Star 数来自 GitHub API，仅作为热度参考。</li>
      </ul>
      <p>需要特别说明的是：<strong>“精选”是编辑判断，不是官方排名</strong>。热度高不等于适合你，排行榜第一也不等于在你的任务上最好用。我们更鼓励你把每个条目当作一个待验证的假设。</p>
    </section>

    <section class="about-section" id="sources">
      <h2>图片与数据来源</h2>
      <p>站内图片分四类，并在每个详情页的截图下方明确标注：</p>
      <div class="about-cards">
        <div class="about-card"><h3>真实首页截图</h3><p>2026 年 12 月用本机 Chrome 无头浏览器采集的 1280×800 首屏截图（裁切为 16:10）。部分条目沿用同作者早期 AI 画廊项目 <a href="https://github.com/wulinjun007/ai-top1000" target="_blank" rel="noopener noreferrer">ai-top1000</a> 的实拍截图，并再次核对了地址与产品现状。</p></div>
        <div class="about-card"><h3>GitHub 仓库卡片</h3><p>开源条目使用 GitHub 官方 Open Graph 社交预览图，统一裁切为 800×500；Star 数通过 GitHub API 刷新。</p></div>
        <div class="about-card"><h3>官网社交预览图</h3><p>部分站点因反爬或登录墙未能实拍，改用其官网公开的 og:image / twitter:image 作为预览。</p></div>
        <div class="about-card"><h3>AI ATLAS 原创封面</h3><p>被 Cloudflare 拦截、页面需要登录或没有合适官网图的条目，由脚本生成统一的星图风格 SVG 封面（星区配色、编号、域名与关键词），不冒充实拍截图。</p></div>
      </div>
      <p>所有截图、标识与预览图的版权归原站所有，这里仅用于索引、介绍与评论。若你是权利人并希望移除某张图片，欢迎提 Issue，我们会尽快处理。</p>
    </section>

    <section class="about-section" id="limits">
      <h2>已知局限</h2>
      <ul class="about-list">
        <li><strong>AI 产品变化很快：</strong>价格、免费额度、收购与停服都可能在收录后变化；详情页标注了核验日期，关键决策请以官网为准。</li>
        <li><strong>评分与 Star 只作参考：</strong>GitHub Star 受历史积累与营销影响，不能直接代表质量；榜单之间口径也不同，建议交叉验证。</li>
        <li><strong>部分站点无法实拍：</strong>Cloudflare 拦截、登录墙或地区限制会导致真实截图缺失，此时使用原创封面或官网预览图并如实标注。</li>
        <li><strong>榜单分数不写入数据：</strong>模型榜单变化极快，本站只收录榜单入口与阅读方法，不固化具体名次，避免误导。</li>
        <li><strong>编辑覆盖仍有边界：</strong>中文优先，部分小而美的英文工具或非英语地区产品可能尚未收录；欢迎通过 Issue 补充。</li>
      </ul>
    </section>

    <section class="about-section" id="credits">
      <h2>设计致谢与许可</h2>
      <p>视觉与交互语言参考并沿用自 <a href="{meta.REFERENCE_URL}" target="_blank" rel="noopener noreferrer">LINJUN · 吴林骏的个人博客与作品集</a>（<a href="https://github.com/wulinjun007/linjun-blog" target="_blank" rel="noopener noreferrer">linjun-blog</a>，MIT）：深空星野首屏、点阵地平线画布、钴蓝强调色、Roboto Variable 自托管字体、磨砂分段控件与描边字标页脚。在此基础上重做了星区卡片、路线组合、图鉴筛选、详情页与收藏体系。</p>
      <p>本站代码以 MIT 许可开源在 <a href="{meta.GITHUB_REPO}" target="_blank" rel="noopener noreferrer">GitHub</a>；欢迎 Fork、提 PR 或把它当作自己行业图鉴的起点。</p>
      <div class="about-credits">
        <a class="about-credit" href="{meta.REFERENCE_URL}" target="_blank" rel="noopener noreferrer">linjun-blog ↗</a>
        <a class="about-credit" href="https://github.com/wulinjun007/ai-top1000" target="_blank" rel="noopener noreferrer">ai-top1000 ↗</a>
        <a class="about-credit" href="https://pages.github.com/" target="_blank" rel="noopener noreferrer">GitHub Pages ↗</a>
        <a class="about-credit" href="https://fonts.google.com/specimen/Roboto" target="_blank" rel="noopener noreferrer">Roboto (OFL) ↗</a>
      </div>
    </section>

    <section class="about-section" id="contribute">
      <h2>提交遗漏或纠错</h2>
      <p>发现链接失效、产品已更名，或有一个“怎么没人告诉我”的宝藏网站？直接在 GitHub 提 Issue，附上名称、官网地址与一句推荐理由即可。也可以修改 <code>scripts/catalog_parts/</code> 下的条目后提 PR。</p>
      <p style="margin-top:18px"><a class="v2-btn v2-btn--main v2-btn--capsule" href="{meta.GITHUB_REPO}/issues/new" target="_blank" rel="noopener noreferrer">去 GitHub 提 Issue <span class="v2-btn__arrow" aria-hidden="true">↗</span></a></p>
    </section>
  </div>
</main>
{overlays()}
{footer()}"""
    return head(title, desc, "about.html", ["assets/js/atlas.js"]) + "\n<body>\n" + body + "\n</body>\n</html>\n"


# ---------------------------------------------------------------------------
# 404.html
# ---------------------------------------------------------------------------
def build_404():
    title = "页面走丢了 · AI ATLAS"
    desc = "这个坐标不存在，返回 AI ATLAS 首页或全部图鉴继续探索。"
    quick = "".join(f'<a class="about-credit" href="explore.html?cat={c["id"]}"><i class="a-dot" style="--accent:{c["accent"]}"></i>{esc(c["name"])}</a>' for c in CATS)
    body = f"""{header("")}
<main id="main" class="atlas-main">
  <section class="notfound">
    <div class="notfound__code" aria-hidden="true">404</div>
    <h1>这个坐标不在这张星图上</h1>
    <p>页面可能已经移动、改名，或者链接里藏了一个错别字。回到首页重新出发，或者直接去图鉴里逛逛。</p>
    <div class="notfound__actions">
      <a class="v2-btn v2-btn--main v2-btn--lg v2-btn--capsule" href="index.html"><span>回到首页</span><span class="v2-btn__arrow" aria-hidden="true">→</span></a>
      <a class="v2-btn v2-btn--ghost v2-btn--lg v2-btn--capsule" href="explore.html"><span>打开全部图鉴</span></a>
    </div>
    <div class="about-credits" style="justify-content:center;margin-top:28px">{quick}</div>
  </section>
</main>
{overlays()}
{footer()}"""
    return head(title, desc, "404.html", ["assets/js/atlas.js"]) + "\n<body>\n" + body + "\n</body>\n</html>\n"


def build_extras():
    # sitemap
    urls = [
        (meta.SITE_URL, "1.0"),
        (meta.SITE_URL + "explore.html", "0.9"),
        (meta.SITE_URL + "about.html", "0.6"),
    ] + [(f"{meta.SITE_URL}item.html?id={quote(it['slug'])}", "0.5") for it in DATA["items"]]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for loc, pr in urls:
        sitemap += f"  <url>\n    <loc>{esc(loc)}</loc>\n    <lastmod>{meta.UPDATED}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>{pr}</priority>\n  </url>\n"
    sitemap += "</urlset>\n"
    (ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")

    robots = f"User-agent: *\nAllow: /\n\nSitemap: {meta.SITE_URL}sitemap.xml\n"
    (ROOT / "robots.txt").write_text(robots, encoding="utf-8")

    lines = [
        "# AI ATLAS · 全球 AI 精品图鉴",
        "",
        f"> {meta.DESCRIPTION}",
        "",
        f"- 线上地址：{meta.SITE_URL}",
        f"- 数据文件：{meta.SITE_URL}data/items.json",
        f"- 更新日期：{meta.UPDATED}",
        f"- 规模：{TOTAL} 个坐标 / {STATS['cats']} 大星区 / {STATS['subs']} 个子类 / {STATS['screenshots']} 张截图或官方卡片",
        "",
        "## 星区",
        "",
    ]
    for c in CATS:
        lines.append(f"### {c['num']} · {c['name']}（{c['en']}，{c['count']} 个）")
        lines.append(f"{c['tagline']}。{c['desc']}")
        lines.append("子类：" + "、".join(f"{s['name']}({s['count']})" for s in c["subs"]))
        picks = [it for it in DATA["items"] if it["cat"] == c["id"]][:6]
        lines.append("代表条目：" + "；".join(f"[{it['name']}]({it['url']}) — {it['desc']}" for it in picks))
        lines.append("")
    lines += [
        "## 四条精选路线",
        "",
    ]
    by_slug = {it["slug"]: it for it in DATA["items"]}
    for kit in DATA["kits"]:
        lines.append(f"### {kit['name']} — {kit['tagline']}")
        lines.append(kit["desc"])
        lines.append(" → ".join(f"[{by_slug[s]['name']}]({by_slug[s]['url']})" for s in kit["items"] if s in by_slug))
        lines.append("")
    lines += [
        "## 使用说明",
        "",
        "- 所有条目均附中文导语、为什么收录、三个亮点、适合人群与一条上手建议。",
        "- 链接与星数核验于 2026-12-27；价格与功能以官网为准。",
        "- 欢迎通过 GitHub Issue 提交遗漏或纠错。",
        "",
    ]
    (ROOT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")


def main():
    (ROOT / "index.html").write_text(build_index(), encoding="utf-8")
    (ROOT / "explore.html").write_text(build_explore(), encoding="utf-8")
    (ROOT / "item.html").write_text(build_item(), encoding="utf-8")
    (ROOT / "about.html").write_text(build_about(), encoding="utf-8")
    (ROOT / "404.html").write_text(build_404(), encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    build_extras()
    print("wrote index.html, explore.html, item.html, about.html, 404.html, sitemap.xml, robots.txt, llms.txt")


if __name__ == "__main__":
    main()
