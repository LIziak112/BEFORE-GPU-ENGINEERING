#!/usr/bin/env python3
"""
BEFORE-GPU-ENGINEERING Lossless SVG Slot Extraction, Application & Dual-Core QA Pipeline.
Strictly preserves every non-text byte of inline <svg> blocks (viewBox, feTurbulence,
feDisplacementMap, CDATA styles, <path> coordinates, <tspan> attributes).
"""

import argparse
import concurrent.futures
import glob
import html as html_lib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple
from bs4 import BeautifulSoup, Comment

REPO_DIR = Path(os.environ.get("BGE_REPO_DIR", str(Path(__file__).resolve().parent.parent)))
_DEFAULT_REF = REPO_DIR.parent / "bge-en-ref" if (REPO_DIR.parent / "bge-en-ref").exists() else Path("/working_dir/repos/bge-en-ref")
REF_DIR = Path(os.environ.get("BGE_REF_DIR", str(_DEFAULT_REF)))
WORK_DIR = REPO_DIR / "work"
META_DIR = REPO_DIR / "translation_meta"

LXGW_FONT_LINK = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/lxgw-wenkai-webfont@1.7.0/style.css">'

SVG_RE = re.compile(r"<svg\b[\s\S]*?</svg>")
TEXT_TAG_RE = re.compile(r"(<text\b[^>]*>)([\s\S]*?)(</text>)")
TAG_SPLIT_RE = re.compile(r"(<[^>]+>)")

BLOCK_TAGS = {"h1", "h2", "h3", "p", "li"}


def xml_escape_text(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def visual_width(s: str) -> float:
    w = 0.0
    for ch in s:
        code = ord(ch)
        if (
            0x4E00 <= code <= 0x9FFF
            or 0x3400 <= code <= 0x4DBF
            or 0x3000 <= code <= 0x303F
            or 0xFF00 <= code <= 0xFFEF
            or 0x2000 <= code <= 0x206F and ch in "—…“”‘’"
        ):
            w += 1.85
        else:
            w += 1.0
    return w


def is_keep_as_is_svg_text(s: str) -> bool:
    t = s.strip()
    if not t:
        return True
    # Pure symbols, digits, arrows, single letter, or simple identifiers like T0, SM 0, vs
    if re.fullmatch(r"[\d\s\.\,\+\-\×\÷\=\→\←\↓\↑\⋯\…\(\)\[\]\{\}\/\:\;\%\*\&\#\?\!\|\<\>]+", t):
        return True
    if len(t) == 1 and re.fullmatch(r"[A-Za-z0-9]", t):
        return True
    if len(t) == 2 and (re.search(r"\d", t) or t.upper() in {"SM", "OS", "AI", "IO", "L1", "L2", "L3", "PC", "ID", "KV", "UM", "FE", "BK", "TN", "WN", "KG"}):
        return True
    if t.lower() in {"vs", "vs."}:
        return True
    return False


def load_chapter_map() -> Dict[int, Path]:
    titles_path = META_DIR / "chapter_titles.json"
    if titles_path.exists():
        data = json.loads(titles_path.read_text(encoding="utf-8"))
        return {int(k): Path(v["path"]) for k, v in data["chapters"].items()}
    mapping = {}
    for p in glob.glob(str(REF_DIR / "*" / "chapter-*.html")):
        m = re.search(r"chapter-(\d+)\.html$", p)
        if m:
            mapping[int(m.group(1))] = Path(p).relative_to(REF_DIR)
    return mapping


def parse_chapters_arg(spec: str, available: Dict[int, Path]) -> List[int]:
    if spec.strip().lower() == "all":
        return sorted(available.keys())
    result = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            for n in range(int(a), int(b) + 1):
                if n in available:
                    result.add(n)
        else:
            n = int(part)
            if n in available:
                result.add(n)
    return sorted(result)


def read_ref_text(rel_path: str) -> str:
    p = REF_DIR / rel_path
    if p.exists():
        return p.read_text(encoding="utf-8")
    import subprocess
    return subprocess.check_output(["git", "show", f"main:{Path(rel_path).as_posix()}"], cwd=REPO_DIR, text=True)


def freeze_svgs(raw_html: str) -> Tuple[str, List[str]]:
    svgs: List[str] = []

    def _repl(m: re.Match) -> str:
        idx = len(svgs)
        svgs.append(m.group(0))
        return f"<!--__BGE_SVG_SLOT_{idx}__-->"

    stripped = SVG_RE.sub(_repl, raw_html)
    return stripped, svgs


def extract_svg_slots(svgs: List[str]) -> List[Dict[str, Any]]:
    slots: List[Dict[str, Any]] = []
    for svg_idx, svg_str in enumerate(svgs):
        for text_idx, m in enumerate(TEXT_TAG_RE.finditer(svg_str)):
            open_tag, inner, _ = m.group(1), m.group(2), m.group(3)
            attrs = {}
            for attr in ("x", "y", "font-size", "text-anchor"):
                am = re.search(rf'\b{attr}="([^"]*)"', open_tag)
                if am:
                    attrs[attr] = am.group(1)
            parts = TAG_SPLIT_RE.split(inner)
            seg_idx = 0
            for part in parts:
                if not part or part.startswith("<"):
                    continue
                if not part.strip():
                    continue
                lead_ws = part[: len(part) - len(part.lstrip())]
                trail_ws = part[len(part.rstrip()) :]
                core = html_lib.unescape(part.strip())
                slots.append(
                    {
                        "id": f"svg_{svg_idx}_t_{text_idx}_s_{seg_idx}",
                        "svg_idx": svg_idx,
                        "text_idx": text_idx,
                        "seg_idx": seg_idx,
                        "attrs": attrs,
                        "lead_ws": lead_ws,
                        "trail_ws": trail_ws,
                        "src": core,
                        "keep_as_is": is_keep_as_is_svg_text(core),
                        "max_cjk_chars": max(4, round(len(core) * 0.58)),
                        "zh": core if is_keep_as_is_svg_text(core) else "",
                    }
                )
                seg_idx += 1
    return slots


def apply_svg_slots(svgs: List[str], svg_slots: List[Dict[str, Any]]) -> List[str]:
    lookup: Dict[Tuple[int, int, int], Dict[str, Any]] = {}
    for s in svg_slots:
        lookup[(s["svg_idx"], s["text_idx"], s["seg_idx"])] = s

    out_svgs: List[str] = []
    for svg_idx, svg_str in enumerate(svgs):
        text_counter = {"idx": 0}

        def _repl_text(m: re.Match) -> str:
            t_idx = text_counter["idx"]
            text_counter["idx"] += 1
            open_tag, inner, close_tag = m.group(1), m.group(2), m.group(3)
            parts = TAG_SPLIT_RE.split(inner)
            seg_idx = 0
            new_parts = []
            for part in parts:
                if not part or part.startswith("<") or not part.strip():
                    new_parts.append(part)
                    continue
                slot = lookup.get((svg_idx, t_idx, seg_idx))
                if slot is not None:
                    zh_val = slot.get("zh") if slot.get("zh") not in (None, "") else slot["src"]
                    new_parts.append(
                        f"{slot.get('lead_ws', '')}{xml_escape_text(zh_val)}{slot.get('trail_ws', '')}"
                    )
                else:
                    new_parts.append(part)
                seg_idx += 1
            return open_tag + "".join(new_parts) + close_tag

        out_svgs.append(TEXT_TAG_RE.sub(_repl_text, svg_str))
    return out_svgs


def strip_svg_text_for_geometry_check(svg_str: str) -> str:
    def _repl_text(m: re.Match) -> str:
        open_tag, inner, close_tag = m.group(1), m.group(2), m.group(3)
        parts = TAG_SPLIT_RE.split(inner)
        kept = []
        for part in parts:
            if part.startswith("<"):
                kept.append(part)
            elif not part.strip():
                kept.append(part)
            else:
                lead_ws = part[: len(part) - len(part.lstrip())]
                trail_ws = part[len(part.rstrip()) :]
                kept.append(lead_ws + "__TXT__" + trail_ws)
        return open_tag + "".join(kept) + close_tag

    return TEXT_TAG_RE.sub(_repl_text, svg_str)


def find_body_block_elements(grid) -> List[Any]:
    elements = []
    for el in grid.find_all(True):
        is_target = (el.name in BLOCK_TAGS) or (
            el.name == "span" and "annotation" in (el.get("class") or [])
        )
        if not is_target:
            continue
        # Skip if nested inside another already-targeted block
        parent = el.parent
        nested = False
        while parent is not None and parent is not grid:
            if parent.name in BLOCK_TAGS or (
                parent.name == "span" and "annotation" in (parent.get("class") or [])
            ):
                nested = True
                break
            parent = parent.parent
        if not nested:
            elements.append(el)
    return elements


def extract_one(args: Tuple[int, str]) -> str:
    ch_num, rel_path = args
    raw_html = read_ref_text(str(rel_path))
    stripped_html, svgs = freeze_svgs(raw_html)
    soup = BeautifulSoup(stripped_html, "html.parser")

    head_title = soup.title.get_text() if soup.title else ""
    nav_prev_el = soup.find("a", class_="nav-prev")
    nav_next_el = soup.find("a", class_="nav-next")
    title_row = soup.find("div", class_="notebook-title-row")
    title_row_span = title_row.find("span") if title_row else None

    grid = soup.find("div", class_="notebook-grid-content")
    block_els = find_body_block_elements(grid) if grid else []
    body_blocks = []
    for idx, el in enumerate(block_els):
        body_blocks.append(
            {
                "id": f"block_{idx}",
                "tag": el.name,
                "classes": el.get("class") or [],
                "src_html": el.decode_contents().strip(),
                "zh_html": "",
            }
        )

    svg_slots = extract_svg_slots(svgs)

    payload = {
        "chapter": ch_num,
        "rel_path": rel_path,
        "svg_count": len(svgs),
        "head_title": {"src": head_title, "zh": ""},
        "nav_prev": {"src": nav_prev_el.get_text(), "zh": ""} if nav_prev_el else None,
        "nav_next": {"src": nav_next_el.get_text(), "zh": ""} if nav_next_el else None,
        "title_row_span": {
            "src_html": title_row_span.decode_contents().strip(),
            "zh_html": "",
        }
        if title_row_span
        else None,
        "body_blocks": body_blocks,
        "svg_slots": svg_slots,
    }

    WORK_DIR.mkdir(parents=True, exist_ok=True)
    out_path = WORK_DIR / f"ch-{ch_num}.src.json"
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return f"ch-{ch_num}: {len(body_blocks)} body blocks, {len(svgs)} SVGs ({len(svg_slots)} SVG text slots)"


def apply_one(args: Tuple[int, str]) -> str:
    ch_num, rel_path = args
    zh_path = WORK_DIR / f"ch-{ch_num}.zh.json"
    if not zh_path.exists():
        raise FileNotFoundError(f"Missing translation file: {zh_path}")
    data = json.loads(zh_path.read_text(encoding="utf-8"))

    raw_html = read_ref_text(str(rel_path))
    stripped_html, svgs = freeze_svgs(raw_html)
    soup = BeautifulSoup(stripped_html, "html.parser")

    # 1. lang="zh-CN"
    html_tag = soup.find("html")
    if html_tag:
        html_tag["lang"] = "zh-CN"

    # 2. Inject LXGW WenKai webfont before ../style.css
    head = soup.find("head")
    if head and "lxgw-wenkai-webfont" not in str(head):
        style_link = head.find("link", href=re.compile(r"style\.css"))
        font_tag = BeautifulSoup(LXGW_FONT_LINK, "html.parser").link
        if style_link:
            style_link.insert_before(font_tag)
            style_link.insert_before("\n  ")
        else:
            head.append(font_tag)

    # 3. Title & Nav
    if soup.title and data.get("head_title") and data["head_title"].get("zh"):
        soup.title.string = data["head_title"]["zh"]

    nav_prev_el = soup.find("a", class_="nav-prev")
    if nav_prev_el and data.get("nav_prev") and data["nav_prev"].get("zh"):
        nav_prev_el.string = data["nav_prev"]["zh"]

    nav_next_el = soup.find("a", class_="nav-next")
    if nav_next_el and data.get("nav_next") and data["nav_next"].get("zh"):
        nav_next_el.string = data["nav_next"]["zh"]

    # 4. Title row & index/home links
    title_row = soup.find("div", class_="notebook-title-row")
    if title_row:
        title_row_span = title_row.find("span")
        if title_row_span and data.get("title_row_span") and data["title_row_span"].get("zh_html"):
            frag = BeautifulSoup(data["title_row_span"]["zh_html"], "html.parser")
            title_row_span.clear()
            for child in list(frag.contents):
                title_row_span.append(child)
        for a in title_row.find_all("a", class_="index-link"):
            txt = a.get_text().strip().lower()
            if txt == "index":
                a.string = "目录"
            elif txt == "home":
                a.string = "首页"

    # 5. Body blocks
    grid = soup.find("div", class_="notebook-grid-content")
    block_els = find_body_block_elements(grid) if grid else []
    zh_blocks = data.get("body_blocks", [])
    if len(block_els) != len(zh_blocks):
        raise ValueError(
            f"ch-{ch_num}: block count mismatch (HTML={len(block_els)}, JSON={len(zh_blocks)})"
        )
    for el, b in zip(block_els, zh_blocks):
        content_html = b.get("zh_html") or b.get("src_html", "")
        frag = BeautifulSoup(content_html, "html.parser")
        el.clear()
        for child in list(frag.contents):
            el.append(child)

    # 6. Restore SVGs with translated <text> slots
    out_svgs = apply_svg_slots(svgs, data.get("svg_slots", []))
    rendered = str(soup)
    for idx, svg_str in enumerate(out_svgs):
        placeholder = f"<!--__BGE_SVG_SLOT_{idx}__-->"
        if placeholder not in rendered:
            raise RuntimeError(f"ch-{ch_num}: lost SVG placeholder {placeholder}")
        rendered = rendered.replace(placeholder, svg_str, 1)

    target_file = REPO_DIR / rel_path
    target_file.write_text(rendered, encoding="utf-8")
    return f"ch-{ch_num}: applied -> {rel_path}"


def verify_one(args: Tuple[int, str, Dict[str, Any]]) -> Dict[str, Any]:
    ch_num, rel_path, glossary = args
    tgt_file = REPO_DIR / rel_path
    errors: List[str] = []
    warnings: List[str] = []

    if not tgt_file.exists():
        return {"chapter": ch_num, "errors": [f"Missing target file {rel_path}"], "warnings": []}

    ref_html = read_ref_text(str(rel_path))
    tgt_html = tgt_file.read_text(encoding="utf-8")

    ref_stripped, ref_svgs = freeze_svgs(ref_html)
    tgt_stripped, tgt_svgs = freeze_svgs(tgt_html)

    # Check 1: SVG geometry zero-loss
    if len(ref_svgs) != len(tgt_svgs):
        errors.append(f"SVG count mismatch: ref={len(ref_svgs)}, tgt={len(tgt_svgs)}")
    else:
        for i, (r_svg, t_svg) in enumerate(zip(ref_svgs, tgt_svgs)):
            r_geom = strip_svg_text_for_geometry_check(r_svg)
            t_geom = strip_svg_text_for_geometry_check(t_svg)
            if r_geom != t_geom:
                errors.append(f"SVG #{i} non-text geometry/filter/attribute modified!")

    # Check 2: Node & highlight conservation
    ref_text_count = sum(len(TEXT_TAG_RE.findall(s)) for s in ref_svgs)
    tgt_text_count = sum(len(TEXT_TAG_RE.findall(s)) for s in tgt_svgs)
    if ref_text_count != tgt_text_count:
        errors.append(f"SVG <text> count mismatch: ref={ref_text_count}, tgt={tgt_text_count}")

    ref_soup = BeautifulSoup(ref_stripped, "html.parser")
    tgt_soup = BeautifulSoup(tgt_stripped, "html.parser")

    if (tgt_soup.find("html") or {}).get("lang") != "zh-CN":
        errors.append('Missing <html lang="zh-CN">')

    if "lxgw-wenkai-webfont" not in tgt_html:
        errors.append("Missing LXGW WenKai webfont link in <head>")

    ref_callouts = len(ref_soup.find_all(class_="callout-box"))
    tgt_callouts = len(tgt_soup.find_all(class_="callout-box"))
    if ref_callouts != tgt_callouts:
        errors.append(f".callout-box count mismatch: ref={ref_callouts}, tgt={tgt_callouts}")

    hl_classes = {"hl-yellow", "hl-pink", "hl-blue", "hl-green", "hl-red"}
    ref_hl = sum(
        1 for el in ref_soup.find_all(True) if hl_classes.intersection(el.get("class") or [])
    )
    tgt_hl = sum(
        1 for el in tgt_soup.find_all(True) if hl_classes.intersection(el.get("class") or [])
    )
    if ref_hl > 0 and tgt_hl < int(ref_hl * 0.85):
        errors.append(f"Inline highlight loss: ref={ref_hl}, tgt={tgt_hl}")

    # Check 3: Untranslated English sentences (4+ consecutive ordinary English words)
    keep_tokens = set(t.lower() for t in glossary.get("keep_english_tokens", []))
    # Remove code, script, style, notebook-header before scanning
    scan_soup = BeautifulSoup(tgt_stripped, "html.parser")
    for tag in scan_soup.find_all(["code", "script", "style"]):
        tag.decompose()
    hdr = scan_soup.find("div", class_="notebook-header")
    if hdr:
        hdr.decompose()

    grid = scan_soup.find("div", class_="notebook-grid-content")
    text_chunks = []
    if grid:
        for el in find_body_block_elements(grid):
            text_chunks.append(("body", el.get_text(" ", strip=True)))
    for s_idx, t_svg in enumerate(tgt_svgs):
        for t_m in TEXT_TAG_RE.finditer(t_svg):
            plain = re.sub(r"<[^>]+>", " ", t_m.group(2))
            text_chunks.append((f"svg_{s_idx}", html_lib.unescape(plain).strip()))

    en_run_re = re.compile(r"\b([A-Za-z]{2,}(?:\s+[A-Za-z]{2,}){3,})\b")
    for loc, txt in text_chunks:
        for m in en_run_re.finditer(txt):
            words = [w.lower() for w in m.group(1).split()]
            non_keep = [w for w in words if w not in keep_tokens]
            if len(non_keep) >= 4:
                errors.append(f"Untranslated English phrase in {loc}: '{m.group(1)[:60]}'")

    # Check 4: SVG text width overflow warning
    ref_slots = extract_svg_slots(ref_svgs)
    tgt_slots = extract_svg_slots(tgt_svgs)
    if len(ref_slots) == len(tgt_slots):
        for rs, ts in zip(ref_slots, tgt_slots):
            if len(rs["src"]) >= 8:
                rw = visual_width(rs["src"])
                tw = visual_width(ts["src"])
                if rw > 0 and tw > rw * 1.40:
                    warnings.append(
                        f"{rs['id']} width {tw:.1f} > 1.40x ref {rw:.1f}: '{rs['src']}' -> '{ts['src']}'"
                    )

    # Check 5: Forbidden glossary translations & local link existence
    full_visible = (grid.get_text(" ") if grid else "") + " " + " ".join(
        ts["src"] for ts in tgt_slots
    )
    for bad in glossary.get("forbidden_translations", []):
        if bad in full_visible:
            errors.append(f"Forbidden translation found: '{bad}'")

    for tag in tgt_soup.find_all(["a", "link", "script"]):
        url = tag.get("href") or tag.get("src")
        if not url or url.startswith(("http://", "https://", "#", "mailto:", "javascript:")):
            continue
        resolved = (tgt_file.parent / url.split("#")[0].split("?")[0]).resolve()
        if not resolved.exists():
            errors.append(f"Broken local link: {url}")

    return {
        "chapter": ch_num,
        "rel_path": rel_path,
        "svg_count": len(tgt_svgs),
        "svg_text_count": tgt_text_count,
        "hl_ref": ref_hl,
        "hl_tgt": tgt_hl,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="BGE lossless translation pipeline")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("extract", "apply", "verify"):
        p = sub.add_parser(name)
        p.add_argument("--chapters", required=True, help="e.g. 1-3 or 4,5,6 or all")
        p.add_argument("--jobs", type=int, default=2, help="Parallel worker count (default 2)")

    args = parser.parse_args()
    ch_map = load_chapter_map()
    chapters = parse_chapters_arg(args.chapters, ch_map)
    if not chapters:
        print("No matching chapters found.", file=sys.stderr)
        return 1

    if args.cmd == "extract":
        tasks = [(c, str(ch_map[c])) for c in chapters]
        with concurrent.futures.ProcessPoolExecutor(max_workers=args.jobs) as ex:
            for res in ex.map(extract_one, tasks):
                print(res)
        return 0

    if args.cmd == "apply":
        tasks = [(c, str(ch_map[c])) for c in chapters]
        with concurrent.futures.ProcessPoolExecutor(max_workers=args.jobs) as ex:
            for res in ex.map(apply_one, tasks):
                print(res)
        return 0

    if args.cmd == "verify":
        glossary = json.loads((META_DIR / "glossary.json").read_text(encoding="utf-8"))
        tasks = [(c, str(ch_map[c]), glossary) for c in chapters]
        total_err = 0
        total_warn = 0
        with concurrent.futures.ProcessPoolExecutor(max_workers=args.jobs) as ex:
            for r in ex.map(verify_one, tasks):
                ec, wc = len(r["errors"]), len(r["warnings"])
                total_err += ec
                total_warn += wc
                status = "PASS" if ec == 0 and wc == 0 else ("WARN" if ec == 0 else "FAIL")
                print(
                    f"[{status}] ch-{r['chapter']} ({r['rel_path']}) | "
                    f"SVGs={r['svg_count']} (<text>={r['svg_text_count']}) | "
                    f"hl={r['hl_tgt']}/{r['hl_ref']} | errors={ec} warnings={wc}"
                )
                for e in r["errors"]:
                    print(f"   ERROR: {e}")
                for w in r["warnings"]:
                    print(f"   WARN:  {w}")
        print(f"\nSummary: {len(chapters)} chapters checked, {total_err} errors, {total_warn} warnings.")
        return 0 if total_err == 0 else 2

    return 1


if __name__ == "__main__":
    sys.exit(main())
