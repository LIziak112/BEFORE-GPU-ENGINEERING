# Fork 三分支部署与上游 3 行链接 PR 操作指南

本仓库已在 `.git` 中预置好完整的四条分支，解压后无需手工搬运文件即可直接推送上线并发起上游 PR：

| 分支名 | 用途 | 状态 |
| :--- | :--- | :--- |
| `main` | 100% 字节对齐原作者 `BEFORE-GPU-ENGINEERING/main`（用于后续拉取第 53–56 章更新） | 已就绪 |
| `zh-cn` | 中文版完整双语工程主分支（含 `work/*.json`、`translation_meta/` 与校对流水线） | 已就绪 |
| `gh-pages` | 纯净静态发布分支（已剔除工程中间文件、已做外链字体异步去阻塞、根路径 `/` 直达中文目录、保留原作者主页为 `author.html`） | 已由 `scripts/build_pages.py` 构建就绪 |
| `pr/add-zh-cn-translation-link` | 基于原版 `main` 仅在 `README.md` 增加 2 行中文版入口链接的极简 PR 分支 | 已由 `scripts/prepare_upstream_pr.py` 构建就绪 |

## 第一步：在 GitHub 上 Fork 并推送分支（30 秒完成）

1. 登录 GitHub，打开原仓库 `https://github.com/BEFORE-GPU-ENGINEERING/BEFORE-GPU-ENGINEERING`，点击右上角 **Fork**（保持默认仓库名 `BEFORE-GPU-ENGINEERING` 即可；若你修改了仓库名或绑定了自定义域名，只需在推送前跑一行下文的参数覆盖命令）。
2. 在本地解压后的仓库根目录执行：

```bash
# 1. 将 origin 指向你自己的 Fork，将 upstream 指向原作者仓库
git remote set-url origin git@github.com:LIziak112/BEFORE-GPU-ENGINEERING.git
git remote add upstream https://github.com/BEFORE-GPU-ENGINEERING/BEFORE-GPU-ENGINEERING.git 2>/dev/null || true

# 2. 补齐原仓库历史提交（消除 shallow 浅克隆标记，仅需几十 KB）
git fetch --unshallow origin

# 3. 如果你的最终在线地址不是 https://liziak112.github.io/BEFORE-GPU-ENGINEERING/（例如绑定了 Cloudflare Pages 域名），先用实际地址刷新一次 PR 分支：
# python3 scripts/prepare_upstream_pr.py --github-user LIziak112 --repo BEFORE-GPU-ENGINEERING --site-url "https://你的实际域名/"

# 4. 一次性推送中文工程分支、静态发布分支与上游 PR 分支
git push -u origin zh-cn gh-pages pr/add-zh-cn-translation-link
```

## 第二步：开启公开在线阅读站点（先确认站点可访问，再提 PR）

- **方式 A：GitHub Pages（最省心，零配置）**
  1. 进入你的 Fork 仓库 `Settings` → `Pages`。
  2. 在 `Build and deployment` 中选择 `Deploy from a branch`，Branch 选 **`gh-pages`**、目录选 **`/ (root)`**，点击 `Save`。
  3. 等待约 30～60 秒，访问 `https://liziak112.github.io/BEFORE-GPU-ENGINEERING/`，确认直接打开中文数字手账主目录（`gh-pages` 分支已将外链字体改为非阻塞异步加载，国内网络也不会卡白屏）。
  4. 可选：在仓库 `Settings` → `General` → `Default branch` 中将默认分支设为 `zh-cn`，这样别人点进你的仓库主页直接看到中文版 `README.md`。

- **方式 B：Cloudflare Pages（国内直连更快，免费无限流量）**
  1. 在 Cloudflare Dashboard → `Workers & Pages` → `Create` → 连接你的 GitHub Fork 仓库。
  2. Production branch 选 **`gh-pages`**，Build command 留空，Build output directory 填 `/` 即可直接发布。
  3. 拿到 Cloudflare Pages 域名后，运行 `python3 scripts/prepare_upstream_pr.py --github-user LIziak112 --repo BEFORE-GPU-ENGINEERING --site-url "https://你的域名/"` 并 `git push -f origin pr/add-zh-cn-translation-link` 更新 PR 链接。

- **（可选）方式 C：在你自己的服务器上挂一份纯离线私有镜像自用**
  若想在完全断网或零外链环境下自用秒开，可导出零外链版本并同步到服务器独立静态目录（**建议仅自用，不把业务机域名写进公开 PR**）：
  ```bash
  python3 scripts/build_pages.py --font-mode offline --out-dir /tmp/bge-offline
  # 上传 /tmp/bge-offline 到服务器 /var/www/bge-zh 后，在 Nginx server 块内添加：
  # location ^~ /gpu-notes/ {
  #     alias /var/www/bge-zh/;
  #     index index.html;
  #     gzip_static on;
  #     expires 7d;
  # }
  ```

## 第三步：向上游发起 3 行 README 链接 PR（高合入率模板）

确认 `https://liziak112.github.io/BEFORE-GPU-ENGINEERING/` 已能正常打开后，访问：
`https://github.com/BEFORE-GPU-ENGINEERING/BEFORE-GPU-ENGINEERING/compare/main...LIziak112:BEFORE-GPU-ENGINEERING:pr/add-zh-cn-translation-link`

核对页面下方的 Diff **只有 `README.md` 新增 2 行翻译链接**，然后直接复制以下英文标题与正文提交 PR：

### PR Title
```text
docs(readme): add Simplified Chinese (zh-CN) translation link
```

### PR Description
```markdown
## Why

Make *Before GPU Engineering* accessible to Mandarin-speaking developers and students while adding zero maintenance overhead to the upstream repository.

## What changed

- Added a 2-line `🌐 Translations: 简体中文 (Simplified Chinese)` link under the live notebook CTA in `README.md` pointing to the hosted Chinese digital notebook and fork branch.

## Scope & Translation Highlights

- **Full coverage**: All 4 phases / 56 chapters and `toc.html` translated and technically proofread from first principles (`zh-CN`).
- **100% lossless inline SVGs**: All 114 hand-drawn architecture SVGs (2,393 `<text>` nodes) keep every non-text geometry, filter (`feTurbulence` / `feDisplacementMap`), and path byte untouched, with diagram labels fitted cleanly inside existing bounding boxes.
- **32px graph-paper rhythm**: Paired with `LXGW WenKai` handwriting CJK fallback while preserving the strict `32px` notebook baseline grid and MIT license attribution.

## Verification

- Live Chinese notebook: https://liziak112.github.io/BEFORE-GPU-ENGINEERING/
- Translation source branch: https://github.com/LIziak112/BEFORE-GPU-ENGINEERING/tree/zh-cn
```

## 第四步：后续原作者更新第 53–56 章时的增量同步命令

当原作者更新上游章节后，你在本地只需三步即可同步更新并重新发布 `gh-pages`：

```bash
# 1. 拉取上游最新英文 main 分支并检出参考目录
git checkout main && git pull upstream main
git worktree add ../bge-en-ref main

# 2. 切回 zh-cn 抽取新章节、翻译 work/ch-53..56.zh.json 后回写校验
git checkout zh-cn
BGE_REF_DIR=../bge-en-ref python3 scripts/bge_pipeline.py extract --chapters 53-56
# （填入译文后）
BGE_REF_DIR=../bge-en-ref python3 scripts/bge_pipeline.py apply --chapters 53-56
BGE_REF_DIR=../bge-en-ref python3 scripts/bge_pipeline.py verify --chapters all

# 3. 一键重建纯净 gh-pages 分支并推送上线
python3 scripts/build_pages.py --commit-branch gh-pages --clean-out
git worktree remove ../bge-en-ref
git push origin main zh-cn gh-pages
```
