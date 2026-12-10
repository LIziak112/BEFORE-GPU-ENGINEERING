# BEFORE-GPU-ENGINEERING 中文版译风准则（STYLE GUIDE）

## 1. 语体定位：第一性原理硬核手账
原书是作者在方格纸上从晶体管一路推导到 GEMM 调优的“第一人称硬核手账”（*worked out from first principles*）。中文译文必须保持**清澈、利落、有推导推进感的技术白话书面语**——像一位功底极深的系统工程师拿笔在纸上给你讲透硬件物理瓶颈。

## 2. 三大禁忌
1. **严禁欧化翻译腔**：拒绝“它被设计用来……”“当涉及到……时”“作为一个……”“这是为什么……”等生硬直译句式，按中文因果与主谓习惯自然重排语序。
2. **严禁 AI 总结废话与浮夸形容词**：不擅自添油加醋、不拔高抒情、不出现“总而言之，综上所述”等空洞套话。
3. **严禁油腻评书腔、方言俗词或网络烂梗**：保持克制、准确、专业的工程师质感。

## 3. 术语与代码纪律
- 严格遵循 `translation_meta/glossary.json` 中的 `preferred_terms`、`keep_english_tokens` 与 `forbidden_translations`。
- 所有 C++/CUDA 语法标识符（`__global__`、`__shared__`、`__syncthreads()`、`threadIdx`、`blockIdx`、`blockDim`、`gridDim` 等）与数学公式变量原样保留，严禁翻译。
- 中英文混排时，中文与半角英文/数字之间保留一个空格（如 `10,000 个核心`、`GPU 核心`），全角中文标点（`，。：；？！（）“”`）不额外加空格。

## 4. 内联高亮与 SVG 字宽铁律
- **内联视觉标记 100% 守恒**：原文段落中的 `<span class="hl-yellow">`、`<strong class="hl-green">`、`<span class="text-red bold">`、`<span class="arrow">↳</span>`、`<code>` 等荧光笔重点标记，必须在译文中 100% 保留对应标签和 CSS class，并包裹在精准对应的中文核心语义词组上。
- **SVG `<text>` 极简凝练原则**：SVG 图表中的 `<text>` 受手绘方框固定像素坐标约束。1 个汉字的视觉宽度约等于 1.7～2.0 个半角英文字母，因此中文译文字数原则上不超过原英文字符数的 `0.55` 倍，整体视觉宽度不超过原英文的 `1.35` 倍，严禁写出超长句子撑破手绘边框。
- **非文本 SVG 字节零损**：严禁改动 `<svg>` 内除 `<text>` 叶子文本以外的任何字节（包括 `viewBox`、`feTurbulence`、`feDisplacementMap`、`<![CDATA[...]]>` 与 `<path>` 路径）。
