#!/usr/bin/env python3
"""Build the visual asset set for AI ATLAS.

Priority for every entry:
  1. Reuse a real screenshot from the earlier wulinjun007/ai-top1000 gallery (same design system).
  2. Use a fresh Playwright capture from /tmp/atlas-captures (scripts/capture_shots.mjs).
  3. Use a GitHub social preview card for repository-only entries.
  4. Use the website's own og:image / twitter:image.
  5. Draw an original AI ATLAS SVG poster in the category accent.

Every raster asset is center-cropped to 16:10 and exported as 800x500 + 400x250 WebP.
Outputs: assets/shots/<slug>.webp(+.400.webp), assets/covers/<slug>.svg, data/assets.json.
"""
from __future__ import annotations

import hashlib
import html
import io
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import urllib.request
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PRIOR_ROOT = Path("/tmp/ref-ai1000")
CAPTURE_ROOT = Path("/tmp/atlas-captures")
GH_CACHE = Path("/tmp/atlas-gh")
SHOTS = ROOT / "assets" / "shots"
COVERS = ROOT / "assets" / "covers"
SHOTS.mkdir(parents=True, exist_ok=True)
COVERS.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

# Manual corrections after visual QA (see scripts/README or git history).
MANUAL_PRIOR = {"swe-bench-pro": 380, "luma": 100}
FORCE_POSTER = set()
FORCE_OG = {"arena", "arena-code", "arena-video"}  # skip the Cloudflare-interstitial "screenshot" and use the official OG image
CAPTURE_OVERRIDES = {
    "openai-codex": "/tmp/atlas-fix/openai-codex-fix.png",
    "lerobot": "/tmp/atlas-fix/lerobot-fix.png",
    "jimeng": "/tmp/atlas-fix/jimeng-fix.png",
    "veo": "/tmp/atlas-fix/veo-fix.png",
    "kaggle": "/tmp/atlas-fix/kaggle-fix.png",
    "workato": "/tmp/atlas-fix/workato-fix.png",
    "hf-trending": "/tmp/atlas-fix2/hf-trending.png",
    "openrouter-rankings": "/tmp/atlas-fix2/openrouter-rankings.png",
    "cursor-cli": "/tmp/atlas-fix2/cursor-cli.png",
    "aider-leaderboards": "/tmp/atlas-fix2/aider-leaderboards.png",
    "epoch-ai": "/tmp/atlas-fix2/epoch-ai.png",
}

CAT_ICON = {
    "nav": "compass", "models": "spark", "skills": "layers", "workflow": "flow",
    "mcp": "plug", "cli": "terminal", "rank": "chart", "more": "gem",
}


def norm_url(u: str) -> str:
    u = u.lower().strip()
    u = re.sub(r"^https?://", "", u)
    u = re.sub(r"^www\.", "", u)
    return u.rstrip("/")


def gh_slug(u: str | None):
    m = re.match(r"https?://github\.com/([^/]+)/([^/#?]+)", u or "")
    return (m.group(1) + "/" + m.group(2)).lower().removesuffix(".git") if m else None


def host(u: str) -> str:
    try:
        return urlparse(u).netloc.lower().replace("www.", "")
    except Exception:
        return ""


def load_prior_map(items):
    """Exact URL / repo matches only — host-level fallbacks picked the wrong page too often."""
    prior_path = PRIOR_ROOT / "data" / "items.json"
    if not prior_path.exists():
        return {}
    prior = json.loads(prior_path.read_text(encoding="utf-8"))["items"]
    by_url, by_gh, by_id = {}, {}, {}
    for p in prior:
        by_url.setdefault(norm_url(p["url"]), []).append(p)
        by_id[p["id"]] = p
        g = gh_slug(p["url"])
        if g:
            by_gh.setdefault(g, []).append(p)
    out = {}
    for it in items:
        cands = by_url.get(norm_url(it["url"]), [])
        if not cands and it.get("repo") and it["url"].startswith("https://github.com/"):
            cands = by_gh.get(it["repo"].lower(), [])
        if not cands and it["slug"] in MANUAL_PRIOR:
            p = by_id.get(MANUAL_PRIOR[it["slug"]])
            cands = [p] if p else []
        if cands:
            out[it["slug"]] = cands[0]
    return out


def export_raster(src: Image.Image, slug: str) -> tuple[str, str]:
    """Center-crop any image to 16:10 and save 800x500 + 400x250 WebP."""
    src = src.convert("RGB")
    w, h = src.size
    target = 16 / 10
    if w / h > target:
        nw = int(h * target)
        left = (w - nw) // 2
        box = (left, 0, left + nw, h)
    else:
        nh = int(w / target)
        top = (h - nh) // 2
        box = (0, top, w, top + nh)
    crop = src.crop(box)
    big = crop.resize((800, 500), Image.LANCZOS)
    small = crop.resize((400, 250), Image.LANCZOS)
    big_path = SHOTS / f"{slug}.webp"
    small_path = SHOTS / f"{slug}.400.webp"
    big.save(big_path, "WEBP", quality=84, method=6)
    small.save(small_path, "WEBP", quality=78, method=6)
    return f"assets/shots/{big_path.name}", f"assets/shots/{small_path.name}"


def raster_stats(img: Image.Image) -> tuple[float, int]:
    """Return (stddev of luminance, number of distinct coarse colors) to reject blank shots."""
    g = img.convert("L").resize((64, 40))
    px = list(g.getdata())
    mean = sum(px) / len(px)
    var = sum((p - mean) ** 2 for p in px) / len(px)
    coarse = img.convert("RGB").resize((32, 20)).getcolors(maxcolors=100000)
    return math.sqrt(var), len(coarse or [])


def download(url: str, dest: Path, timeout=25) -> bool:
    dest.parent.mkdir(parents=True, exist_ok=True)
    p = subprocess.run(
        ["curl", "-sL", "--compressed", "--max-time", str(timeout), "-A", UA, "-o", str(dest), "-w", "%{http_code}", url],
        capture_output=True, text=True,
    )
    code = (p.stdout or "").strip()
    return code == "200" and dest.exists() and dest.stat().st_size > 1500


def fetch_og_image(url: str, slug: str) -> tuple[Image.Image, str] | None:
    dest = GH_CACHE / f"og-{slug}.html"
    if not download(url, dest):
        return None
    raw = dest.read_bytes().decode("utf-8", "ignore")
    patterns = [
        r'<meta[^>]+property=["\']og:image(?::secure_url)?["\'][^>]+content=["\']([^"\']+)',
        r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image',
        r'<meta[^>]+name=["\']twitter:image(?::src)?["\'][^>]+content=["\']([^"\']+)',
        r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+name=["\']twitter:image',
    ]
    og = None
    for pat in patterns:
        m = re.search(pat, raw, re.I)
        if m:
            og = html.unescape(m.group(1))
            break
    if not og:
        return None
    if og.startswith("//"):
        og = "https:" + og
    elif og.startswith("/"):
        parsed = urlparse(url)
        og = f"{parsed.scheme}://{parsed.netloc}{og}"
    ext = Path(urlparse(og).path).suffix.lower()
    if ext not in (".png", ".jpg", ".jpeg", ".webp", ".gif"):
        ext = ".img"
    img_dest = GH_CACHE / f"og-{slug}{ext}"
    if not download(og, img_dest):
        return None
    try:
        img = Image.open(img_dest)
        img.load()
        if min(img.size) < 300:
            return None
        return img, og
    except Exception:
        return None


def fetch_gh_card(repo: str, slug: str) -> Image.Image | None:
    dest = GH_CACHE / f"gh-{repo.replace('/', '__')}.png"
    if not dest.exists() or dest.stat().st_size < 5000:
        if not download(f"https://opengraph.githubassets.com/1/{repo}", dest):
            return None
    try:
        img = Image.open(dest)
        img.load()
        return img
    except Exception:
        return None


# ---------------------------------------------------------------------------
# Original SVG poster
# ---------------------------------------------------------------------------
def poster_svg(it: dict, total: int, accent: str, cat_en: str) -> str:
    slug = it["slug"]
    seed = int(hashlib.sha1(slug.encode()).hexdigest()[:8], 16)
    rng = random.Random(seed)
    W, H = 800, 500
    e = html.escape
    name = it["name"]
    # Choose a display name size that fits the 520px title box.
    weight = sum(1.9 if ord(c) > 127 else 1.0 for c in name)
    title_size = max(30, min(58, int(520 / max(weight, 1) * 1.55)))
    title_size = min(title_size, 58)
    mono = "".join(w[0] for w in re.findall(r"[A-Za-z0-9]+|[\u4e00-\u9fff]", name)[:2]).upper()
    if not mono:
        mono = "A"
    if re.search(r"[\u4e00-\u9fff]", mono):
        mono = name[:1]

    # Rotate the accent a little so posters feel individual while staying in the category hue.
    def hex_to_rgb(h):
        h = h.lstrip("#")
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

    ar, ag, ab = hex_to_rgb(accent)

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(name)}">']
    parts.append(f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#05070e"/><stop offset=".55" stop-color="#0a1024"/><stop offset="1" stop-color="#0c1636"/></linearGradient>
<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{accent}" stop-opacity=".62"/><stop offset=".55" stop-color="{accent}" stop-opacity=".16"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
<linearGradient id="acc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/><stop offset=".35" stop-color="{accent}"/><stop offset="1" stop-color="{accent}" stop-opacity=".35"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity=".28"/></linearGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.15" fill="#ffffff" fill-opacity=".11"/></pattern>
<pattern id="grid" width="64" height="64" patternUnits="userSpaceOnUse"><path d="M64 0H0V64" fill="none" stroke="#ffffff" stroke-opacity=".055" stroke-width="1"/></pattern>
<filter id="blur"><feGaussianBlur stdDeviation="16"/></filter>
</defs>''')
    parts.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    parts.append(f'<rect width="{W}" height="{H}" fill="url(#grid)"/>')
    # accent glows
    gx, gy = rng.choice([(610, 170), (640, 300), (560, 120), (690, 220)])
    parts.append(f'<circle cx="{gx}" cy="{gy}" r="300" fill="url(#glow)" opacity=".9"/>')
    parts.append(f'<circle cx="{rng.randint(40, 180)}" cy="{rng.randint(330, 470)}" r="180" fill="{accent}" opacity=".10" filter="url(#blur)"/>')
    # poster frame lines
    parts.append(f'<g fill="none" stroke="#ffffff" stroke-opacity=".14" stroke-width="1"><line x1="48" y1="76" x2="752" y2="76"/><line x1="48" y1="420" x2="752" y2="420"/></g>')
    # right-side constellation motif
    cx, cy = rng.randint(560, 640), rng.randint(160, 250)
    pts = []
    n = rng.randint(6, 9)
    for i in range(n):
        ang = (i / n) * math.tau + rng.uniform(-0.35, 0.35)
        rad = rng.uniform(55, 165)
        pts.append((cx + math.cos(ang) * rad * 1.05, cy + math.sin(ang) * rad * 0.76))
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + rng.randint(1, 2)) % n]
        parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{accent}" stroke-opacity=".36" stroke-width="1.1"/>')
    for i, (x, y) in enumerate(pts):
        r = rng.choice([3.5, 5, 7, 10])
        op = rng.uniform(0.6, 1)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 10}" fill="{accent}" opacity=".10"/>')
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{"#ffffff" if i == 0 else accent}" opacity="{op:.2f}"/>')
    # big ring + orbit
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="#ffffff" stroke-opacity=".10" stroke-width="1" stroke-dasharray="2 7"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="108" fill="none" stroke="{accent}" stroke-opacity=".24" stroke-width="1.2"/>')
    # giant faded index on the right bottom
    parts.append(f'<text x="752" y="398" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-weight="800" font-size="150" fill="url(#acc)" opacity=".16">{int(it["id"]):03d}</text>')
    # monogram tile
    parts.append(f'<g transform="translate(48 102)"><rect width="74" height="74" rx="20" fill="#0b1124" stroke="{accent}" stroke-opacity=".52" stroke-width="1.3"/><rect x="1" y="1" width="72" height="72" rx="19" fill="url(#glow)" opacity=".32"/><text x="37" y="49" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-weight="800" font-size="{34 if len(mono) <= 1 else 27}" fill="#ffffff">{e(mono)}</text></g>')
    # header labels
    parts.append(f'<text x="48" y="58" font-family="Helvetica, Arial, sans-serif" font-size="12.5" font-weight="700" letter-spacing="3.2" fill="#e7eeff" opacity=".86">AI ATLAS · 2026</text>')
    parts.append(f'<text x="752" y="58" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-size="11.5" font-weight="700" letter-spacing="2.2" fill="#9fb2d8" opacity=".9">NO. {int(it["id"]):03d} / {total} · {e(cat_en)}</text>')
    # kicker
    parts.append(f'<text x="50" y="164" font-family="Helvetica, Arial, sans-serif" font-size="12.5" font-weight="700" letter-spacing="2.6" fill="{accent}">{e(it["kind"].upper() if it["kind"].isascii() else it["kind"])} · {e(it["sub"])}</text>'.replace("产品 ·", "PRODUCT ·").replace("开源 ·", "OPEN SOURCE ·").replace("目录 ·", "DIRECTORY ·").replace("榜单 ·", "LEADERBOARD ·").replace("内容 ·", "READING ·"))
    # name
    parts.append(f'<text x="46" y="274" font-family="PingFang SC, Hiragino Sans GB, Microsoft YaHei, Helvetica, Arial, sans-serif" font-weight="800" font-size="{title_size}" letter-spacing="-1" fill="url(#fade)">{e(name)}</text>')
    # domain pill + category
    dom = it["domain"][:42]
    parts.append(f'<g transform="translate(48 318)"><rect width="{min(360, 22 + len(dom) * 8.1):.0f}" height="32" rx="16" fill="#ffffff" fill-opacity=".07" stroke="#ffffff" stroke-opacity=".16"/><circle cx="17" cy="16" r="4" fill="{accent}"/><text x="29" y="21" font-family="SF Mono, Menlo, Consolas, monospace" font-size="13" fill="#dfe8fb" opacity=".9">{e(dom)}</text></g>')
    # bottom caption
    short = it["desc"].split("，")[0].split("。")[0][:26]
    parts.append(f'<text x="48" y="458" font-family="PingFang SC, Hiragino Sans GB, Microsoft YaHei, Helvetica, Arial, sans-serif" font-size="16" fill="#a9b8d6">{e(short)}</text>')
    parts.append(f'<text x="752" y="458" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-size="11" font-weight="700" letter-spacing="2" fill="#7d90b6">CURATED BY {e("AI ATLAS")}</text>')
    parts.append(f'<rect width="{W}" height="{H}" fill="url(#dots)" opacity=".7"/>')
    parts.append(f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="0" fill="none" stroke="#ffffff" stroke-opacity=".08" stroke-width="1.5"/>')
    parts.append("</svg>")
    return "\n".join(parts)


def main() -> None:
    data = json.loads((ROOT / "data" / "items.json").read_text(encoding="utf-8"))
    items = data["items"]
    total = len(items)
    cats = {c["id"]: c for c in data["cats"]}
    prior_map = load_prior_map(items)
    capture_report = {}
    if (CAPTURE_ROOT / "report.json").exists():
        capture_report = json.loads((CAPTURE_ROOT / "report.json").read_text())

    assets = {}
    source_count = Counter()
    fallback_list = []
    existing = {}
    manifest_path = ROOT / "data" / "assets.json"
    if manifest_path.exists() and os.environ.get("FORCE_ASSETS") != "1":
        try:
            existing = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    for it in items:
        slug = it["slug"]
        credit = "AI ATLAS 原创封面"
        done = False

        # Keep already-built assets (committed in the repo); use FORCE_ASSETS=1 to rebuild everything.
        prev = existing.get(slug)
        if prev and slug not in CAPTURE_OVERRIDES and (ROOT / prev.get("img", "")).is_file() and (ROOT / prev.get("imgSmall", "")).is_file():
            assets[slug] = prev
            source_count["existing"] += 1
            continue

        # 0) manual capture overrides from QA, or forced poster
        if slug in FORCE_POSTER:
            pass
        elif slug in CAPTURE_OVERRIDES and Path(CAPTURE_OVERRIDES[slug]).exists():
            try:
                img = Image.open(CAPTURE_OVERRIDES[slug])
                img.load()
                big, small = export_raster(img, slug)
                assets[slug] = {"img": big, "imgSmall": small, "imgType": "capture", "credit": "真实首页截图 · 2026.12 采集", "source": it["url"]}
                source_count["override"] += 1
                done = True
            except Exception:
                pass

        force_og = slug in FORCE_OG

        # 1) prior real screenshot (exact URL or GitHub repository match)
        p = None if (done or force_og) else prior_map.get(slug)
        if p and not done:
            src_path = PRIOR_ROOT / p.get("imgSmall", "") if p.get("isShot") else None
            # Prefer the large image; fall back to small.
            candidates = [PRIOR_ROOT / p.get("img", ""), PRIOR_ROOT / p.get("imgSmall", "")]
            for cand in candidates:
                if cand.exists() and cand.is_file():
                    try:
                        img = Image.open(cand)
                        img.load()
                        if min(img.size) >= 300:
                            big, small = export_raster(img, slug)
                            if p["part"] == "A":
                                credit, itype = "真实首页截图 · 2026.12 采集", "screenshot"
                            elif p["part"] == "B":
                                credit, itype = "GitHub 仓库卡片 · 官方社交预览", "repo"
                            else:
                                credit, itype = "Hugging Face 官方预览图", "og"
                            assets[slug] = {"img": big, "imgSmall": small, "imgType": itype, "credit": credit, "source": p["slug"]}
                            source_count["prior_" + p["part"]] += 1
                            done = True
                            break
                    except Exception:
                        continue
        # 2) fresh Playwright capture
        if not done and not force_og:
            info = capture_report.get(slug)
            png = CAPTURE_ROOT / f"{slug}.png"
            if info and info.get("ok") and png.exists():
                try:
                    img = Image.open(png)
                    img.load()
                    sd, colors = raster_stats(img)
                    if sd >= 12 and colors >= 24:
                        big, small = export_raster(img, slug)
                        assets[slug] = {"img": big, "imgSmall": small, "imgType": "capture", "credit": "真实首页截图 · 2026.12 采集", "source": info.get("url", it["url"])}
                        source_count["capture"] += 1
                        done = True
                except Exception:
                    pass
        # 3) GitHub card
        if not done and it.get("repo"):
            img = fetch_gh_card(it["repo"], slug)
            if img is not None:
                big, small = export_raster(img, slug)
                assets[slug] = {"img": big, "imgSmall": small, "imgType": "repo", "credit": "GitHub 仓库卡片 · 官方社交预览", "source": f"https://github.com/{it['repo']}"}
                source_count["github"] += 1
                done = True
        # 4) website og:image
        if not done and not host(it["url"]).endswith("github.com"):
            got = fetch_og_image(it["url"], slug)
            if got is not None:
                img, og_url = got
                big, small = export_raster(img, slug)
                assets[slug] = {"img": big, "imgSmall": small, "imgType": "og", "credit": "官网社交预览图", "source": og_url}
                source_count["og"] += 1
                done = True
        # 5) original poster
        if not done:
            # use 1-based id in poster; data ids are already assigned
            svg = poster_svg(it, total, it["accent"], it["catEn"])
            path = COVERS / f"{slug}.svg"
            path.write_text(svg, encoding="utf-8")
            assets[slug] = {"img": f"assets/covers/{slug}.svg", "imgSmall": f"assets/covers/{slug}.svg", "imgType": "poster", "credit": "AI ATLAS 原创封面", "source": "generated"}
            source_count["poster"] += 1
            fallback_list.append(slug)

    # Reuse an already-fetched official OG image when the main domain is Cloudflare-protected.
    for target, source_slug in {"arena": "arena-code"}.items():
        src = assets.get(source_slug) or {}
        if assets.get(target, {}).get("imgType") == "poster" and src.get("imgType") == "og":
            for suffix in ("", ".400"):
                shutil.copyfile(ROOT / f"assets/shots/{source_slug}{suffix}.webp", ROOT / f"assets/shots/{target}{suffix}.webp")
            assets[target] = {"img": f"assets/shots/{target}.webp", "imgSmall": f"assets/shots/{target}.400.webp", "imgType": "og", "credit": "官网社交预览图", "source": src.get("source")}
            source_count["og"] += 1
            source_count["poster"] -= 1
            if target in fallback_list:
                fallback_list.remove(target)
            if (COVERS / f"{target}.svg").exists():
                (COVERS / f"{target}.svg").unlink()

    (ROOT / "data" / "assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1), encoding="utf-8")
    print("assets:", dict(source_count), "total", len(assets))
    print("fallback posters:", len(fallback_list))
    if fallback_list:
        print("  " + ", ".join(fallback_list))


if __name__ == "__main__":
    main()
