"""Shared record helper for the AI ATLAS catalog source."""


def E(slug, name, sub, kind, url, desc, why, best_for, highlights, tip,
      pricing="免费", region="海外", repo=None, featured=False):
    """One curated entry.

    slug: unique kebab-case id used in item.html?id=<slug>
    kind: 产品 | 开源 | 目录 | 榜单 | 内容
    pricing: 免费 | 开源免费 | 免费增值 | 按量付费 | 付费/订阅
    region: 中国 | 海外 | 全球
    """
    return {
        "slug": slug,
        "name": name,
        "sub": sub,
        "kind": kind,
        "url": url,
        "repo": repo,
        "desc": desc,
        "why": why,
        "bestFor": list(best_for),
        "highlights": list(highlights),
        "tip": tip,
        "pricing": pricing,
        "region": region,
        "featured": bool(featured),
    }
