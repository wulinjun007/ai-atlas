#!/usr/bin/env python3
"""Assemble data/items.json from the curated catalog parts, repo stars and asset manifest."""
from __future__ import annotations

import json
import sys
from collections import Counter, OrderedDict
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import site_meta as meta  # noqa: E402
from catalog_parts import cli, mcp, models, more_infra, more_visual, nav, rank, skills, workflow  # noqa: E402

PARTS = [nav, models, skills, workflow, mcp, cli, rank, more_visual, more_infra]
RAW = [item for part in PARTS for item in part.ITEMS]


def fmt_stars(n: int) -> str:
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}".rstrip("0").rstrip(".") + "M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}".rstrip("0").rstrip(".") + "k"
    return str(n)


def load_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default


def main() -> None:
    stars_map = load_json(ROOT / "data" / "stars.json", load_json(Path("/tmp/repo-stars.json"), {}))
    assets = load_json(ROOT / "data" / "assets.json", {})

    cat_order = {c["id"]: i for i, c in enumerate(meta.CATS)}
    items = []
    for raw in RAW:
        cat = meta.cat_by_id(raw["cat"] if "cat" in raw else find_cat(raw, PARTS, meta))
        if cat is None:
            raise SystemExit(f"Unknown category for {raw['slug']}")
        items.append(raw)

    # sort by category order, then subcategory order, preserving curated order inside each subcategory
    def sort_key(pair):
        idx, raw = pair
        cat_id = find_cat(raw, PARTS, meta)
        cat = meta.cat_by_id(cat_id)
        return (cat_order[cat_id], cat["subs"].index(raw["sub"]), idx)

    ordered = [raw for _, raw in sorted(enumerate(items), key=sort_key)]

    seen = set()
    out_items = []
    for idx, raw in enumerate(ordered, start=1):
        slug = raw["slug"]
        if slug in seen:
            raise SystemExit(f"Duplicate slug: {slug}")
        seen.add(slug)
        cat_id = find_cat(raw, PARTS, meta)
        cat = meta.cat_by_id(cat_id)
        repo = raw.get("repo")
        star_info = stars_map.get(repo) if repo else None
        stars = None
        if isinstance(star_info, dict):
            stars = star_info.get("stars")
        elif isinstance(star_info, int):
            stars = star_info
        asset = assets.get(slug, {})
        img = asset.get("img", f"assets/shots/{slug}.svg")
        img_small = asset.get("imgSmall", img)
        host = urlparse(raw["url"]).netloc.replace("www.", "")
        item = {
            "id": idx,
            "slug": slug,
            "name": raw["name"],
            "cat": cat_id,
            "catName": cat["name"],
            "catEn": cat["en"],
            "accent": cat["accent"],
            "sub": raw["sub"],
            "kind": raw["kind"],
            "url": raw["url"],
            "repo": repo,
            "domain": host,
            "desc": raw["desc"],
            "why": raw["why"],
            "bestFor": raw["bestFor"],
            "highlights": raw["highlights"],
            "tip": raw["tip"],
            "pricing": raw["pricing"],
            "region": raw["region"],
            "stars": stars,
            "heat": f"{fmt_stars(stars)} stars" if stars else None,
            "featured": bool(raw.get("featured")),
            "img": img,
            "imgSmall": img_small,
            "imgType": asset.get("imgType", "poster"),
            "imgCredit": asset.get("credit", "AI ATLAS 原创封面"),
            "added": meta.UPDATED,
        }
        out_items.append(item)

    by_slug = {it["slug"]: it for it in out_items}
    cat_counts = Counter(it["cat"] for it in out_items)
    sub_counts = Counter((it["cat"], it["sub"]) for it in out_items)
    cats_out = []
    for cat in meta.CATS:
        subs = [s for s in cat["subs"] if sub_counts[(cat["id"], s)]]
        cats_out.append({
            "id": cat["id"],
            "num": cat["num"],
            "name": cat["name"],
            "en": cat["en"],
            "accent": cat["accent"],
            "icon": cat["icon"],
            "tagline": cat["tagline"],
            "desc": cat["desc"],
            "count": cat_counts[cat["id"]],
            "subs": [{"name": s, "count": sub_counts[(cat["id"], s)]} for s in subs],
        })

    for kit in meta.KITS:
        missing = [s for s in kit["items"] if s not in by_slug]
        if missing:
            raise SystemExit(f"Kit {kit['id']} references unknown slugs: {missing}")
    for step in meta.METHOD:
        missing = [s for s in step["links"] if s not in by_slug]
        if missing:
            raise SystemExit(f"Method {step['num']} references unknown slugs: {missing}")
    for s in meta.FEATURED + meta.HOME_PREVIEW + meta.HOME_GEMS:
        if s not in by_slug:
            raise SystemExit(f"Unknown homepage slug: {s}")

    shots = sum(1 for it in out_items if it["imgType"] in ("screenshot", "repo", "capture", "og"))
    data = {
        "generated": meta.UPDATED,
        "brand": meta.BRAND,
        "siteUrl": meta.SITE_URL,
        "stats": {
            "total": len(out_items),
            "cats": len(cats_out),
            "subs": sum(len(c["subs"]) for c in cats_out),
            "screenshots": shots,
            "openSource": sum(1 for it in out_items if it["kind"] == "开源" or it["pricing"] == "开源免费"),
            "china": sum(1 for it in out_items if it["region"] == "中国"),
            "featured": sum(1 for it in out_items if it["featured"]),
        },
        "cats": cats_out,
        "kits": meta.KITS,
        "method": meta.METHOD,
        "featured": meta.FEATURED,
        "homePreview": meta.HOME_PREVIEW,
        "homeGems": meta.HOME_GEMS,
        "items": out_items,
    }
    dest = ROOT / "data" / "items.json"
    dest.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"wrote {dest.relative_to(ROOT)}: {len(out_items)} items, {data['stats']['subs']} subcategories, {shots} visual assets")


def find_cat(raw, parts, meta):
    """The category id is derived from the part module an item came from."""
    if "cat" in raw:
        return raw["cat"]
    for part in parts:
        if raw in part.ITEMS:
            return CAT_OF_MODULE[part.__name__.rsplit(".", 1)[-1]]
    raise SystemExit(f"Cannot determine category for {raw.get('slug')}")


CAT_OF_MODULE = {
    "nav": "nav",
    "models": "models",
    "skills": "skills",
    "workflow": "workflow",
    "mcp": "mcp",
    "cli": "cli",
    "rank": "rank",
    "more_visual": "more",
    "more_infra": "more",
}


if __name__ == "__main__":
    main()
