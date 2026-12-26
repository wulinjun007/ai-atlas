#!/usr/bin/env python3
"""Refresh GitHub star counts for every repository referenced by data/items.json."""
from __future__ import annotations

import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fetch(repo: str):
    p = subprocess.run(
        ["gh", "api", f"repos/{repo}", "--jq", "{stars: .stargazers_count, archived: .archived, fullName: .full_name}"],
        capture_output=True, text=True,
    )
    if p.returncode != 0:
        return repo, None
    try:
        return repo, json.loads(p.stdout)
    except json.JSONDecodeError:
        return repo, None


def main() -> None:
    data = json.loads((ROOT / "data" / "items.json").read_text(encoding="utf-8"))
    repos = sorted({it["repo"] for it in data["items"] if it.get("repo")})
    out = {}
    with ThreadPoolExecutor(max_workers=6) as ex:
        for repo, info in ex.map(fetch, repos):
            if info:
                out[repo] = info
            else:
                print("skip (not found):", repo)
    dest = ROOT / "data" / "stars.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"wrote {dest.relative_to(ROOT)} with {len(out)} repositories")


if __name__ == "__main__":
    main()
