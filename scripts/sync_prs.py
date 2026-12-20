#!/usr/bin/env python3
"""Sync recent merged external PRs into README.md and update PR count badges/SVGs."""

from __future__ import annotations

import json
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GH_USERNAME", "tang-ontheway")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"
SVG_PATHS = [ROOT / "assets" / "neofetch-dark.svg", ROOT / "assets" / "neofetch-light.svg"]

START_MARKER = "<!--START_SECTION:recent-merged-prs-->"
END_MARKER = "<!--END_SECTION:recent-merged-prs-->"


def fetch_merged_prs(username: str, per_page: int = 30) -> tuple[int, list[dict]]:
    query = urllib.parse.quote(f"is:pr author:{username} is:merged -user:{username}")
    url = f"https://api.github.com/search/issues?q={query}&sort=updated&order=desc&per_page={per_page}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{username}-profile-sync",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return int(data.get("total_count", 0)), data.get("items", [])


def format_pr_lines(items: list[dict], limit: int = 12) -> str:
    lines: list[str] = []
    for item in items[:limit]:
        repo_url = item.get("repository_url", "")
        repo_full = "/".join(repo_url.rstrip("/").split("/")[-2:])
        number = item.get("number")
        pr_url = item.get("html_url", "")
        title = (item.get("title") or "").replace("\n", " ").strip()
        closed_at = (item.get("closed_at") or item.get("updated_at") or "")[:10]
        lines.append(f"- `{closed_at}` · **[{repo_full}#{number}]({pr_url})** — {title}")
    return "\n".join(lines)


def main() -> None:
    total, items = fetch_merged_prs(USERNAME)
    if total <= 0 or not items:
        print("No merged external PRs returned; skipping update.")
        return

    readme = README_PATH.read_text(encoding="utf-8")

    # Update auto-synced section
    pattern = re.compile(rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}", re.DOTALL)
    replacement = f"{START_MARKER}\n{format_pr_lines(items)}\n{END_MARKER}"
    if pattern.search(readme):
        readme = pattern.sub(replacement, readme, count=1)

    # Update badge count only if direct merged + Copybara/Co-Author (8) exceeds current
    effective_total = total + 8
    m_badge = re.search(r"img\.shields\.io/badge/Accepted_OSS_PRs-(\d+)-8957e5", readme)
    if m_badge and effective_total > int(m_badge.group(1)):
        readme = re.sub(
            r"(img\.shields\.io/badge/Accepted_OSS_PRs-)\d+(-8957e5)",
            rf"\g<1>{effective_total}\g<2>",
            readme,
        )
    README_PATH.write_text(readme, encoding="utf-8")

    # Update neofetch SVGs landed PR count only if it increased
    for svg_path in SVG_PATHS:
        if svg_path.exists():
            svg = svg_path.read_text(encoding="utf-8")
            m_svg = re.search(r'<tspan class="merged">(\d+) Landed</tspan>', svg)
            if m_svg and effective_total > int(m_svg.group(1)):
                svg = re.sub(r'(<tspan class="merged">)\d+( Landed</tspan>)', rf"\g<1>{effective_total}\g<2>", svg)
                svg_path.write_text(svg, encoding="utf-8")

    print(f"Synced {total} merged PRs successfully.")


if __name__ == "__main__":
    main()
