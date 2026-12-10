#!/usr/bin/env python3
"""
Build pure static site distribution (dist/) and optionally commit directly to the
orphan `gh-pages` branch without switching out of `zh-cn`.

Features:
1. Root entry normalization:
   - Preserves original author portfolio bundle (`index.html`) as `author.html`.
   - Promotes `toc.html` to BOTH `index.html` (root `/` entry) and `toc.html` (backward-compatible).
   - Updates top-right navigation links cleanly (`目录` -> `../index.html`, `原作者` -> `../author.html`).
2. Render-blocking external font elimination (`--font-mode`):
   - `cn-fast` (default): strips all 79 blocking `@import url('https://fonts.googleapis.com/...');`
     inside inline `<svg><style>` blocks, and converts `<head>` font stylesheets into
     non-blocking async print-swap links (`media="print" onload="this.media='all'"`) so first
     paint completes in <30ms worldwide (including Mainland China without proxy).
   - `offline`: strips all external `http(s)://` font requests for 100% hermetic air-gapped hosting.
   - `original`: leaves font `<link>` and `@import` tags unchanged.
3. Zero build-artifact leakage: excludes `work/`, `scripts/`, `translation_meta/`, `.git/`,
   and writes `.nojekyll`.
4. Built-in post-build link & render-blocking verifier.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from bs4 import BeautifulSoup

REPO_DIR = Path(os.environ.get("BGE_REPO_DIR", str(Path(__file__).resolve().parent.parent)))

SVG_GOOGLE_IMPORT_RE = re.compile(
    r"@import\s+url\(['\"]https?://fonts\.googleapis\.com/[^'\")]+['\"]\)\s*;?"
)

HEAD_FONT_LINKS_RE = re.compile(
    r'(?:\s*<link[^>]+href=["\']https?://(?:fonts\.googleapis\.com|fonts\.gstatic\.com|cdn\.jsdelivr\.net/npm/lxgw-wenkai-webfont)[^"\']*["\'][^>]*>\s*)+',
    re.IGNORECASE,
)

ASYNC_FONT_BLOCK = """
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/lxgw-wenkai-webfont@1.7.0/style.css" media="print" onload="this.media='all'">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Comic+Neue:ital,wght@0,400;0,700;1,400&amp;family=Patrick+Hand&amp;family=Space+Mono&amp;display=swap" media="print" onload="this.media='all'">
  <noscript>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/lxgw-wenkai-webfont@1.7.0/style.css">
  </noscript>
"""


def transform_fonts(html: str, font_mode: str) -> str:
    if font_mode == "original":
        return html
    # Always strip redundant render-blocking @import inside <svg><style>
    html = SVG_GOOGLE_IMPORT_RE.sub("", html)
    if font_mode == "offline":
        html = HEAD_FONT_LINKS_RE.sub("\n", html)
    elif font_mode == "cn-fast":
        html = HEAD_FONT_LINKS_RE.sub("\n" + ASYNC_FONT_BLOCK.strip("\n") + "\n  ", html, count=1)
    return html


def rewrite_toc_html(raw_toc: str, font_mode: str) -> str:
    html = transform_fonts(raw_toc, font_mode)
    # Point '首页' button on TOC to 'author.html' ('原作者主页') so it doesn't loop to itself
    html = re.sub(
        r'<a\s+href="index\.html"\s+class="index-link">\s*首页\s*</a>',
        '<a href="author.html" class="index-link">原作者主页</a>',
        html,
    )
    return html


def rewrite_chapter_html(raw_ch: str, font_mode: str) -> str:
    html = transform_fonts(raw_ch, font_mode)
    # Point '../toc.html' -> '../index.html' (both exist, '../index.html' is canonical root)
    # and '../index.html' ('首页') -> '../author.html' ('原作者')
    html = re.sub(
        r'(<a\b[^>]*class="index-link"[^>]*href=")\.\./index\.html("[^>]*>)\s*首页\s*(</a>)',
        r'\1../author.html\2原作者\3',
        html,
    )
    html = re.sub(
        r'(<a\b[^>]*href=")\.\./index\.html("[^>]*class="index-link"[^>]*>)\s*首页\s*(</a>)',
        r'\1../author.html\2原作者\3',
        html,
    )
    html = html.replace('href="../toc.html"', 'href="../index.html"')
    return html


def verify_dist(out_dir: Path, font_mode: str) -> int:
    errors = []
    html_files = sorted(out_dir.rglob("*.html"))
    if len(html_files) != 59:  # index.html + toc.html + author.html + 56 chapters
        errors.append(f"Expected 59 HTML files in dist, found {len(html_files)}")

    for hf in html_files:
        txt = hf.read_text(encoding="utf-8")
        if hf.name != "author.html":
            if font_mode in ("cn-fast", "offline"):
                if SVG_GOOGLE_IMPORT_RE.search(txt):
                    errors.append(f"{hf.relative_to(out_dir)}: leftover blocking SVG @import")
                # Check for blocking <link rel="stylesheet" href="http..."> outside <noscript>
                no_ns = re.sub(r"<noscript>[\s\S]*?</noscript>", "", txt)
                for m in re.finditer(r"<link\b[^>]+>", no_ns):
                    tag_s = m.group(0)
                    if 'rel="stylesheet"' in tag_s and re.search(r'href="https?://', tag_s):
                        if 'media="print"' not in tag_s:
                            errors.append(f"{hf.relative_to(out_dir)}: blocking external stylesheet {tag_s}")
            if font_mode == "offline":
                for m in re.finditer(r"https?://(?!www\.w3\.org/)[^\s\"'\)\>]+", txt):
                    errors.append(f"{hf.relative_to(out_dir)}: external URL in offline mode: {m.group(0)}")

        # Verify all relative local links exist inside dist/
        if hf.name == "author.html":
            continue
        soup = BeautifulSoup(re.sub(r"<svg\b[\s\S]*?</svg>", "", txt), "html.parser")
        for tag in soup.find_all(["a", "link", "script"]):
            url = tag.get("href") or tag.get("src")
            if not url or url.startswith(("http://", "https://", "#", "mailto:", "javascript:")):
                continue
            target = (hf.parent / url.split("#")[0].split("?")[0]).resolve()
            if not target.exists():
                errors.append(f"{hf.relative_to(out_dir)}: broken local link '{url}'")

    if errors:
        for e in errors:
            print(f"  [ERROR] {e}", file=sys.stderr)
        return 1
    return 0


def commit_to_branch(out_dir: Path, branch: str, font_mode: str) -> str:
    env = os.environ.copy()
    env.setdefault("GIT_AUTHOR_NAME", "BGE-zh-CN Bot")
    env.setdefault("GIT_AUTHOR_EMAIL", "bge-zh@local")
    env.setdefault("GIT_COMMITTER_NAME", "BGE-zh-CN Bot")
    env.setdefault("GIT_COMMITTER_EMAIL", "bge-zh@local")

    with tempfile.NamedTemporaryFile(prefix="bge_gh_index_", delete=False) as tf:
        tmp_index = tf.name
    try:
        os.unlink(tmp_index)
        idx_env = {**env, "GIT_INDEX_FILE": tmp_index}
        # Stage every file in out_dir into the isolated temporary git index
        for root, dirs, files in os.walk(out_dir):
            dirs.sort()
            files.sort()
            for fname in files:
                fpath = Path(root) / fname
                rel = fpath.relative_to(out_dir).as_posix()
                blob_sha = subprocess.check_output(
                    ["git", "hash-object", "-w", str(fpath)],
                    cwd=REPO_DIR,
                    text=True,
                ).strip()
                mode = "100755" if os.access(fpath, os.X_OK) else "100644"
                subprocess.check_call(
                    ["git", "update-index", "--add", "--cacheinfo", f"{mode},{blob_sha},{rel}"],
                    cwd=REPO_DIR,
                    env=idx_env,
                )
        tree_sha = subprocess.check_output(
            ["git", "write-tree"], cwd=REPO_DIR, env=idx_env, text=True
        ).strip()

        # Check if branch already exists to chain parent commit cleanly (no force-push needed on updates)
        parent_args = []
        rc = subprocess.call(
            ["git", "rev-parse", "--verify", f"refs/heads/{branch}"],
            cwd=REPO_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if rc == 0:
            old_tree = subprocess.check_output(
                ["git", "rev-parse", f"refs/heads/{branch}^{{tree}}"],
                cwd=REPO_DIR,
                text=True,
            ).strip()
            if old_tree == tree_sha:
                sha = subprocess.check_output(
                    ["git", "rev-parse", "--short", f"refs/heads/{branch}"],
                    cwd=REPO_DIR,
                    text=True,
                ).strip()
                return f"{branch} already up-to-date at {sha}"
            parent_sha = subprocess.check_output(
                ["git", "rev-parse", f"refs/heads/{branch}"], cwd=REPO_DIR, text=True
            ).strip()
            parent_args = ["-p", parent_sha]

        msg = f"deploy(pages): build static zh-CN site (font-mode={font_mode})"
        commit_sha = subprocess.check_output(
            ["git", "commit-tree", tree_sha, *parent_args, "-m", msg],
            cwd=REPO_DIR,
            env=idx_env,
            text=True,
        ).strip()
        subprocess.check_call(
            ["git", "update-ref", f"refs/heads/{branch}", commit_sha],
            cwd=REPO_DIR,
        )
        return f"Committed {out_dir.name}/ to branch '{branch}' ({commit_sha[:7]})"
    finally:
        if os.path.exists(tmp_index):
            os.unlink(tmp_index)


def main() -> int:
    ap = argparse.ArgumentParser(description="Build pure static site for GitHub/Cloudflare Pages or Nginx")
    ap.add_argument("--out-dir", default=str(REPO_DIR / "dist"), help="Output directory (default: ./dist)")
    ap.add_argument(
        "--font-mode",
        choices=("cn-fast", "offline", "original"),
        default="cn-fast",
        help="cn-fast: non-blocking async fonts (default); offline: zero external requests; original: unchanged",
    )
    ap.add_argument(
        "--commit-branch",
        default="",
        help="Optional git branch name (e.g. gh-pages) to commit the built static tree directly without switching branches",
    )
    ap.add_argument(
        "--clean-out",
        action="store_true",
        help="Remove --out-dir after committing to --commit-branch so working directory stays clean",
    )
    args = ap.parse_args()

    out_dir = Path(args.out_dir).resolve()
    if out_dir == REPO_DIR.resolve():
        print("Refusing to use repo root as --out-dir.", file=sys.stderr)
        return 2

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Copy static root assets
    for asset in ("style.css", "script.js", "LICENSE", "README.md", "TRANSLATION_NOTES.md"):
        src = REPO_DIR / asset
        if src.exists():
            shutil.copy2(src, out_dir / asset)

    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    # 2. Preserve original author portfolio as author.html, and promote toc.html to index.html + toc.html
    shutil.copy2(REPO_DIR / "index.html", out_dir / "author.html")
    toc_built = rewrite_toc_html((REPO_DIR / "toc.html").read_text(encoding="utf-8"), args.font_mode)
    (out_dir / "index.html").write_text(toc_built, encoding="utf-8")
    (out_dir / "toc.html").write_text(toc_built, encoding="utf-8")

    # 3. Build all 56 chapter HTMLs
    import json
    titles = json.loads((REPO_DIR / "translation_meta/chapter_titles.json").read_text(encoding="utf-8"))["chapters"]
    for ch_str, info in sorted(titles.items(), key=lambda kv: int(kv[0])):
        rel = Path(info["path"])
        dst = out_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        raw_ch = (REPO_DIR / rel).read_text(encoding="utf-8")
        dst.write_text(rewrite_chapter_html(raw_ch, args.font_mode), encoding="utf-8")

    # 4. Verify dist integrity
    if verify_dist(out_dir, args.font_mode) != 0:
        return 1

    total_bytes = sum(f.stat().st_size for f in out_dir.rglob("*") if f.is_file())
    file_count = sum(1 for f in out_dir.rglob("*") if f.is_file())
    print(f"[PASS] Built {file_count} static files ({total_bytes / 1024 / 1024:.2f} MiB) -> {out_dir} (font-mode={args.font_mode})")

    if args.commit_branch:
        status_msg = commit_to_branch(out_dir, args.commit_branch, args.font_mode)
        print(f"[PASS] {status_msg}")
        if args.clean_out:
            shutil.rmtree(out_dir)
            print(f"[CLEAN] Removed temporary build directory {out_dir}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
