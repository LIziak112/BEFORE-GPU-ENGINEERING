#!/usr/bin/env python3
"""
Full-Site Final Audit for BEFORE-GPU-ENGINEERING (zh-CN) across all 56 chapters,
toc.html, README.md, and index.html integrity.
"""
import concurrent.futures
import json
import re
import sys
from pathlib import Path
from bs4 import BeautifulSoup

import os
REPO = Path(os.environ.get("BGE_REPO_DIR", str(Path(__file__).resolve().parent.parent)))
_DEFAULT_REF = REPO.parent / "bge-en-ref" if (REPO.parent / "bge-en-ref").exists() else Path("/working_dir/repos/bge-en-ref")
REF = Path(os.environ.get("BGE_REF_DIR", str(_DEFAULT_REF)))
TITLES = json.loads((REPO / "translation_meta/chapter_titles.json").read_text(encoding="utf-8"))
CHAPTERS = {int(k): v for k, v in TITLES["chapters"].items()}


def audit_chapter(ch_num: int):
    info = CHAPTERS[ch_num]
    path = REPO / info["path"]
    html = path.read_text(encoding="utf-8")
    soup = BeautifulSoup(re.sub(r"<svg\b[\s\S]*?</svg>", "<!--SVG-->", html), "html.parser")
    issues = []

    expected_zh = info["zh"]
    h1 = soup.find("h1")
    h1_txt = h1.get_text(" ", strip=True) if h1 else ""
    if expected_zh not in h1_txt:
        issues.append(f"ch-{ch_num} <h1> mismatch: got '{h1_txt}', expected '{expected_zh}'")

    title_txt = soup.title.get_text(" ", strip=True) if soup.title else ""
    if expected_zh not in title_txt:
        issues.append(f"ch-{ch_num} <title> mismatch: got '{title_txt}', expected '{expected_zh}'")

    # Verify prev/next links and titles
    nav_prev = soup.find("a", class_="nav-prev")
    if ch_num > 1:
        if not nav_prev:
            issues.append(f"ch-{ch_num} missing .nav-prev")
        else:
            prev_ch = ch_num - 1
            if f"第 {prev_ch} 章" not in nav_prev.get_text():
                issues.append(f"ch-{ch_num} .nav-prev missing '第 {prev_ch} 章': '{nav_prev.get_text()}'")
            target = (path.parent / nav_prev["href"]).resolve()
            if not target.exists():
                issues.append(f"ch-{ch_num} broken .nav-prev href: {nav_prev['href']}")

    nav_next = soup.find("a", class_="nav-next")
    if ch_num < 56:
        if not nav_next:
            issues.append(f"ch-{ch_num} missing .nav-next")
        else:
            next_ch = ch_num + 1
            if f"第 {next_ch} 章" not in nav_next.get_text():
                issues.append(f"ch-{ch_num} .nav-next missing '第 {next_ch} 章': '{nav_next.get_text()}'")
            target = (path.parent / nav_next["href"]).resolve()
            if not target.exists():
                issues.append(f"ch-{ch_num} broken .nav-next href: {nav_next['href']}")

    # Check index/home links
    for a in soup.find_all("a", class_="index-link"):
        t = a.get_text(strip=True)
        if t not in ("目录", "首页"):
            issues.append(f"ch-{ch_num} untranslated .index-link: '{t}'")
        target = (path.parent / a["href"]).resolve()
        if not target.exists():
            issues.append(f"ch-{ch_num} broken .index-link href: {a['href']}")

    return ch_num, issues


def main() -> int:
    all_issues = []

    # 1. index.html byte-exact integrity check (falls back to git branch `main` if REF dir absent)
    import subprocess
    ref_idx_bytes = (REF / "index.html").read_bytes() if (REF / "index.html").exists() else subprocess.check_output(["git", "show", "main:index.html"], cwd=REPO)
    if (REPO / "index.html").read_bytes() != ref_idx_bytes:
        all_issues.append("index.html differs from reference (263KB bundle should remain intact)")

    # 2. toc.html check
    toc_html = (REPO / "toc.html").read_text(encoding="utf-8")
    toc_soup = BeautifulSoup(toc_html, "html.parser")
    if (toc_soup.find("html") or {}).get("lang") != "zh-CN":
        all_issues.append("toc.html missing lang='zh-CN'")
    if "lxgw-wenkai-webfont" not in toc_html:
        all_issues.append("toc.html missing LXGW WenKai webfont")
    toc_links = {a["href"]: a.get_text(strip=True) for a in toc_soup.find_all("a", href=True)}
    for ch_num, info in CHAPTERS.items():
        rel = info["path"]
        if rel not in toc_links:
            all_issues.append(f"toc.html missing link to {rel}")
        elif info["zh"] not in toc_links[rel]:
            all_issues.append(f"toc.html title mismatch for ch-{ch_num}: '{toc_links[rel]}'")
        if not (REPO / rel).exists():
            all_issues.append(f"Missing file {rel}")

    # 3. README.md check
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    for ch_num, info in CHAPTERS.items():
        if info["path"] not in readme:
            all_issues.append(f"README.md missing link to {info['path']}")
        if info["zh"] not in readme:
            all_issues.append(f"README.md missing zh title for ch-{ch_num}")

    # 4. Dual-core chapter audit
    with concurrent.futures.ProcessPoolExecutor(max_workers=2) as ex:
        for ch_num, issues in ex.map(audit_chapter, sorted(CHAPTERS.keys())):
            all_issues.extend(issues)

    print(f"Final Audit: 56 chapters + toc.html + README.md + index.html checked.")
    print(f"Total issues: {len(all_issues)}")
    for item in all_issues:
        print(f"  ISSUE: {item}")
    return 0 if not all_issues else 1


if __name__ == "__main__":
    sys.exit(main())
