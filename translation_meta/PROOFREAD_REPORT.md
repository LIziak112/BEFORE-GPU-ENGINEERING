# BEFORE-GPU-ENGINEERING 中文版全书深度校对报告（v1.0.2-zh-cn）

## 一、校对覆盖范围与验收结论

| 审计维度 | 覆盖规模 | 终审结果 |
| :--- | :--- | :--- |
| 章节与外围文档 | 全部 56 章 + `toc.html` + `README.md` + `TRANSLATION_NOTES.md` | **100% 逐句双语核对通过** |
| 正文段落块（`body_blocks`） | 1,470 个 HTML 语义块 | **内联荧光笔高亮、`<code>`、箭头与数值 100% 守恒** |
| 手绘架构图（Inline SVGs） | 114 张 SVG（2,393 个 `<text>` 节点 / 2,465 个文本槽位） | **非文本几何字节零改动，0 越界、0 重叠、宽比全量 ≤ 1.25x** |
| 本轮精校手术级修订总数 | **共 355 处**（覆盖全部 52 个正文实质章节，第 53–56 章占位页核验无误） | **`bge_pipeline.py verify` 与 `final_audit.py` 0 错误 / 0 警告** |

## 二、修订类别统计与关键问题剖析

| 修订类别 | 修订数量 | 核心解决的质量问题 |
| :--- | :---: | :--- |
| 硬件微架构与定量数学严谨性（`technical`） | 39 | 修正中文倍数语法病句（如“缩小 100 倍 / 骤降 32 倍 / 砍掉好几倍”修正为“缩减到原来的 1/100 / 跌至 1/32”）；纠正第 23 章分支栅栏死锁硬件机理、第 21 章显存 `on-die` 误称、第 16 章寄存器限制占用率方向反写、第 30 章 `a dozen bytes`（12 字节）失真、第 33 章自回归显存通读比喻歧义、第 52 章片上暂存器分块误译为缓存等。 |
| 术语统一与代码标识符规范（`terminology`） | 44 | 全站原子补全第 23 章 `__syncthreads()` 括号；将第 9 章微型框内易歧义的“寄存”规范为 `Reg`；统一 `Warp`、`Tensor Core`、`Token`、`数据分块（Tile）`、`寄存器堆`、`流（Stream）` 大小写与标准译名。 |
| SVG 图内几何边界与漏译修复（`svg_fit`） | 22 | 修复第 2 章 `第 i 行` 超出 `viewBox` 左边界并碰撞箭头的坐标溢出（改为 `行 i` / `列 j`）；通过无头浏览器视觉抽检捕获并汉化第 23 章图内漏译的 `NO -> 不行` 及 `// BUG! -> // 错误！`；收紧第 3/11/12/16/24/25 章窄框超宽标签，统一 SVG 全角标点。 |
| 破除欧化翻译腔（`translationese`） | 32 | 彻底清除全书“这就是为什么……”“这正是为什么……”“它允许你……”“物理不允许我们……”“在……的情况下”“同时在飞的线程（threads in flight -> 在途运行）”等生硬直译句式。 |
| 剔除网络俗词与语体洗练（`style`） | 218 | 彻底清除“神仙内存”“大实话”“蚊子腿”“快到飞起”“按在地上摩擦”“占着茅坑”“傻等”“干瞪眼”“伺候”“死磕”“扎心”“掉链子”“人畜无害”等口语俗词及不当量词（如“一颗 GPU 线程”“一座大语言模型”），统一为清澈利落的系统工程师书面语。 |

## 三、分章节关键修订明细摘录（全部 56 章逐章清单）

### 第 1 章（共 3 处修订）
- **`block_23`** `[technical]`：`反观 GPU 核心，它只是一个微小的、只管埋头算数的“傻瓜”计算单元——没有硕大的私有缓存，也没有复杂的推测电路。一旦把那些“聪明”部件统统砍掉...` → `反观 GPU 核心，它只是一个微小的、只管埋头算数的“傻瓜”计算单元——没有硕大的私有缓存，也没有复杂的推测电路。一旦把那些“聪明”部件统统砍掉...`（修正中文数学表达错误（“shrinks by a factor of 100”应译为“缩减到原来的 1/100”而非“缩小 100 倍”），并消解句末“这就是……的真正原因”翻译腔。）
- **`block_31`** `[style]`：`你可能会想：既然 GPU 核心这么多，直接把操作系统跑在 GPU 上岂不是快到飞起？恰恰相反，操作系统正是 GPU 最不擅长的那类负载。` → `你可能会想：既然 GPU 核心这么多，直接把操作系统跑在 GPU 上岂不是快得惊人？恰恰相反，操作系统正是 GPU 最不擅长的那类负载。`（去除网络口语“快到飞起”，统一为利落的技术白话书面语。）
- **`block_24`** `[style]`：`庞大的管家与缓存伺候一个极速工人；GPU：精简的管家指挥成千上万个专职算数工人。` → `庞大的管家与缓存服务一个极速工人；GPU：精简的管家指挥数千个专职算术工人。`（去除口语词“伺候”，修正“算数->算术”，并将 thousands 与第 2 章统一为“数千个”。）

### 第 2 章（共 5 处修订）
- **`block_16`** `[style]`：`于是它把每个输出格子分配给各自的微型核心——一个坑位配一个工人，百万级任务齐发。不过，要真正理解为什么 CPU 没法照搬这招，我们得再往下钻一层……` → `于是它把每个输出格子分配给各自的微型核心——一格配一个工人，数百万个格子与工人同时开火。不过，要真正理解为什么 CPU 没法照搬这招，我们得再往...`（去除职场俚语“坑位”，与前文“结果[第 1 格] / 输出格子”保持术语一致，并准确还原“Millions of slots, millions of workers, all firing together”。）
- **`block_26`** `[technical]`：`<strong class="hl-green">GPU 核心</strong>的做法正好相反：它让一位精简的管家统一指挥<em>成百上千</e...` → `<strong class="hl-green">GPU 核心</strong>的做法正好相反：它让一位精简的管家统一指挥<em>数千</em>...`（原文两处均为“thousands of workers”，原译先降级为“成百上千”后又夸大为“成千上万”，统一修正为准确的量级“数千”。）
- **`svg_0_t_1_s_0`** `[svg_fit]`：`第 i 行` → `行 i`（原译“第 i 行”（视觉宽比 1.34x）在 x=15 居中时左边界溢至 x=-5.3，右边界达 x=35.3 触碰右侧箭头起点 M 34,152.5；精简为“行 i”（0.77x，[4.9..25.1]）彻底消除几何碰撞。）
- **`svg_0_t_3_s_0`** `[svg_fit]`：`第 j 列` → `列 j`（原译“第 j 列”视觉宽比 1.34x 超出 1.25x 目标上限，与“行 i”对称精简为“列 j”（0.77x）。）
- **`block_29`** `[style]`：`核心再多也只能干瞪眼` → `核心再多也只能空转等待`（去除口语俗词“干瞪眼”。）

### 第 3 章（共 3 处修订）
- **`block_11`** `[translationese]`：`GPU 扫一眼就知道所有格子彼此独立，直接把任务打散成数百万份，逐一分给各自的微型核心齐头并进。核心之间全程无需互通消息——<strong cl...` → `GPU 扫一眼就知道所有格子彼此独立，直接把任务打散成数百万份，逐一分给各自的微型核心齐头并进。核心之间全程无需互通消息——<strong cl...`（去除浮夸词“理想国”（dream case）与欧化句式“也正是为什么……”。）
- **`block_27`** `[style]`：`<strong>“十月怀胎”定律：</strong>计算机科学里有一句最直白的大实话：<strong class="hl-green">九个妈妈...` → `<strong>“怀胎十月”法则：</strong>计算机科学里有一句最坦诚的铁律：<strong class="hl-green">九位母亲无...`（消除俗词“大实话”及幼儿化口语“九个妈妈……生出一个宝宝”，还原《人月神话》经典工程格言的克制与力度。）
- **`svg_0_t_5_s_0`** `[svg_fit]`：`大幅缩短！` → `骤缩！`（原译“大幅缩短！”视觉宽比达 1.32x（超过 1.25x 目标上限）且额外添加了形容词；精简为“骤缩！”（0.79x），精准贴合右侧骤缩至 20px 的并行色块。）

### 第 4 章（共 2 处修订）
- **`block_29`** `[translationese]`：`<span class="arrow">↳</span> 这就是为什么每一颗正经的 AI 芯片（比如用来训练大模型的 H100 和 A100）全...` → `<span class="arrow">↳</span> 正因如此，几乎所有主力 AI 芯片（比如训练大模型的 H100 和 A100）都清一色...`（消除“这就是为什么……”欧化翻译腔与“正经的/上了”口语词，提升技术表达准确度。）
- **`block_23`** `[style]`：`对着少量数据死磕重度运算的任务` → `在少量数据上密集执行重度运算的任务`（去除口语俗词“死磕”。）

### 第 5 章（共 3 处修订）
- **`block_14`** `[style]`：`<span class="arrow">↳</span> 斜坡区最扎心的真相就在这儿：你花大价钱买了块 FLOPS 翻倍的新芯片，工人现在每秒能...` → `<span class="arrow">↳</span> 斜坡区最残酷的现实就在这儿：你花大价钱买了块 FLOPS 翻倍的新芯片，工人现在每秒能...`（消除网络俚语“扎心”，保持冷峻清晰的工程语体。）
- **`block_26`** `[translationese]`：`这就是为什么只顾着拉高芯片算力、却不看带宽，往往是最大的冤枉钱。一块利用率只有 <span class="text-red bold">20%<...` → `所以，脱离带宽去单纯拔高芯片算力，往往是最大的资金浪费。一块利用率只有 <span class="text-red bold">20%</spa...`（消除“这就是为什么……”欧化句式及口语“冤枉钱”。）
- **`block_30`** `[translationese]`：`当代码顶到平顶时，意味着每一颗核心都已经把双手抡到了极限，再也找不到更高的挡位。` → `代码顶到平顶，就意味着每一颗核心都已经把双手抡到了极限，再也找不到更高的挡位。`（消除“当……时，意味着……”缺主语欧化句式。）

### 第 6 章（共 1 处修订）
- **`svg_0_t_11_s_0`** `[svg_fit]`：`“银行地下金库”` → `“银行的地下金库”`（x=260 左对齐文本对应 x=380 箭头起点，“银行的地下金库”（宽约 108px，右端至 x=368，宽比 0.60x）既与正文第 18 段一致，也在几何上更自然衔接右侧箭头尾部。）

### 第 7 章（共 6 处修订）
- **`block_6`** `[technical]`：`换个办法：把后厨按每 32 人编成一队。现在主厨只需要管大约 <span class="hl-yellow">100 个小队</span>，而不...` → `换个办法：把后厨按每 32 人编成一队。现在主厨只需要管大约 <span class="hl-yellow">100 个小队</span>，而不...`（修正中文倍数定量表达错误（3200 降至 100，“shrank by a factor of 32”应为“缩减到原来的 1/32”而非“缩小了 32 倍”）。）
- **`block_13`** `[style]`：`顺着往下追问核心问题：<strong>到底为什么要把线程捆在一起？</strong>直接给每个线程配一位专属管家、让它们各自放飞岂不是更灵活？为...` → `顺着往下追问核心问题：<strong>到底为什么要把线程捆在一起？</strong>直接给每个线程配一位专属管家、让它们各自独立运行，岂不是更灵...`（去除网络口语“各自放飞”（let it run free），改为“各自独立运行”。）
- **`block_18`** `[style]`：`<strong class="hl-yellow">控制税爆表：</strong>给每位厨师都配一名专属领班和一名质检员，3200 名厨师的后厨...` → `<strong class="hl-yellow">高昂的控制税：</strong>给每位厨师都配一名专属领班和一名质检员，3200 名厨师的后...`（去除网络用语“爆表”，准确对应原文小标题“The control tax:”。）
- **`block_21`** `[technical]`：`面对这三道难题，GPU 给出的统一解法就是 <strong class="hl-blue">Warp</strong>：一名领班、一名质检员，下...` → `面对这三道难题，GPU 给出的统一解法就是 <strong class="hl-blue">Warp</strong>：一名领班、一名质检员，下...`（修正中文倍数定量表达错误（“drops by 32x”应为“骤降至原来的 1/32”而非“骤降 32 倍”）。）
- **`svg_0_t_12_s_0`** `[technical]`：`省硅片：管家减少 32 倍` → `省硅片：管家减至 1/32`（修正 SVG 标签中的中文倍数病句（“32x fewer managers”应为“管家减至 1/32”，视觉宽比同步优化至 0.54x）。）
- **`block_17`** `[style]`：`单单伺候一个工人，这套班子就已经不轻了` → `单单服务一个工人，这套装备就已经不轻了`（去除口语词“伺候/班子”，对齐英文 equipment。）

### 第 8 章（共 3 处修订）
- **`block_9`** `[style]`：`接下来发生的一幕非常扎心。老师先下令：<em>“A 组，现在开始算数学题；B 组，原地坐好别动。”</em>于是 16 名学生埋头计算，另外 1...` → `接下来实际发生的一幕代价惨重。老师先下令：<em>“A 组，现在开始算数学题；B 组，原地坐好别动。”</em>于是 16 名学生埋头计算，另外...`（去除网络口语“扎心”（it's painful），保持工程文本质感。）
- **`block_13`** `[style]`：`紧接着就会冒出一个显而易见的问题：CPU 整天都在跑海量的 <code>if/else</code>，怎么从来不见它掉链子？为什么分支语句能把 ...` → `紧接着就会冒出一个显而易见的问题：CPU 整天都在跑海量的 <code>if/else</code>，怎么从来不见它受拖累？为什么分支语句能把 ...`（将俗语“掉链子”（never seems to suffer）润色为更准确的技术书面语“受拖累”。）
- **`block_16`** `[style]`：`CPU 不会傻等结果` → `CPU 不会原地空等结果`（去除口语俗词“傻等”。）

### 第 9 章（共 6 处修订）
- **`block_17`** `[style]`：`现在上真正能照出差异的试金石：代码出现分支时会怎样？假设你写了这么一句：<code>如果数值大于 10 就翻倍，否则加 5。</code>恰好一...` → `现在来看真正能照出两者差异的试金石：代码出现分支时会怎样？假设你写了这么一句：<code>如果数值大于 10，就翻倍；否则加 5。</code>...`（修正口语“现在上……”，并规范 <code> 内伪代码自然语言子句的标点切分，保持与原文三段条件句式一致。）
- **`block_18`** `[style]`：`<strong>SIMD 靠的是<strong class="hl-pink">手动掩码（Manual Masking）</strong>。</...` → `<strong>SIMD 靠的是<strong class="hl-pink">手动掩码（Manual Masking）</strong>。</...`（去除网络/游戏黑话“手搓”（writing that masking yourself），改为“纯靠手工编写掩码”。）
- **`svg_0_t_13_s_0`** `[terminology]`：`寄存` → `Reg`（中文硬件术语中“寄存器”不可简称为“寄存”（易误解为行李寄存），且 30x15 微型方框（font-size=9）容不下三字“寄存器”（1.85x）；与上方 T1 对齐保留标准硬件缩写 Reg（1.00x）。）
- **`svg_0_t_15_s_0`** `[terminology]`：`寄存` → `Reg`（同 svg_0_t_13_s_0：将不规范简称“寄存”统一为标准硬件寄存器缩写 Reg（适配 30x15 微型框）。）
- **`svg_0_t_17_s_0`** `[terminology]`：`寄存` → `Reg`（同 svg_0_t_13_s_0：将不规范简称“寄存”统一为标准硬件寄存器缩写 Reg（适配 30x15 微型框）。）
- **`svg_0_t_19_s_0`** `[terminology]`：`寄存` → `Reg`（同 svg_0_t_13_s_0：将不规范简称“寄存”统一为标准硬件寄存器缩写 Reg（适配 30x15 微型框）。）

### 第 10 章（共 4 处修订）
- **`block_9`** `[style]`：`<span class="arrow">↳</span> 到这里，高占用率看起来确实很香：驻留的 Warp 越多，替补席就越厚，随时能切过去干的...` → `<span class="arrow">↳</span> 到这里，高占用率看起来确实很诱人：驻留的 Warp 越多，替补席就越厚，随时能切过去干...`（去除网络口语“很香”（looks good），改为“很诱人”。）
- **`block_20`** `[style]`：`<strong>第二，每个线程手里都有了彼此独立的活可以嚼。</strong>当这四个数里的第一个还在从内存往回搬的路上时，这个线程就已经可以对...` → `<strong>第二，每个线程手里都有了彼此独立的计算可以推进。</strong>当这四个数里的第一个还在从内存往回搬的路上时，这个线程就已经可...`（修正生硬直译词“活可以嚼”（work to chew on），使指令级并行推导更自然。）
- **`block_25`** `[technical]`：`拿寄存器举例。一颗 SM 的寄存器总预算是一定的。如果每个线程只占很少几个寄存器，SM 里就能塞进一大批线程，占用率自然高；可一旦你的代码变复杂...` → `拿寄存器举例。一颗 SM 的寄存器总预算是一定的。如果每个线程只占很少几个寄存器，SM 里就能塞进一大批线程，占用率自然高；可一旦你的代码变复杂...`（原文为“each thread eats more registers”（而非“翻倍”）：由于 SM 资源按线程块/Warp 粒度量化分配，单线程寄存器只需跨过阈值即可导致驻留线程数直接腰斩，去掉擅自添加的“翻倍”更符合真实 GPU 硬件微架构语义。）
- **`block_20`** `[style]`：`靠自己就把流水线喂得饱饱的，不必傻等。` → `靠自己就能让流水线保持满载运转，不必原地空等。`（去除口语俗词“喂得饱饱的/傻等”。）

### 第 11 章（共 2 处修订）
- **`block_11`** `[terminology]`：`<strong>第二，现代 GPU 配备了专为此事打造的硬件单元，叫作 <strong class="hl-blue">Tensor Cores...` → `<strong>第二，现代 GPU 配备了专为此事打造的硬件单元，叫作 <strong class="hl-blue">Tensor Core<...`（统一中文语境下英文专有硬件单元的单复数写法，与紧接下一句的“Tensor Core”完全一致。）
- **`svg_0_t_5_s_0`** `[svg_fit]`：`加锁` → `锁`（原框为 30x30（stroke-width=2，含手绘滤镜扰动后内宽约 25px），font-size=12 下两字“加锁”（24px）贴近边框；精简为“锁”（12px，宽比 0.46x）留出充裕呼吸空间。）

### 第 12 章（共 5 处修订）
- **`block_2`** `[style]`：`GPU 身上有一个最反直觉的事实：它的单个核心既不聪明，跑得也不快。每个核心都只是一个主频偏低的<strong class="hl-green"...` → `GPU 身上有一个最反直觉的事实：它的单个核心既不聪明，跑得也不快。每个核心都只是一个主频偏低的<strong class="hl-green"...`（将口语化俗词“甩开几条街”（runs circles around the CPU）润色为更洗练的“远远甩在身后”。）
- **`block_9`** `[technical]`：`CPU 痛恨等待。它的整套设计哲学只有一句话：绝不让核心闲着，哪怕一微秒也不行。于是它不惜血本地砸入硅片资源，千方百计让等待消失：用硕大的缓存把...` → `CPU 痛恨等待。它的整套设计哲学只有一句话：绝不让核心闲着，哪怕一微秒也不行。于是它不惜血本地砸入硅片资源，千方百计让等待消失：用硕大的缓存把...`（微调分支预测与预取表述，避免将分支预测窄化为仅预测“数据”，兼顾原文通俗性与 CPU 微架构严谨度。）
- **`svg_0_t_19_s_0`** `[svg_fit]`：`下一桌就绪` → `候补就绪`（Table 3 方框宽仅 60px（font-size=12），原译五字“下一桌就绪”像素宽达 60px 紧贴左右边框；精简为四字“候补就绪”（48px，宽比 0.74x）确保框内留白。）
- **`svg_0_t_21_s_0`** `[svg_fit]`：`点单中……` → `正在点单`（Table 4 方框宽仅 60px（font-size=12），原译“点单中……”含两个全角省略号共占 60px 触碰边框；精简为四字“正在点单”（48px，宽比 0.67x）彻底消除溢出隐患。）
- **`block_14 / block_16 / svg_0_t_23_s_0`** `[style]`：`伺候（3 处）` → `招呼（3 处）`（统一小馆比喻语境下的自然用词，消除“伺候”油腻感。）

### 第 13 章（共 7 处修订）
- **`block_2`** `[translationese]`：`这里有一个颇具诱惑力的念头：缓存是芯片上最快的存储，它把数据紧贴在核心身旁，让核心几乎不用等待。` → `不妨设想一个很诱人的主意：缓存是芯片上速度最快的内存，能把数据紧贴在核心身旁，让核心不必等待。`（消除“这里有一个颇具诱惑力的念头”欧化起句，并将模糊的“存储”精确为“内存”（避免与更快的寄存器混淆）。）
- **`block_3`** `[style]`：`CPU 的缓存硕大无比，GPU 的缓存少得可怜。那为什么不干脆给 GPU 也配上 CPU 风格的超大缓存，让它跑得更快呢？听起来合情合理，<sp...` → `CPU 的缓存硕大无比，GPU 的缓存少得可怜。那为什么不干脆给 GPU 也配上 CPU 风格的超大缓存，让它跑得更快呢？听起来合情合理，<sp...`（剔除略显网文腔的“硬核规律”，还原英文严谨自然的技术推演语气。）
- **`block_9`** `[style]`：`不妨把它想象成一根可以左右拖动的滑块，用来把整块芯片切分给“缓存”和“算术核心”。` → `不妨把它想象成一个可以左右拖动的滑块，把整块芯片的面积在“缓存”与“算术核心”之间切分。`（修正量词搭配不当（“一根滑块”改为“一个滑块”），精简句式。）
- **`block_11`** `[style]`：`现在试着把滑块往缓存方向拖。推到缓存占去大约三分之一芯片面积时，核心数量随之缩水——比如从 85 个掉到 70 个。结果你得到了一颗两头落空的四...` → `现在试着把滑块往缓存方向拖。推到缓存占去大约三分之一芯片面积时，核心数量随之缩水——比如从 85 个掉到 70 个。结果你得到了一颗两头落空的四...`（去除“说它是…吧”的口语评书腔，并将“不伦不类的中间地带”收束为与配图“混合陷阱”呼应的“折中的混合地带”。）
- **`block_16`** `[style]`：`它叫<strong class="hl-blue">缓存一致性（Cache Coherency）</strong>，是一台纯粹白烧电力的无底洞。` → `它叫<strong class="hl-blue">缓存一致性（Cache Coherency）</strong>，纯粹在白白消耗功耗。`（修正“是一台…无底洞”的病句与量词错配，直译紧扣原文 burns power for nothing。）
- **`block_23`** `[terminology]`：`GPU 的策略恰如一面镜像：把算术单元塞得越满越好，维持数千个核心，刻意把缓存压到极小以节省硅片；至于由此带来的访存延迟，它不靠缓存去扛，而是靠...` → `GPU 的策略恰如一面镜像：把算术单元塞得越满越好，维持数千个核心，刻意把缓存压到极小以节省硅片；至于由此带来的访存延迟，它不靠缓存去扛，而是靠...`（将偏杂耍口吻的“切换戏法”与操作系统色彩的“休眠”修正为符合 GPU Warp 调度语义的“快速切换的巧招”与“暂时挂起”。）
- **`svg_0_t_15_s_0`** `[style]`：`空荡` → `空置`（修正单用略显生硬的“空荡”，与下一行“大仓库”组合为“空置 / 大仓库”。）

### 第 14 章（共 10 处修订）
- **`block_3`** `[style]`：`计算核心在前面飞奔，数据运送在后面龟爬，两者之间的鸿沟越拉越大。这道不断扩大的裂谷有一个专有名字——<strong class="hl-pink...` → `计算核心在前面飞奔，数据运送在后面龟爬，两者之间的鸿沟越拉越大。这道不断扩大的裂谷有一个专有名字——<strong class="hl-pink...`（去除口语俗词“死活追不上”与“长成这副模样”，提升技术书面语质感。）
- **`block_7`** `[technical]`：`但内存受制于某种无法同步微缩的东西：数据必须穿过一根根实打实的金属导线，才能从内存芯片里运出来，而单根导线的运载能力存在硬上限。你没法像缩小晶体...` → `内存则受制于另一类无法同步微缩的物理约束：数据必须经由实体金属导线传出内存芯片，而单根导线的传输能力存在硬上限。你无法像缩小晶体管那样无止境地把...`（消除“受制于某种无法同步微缩的东西”欧化翻译腔，准确表述金属互连导线的物理带宽瓶颈。）
- **`block_9`** `[style]`：`陷阱就在这里。当我们缩小内存芯片以塞进更多比特时，这些小水桶也跟着变小了。微型水桶装不了多少电荷，而且电荷<span class="hl-pin...` → `陷阱就在这里。当我们缩小内存芯片以塞进更多比特时，这些小水桶也跟着变小了。微型水桶装不了多少电荷，而且电荷<span class="hl-pin...`（将口语化的“物理学写死的，绝非工程师偷懒”打磨为严谨利落的书面表达。）
- **`block_11`** `[technical]`：`于是局面变成了这样：一台不断提速的算力机器，硬生生绑在一条物理上拒绝提速的补给线上。更残酷的是，换一颗更快的芯片非但解决不了问题，反而让情况更糟...` → `于是局面变成了这样：一台不断提速的算力机器，硬生生绑在一条物理上无法提速的补给线上。更残酷的是，换一颗更快的芯片非但解决不了问题，反而让情况更糟...`（避免“饿死”（易与调度线程饥饿 starvation 混淆）及生硬拟人“拒绝提速”，改为“断粮空等”与“物理上无法提速”。）
- **`block_13`** `[style]`：`<strong>第一，把内存垂直堆叠起来。</strong>传统内存芯片像摊大饼一样平铺在电路板上，零散又遥远。HBM 把这些芯片一层层摞成高塔...` → `<strong>第一，把内存垂直堆叠起来。</strong>传统内存芯片平铺散落在电路板上，既占空间又离核心很远。HBM 把这些芯片一层层摞成高...`（剔除口语俗喻“像摊大饼一样”，保持清爽技术白话。）
- **`block_14`** `[terminology]`：`<strong>第二，把内存高塔直接搬到计算单元旁边。</strong>不再隔着漫长的电路板走线遥遥相望，HBM 堆叠塔直接和 GPU 坐落在同...` → `<strong>第二，把内存高塔直接搬到计算单元旁边。</strong>不再隔着漫长的电路板走线遥遥相望，HBM 堆叠塔直接与 GPU 封装在同...`（将“硅底座”精确对齐至本章 SVG 图表术语“硅中介层底座”（Silicon Interposer）。）
- **`block_19`** `[style]`：`因此，文本生成是极其惨烈的访存受限任务：核心只算了寥寥几步，就得干坐着苦等下一座数据大山运过来。如果没有极宽的内存通道，那些造价昂贵的张量核心绝...` → `因此，文本生成是极其典型的访存受限任务：核心只算了寥寥几步，就得干坐着等下一座数据大山运过来。如果没有极宽的内存通道，那些造价昂贵的张量核心绝大...`（消除“蹦字”“慢到令人崩溃”等口语夸张表达，准确描述自回归逐词生成瓶颈。）
- **`block_22`** `[style]`：`最后补上一句大实话，它能解释为什么这种神仙内存没有普及到所有设备里：HBM 又贵又死板。把芯片摞成高塔，再精准对位封装到 GPU 旁边的共用硅底...` → `最后补充一条客观注脚，说明为什么这种高端内存没有普及到所有设备中：HBM 造价高昂且结构刚性极强。将多层裸片垂直堆叠，再精密对位封装到 GPU ...`（彻底重写口语俗词“大实话”“神仙内存”“又贵又死板”，还原专业半导体封装工程语体。）
- *……其余 2 处标点、间距与句式洗练已同步写入 `work/ch-14.zh.json` 与对应章节 HTML。*

### 第 15 章（共 5 处修订）
- **`block_3`** `[style]`：`如果你的第一反应只是“多堆点核心”，那当场就挂了。因为训练 AI 模型背后最深刻的真相只有一条：<strong class="hl-pink">...` → `如果你的回答只是“多堆些核心”，当场就会被淘汰。因为训练 AI 模型背后最深刻的真相只有一条：<strong class="hl-pink">算...`（剔除学生口语“那当场就挂了”，提升面试工程推演语境的专业度。）
- **`block_7`** `[style]`：`模型训练是繁重、高度重复且完全可预测的算术——周而复始地做着同样的<span class="hl-yellow">矩阵乘法</span>。所以你...` → `模型训练是繁重、高度重复且完全可预测的算术——周而复始地执行同样的<span class="hl-yellow">矩阵乘法</span>。所以你...`（去除“把那些玩意统统拆掉”“一辈子只干一件事”等粗疏口语，准确对应硬连线矩阵计算单元设计。）
- **`block_14`** `[technical]`：`第三，怎么管好这成千上万名工人？如果给每个工人都配一个专属管家，光管理电路就会把整块芯片吃干抹净，甚至在繁重的记账开销下彻底过热融化。` → `第三，怎么管好这成千上万名工人？如果给每个工人都配一个专属管家，光管理电路就会占满整块芯片，并在自身繁重的记账功耗下不堪重负。`（修正“彻底过热融化”（融化多用于冰雪，且原文 melt under its own bookkeeping 指被控制开销与功耗压垮）。）
- **`block_19`** `[style]`：`取而代之的办法是：提前备好一大堆随时待命的任务。只要某个小组因为等数据停了下来，调度器瞬间就切到另一个数据已经就绪的小组继续算；等一圈轮转回来，...` → `取而代之的办法是：提前备好一大批随时就绪的任务。只要某个小组因为等数据停了下来，调度器瞬间就切到另一个数据已经就绪的小组继续算；等一圈轮转回来，...`（剔除略显油腻的“伺候”与口语“落袋”，改为“轮流服务”与“早已到达”。）
- **`block_24`** `[style]`：`所以你必须在芯片之间直接架设专用的<strong class="hl-blue">高速直连链路</strong>，彻底绕开慢速的通用通道，快到让...` → `所以你必须在芯片之间直接架设专用的<strong class="hl-blue">高速直连链路</strong>，彻底绕开慢速的通用通道，快到让...`（剔除武侠评书风俗词“神兵利器”与“嘶吼”，保持冷静专业的系统架构语调。）

### 第 16 章（共 17 处修订）
- **`block_1`** `[style]`：`*解剖一颗 GPU 线程*` → `*解剖 GPU 线程*`（修正量词错误（“一颗”适用于物理芯片，不适用于逻辑线程，尤其本章核心论点正是线程并非物理实体）。）
- **`block_10`** `[technical]`：`它的全局位置等于<strong class="hl-yellow">所在线程块编号乘以线程块大小，再加上它在块内的位置</strong>。假设每...` → `它的全局位置等于<strong class="hl-yellow">所在线程块编号乘以线程块大小，再加上它在块内的位置</strong>。假设每...`（消除从 0 开始计数时“第 6 号元素”与“第 7 个元素”的潜在序数歧义，明确为“索引为 6 的元素”。）
- **`block_23`** `[translationese]`：`原本该并行的两条路径被迫一前一后串行执行，Warp 花了双倍时间干完活，效率直接腰斩。这就是为什么在 GPU 代码里写分支代价如此惨重。` → `原本可以并行的两条路径被迫一前一后串行执行，整个 Warp 耗时翻倍、执行效率减半——这正是 GPU 代码中分支跳转代价高昂的原因。`（消除“这就是为什么…”典型欧化翻译腔句式。）
- **`block_28`** `[technical]`：`现在你随手多加了几个局部变量，每个线程涨到 64 个寄存器。寄存器池瞬间只能装下一半的线程，占用率骤降至 50%，大批算术单元被迫空转。你根本没...` → `现在你多加了几个局部变量，每个线程涨到 64 个寄存器。寄存器池瞬间只能装下一半的线程，占用率骤降至 50%，算术单元随之出现空转。你根本没改启...`（删去原文未出现的“大批”夸大修饰与“活活卡住了脖子”的煽情口语，准确传达寄存器占用率对延迟隐藏的制约。）
- **`block_31`** `[technical]`：`因为标准 C++ 是为 CPU 那台“重型引擎”量身定做的。这门语言在骨子里假设：线程彼此独立、内存平坦统一、分支跳转几乎免费。编译器面对一个普...` → `因为标准 C++ 是为 CPU 那台“重型引擎”量身定做的。这门语言在底层假设：线程彼此独立、内存平坦统一、分支跳转几乎零开销。编译器面对一个普...`（修正“打爆寄存器占用率”的语义方向错误（寄存器超用会导致占用率跌落而非爆表），改为“拖垮受寄存器限制的占用率”。）
- **`svg_1_t_42_s_1`** `[style]`：`,` → `，`（将中文词组“块 1”与“线程 2”之间的半角逗号修正为全角中文逗号。）
- **`svg_2_t_18_s_0`** `[style]`：`行` → `是`（与下文“否”配对统一，替换偏口语的“行”。）
- **`svg_2_t_18_s_2`** `[terminology]`：`no` → `否`（补译因短词规则漏译的英文“no”，与“是 -> 放行”对称构成“否 -> 排队等候”。）
- *……其余 9 处标点、间距与句式洗练已同步写入 `work/ch-16.zh.json` 与对应章节 HTML。*

### 第 17 章（共 14 处修订）
- **`block_5`** `[style]`：`模具内部写的代码，仅仅是给<em>单个线程</em>看的操作说明书。函数体里只字未提它总共要执行多少次——执行次数完全由外头那对古怪的三尖括号语...` → `模具内部写的代码，仅仅是给<em>单个线程</em>看的操作说明书。函数体里只字未提它总共要执行多少次——执行次数完全由外头那对独特的三尖括号语...`（删去原文该段并未出现的自增尾句“是一份网格启动契约”，保持与原文严丝合缝。）
- **`block_22`** `[technical]`：`看看启动极小线程块会发生什么：假设每个块只配 2 个线程。硬件依然得为它们预留一整个 32 通道的 Warp，照旧为 32 条通道取指、译码、烧...` → `看看启动极小线程块会发生什么：假设每个块只配 2 个线程。硬件依然得为它们预留一整个 32 通道的 Warp，照旧为 32 条通道取指、译码、耗...`（将口语词“烧电”“干正事”“干瞪眼”修正为符合 SIMT 通道屏蔽机制的技术表述。）
- **`block_24`** `[style]`：`而 <code>add&lt;&lt;&lt;1, 1&gt;&gt;&gt;()</code>（单线程启动）更是最糟糕的极端情况：一条低频 G...` → `而 <code>add&lt;&lt;&lt;1, 1&gt;&gt;&gt;()</code>（单线程启动）更是最糟糕的极端情况：一条低频 G...`（彻底剔除网络烂梗“按在地上摩擦”，恢复克制专业的技术对比语气。）
- **`block_25`** `[translationese]`：`这正是为什么真正的 GPU 代码里绝不会出现 2 或 37 这种线程块大小。一个 37 线程的块会先填满 1 个 32 线程的 Warp，剩下多...` → `正因如此，实际工程中的 GPU 代码绝不会使用 2 或 37 这种线程块大小。一个 37 线程的块会先填满 1 个 32 线程的 Warp，多出...`（消除“这正是为什么…”欧化翻译腔。）
- **`block_26`** `[style]`：`<span class="arrow">↳</span> 线程块大小必须永远取 32 的整数倍——通常是 128、256 或 512——这样每个...` → `<span class="arrow">↳</span> 线程块大小总是取 32 的整数倍——通常是 128、256 或 512——让每个 Wa...`（消除“那个‘32’的魔法数字”叠床架屋的“的”字结构与生硬语气。）
- **`svg_1_t_4_s_0`** `[style]`：`(2 块 × 64)` → `（2 块 × 64）`（中文语境统一使用全角括号。）
- **`svg_1_t_7_s_0`** `[style]`：`(4096 块 × 512)` → `（4096 块 × 512）`（中文语境统一使用全角括号。）
- **`svg_2_t_13_s_1`** `[style]`：`,` → `，`（将中文词组“线程 5”与“块 0”之间的半角逗号修正为全角逗号。）
- *……其余 6 处标点、间距与句式洗练已同步写入 `work/ch-17.zh.json` 与对应章节 HTML。*

### 第 18 章（共 15 处修订）
- **`block_8`** `[style]`：`因为<strong class="hl-yellow">座位号会在不同线程块之间重复出现</strong>。0 号块里的线程编号是 0、1、2、...` → `因为<strong class="hl-yellow">座位号会在不同线程块之间重复出现</strong>。0 号块里的线程编号是 0、1、2、...`（去除略显夸张口语的“头号线程”“全撞死在同一个元素上”，改为更准确的“首个线程”“全部冲撞到同一个元素上”。）
- **`block_22`** `[style]`：`记住，一个 Warp（线程束）是 32 个步调一致推进的线程。硬件最喜闻乐见的局面，是这 32 个线程恰好去读 32 个紧紧挨着的内存槽位——因...` → `记住，一个 Warp（线程束）是 32 个步调一致推进的线程。硬件最高效的理想状态，是这 32 个线程恰好读取 32 个相邻的内存槽位——这样硬...`（剔除套话“最喜闻乐见的局面”，精准强化合并访存（Memory Coalescing）为单次事务的硬件语义。）
- **`block_25`** `[style]`：`线程的块内座位号（<code>threadIdx.x</code>）是在 Warp 内变化最快的维度，因此它必须绑定到内存排布最连续的那一维——...` → `线程的块内座位号（<code>threadIdx.x</code>）是在 Warp 内变化最快的维度，因此它必须绑定到内存排布最连续的那一维——...`（去除口语重复夸张词“惨遭腰斩再腰斩”，改为精确的“有效内存带宽就会瞬间暴跌”。）
- **`block_26`** `[technical]`：`所以，线程索引公式绝不只是防止线程互相撞车的记账工具。你排列坐标的精确顺序，决定了硬件是“一口喂饱整个 Warp”，还是被“32 次零散访存活活...` → `所以，线程索引公式绝不只是防止线程互相撞车的记账工具。你编排坐标的精确顺序，直接决定了是一次合并读取喂饱整个 Warp，还是拆成 32 次零散读...`（修正主语与因果倒置病句（原译“决定了硬件是‘一口喂饱整个 Warp’，还是被‘32 次零散访存活活饿死’”误让“硬件”充当了被饿死的主语，原文 starving it 中 it 指代 the warp）。）
- **`svg_1_t_0_s_0`** `[style]`：`GPS 定位公式 (1D)` → `GPS 定位公式（1D）`（中文语境统一使用全角括号。）
- **`svg_3_t_47_s_0`** `[style]`：`块 1, 座 2 → 门` → `块 1，座 2 → 门`（将中文词组间的半角逗号修正为全角逗号。）
- **`svg_4_t_1_s_0`** `[style]`：`2D 图像 (宽 W = 8)` → `2D 图像（宽 W = 8）`（中文语境统一使用全角括号。）
- **`svg_4_t_3_s_0`** `[style]`：`x (列)` → `x（列）`（中文语境统一使用全角括号。）
- *……其余 7 处标点、间距与句式洗练已同步写入 `work/ch-18.zh.json` 与对应章节 HTML。*

### 第 19 章（共 10 处修订）
- **`block_2`** `[terminology]`：`GPU 上跑着成千上万个线程，你很自然地会想：能不能让它们都在某一行代码前停下来彼此等一等，就像同步任何一群工人那样？在 GPU 上，<stro...` → `GPU 上跑着成千上万个线程，你很自然地会想：能不能让它们都在某一行代码前停下来彼此等一等，就像同步任何一群工人那样？在 GPU 上，<stro...`（将口语化的“把整台机器冻死”统一为与本章副标题一致的系统工程术语“锁死整台机器”。）
- **`block_3`** `[style]`：`<span class="arrow">↳</span> 先厘清一个大家天天混为一谈的区别，因为后面的一切推导都建立在它之上：线程块（Block...` → `<span class="arrow">↳</span> 先厘清一个人们经常混为一谈的核心区别，后面的一切推导都建立在它之上：线程块（Block...`（去除口语“大家天天”，使过渡句更干练。）
- **`block_4`** `[technical]`：`<strong class="hl-yellow">线程块（Block）</strong>是软件概念，只是你在代码里选定的一个逻辑分组——比如一...` → `<strong class="hl-yellow">线程块（Block）</strong>是软件概念，只是你在代码里选定的一个逻辑分组——比如一...`（将“刻在硅片上”“焊死在里面的”升级为准确的芯片制造表达“蚀刻在硅片上”“固化在硅片里的”。）
- **`block_13`** `[translationese]`：`同样的道理，也解释了为什么你<em>确实</em>拥有的块内同步机制只能在单个 Block 内部生效。当你命令一个 Block 里的所有线程彼此...` → `同样的道理，也解释了为什么硬件<em>真正</em>提供的块内同步只能在单个 Block 内部生效。当你命令一个 Block 里的所有线程彼此等...`（消除“你确实拥有的块内同步机制”（the in-block sync you *do* have）的欧化直译腔。）
- **`block_20`** `[terminology]`：`双方互相死等，机器就此永久冻结。这就是教科书级别的死锁配方——循环等待。` → `双方互相死等，机器就此永久卡死。这就是教科书级别的死锁配方——循环等待。`（将西式直译“永久冻结”修正为地道中文系统术语“永久卡死”。）
- **`block_23`** `[translationese]`：`<span class="arrow">↳</span> 这条规则源于物理规律，而非硬件偷懒。你之所以无法同步整个 Grid，是因为还在队列里排...` → `<span class="arrow">↳</span> 这条规则源于物理约束，而非设计偷懒：只要正在运行的 Block 还占着 SM 停在原地...`（重排欧化后置条件从句“——只要正在运行的 Block 还死死占着 SM 等它们”，按中文先因后果逻辑顺畅推进。）
- **`block_29`** `[terminology]`：`正是同样的物理局域性，让块内同步快如闪电，也让跨芯片同步慢如蜗牛。至于全网格等待，它在一般情况下根本行不通——因为芯片是按波次跑任务的，让正在跑...` → `正是同样的物理局域性，让块内同步快如闪电，也让跨芯片同步慢如蜗牛。至于全网格等待，它在一般情况下根本行不通——因为芯片是按波次执行任务的，让正在...`（将“永久冻结”统一为“永久卡死”，与全文死锁术语一致。）
- **`svg_0_t_13_s_0`** `[technical]`：`焊死在芯片上——硅片上的物理房间` → `固化于芯片内——硅片上的物理房间`（与正文同步，将“焊死在芯片上”优化为“固化于芯片内”。）
- *……其余 2 处标点、间距与句式洗练已同步写入 `work/ch-19.zh.json` 与对应章节 HTML。*

### 第 20 章（共 9 处修订）
- **`block_6`** `[style]`：`再看共享内存除了“快”之外真正特别的地方。GPU 本来就有自动缓存，试图把常用数据留在近处；但那些缓存由硬件全权托管，只能<strong cla...` → `再看共享内存除了“快”之外真正特别的地方。GPU 本来就有自动缓存，试图把常用数据留在近处；但那些缓存由硬件全权托管，只能<strong cla...`（将贬损口语“瞎猜”修正为客观准确的“替你猜测该保留什么”（对应硬件缓存替换策略）。）
- **`block_16`** `[terminology]`：`确实如此，而屏障防的正是这件事。屏障立下了一条死规矩：<strong class="hl-blue">队里每个线程都必须抵达这条线</stron...` → `确实如此，而屏障防的正是这件事。屏障立下了一条铁律：<strong class="hl-blue">队里每个线程都必须抵达这条线</strong...`（将生硬直译的“数据瓦片（Tile）”统一为术语表标准的“数据分块（Tile）”，并剔除“板上钉钉地”“一起开读”等口语。）
- **`block_21`** `[style]`：`现在换一个贪心的小队，一口气要走几乎整块暂存器。结果整个处理单元上<strong class="hl-pink">只装得下这一支小队</stro...` → `现在换一个贪心的小队，一口气占走几乎整块暂存器。结果整个处理单元上<strong class="hl-pink">只装得下这一支小队</stro...`（剔除“干晾着”“占得太狠”“榨干”等口语色彩词汇，使占用率权衡推导更沉稳清晰。）
- **`block_23`** `[style]`：`整幅拼图至此严丝合缝。片上暂存器之所以快，是因为它体量小、离核心近，是用寸土寸金的芯片面积换来的。用好它的姿势是：将数据一次性搬进来，在片上反复...` → `整幅拼图至此严丝合缝。片上暂存器之所以快，是因为它容量小、离核心近，是用寸土寸金的芯片面积换来的。正确的使用方式是：把数据一次性暂存进来，在片上...`（彻底剔除网络俗语“用好它的姿势是”，改为干净的工程书面语。）
- **`block_25`** `[style]`：`最深刻的教训在于：在 GPU 上，性能很少取决于算术本身算得有多快。<br/> <span class="hl-yellow" style="f...` → `最深刻的启示在于：在 GPU 上，性能很少取决于算术本身算得有多快。<br/> <span class="hl-yellow" style="f...`（修正“最锋利的那把利刃”语义重复病句（“利”即“锋利”）。）
- **`svg_0_t_3_s_0`** `[style]`：`• 容量大 (GB 级)` → `• 容量大（GB 级）`（中文语境统一使用全角括号。）
- **`svg_0_t_12_s_0`** `[style]`：`• 容量小 (KB 级)` → `• 容量小（KB 级）`（中文语境统一使用全角括号。）
- **`svg_4_t_5_s_0`** `[style]`：`芯片面积直接炸穿` → `会撑爆整块芯片`（剔除网文口语“芯片面积直接炸穿”，改为更克制的“会撑爆整块芯片”。）
- *……其余 1 处标点、间距与句式洗练已同步写入 `work/ch-20.zh.json` 与对应章节 HTML。*

### 第 21 章（共 13 处修订）
- **`block_7`** `[style]`：`如果只有一个线程，确实如此。但 GPU 里有<strong class="hl-yellow">一万个线程</strong>。把低延迟内存想象成...` → `如果只有一个线程，确实如此。但 GPU 里有<strong class="hl-yellow">一万个线程</strong>。把低延迟内存想象成...`（剔除口语俗词“爽极了”，保持技术比喻的克制与准确。）
- **`block_10`** `[technical]`：`接下来看看连接这两个世界的桥，它正是全章的头号反派。两套内存之间靠一条叫作 <strong class="hl-pink">PCIe 总线</s...` → `接下来看看连接这两个世界的桥，它正是全章的头号反派。两套内存之间靠一条叫作 <strong class="hl-pink">PCIe 总线</s...`（修正硬件概念偏差：>1000 GB/s 指 GPU 显存（VRAM/HBM）到核心的卡内/封装内带宽（internal superhighway），并非硅片“片内”（on-die SRAM 带宽远高于此），故将“片内超级高速公路”修正为“内部超级高速公路”。）
- **`block_12`** `[style]`：`正因为主机内存与设备显存物理隔离，你没法上来就直接算，每次都得跳一套<strong class="hl-blue">三步舞</strong>：第...` → `正因为主机内存与设备显存物理隔离，你没法上来就直接计算，每次都得走完一套<strong class="hl-blue">三步舞</strong>...`（剔除生硬口语“无从下口计算”，改为自然准确的“无法开始计算”。）
- **`block_14`** `[translationese]`：`现在来看那个几乎所有人都踩过的坑，它有个值得记住的大名：<strong class="hl-red">阿姆达尔定律（Amdahl's Law）<...` → `现在来看那个几乎所有人都踩过的坑，它有个值得记住的名字：<strong class="hl-red">阿姆达尔定律（Amdahl's Law）<...`（消除“墙上时钟走过的真实耗时”（wall-clock time）的生硬字面直译，改为符合系统性能工程习惯的“实际测得的端到端总耗时”。）
- **`block_19`** `[terminology]`：`第一道防线是<strong class="hl-yellow">复用（Reuse）</strong>——为每个搬运过来的字节做足海量运算。最契合...` → `第一道防线是<strong class="hl-yellow">复用（Reuse）</strong>——为每个搬运过来的字节做足海量运算。最契合...`（将生造感较强的“高算术字节比”（high math-to-bytes）优化为更自然且贴近算术强度定义的“高计算字节比”。）
- **`block_27`** `[technical]`：`想知道这座桥最可怕的一面，不妨设想一条听起来很诱人的捷径：干嘛要提前拷贝呢？直接让 GPU 在每一步计算时伸手跨桥去主机 RAM 拿一个数不行吗...` → `想看清这座桥最致命的一面，不妨设想一条听起来很诱人的捷径：干嘛要提前拷贝呢？直接让 GPU 在每一步计算时伸手跨桥去主机 RAM 拿一个数不行吗...`（修正“片内超级高速路”为“GPU 内部的超级高速路”（显存位于 GPU 卡/封装内而非裸片片内），并剔除“耗死在了傻等”等粗疏口语。）
- **`svg_0_t_3_s_0`** `[style]`：`单人极爽 — 万人崩溃` → `单人极快 — 万人拥堵`（剔除口语俗词“单人极爽 — 万人崩溃”，更准确传达自动售货机排队拥堵的比喻。）
- **`svg_0_t_12_s_0`** `[translationese]`：`全员拿到数据` → `所有人同一瞬间`（重排双行 SVG 标签“everyone gets data / at the same time”的英文倒装语序，使上下两行顺读为“所有人同一瞬间 / 同时拿到数据”。）
- *……其余 5 处标点、间距与句式洗练已同步写入 `work/ch-21.zh.json` 与对应章节 HTML。*

### 第 22 章（共 17 处修订）
- **`block_0`** `[style]`：`<span class="hl-pink">Kernel 启动开销 — 隐形税</span>` → `<span class="hl-pink">Kernel 启动开销——隐形税</span>`（Use standard Chinese double em-dash (——) without surrounding spaces while preserving 'Kernel 启动开销' substring for final_audit.py.）
- **`block_2`** `[style]`：`在 GPU 上启动一次任务并不是免费的，这常让不少人意外，因为大家下意识把它当成了普通函数调用。代码里调用一个普通函数只需不到 1 纳秒——一次...` → `在 GPU 上启动一次任务并不是免费的，这常让不少人意外，因为大家下意识把它当成了普通函数调用。代码里调用一个普通函数只需不到 1 纳秒——一次...`（Remove stray half-width space between CJK characters ('微秒</strong> 的开销' -> '微秒</strong>的开销') and fix orthography ('办手续的功夫' -> '办手续的工夫' for time spent).）
- **`block_12`** `[style]`：`体会这一点的最好方式，是想象把工作规模一路拉大。启动税是一笔固定成本——不管活大活小，都得先交这几微秒。现在脑补一个控制问题规模的滑块：滑到 2...` → `体会这一点的最好方式，是想象把工作规模一路拉大。启动税是一笔固定成本——不管活大活小，都得先交这几微秒。不妨想象一个调节问题规模的滑块：滑到 2...`（Replace internet slang '脑补' with clean technical prose '不妨想象', and trim redundant '几乎 100% 全是' to '几乎全是'.）
- **`block_16`** `[style]`：`<strong>1. 算子融合（Fusion）：</strong>如果手头有三个连续的小步骤要执行，别傻傻地发三次 Kernel、交三次启动税。...` → `<strong>1. 算子融合（Fusion）：</strong>如果手头有三个连续的小步骤要执行，不要分三次启动 Kernel、交三次启动税。...`（Eliminate colloquialism '别傻傻地发三次' in favor of crisp engineering register '不要分三次启动'.）
- **`svg_2_t_4_s_0`** `[translationese]`：`这座桥比内部` → `相比片上高速路`（Fix English-word-order calque ('这座桥比内部 / 15 - 30× / 更窄！') so the 3-line vertical callout reads naturally in Chinese.）
- **`svg_2_t_6_s_0`** `[translationese]`：`更窄！` → `通道收窄`（Pair with svg_2_t_4_s_0 ('相比片上高速路 / 15 - 30× / 通道收窄') to eliminate awkward calque while keeping 15 - 30× centered in bold.）
- **`svg_3_t_4_s_0`** `[style]`：`一个人用很爽，` → `服务单人极佳，`（Replace colloquial slang '很爽' with clean engineering register matching 'Great for one person.'.）
- **`svg_3_t_5_s_0`** `[style]`：`一万人彻底崩溃。` → `面对万人无解。`（Pair symmetrically with svg_3_t_4_s_0 ('服务单人极佳，/ 面对万人无解。') for 'Hopeless for 10,000.'.）
- *……其余 9 处标点、间距与句式洗练已同步写入 `work/ch-22.zh.json` 与对应章节 HTML。*

### 第 23 章（共 17 处修订）
- **`block_15`** `[style]`：`顺着硬件逻辑走一遍，就能看清它为什么会死锁。进入分支的那批线程到达栅栏后停下来，死等整个线程块的其他同伴到齐。但跳过了分支的那批线程压根不会经过...` → `顺着硬件逻辑走一遍，就能看清它为什么会死锁。进入分支的那批线程到达栅栏后停下来，死等整个线程块的其他同伴到齐。但跳过了分支的那批线程压根不会经过...`（Replace melodramatic idiom '等到地老天荒' with clean, restrained prose '永远等下去' ('They wait forever.').）
- **`block_16`** `[technical]`：`<span class="arrow">↳</span> 哪怕你在 <code>if</code> 和 <code>else</code> 两条...` → `<span class="arrow">↳</span> 哪怕你在 <code>if</code> 和 <code>else</code> 两条...`（Fix CUDA hardware semantics: in SASS both branches may compile to BAR.SYNC 0 (not necessarily independent hardware barrier resources), and intra-warp/intra-block divergence across distinct __syncthreads() sites deadlocks or produces undefined behavior because all block threads fail to converge at the same barrier execution.）
- **`svg_0_t_3_s_0`** `[style]`：`(写者)` → `（写者）`（Replace half-width parentheses wrapping CJK with full-width parentheses (42px width fits cleanly inside 50px margin before rect x=102).）
- **`svg_0_t_8_s_0`** `[style]`：`(全员可见)` → `（全员可见）`（Replace half-width parentheses wrapping CJK with full-width parentheses.）
- **`svg_0_t_11_s_0`** `[style]`：`(读者)` → `（读者）`（Replace half-width parentheses wrapping CJK with full-width parentheses (98px clearance before rect x=150).）
- **`svg_1_t_3_s_0`** `[terminology]`：`加载可能抢在更早的存储退休前抵达内存。` → `加载可能抢在更早的存储提交前抵达内存。`（Replace literal translationese '存储退休' ('store has retired') with idiomatic architecture term '存储提交', consistent with block_6 ('写操作彻底提交') and SVG 2 ('提交').）
- **`svg_1_t_5_s_0`** `[style]`：`指令 0: 存 → SMEM` → `指令 0：存 → SMEM`（Use full-width colon in Chinese instruction label to match '存储路径：' and '加载路径：' in the same SVG.）
- **`svg_1_t_6_s_0`** `[style]`：`指令 1: 读（独立流水线）` → `指令 1：读（独立流水线）`（Use full-width colon in Chinese instruction label consistently with full-width parentheses on the same line.）
- *……其余 9 处标点、间距与句式洗练已同步写入 `work/ch-23.zh.json` 与对应章节 HTML。*

### 第 24 章（共 5 处修订）
- **`block_4`** `[style]`：`先看为什么给计数器加 1 会这么危险——毕竟它表面上人畜无害。陷阱在于，自增在硬件上根本不是一步操作，而是三步：线程先从内存里把计数器的当前值读...` → `先看为什么给计数器加 1 会这么危险——毕竟它乍看之下毫无危险。陷阱在于，自增在硬件上根本不是一步操作，而是三步：线程先从内存里把计数器的当前值...`（Replace internet cliché '人畜无害' with clean technical prose '乍看之下毫无危险' ('because it looks harmless').）
- **`svg_3_t_1_s_0`** `[svg_fit]`：`1. 执行顺序` → `1. 不可预测的`（Rebalance two-line header ('1. UNPREDICTABLE' / 'ORDER') so line 2 stays well within 1.25x visual width.）
- **`svg_3_t_2_s_0`** `[svg_fit]`：`不可预测` → `顺序`（Reduce visual width ratio from 1.48x ('不可预测' vs 'ORDER') to 0.74x ('顺序' vs 'ORDER').）
- **`svg_7_t_0_s_0`** `[style]`：`Warp 级 vs 线程块级同步` → `Warp 级 vs. 线程块级同步`（Standardize 'vs.' punctuation to match chapter_titles.json and Ch 22 SVG titles.）
- **`svg_7_t_12_s_0`** `[style]`：`单 Warp (32)` → `单 Warp（32）`（Standardize parentheses in Chinese label inside 210px rect.）

### 第 25 章（共 11 处修订）
- **`block_21`** `[style]`：`面对一个既拒绝崩溃、又在观测时隐身的幽灵，怎么抓它？靠常规错误检查（如检查 <code>cudaError_t</code>）是指望不上的——它...` → `面对一个既拒绝崩溃、又在观测时隐身的幽灵，怎么抓它？靠常规错误检查（如检查 <code>cudaError_t</code>）是指望不上的——它...`（Replace cutesy phrasing '只会笑眯眯地放行' with crisp engineering prose '照样会痛快放行' ('will happily wave through').）
- **`block_25`** `[translationese]`：`统观全局：在 GPU 上，单次跑绿什么也证明不了，因为正确性从不是默认馈赠，而是你在面对一台本质上混沌的并行机器时必须主动兑现的正确性契约。正确...` → `统观全局：在 GPU 上，单次跑绿什么也证明不了——正确性从不是默认属性，面对一台本质上混沌的并行机器，你必须靠设计主动锁死它。正确答案可能纯属...`（Eliminate stacked '的' modifier chain and repetitive '正确性…正确性契约' ('是你在面对一台本质上混沌的并行机器时必须主动兑现的正确性契约').）
- **`svg_0_t_5_s_0`** `[svg_fit]`：`第 1 次` → `运行 1`（Reduce visual width ratio inside 66px rect from 1.34x to 1.14x (<= 1.25x) for 'Run 1'.）
- **`svg_0_t_7_s_0`** `[svg_fit]`：`第 2 次` → `运行 2`（Reduce visual width ratio inside 66px rect from 1.34x to 1.14x (<= 1.25x) for 'Run 2'.）
- **`svg_0_t_9_s_0`** `[svg_fit]`：`第 N 次` → `运行 N`（Reduce visual width ratio inside 66px rect from 1.34x to 1.14x (<= 1.25x) for 'Run N'.）
- **`svg_0_t_17_s_0`** `[svg_fit]`：`第 1 次` → `运行 1`（Reduce visual width ratio inside tight 52px rect from 1.34x to 1.14x (<= 1.25x) for 'Run 1'.）
- **`svg_0_t_19_s_0`** `[svg_fit]`：`第 2 次` → `运行 2`（Reduce visual width ratio inside tight 52px rect from 1.34x to 1.14x (<= 1.25x) for 'Run 2'.）
- **`svg_0_t_21_s_0`** `[svg_fit]`：`第 3 次` → `运行 3`（Reduce visual width ratio inside tight 52px rect from 1.34x to 1.14x (<= 1.25x) for 'Run 3'.）
- *……其余 3 处标点、间距与句式洗练已同步写入 `work/ch-25.zh.json` 与对应章节 HTML。*

### 第 26 章（共 5 处修订）
- **`block_5`** `[style]`：`破局之道，是故意把硬件压满。你不再只启动一批线程，而是给每个核心塞进几十批——数量远远超过同一时刻能同时运行的上限。线程以 32 个为一组固定打...` → `破局之道，是故意把硬件压满。你不再只启动一批线程，而是给每个核心塞进几十批——数量远远超过同一时刻能同时运行的上限。线程按 32 个一组固定打包...`（Eliminate nested full-width parentheses '（即 Warp（线程束））' in favor of smooth prose '固定打包成 Warp（线程束）'.）
- **`block_11`** `[translationese]`：`现在来问那个最核心的问题：当调度器从一个 Warp 切换到另一个 Warp 时，到底搬运了多少数据？<strong class="hl-gree...` → `现在来问那个最核心的问题：当调度器从一个 Warp 切换到另一个 Warp 时，到底搬运了多少数据？<strong class="hl-gree...`（Eliminate Europeanized translationese '这就是为什么…' (forbidden in STYLE_GUIDE.md) using natural causal transition '正因如此，…'.）
- **`svg_1_t_5_s_0`** `[style]`：`漫长等待...` → `漫长等待……`（Replace half-width ASCII ellipsis '...' after CJK characters with standard Chinese ellipsis '……'.）
- **`svg_1_t_16_s_0`** `[style]`：`所有核心同时发起访存...` → `所有核心同时发起访存……`（Replace half-width ASCII ellipsis '...' after CJK characters with standard Chinese ellipsis '……'.）
- **`svg_1_t_29_s_0`** `[style]`：`部分等待时...` → `部分等待时……`（Replace half-width ASCII ellipsis '...' after CJK characters with standard Chinese ellipsis '……'.）

### 第 27 章（共 6 处修订）
- **`block_7`** `[translationese]`：`每一级都各自独立地把接力棒传给下一级，这正是为什么它是一场接力赛，而不是一次同步函数调用。<span class="hl-yellow">没有任...` → `每一级都各自独立地把接力棒传给下一级——所以它本质上是一场接力赛，而不是一次同步函数调用。<span class="hl-yellow">没有任...`（Eliminate Europeanized '这正是为什么…' ('which is exactly why...') using natural Chinese causal flow.）
- **`block_14`** `[translationese]`：`因为有某种机制在他们毫无察觉的情况下悄悄救了场。当你把计算结果从 GPU 拷贝回 CPU 时，那次拷贝操作<strong class="hl-g...` → `因为有道机制在背后悄悄救了场，只是他们浑然不知。当你把计算结果从 GPU 拷贝回 CPU 时，那次拷贝操作<strong class="hl-g...`（Tighten translationese '在他们毫无察觉的情况下' naturally and clarify 'in its line' as '在同队列中此前提交的' for accurate CUDA stream/queue semantics.）
- **`block_15`** `[translationese]`：`初学者从未写过显式等待，他们只是顺手把数据拷了回来，而拷贝函数默默阻塞住了 CPU，直到 GPU 彻底完工。潜在的逻辑缺陷其实一直都在，只是被拷...` → `初学者从未写过显式等待，只是顺手把数据拷了回来，而拷贝函数默默阻塞住 CPU，直到 GPU 彻底完工。隐患其实一直都在，只是让拷贝操作给遮住了—...`（Eliminate stiff passive '被拷贝操作掩盖了' and Europeanized '这正是为什么…' ('which is why...').）
- **`svg_2_t_5_s_0`** `[style]`：`// BUG!` → `// 错误！`（Translate inline diagram code comment '// BUG!' to '// 错误！' (1.22x width <= 1.25x, 79px box margin) consistently with translated sibling comments '// 在 GPU 上填充数组' and '// 立刻读取结果'.）
- **`svg_2_t_10_s_0`** `[style]`：`Kernel 运行中...` → `Kernel 运行中……`（Replace half-width ASCII ellipsis '...' after CJK characters with standard Chinese ellipsis '……'.）
- **`svg_5_t_6_s_0`** `[style]`：`GPU 显存 (VRAM)` → `GPU 显存（VRAM）`（Use full-width parentheses consistently with 'CPU（主机）' and 'GPU（设备）' across SVGs.）

### 第 28 章（共 7 处修订）
- **`block_3`** `[terminology]`：`在 GPU 上跑一项大任务，最直觉的写法就是按顺序走完三步：把数据拷进去、跑计算、把结果拷出来。这么写确实能跑通，却把整台机器的大半算力白白荒废...` → `在 GPU 上跑一项大任务，最直觉的写法就是按顺序走完三步：把数据拷进去、跑计算、把结果拷出来。这么写确实能跑通，却把整台机器的大半算力白白荒废...`（Capitalize first-appearance English term gloss '（Asynchronous）' consistently with '（Fire-and-Forget）', '（Lockstep）', and '（Stream）'.）
- **`block_13`** `[style]`：`第二个陷阱在于内存位置：拷贝引擎（DMA）只有在 CPU 内存被锁死在原地时，才能真正独立工作。正常情况下，操作系统随时可以把你程序在内存里的数...` → `第二个陷阱在于内存位置：拷贝引擎（DMA）只有在主机内存锁死在原地时，才能真正独立工作。默认情况下，操作系统随时可以把虚拟内存里的数据悄悄换出或...`（Sharpen OS virtual-to-physical paging / DMA hardware accuracy ('虚拟内存…换出或搬到别的物理页', '主机物理内存') and remove stiff '被…' passives.）
- **`svg_0_t_9_s_0`** `[style]`：`下一块...` → `下一块……`（Replace half-width ASCII ellipsis '...' after CJK characters with standard Chinese ellipsis '……'.）
- **`svg_2_t_28_s_0`** `[style]`：`≈ max(T1, T2, T3) — 逼近 3x 加速。` → `≈ max(T1, T2, T3) —— 逼近 3× 加速。`（Standardize double em-dash (——) and multiplication sign (3×) to match sibling SVGs.）
- **`svg_5_t_12_s_0`** `[style]`：`流 0:` → `流 0：`（Replace half-width colon with full-width colon in Chinese stream label (35px width leaves 33px clearance before rect x=440).）
- **`svg_5_t_16_s_0`** `[style]`：`流 1:` → `流 1：`（Replace half-width colon with full-width colon in Chinese stream label (35px width leaves 33px clearance before rect x=440).）
- **`svg_5_t_20_s_0`** `[style]`：`流 2:` → `流 2：`（Replace half-width colon with full-width colon in Chinese stream label (35px width leaves 33px clearance before rect x=440).）

### 第 29 章（共 10 处修订）
- **`block_2`** `[translationese]`：`先看一个足以打破直觉的谜题。一组 32 个线程（即一个 Warp）从内存读取 32 个数值：一种写法读取 32 个相邻槽位，另一种写法读取 32...` → `先看一个足以打破直觉的谜题。一组 32 个线程（即一个 Warp）从内存读取 32 个数值：一种写法读取 32 个相邻槽位，另一种写法读取 32...`（Eliminate Europeanized '是如何按物理方式送达的' while preserving hl-yellow tag.）
- **`block_9`** `[style]`：`如果这 32 个线程读取的是相邻槽位——线程 0 读开头，线程 1 紧随其后，依次排列——那么这 32 个数值就全落在<span class="...` → `如果这 32 个线程读取的是相邻槽位——线程 0 读开头，线程 1 紧随其后，依次排列——那么这 32 个数值就全落在<span class="...`（Replace misused idiom '一眼识破' (implies seeing through deception) with accurate hardware verb '识别出这一点'.）
- **`block_19`** `[technical]`：`解法是<strong class="hl-pink">翻转数据布局</strong>。不要把完整粒子首尾相接地排成结构体数组，而是把所有粒子的 ...` → `解法是<strong class="hl-pink">翻转数据布局</strong>。不要把完整粒子首尾相接地排成结构体数组，而是把所有粒子的 ...`（Clarify that the Warp's 32 memory requests coalesce into 1 transaction rather than the Warp itself 'collapsing'.）
- **`block_22`** `[style]`：`补充两个务实的细节。硬件对“完美对齐”并没有那么苛刻。如果你的 32 个数值彼此连续，只是稍微偏离了货箱边界、横跨两个货箱，那你付出的也只是 2...` → `补充两个务实的细节。硬件对“完美对齐”并没有那么苛刻。如果你的 32 个数值彼此连续，只是稍微偏离了货箱边界、横跨两个货箱，那你付出的也只是 2...`（Replace colloquial slang '死磕' with crisp technical register '苛求'.）
- **`block_29`** `[translationese]`：`这条教训与这台硬件的其他铁律如出一辙……<br/> <span class="hl-yellow" style="font-family: in...` → `这条教训与这台硬件的其他铁律如出一辙……<br/> <span class="hl-yellow" style="font-family: in...`（Eliminate awkward adverbial '浪费地折腾' for 'wasteful trips'.）
- **`svg_1_t_7_s_0`** `[style]`：`只要 1 个数 → 送来 128 B → 124 B 搭顺风车` → `只需 1 个数 → 送来 128 B → 124 B 顺带搬来`（Refine SVG label '搭顺风车' to concise, neutral technical phrasing '顺带搬来'.）
- **`svg_5_t_43_s_0`** `[technical]`：`把 32 线程共需的字段打包紧排——SoA 一口喂饱整个 Warp。` → `把 32 线程共需的字段连续紧排——SoA 一次喂饱整个 Warp。`（Avoid '打包' for SoA (which block_20 uses for AoS per-particle bundling); use '连续紧排'.）
- **`svg_6_t_1_s_0`** `[style]`：`连续但跨边界仅代价 2 倍——远非真正离散的 32 倍。` → `连续但跨界仅付 2 倍代价——远非真正离散的 32 倍。`（Fix ungrammatical noun-as-verb '仅代价 2 倍' to idiomatic '仅付 2 倍代价'.）
- *……其余 2 处标点、间距与句式洗练已同步写入 `work/ch-29.zh.json` 与对应章节 HTML。*

### 第 30 章（共 6 处修订）
- **`block_3`** `[style]`：`<span class="arrow">↳</span> 先抓住贯穿这六种病根的共同点：每一种，本质上都是没能让计算核心持续吃上有效活儿。核心本...` → `<span class="arrow">↳</span> 先抓住贯穿这六种病根的共同点：每一种，本质上都是没能把有效任务持续喂给计算核心。核心本...`（Remove colloquialisms ('吃上有效活儿', '掉链子', '干坐') for clean engineering prose.）
- **`block_5`** `[terminology]`：`头号元凶是<strong class="hl-red">传输开销（Transfer Overhead）</strong>，也是最致命的一种。你的...` → `头号元凶是<strong class="hl-red">传输开销（Transfer Overhead）</strong>，也是最致命的一种。你的...`（Standardize 'the main computer' to '主机' and replace colloquial '倒腾' with '搬运'.）
- **`block_6`** `[translationese]`：`<strong class="hl-green">解法：</strong>停止来回打乒乓。让数据跨越多个操作一直常驻在 GPU 上，并把零碎任务...` → `<strong class="hl-green">解法：</strong>别再把数据来回搬运。让数据在连续多步运算之间一直常驻 GPU，并把零碎...`（Replace '打乒乓' and Europeanized '跨越多个操作' ('across many operations') with idiomatic Chinese.）
- **`block_8`** `[technical]`：`第二种是<strong class="hl-blue">访存受限（Memory-Bound）</strong>，这常让以为“算术才是重点”的人大...` → `第二种是<strong class="hl-blue">访存受限（Memory-Bound）</strong>，这常让以为“算术才是重点”的人大...`（Fix 'a dozen bytes' from vague '十几个字节' to exact '12 个字节' (2x 4B FP32 reads + 1x 4B FP32 write = 12B) and polish '内存管子'.）
- **`block_18`** `[style]`：`<strong class="hl-green">解法：</strong>守住纪律。只在数据真正跨线程交接的地方设置同步；只需要单个 Warp ...` → `<strong class="hl-green">解法：</strong>守住纪律。只在数据真正跨线程交接的地方设置同步；只需要单个 Warp ...`（Refine colloquial '当护身符到处乱插' to faithful, clean prose for 'never scatter barriers as a superstition'.）
- **`block_20`** `[style]`：`第六种是<strong class="hl-red">合并访存不佳（Poor Coalescing）</strong>，也是最常见、最隐蔽的头号...` → `第六种是<strong class="hl-red">合并访存不佳（Poor Coalescing）</strong>，也是最常见、最隐蔽的头号...`（Eliminate colloquial '就能全部搞定' and awkward '海量浪费的事务'.）

### 第 31 章（共 3 处修订）
- **`block_12`** `[style]`：`最直觉的补救办法也行不通。如果给每个节点都派一个线程，让它们各自顺着指针走呢？照样白搭：线程 1 想读第二个节点，可在线程 0 读出第一个节点的...` → `最直觉的补救方案同样会落空。如果给每个节点都派一个线程，让它们各自顺着指针走呢？根本行不通：线程 1 想读第二个节点，可在线程 0 读出第一个节...`（Replace dialect slang '照样白搭' with clean '根本行不通'.）
- **`block_18`** `[translationese]`：`但在链表遍历里，<span class="hl-yellow">根本没有其他就绪的线程组</span>，因为所有人都在等同一个“下一个指针”揭晓...` → `但在链表遍历里，<span class="hl-yellow">根本没有其他就绪的线程组</span>，因为所有人都在等同一个“下一个指针”揭晓...`（Replace melodramatic translationese '赤裸裸地直面' and colloquial '干坐发呆' with crisp hardware explanation.）
- **`block_19`** `[style]`：`<span class="arrow">↳</span> 更要命的是，GPU 连提前预判都做不到。它无法预先抓取下一个节点，因为在读完当前节点之...` → `<span class="arrow">↳</span> 更棘手的是，GPU 连提前预判都做不到。它无法预先抓取下一个节点，因为在读完当前节点之...`（Tone down colloquial '更要命的是' to '更棘手的是'.）

### 第 32 章（共 4 处修订）
- **`block_2`** `[style]`：`手里有一百万个数，你想求它们的总和。在一台坐拥数千个核心的机器上，这活能跑多快？最直觉的答案其实相当尴尬，而修正它的过程，恰恰会揭开整个并行计算...` → `手里有一百万个数，你想求它们的总和。在一台坐拥数千个核心的机器上，这活能跑多快？最直觉的答案其实相当尴尬，而修正它的过程，恰恰会揭开整个并行计算...`（Remove colloquial '死硬串行的差事' and unprompted hype '并行杰作' (STYLE_GUIDE Rule 2).）
- **`block_5`** `[style]`：`先从最朴素的做法看起，因为它的坑极具启发性。派一个线程写个循环，把每个数依次加到累计总和里，循环一百万次。这当然算得对，可在一块拥有数千核心的芯...` → `先从最朴素的做法看起，因为它的坑极具启发性。派一个线程写个循环，把每个数依次加到累计总和里，循环一百万次。这当然算得对，可在一块拥有数千核心的芯...`（Replace colloquialisms '干瞪眼' and '半点便宜没占到' with crisp technical prose.）
- **`block_8`** `[style]`：`那个共享总和同一时刻只能由一个线程安全更新，否则两个线程同时读到同一个旧值、各自加上自己的数再写回，其中一个人的更新就会被无情覆盖。于是硬件被迫...` → `那个共享总和同一时刻只能由一个线程安全更新，否则两个线程同时读到同一个旧值、各自加上自己的数再写回，其中一次更新就会被直接覆盖。于是硬件只能强制...`（Fix '一个人' thread-person conflation and melodramatic '无情覆盖'.）
- **`block_23`** `[terminology]`：`还有一个值得掌握的微妙细节，因为最朴素的淘汰赛暗藏缺陷。如果每一轮都把紧挨着的相邻元素两两配对，随着轮次推进，仍然活跃的线程会越散越开。这会让 ...` → `还有一个值得掌握的微妙细节，因为最朴素的淘汰赛暗藏缺陷。如果每一轮都把紧挨着的相邻元素两两配对，随着轮次推进，仍然活跃的线程会越散越开。这会让 ...`（Replace '干坐' with '闲置' and render 'fast memory' faithfully as '片上高速内存'.）

### 第 33 章（共 5 处修订）
- **`block_2`** `[translationese]`：`你的 GPU 标称每秒能完成天文数字般的运算。可一旦在上面跑起大语言模型生成文本，计算单元几乎全程都在发呆，真正干活的时间恐怕还不到十分之一。你...` → `你的 GPU 标称每秒能完成天文数字般的运算。可一旦在上面跑起大语言模型生成文本，计算单元几乎全程都在发呆，真正干活的时间恐怕还不到十分之一。芯...`（Eliminate translationese '正处于……的状态' wrapper while keeping hl-red highlight intact.）
- **`block_14`** `[style]`：`带宽受限于你能塞进多少根物理导线来传数据、信号在不失真的前提下能跑多快，以及海量数据搬运带来的发热与功耗。算力可以靠多塞算术单元、改用低精度数值...` → `带宽受限于你能塞进多少根物理导线来传数据、信号在不失真的前提下能跑多快，以及海量数据搬运带来的发热与功耗。算力可以靠多塞算术单元、改用低精度数值...`（Replace internet slang '正面硬刚' with '正面交锋'.）
- **`block_17`** `[technical]`：`想象那个画面：数十亿个参数，挤过有限的内存带宽从显存里搬出来，仅仅为了吐出一个词；紧接着为了下一个词再搬一遍，周而复始。落到每个参数上的运算轻如...` → `想象那个画面：数十亿个参数，挤过有限的内存带宽从显存里搬出来，仅仅为了吐出一个词；紧接着为了下一个词再搬一遍，周而复始。落到每个参数上的运算轻如...`（Fix semantic distortion: 'reading memory one word at a time' means sweeping all parameters out of memory per generated word, NOT reading one word from a card reader ('读卡器').）
- **`block_23`** `[technical]`：`第一，同时维持大量用户的中间状态会吃掉海量显存，堆得太多就会直接爆显存崩溃；第二，<span class="hl-yellow">首字响应时间会...` → `第一，同时保留大量用户的在途状态会消耗巨量显存，堆得太多就会直接耗尽显存而崩溃；第二，<span class="hl-yellow">首字响应会...`（Replace slang '爆显存' with '耗尽显存而崩溃' and clarify the VRAM-capacity vs memory-bandwidth and throughput vs latency tradeoffs.）
- **`block_31`** `[style]`：`它本质上是一套顺手焊了点算力上去的内存系统。<br/> <span class="hl-yellow" style="font-family: ...` → `它本质上是一套外挂了些许算力单元的内存系统。<br/> <span class="hl-yellow" style="font-family: ...`（Refine '顺手焊了点算力上去' to crisper engineering phrasing for 'with some compute bolted on'.）

### 第 34 章（共 5 处修订）
- **`block_2`** `[style]`：`注意力机制（Attention）是每一座大语言模型的心脏，可多年来大家计算它的方式，都在悄无声息地浪费掉几乎整块 GPU 的算力。破局者 <st...` → `注意力机制（Attention）是每一个大语言模型的心脏，可多年来大家计算它的方式，都在悄无声息地浪费掉几乎整块 GPU 的算力。破局者 <st...`（Fix unnatural measure word '每一座大语言模型' to '每一个大语言模型'.）
- **`block_9`** `[terminology]`：`老办法会老老实实把整张大矩阵造出来，全部写回 GPU 主存；接着再整张读回来做归一化，再写回主存；最后再整张读回来做加权输出。这张矩阵实在太大，...` → `老办法会老老实实把整张大矩阵造出来，全部写回 GPU 主显存；接着再整张读回来做归一化，再写回主显存；最后再整张读回来做加权输出。这张矩阵实在太...`（Clarify 'GPU's main memory' as 'GPU 主显存' (avoiding confusion with host RAM '主存') and replace '倒腾' with '搬运'.）
- **`block_11`** `[terminology]`：`结合 GPU 的真实工作方式，你立刻就能看出这为何是一场灾难：核心做算术快如闪电，真正慢到发指的，是从主存里来回搬数据。` → `结合 GPU 的真实工作方式，你立刻就能看出这为何是一场灾难：核心做算术快如闪电，真正拖慢全局的，是从主显存里读取数据。`（Replace exaggerated slang '慢到发指' and standardize '主存' -> '主显存'.）
- **`block_17`** `[style]`：`FlashAttention 用一招“滚动汇总”（在线 Softmax）斩断了这条枷锁。它不再傻等整行算完，而是把一行拆成能装进片上快速内存的小...` → `FlashAttention 用一招“滚动汇总”（在线 Softmax）斩断了这条枷锁。它不再干等整行算完，而是把一行拆成能装进片上快速内存的小...`（Replace colloquial '傻等' with '干等'.）
- **`block_24`** `[style]`：`因为在现代 GPU 上，<strong class="hl-pink">算术几乎免费，数据搬运却贵得要命。</strong>在快速内存里重算一小...` → `因为在现代 GPU 上，<strong class="hl-pink">算术几乎免费，数据搬运却代价高昂。</strong>在快速内存里重算一小...`（Replace colloquial '贵得要命' with clean technical register '代价高昂'.）

### 第 35 章（共 5 处修订）
- **`block_2`** `[style]`：`语言模型给你写一段话时，是一个词一个词往外蹦的；而且每吐出一个新词，都必须回头把前面出现过的每一个词全看一遍。于是，最朴素的实现方式会暴露出一个...` → `语言模型为你生成一段话时，是一个词接一个词依次产出的；而且每生成一个新词，都必须回头审视此前出现过的每一个词。于是，最朴素的实现方式会暴露出一个...`（Polish colloquial '往外蹦的' and trailing colon before standalone callout block.）
- **`block_14`** `[style]`：`你不再浪费算力去重算过去，但现在你必须把整场对话里每一个词的键和值都常驻在内存中，而且这片仓库会毫不留情地越滚越大。每多说一个新词，就多一条必须...` → `你不再浪费算力去重算过去，但现在你必须把整场对话里每一个词的键和值都常驻在内存中，而且这片仓库会毫不留情地越滚越大。每多说一个新词，就多一条必须...`（Replace colloquial '更要命的是' and cliché '最大吞金兽' / '占地面积' with precise VRAM capacity phrasing.）
- **`block_17`** `[style]`：`KV Cache 用一种非常具体的方式让局面雪上加霜：现在，除了搬运模型参数之外，每生成一个新词，你还必须把前面所有词那份不断膨胀的键和值缓存统...` → `KV Cache 用一种非常具体的方式让局面雪上加霜：现在，除了搬运模型参数之外，每生成一个新词，你还必须把前面所有词那份不断膨胀的键和值缓存统...`（Replace colloquial '每蹦一个词' / '拖出来' with crisp technical phrasing.）
- **`block_22`** `[style]`：`正因如此，业界涌现了大量精巧的工程手段，目标只有一个——驯服这块缓存。最粗暴的存法是一上来就为每路对话预留最大可能长度的连续空间，结果绝大部分地...` → `正因如此，业界涌现了大量精巧的工程手段，目标只有一个——驯服这块缓存。最朴素的存法是一上来就为每路对话预留最大可能长度的连续空间，结果绝大部分地...`（Render 'The naive way of storing it' accurately as '最朴素的存法' rather than '最粗暴的存法'.）
- **`block_23`** `[technical]`：`硬生生把缓存体积砍掉好几倍` → `把缓存体积大幅缩减至原来的几分之一`（修正中文数学倍数语法错误（cutting the cache size by a large factor 不可译作“砍掉好几倍”）。）

### 第 36 章（共 2 处修订）
- **`block_3`** `[translationese]`：`<span class="arrow">↳</span> <strong class="hl-red">量化（Quantization）</st...` → `<span class="arrow">↳</span> <strong class="hl-red">量化（Quantization）</st...`（Unstack triple-'的' noun chain into crisp Chinese clause.）
- **`block_18`** `[style]`：`第二个问题更隐蔽，也才是真正的罪魁祸首：<strong class="hl-blue">离群值（Outliers）。</strong>绝大多数权...` → `第二个问题更隐蔽，也才是真正的罪魁祸首：<strong class="hl-blue">离群值（Outliers）。</strong>绝大多数权...`（Replace colloquialisms '巨无霸' and '开小灶' with precise outlier-isolation phrasing.）

### 第 37 章（共 1 处修订）
- **`block_25`** `[style]`：`正因如此，工程里的量化从来不是粗放蛮干，而是精雕细琢：对离群值单独开小灶，不让它拉垮全局量程；按小组分段量化，让一个极端值最多只影响自己那一小块...` → `正因如此，工程里的量化从来不是粗放蛮干，而是精雕细琢：对离群值单独隔离处理，不让它撑坏全局量程；按小组分块量化，让单个极端值最多只影响自己所在的...`（Replace colloquial '开小灶' and align 'quantize in small groups' with standard '分块量化' (group-wise quantization).）

### 第 38 章（共 6 处修订）
- **`block_4`** `[translationese]`：`它允许你造出一座参数规模远超常规的巨型模型，而每个词只需为其中极小一部分参数买单。你因此既能拥有博学庞大的模型容量，又能享受小得多的模型般的运行...` → `借助这套架构，模型的总参数规模可以远远突破常规上限，但处理每个词时却只需动用其中极小一部分参数、支付极小一部分算力。这样一来，模型既能坐拥巨型模...`（Eliminate Europeanized '它允许你造出一座…' and '小得多的模型般的运行速度'.）
- **`block_7`** `[terminology]`：`模型规模翻倍，处理每个词的速度就大致慢一倍、开销翻一倍，无一例外。不管当前这个词需不需要，整座知识库的全部重量都会压在它身上。这就是那堵硬墙：总...` → `模型规模翻倍，处理每个词的速度就大致慢一倍、开销翻一倍，无一例外。不管当前这个 Token 需不需要，整座知识库的全部重量都会压在它身上。这就是...`（Preserve explicit 'token' in English source with standardized capitalized 'Token'.）
- **`block_10`** `[style]`：`那如果不再建一张每个词都必须硬闯一遍的巨无霸网络，而是拆成许多小巧的专科网络，让每个词只去拜访与自己相关的寥寥几位专家呢？` → `那如果不再建一张每个词都必须完整穿过一遍的庞大单一网络，而是拆成许多小巧的专科网络，让每个词只去拜访与自己相关的寥寥几位专家呢？`（Replace colloquial '硬闯一遍的巨无霸网络' with faithful '完整穿过一遍的庞大单一网络'.）
- **`block_15`** `[terminology]`：`这就像一座大型医院：你不会把每位病人都送去把全院医生看个遍，而是由分诊台把病人精准分流给对应的专科医生——病人看皮肤科时，心内科医生完全可以歇着...` → `这就像一座大型医院：你不会把每位病人都送去把全院医生看个遍，而是由分诊台把病人精准分流给对应的专科医生——病人看皮肤科时，心内科医生完全可以歇着...`（Standardize 'Token（词元）' term order and remove personified classifier '一位路由器'.）
- **`block_20`** `[terminology]`：`所以它并没有降低装下模型的硬件门槛，反而让显存门槛变得更苛刻。它真正买到的是：在你愿意投入的显存容量下，换来远超同速稠密模型的知识储备与能力上限...` → `所以它并没有降低装下模型的硬件门槛，反而让显存门槛变得更苛刻。它真正买到的是：在你愿意投入的显存容量下，换来远超同速稠密模型的知识储备与能力上限...`（Unify 'memory capacity' as '显存容量' and clarify 'spending abundant memory capacity to save scarce compute'.）
- **`block_23`** `[terminology]`：`其二，当模型跨多张 GPU 部署、不同专家驻扎在不同卡上时，一个词若被路由到另一张 GPU 上的专家，它的数据就得跨互联网络跑个来回；一旦大批词...` → `其二，当模型跨多张 GPU 部署、不同专家驻扎在不同卡上时，一个词若被路由到另一张 GPU 上的专家，它的数据就得跨互联网络跑个来回；一旦大批 ...`（Unify 'tokens' as 'Token' across Chapters 38–41.）

### 第 39 章（共 4 处修订）
- **`block_19`** `[style]`：`此刻你心里多半正犯嘀咕，因为这听起来有点像作弊：让一个笨得多的小模型来猜，难道不会拉低输出质量吗？这不就是拿变差的文字去换速度的偷工减料吗？` → `此刻你心里多半正犯嘀咕，因为这听起来有点像作弊：让一个笨得多的小模型来猜，难道不会拉低输出质量吗？这不就是牺牲输出质量去换取速度的折中妥协吗？`（Replace colloquial '偷工减料' with precise '牺牲输出质量去换取速度的折中妥协' ('a quality shortcut').）
- **`block_20`** `[style]`：`恰恰相反，这正是整套机制最优雅的核心。小模型对任何输出都没有最终拍板权，它只负责提案。最终留下来的每一个词，都经过大模型亲口确认“这就是我自己会...` → `恰恰相反，这正是整套机制最优雅的核心。小模型对任何输出都没有最终拍板权，它只负责提案。最终留下来的每一个词，都经过大模型明确确认“这就是我自己会...`（Replace overly anthropomorphic '亲口确认' with '明确确认' ('explicitly confirmed').）
- **`block_21`** `[translationese]`：`因此，最终吐出的文本与大模型单枪匹马生成的版本一字不差，只是抵达终点的速度快得多。小模型只管抛砖引玉，大模型握有唯一的终审大权。速度飙升，质量纹...` → `因此，最终输出的文本与大模型独立生成的版本一字不差，只是生成速度大幅跃升。小模型只负责打草稿探路，大模型握有唯一的终审裁决权。速度飙升，质量分毫...`（Eliminate STYLE_GUIDE-banned '这就是为什么…' sentence pattern and colloquial '偷工减料'.）
- **`block_27`** `[style]`：`投机解码正是抓住这道空隙：先让小而快的草稿模型抢跑猜出后面几个词，再由大模型一趟打包验收，连贯放行猜对的部分并修正第一个错词。你用一趟昂贵访存的...` → `投机解码正是抓住这道空隙：先让小而快的草稿模型抢跑猜出后面几个词，再由大模型一趟打包验收，连贯放行猜对的部分并修正第一个错词。你用一趟昂贵访存的...`（Replace colloquial '亲口盖章' with crisp '逐一核准'.）

### 第 40 章（共 8 处修订）
- **`block_9`** `[style]`：`可问题恰恰在这里悄然爆发，根源就在于一个简单的事实：不同请求需要生成的文本长度天差地别。有的用户只要一个词的回答，有的用户却要一篇千字长文。在静...` → `可问题恰恰在这里悄然爆发，根源就在于一个简单的事实：不同请求需要生成的文本长度天差地别。有的用户只要一个词的回答，有的用户却要一篇千字长文。在静...`（Eliminate vulgar slang '占着茅坑' and '白白糟蹋'.）
- **`block_10`** `[style]`：`想想这会有多惨。假设你把 16 个请求打成一批，其中 15 个飞快结束，唯独 1 个还在源源不断地吐字，那么剩下 15 个槽位就会一直空在那里什...` → `想想这会有多惨。假设你把 16 个请求打成一批，其中 15 个飞快结束，唯独 1 个还在源源不断地吐字，那么剩下 15 个槽位就会一直空在那里什...`（Replace oily colloquialism '伺候' with '服务' and clarify '显存'.）
- **`block_11`** `[style]`：`你付出了满批次的代价，换回的却是几乎没做批处理的效率。更糟的是，刚排队进来的新用户还得傻等这一整批彻底结束才能上车，因为整个批次是锁死的。这种惊...` → `你付出了满批次的代价，换回的却是几乎没做批处理的效率。更糟的是，刚排队进来的新用户还得干等这一整批彻底结束才能开始处理，因为整个批次是锁死的。这...`（Replace colloquial '傻等…上车' with '干等…开始处理'.）
- **`block_14`** `[terminology]`：`这就是<strong class="hl-green">连续批处理</strong>。它的核心洞察在于：批次里的所有请求都是步调一致（Locks...` → `这就是<strong class="hl-green">连续批处理</strong>。它的核心洞察在于：批次里的所有请求都是步调一致（Locks...`（Standardize 'token' casing to 'Token'.）
- **`block_15`** `[terminology]`：`于是，不再锁死整组，而是在每一步迭代时都重新盘点成员名单。哪个请求刚一生成完，立刻退出批次、腾出槽位；队列里等着的新请求当场补位，直接中途并入正...` → `于是，不再锁死整组，而是在每一步迭代时都重新盘点成员名单。哪个请求刚一生成完，立刻退出批次、腾出槽位；队列里等着的新请求当场补位，直接中途并入正...`（Standardize 'token' casing to 'Token'.）
- **`block_20`** `[terminology]`：`现在提出一个清醒的质疑：如果每个 token 都在频繁换人，后台的记账管理岂不是一场噩梦？把新请求中途塞进来，难道不会拖慢已经在跑的老用户吗？` → `现在提出一个清醒的质疑：如果每个 Token 步都在频繁换人，后台的记账管理岂不是一场噩梦？把新请求中途塞进来，难道不会拖慢已经在跑的老用户吗？`（Standardize 'token' casing to 'Token' and clarify 'every token' step.）
- **`block_22`** `[style]`：`更存在一道真实的权衡：新请求刚接入时，必须先一次性消化完它的整段提示词（Prompt），这一步计算量重得多，可能会短暂打断正在生成的老用户的流畅...` → `更存在一道真实的权衡：新请求刚接入时，必须先一次性消化完它的整段提示词（Prompt），这一步计算量重得多，可能会短暂延缓在途请求原本平稳的逐 ...`（Eliminate internet buzzword '吐字丝滑' and render 'token-by-token generation' explicitly as '逐 Token 生成'.）
- **`block_25`** `[terminology]`：`连续批处理通过在每个 token 步长动态重组批次来解决这一顽疾：完成的请求立刻离场、等待的请求即时补位，让批次时刻保持满员，硬件不再为空槽位买...` → `连续批处理通过在每个 Token 步长动态重组批次来解决这一顽疾：完成的请求立刻离场、等待的请求即时补位，让批次时刻保持满员，硬件不再为空槽位买...`（Standardize 'token' casing to 'Token'.）

### 第 41 章（共 2 处修订）
- **`block_14`** `[terminology]`：`代价立竿见影且极其严酷。因为你把同一道运算硬拆到了多块芯片上，芯片之间必须不断把各自的局部结果拼起来才能完成这一步计算——而且这种汇总发生在模型...` → `代价立竿见影且极其严酷。因为你把同一道运算硬拆到了多块芯片上，芯片之间必须不断把各自的局部结果拼起来才能完成这一步计算——而且这种汇总发生在模型...`（Standardize 'Token' casing and replace colloquial '来回倒腾' / '玩得转' with crisp distributed-systems phrasing.）
- **`block_26`** `[style]`：`数据并行复制整套模型，只在步末同步时集中通信；张量并行切分每一层，通信密不透风，因此必须死守最快互联、局限在本地节点内；流水线并行按层排成装配线...` → `数据并行复制整套模型，只在步末同步时集中通信；张量并行切分每一层，通信持续不断，因此必须依赖最快的高速互联、限制在单机节点内部；流水线并行按层排...`（Fix misused idiom '密不透风' (means 'airtight', not 'constant chatter') to '持续不断' and clarify intra-node placement.）

### 第 42 章（共 18 处修订）
- **`block_3`** `[style]`：`<span class="arrow">↳</span> 可这份极速背后藏着一条隐形铁律：一旦踩线违背，这同一块高速内存就会悄无声息地暴跌多达 ...` → `<span class="arrow">↳</span> 可这份高速背后藏着一条隐形规则：一旦触犯它，同一块高速内存就会悄无声息地慢上多达 32...`（修复“暴跌多达 32 倍的速度”搭配不当及“踩线违背”“这同一块”等冗余表达，使语气更利落自然。）
- **`block_4`** `[style]`：`罪魁祸首叫作<strong class="hl-red">存储体冲突（Bank Conflict）</strong>，是 GPU 代码里最常见的...` → `罪魁祸首叫作<strong class="hl-red">存储体冲突（Bank Conflict）</strong>，是 GPU 代码里最常见的...`（去除“按它喜欢的‘队形’”这一戏谑拟人表达，精准还原“access it in the right shape”（访存形态契合硬件结构）。）
- **`block_6`** `[translationese]`：`先从这块高速内存为什么快说起。它之所以几乎能在一瞬间伺候完一整个 32 线程的 Warp（线程束），是因为它压根不是一扇让所有人排长队的独木门—...` → `先从这块高速内存为什么快说起。它之所以几乎能在一瞬间同时响应一整个 32 线程 Warp（线程束）的请求，是因为它并不是一扇让所有线程排长队的单...`（消除“伺候完”“压根”、生造词“独木门”及“被建成了”生硬被动式，明确建立“服务窗口”与“存储体（Bank）”的硬件映射。）
- **`block_7`** `[terminology]`：`因此，当一捆 32 个线程各自索要一个数值时，最理想的画面是 32 扇窗口同时敞开、每扇伺候一个线程，整捆线程在一个时钟拍子里全部拿到数据。32...` → `因此，当一个 Warp 的 32 个线程各自读取一个数值时，最理想的状态是 32 扇窗口同时打开，每扇服务一个线程，整个 Warp 在单个时钟周...`（以标准术语“Warp”“单个时钟周期”“服务”替代“一捆/整捆线程”“一个时钟拍子”“伺候”。）
- **`block_9`** `[technical]`：`可隐患也紧跟着这套设计冒了出来。共享内存按循环交替的方式铺在这 32 扇窗口后面：连续的内存槽位依次分给连续的窗口，满一轮就绕回起点。也就是说，...` → `隐患也直接源自这套设计。共享内存按循环轮转的方式排布在这 32 扇窗口后面：连续的内存槽位依次分配给连续的窗口，满 32 个就绕回起点。也就是说...`（精确表述共享内存连续字按模 32 循环交错映射（modulo-32 interleaved bank mapping）的硬件规律，去除口语尾巴。）
- **`block_10`** `[style]`：`铁律就在这里：<strong class="hl-pink">同一扇窗口同一时刻只能服务一个线程。</strong>如果这捆线程里恰好有两个人要...` → `核心规则就在这里：<strong class="hl-pink">同一扇窗口在同一时刻只能服务一个线程。</strong>如果同一个 Warp ...`（消除“这捆线程里恰好有两个人”的主体混杂及“伺候完”“闲得发慌”等评书口语。）
- **`block_11`** `[style]`：`想象一下最惨烈的灾难场景：假如 32 个线程要取的槽位好巧不巧全都映射到了同一扇窗口。原本该 32 扇窗口并行齐开，现在变成 1 扇窗口排起 3...` → `想象一下最糟糕的极端场景：假如 32 个线程要读取的槽位恰好全都映射到同一扇窗口。原本应该 32 扇窗口并行齐开，现在却变成 1 扇窗口让 32...`（去除“好巧不巧”“逐个伺候”“彻底歇业”等评书俗语，保留 32 路存储体冲突导致 32 周期串行化的严谨推导。）
- **`block_13`** `[style]`：`到底是什么导致大家扎堆挤向同一扇窗口的？` → `到底是什么导致线程扎堆挤向同一扇窗口？`（将口语指代“大家”还原为“线程”，删去句末多余结构助词。）
- *……其余 10 处标点、间距与句式洗练已同步写入 `work/ch-42.zh.json` 与对应章节 HTML。*

### 第 43 章（共 8 处修订）
- **`block_2`** `[terminology]`：`当同一个 Warp（32 个线程组成的一束）里的线程需要彼此共享数据时，最直观的做法是把数据写进共享的片上暂存器（Scratchpad），再让大...` → `当同一个 Warp（线程束）内的 32 个线程需要彼此共享数据时，最直观的做法是先把数据写进共享的片上暂存器（Scratchpad），再各自读回...`（对齐术语表首次规范标注“Warp（线程束）”，去除“让大家”“有人抢跑误读”等拟人口语。）
- **`block_6`** `[style]`：`先看常规做法为什么显得笨重。每个线程都有自己的私有工作数据，存放在芯片上最快的存储——寄存器里，正常情况下别的线程根本看不见。所以，当 5 号线...` → `先看常规做法为什么笨重。每个线程都有自己的私有工作数据，存放在芯片上最快的存储——寄存器中，正常情况下其他线程完全不可见。因此，当 5 号线程需...`（消除“伸手去掏”等口语表达，保持干净的技术白话书面语。）
- **`block_8`** `[technical]`：`这套流程能跑通，但看看代价：你绕道去了一趟独立的内存池，强迫所有人停在屏障前干等；如果好几个线程同时读留言板的同一块区域，它们还得排队串行。仅仅...` → `这套流程虽然可行，但看看代价：你绕道访问了一块独立的内存池，迫使所有线程停在屏障前等待；如果多个线程读取留言板时撞上同一区域的存储体窗口，它们还...`（明确共享内存串行化源于存储体窗口冲突（与第 42 章同地址广播一致，避免误解为读同一地址串行），并清理“干等”等口语。）
- **`block_16`** `[style]`：`答案在于，同一个 Warp 的 32 个线程在物理上共用同一套执行硬件，它们的寄存器也都紧密排布在同一个执行单元的同一片寄存器堆里。正因为它们步...` → `答案在于，同一个 Warp 的 32 个线程在物理上共用同一套执行硬件，它们的寄存器也都紧密排布在该执行单元的同一片寄存器堆（Register ...`（引入术语表标准译名“寄存器堆（Register File）”，替换“住在一起”“互相瞄一眼”等口语措辞。）
- **`block_17`** `[style]`：`这是同一个 Warp 内部线程独享的特权。分属不同 Warp 的线程可能落在芯片的不同角落，彼此也不再步调一致，根本玩不了这招，只能老老实实走慢...` → `这是同一个 Warp 内部线程独享的特权。分属不同 Warp 的线程可能分布在芯片的不同位置，彼此也不再保持步调一致，根本无法使用这一机制，只能...`（去除“玩不了这招”及欧化生硬直译“物理亲密度”，改用准确的“硬件耦合关系”。）
- **`block_22`** `[translationese]`：`现在聊聊它实打实的局限，因为 Shuffle 虽强，施展范围却很窄：它被严格限定在单个 32 线程的 Warp 之内。它无法把数值传给另一个 W...` → `接下来看它的客观局限，因为 Shuffle 虽强，适用范围却很窄：它严格局限于单个 32 线程的 Warp 之内。它无法把数值传给另一个 War...`（消除“它被严格限定在……”生硬被动句与“亲密关系”直译腔。）
- **`block_25`** `[style]`：`把整件事串起来看：线程的寄存器通常是私有的，互相传数就得笨重地绕道共享内存，付上同步屏障和潜在访问冲突的代价。但同一个 Warp 的 32 个线...` → `把整件事串起来看：线程的寄存器通常是私有的，互相传数就得笨重地绕道共享内存，付出同步屏障和潜在访问冲突的代价。但同一个 Warp 的 32 个线...`（修正“付上……代价”为规范搭配“付出……代价”，理顺句末排比节奏。）
- **`block_27`** `[style]`：`更深层的洞见在于：32 个线程组成的 Warp 绝不仅仅是一个调度细节。<br/> <span class="hl-yellow" style=...` → `更深层的洞见在于：32 个线程组成的 Warp 绝不仅仅是一个调度细节。<br/> <span class="hl-yellow" style=...`（将口语化的“榨干这份近邻红利”“直接对话”优化为克制专业的工程书面语。）

### 第 44 章（共 5 处修订）
- **`block_2`** `[style]`：`两个矩阵相乘，是 GPU 干得最重要的一件事。它是每一层神经网络、每一次注意力机制计算的核心，几乎撑起了现代 AI 全部的重头算力。` → `两个矩阵相乘，是 GPU 最核心的一项运算。它是每一层神经网络、每一次注意力机制计算的心脏，几乎承担了现代 AI 全部的重头计算。`（修正“干得最重要的一件事”中的结构助词误用（得/的）及口语俗字“干”。）
- **`block_11`** `[style]`：`输入矩阵里的每一个元素，都不是只从慢速主存搬一次，而是被多少个线程用到就被搬多少次——动辄重复几百遍。真正的乘法算得飞快，于是几乎全部时间都耗死...` → `输入矩阵里的每一个元素，都不是只从慢速主存搬运一次，而是有多少个线程用到它，就要重复搬运多少次——动辄高达数百遍。真正的乘法本身算得很快，于是几...`（消除连续“被……被……”生硬被动句式及“耗死”等口语表达。）
- **`block_14`** `[translationese]`：`这就是分块（Tiling），它动用的正是那块由一组线程共享的高速片上暂存器（Scratchpad）。线程不再各自闷头从慢速主存里流式拖曳整行整列...` → `这就是分块（Tiling），它利用的正是那块由同一线程组共享的高速片上暂存器（Scratchpad）。线程不再各自独立地从慢速主存流式拉取整行与...`（修复“流式拖曳”这一生硬欧化直译，统一术语“分块（Tile）”。）
- **`block_19`** `[technical]`：`打个比方，如果一个 Tile 的尺寸是 16 × 16，那么加载进来的每个数值就能服务整个 Tile 里的一整行或一整列线程——这意味着你把慢速...` → `举例来说，如果一个 Tile 的尺寸是 16 × 16，那么加载进来的每个数值就能服务该 Tile 内的一整行或一整列线程——这意味着慢速主存流...`（修正“砍掉了等于 Tile 宽度的倍数”这一数学歧义病句，精确表述全局访存流量按分块边长 T 成倍缩减至 1/T（此处即 1/16）。）
- **`block_22`** `[style]`：`因为高速片上暂存器实在太小了。它的容量就那么丁点儿，Tile 必须塞得进去；把 Tile 撑得太大，压根就装不下。更糟的是，每组线程霸占的暂存器...` → `因为高速片上暂存器容量极小。它能容纳的数据十分有限，而 Tile 必须完整放进其中；一旦把 Tile 设得太大，根本装不下。更糟糕的是，每个线程...`（剔除“就那么丁点儿”“压根”“活生生掐死”等夸张口语，准确阐明共享内存容量对 SM 常驻线程块数与延迟隐藏的硬约束。）

### 第 45 章（共 8 处修订）
- **`block_3`** `[style]`：`<span class="arrow">↳</span> 于是芯片厂商祭出了一记狠招：直接从硅片上划出一块专地，造出一套什么杂活都不干、只管一口...` → `<span class="arrow">↳</span> 于是芯片设计者采取了一步果断的架构举措：直接在硅片上划出一块面积，打造出一种不做任何其...`（去除“祭出了一记狠招”“什么杂活都不干”等评书腔，提升硬件架构演进叙事质感。）
- **`block_7`** `[technical]`：`矩阵乘法最基本的动作，是取出两个数相乘，再把乘积累加到总和里——也就是一次乘加运算（Multiply-Add）。普通核心每个时钟节拍只能完成一次...` → `矩阵乘法最基本的操作，是取出两个数相乘，再把乘积累加到运行总和里——即一次乘加运算（Multiply-Add，FMA）。普通核心每个时钟周期只能...`（明确标量乘加（FMA）与时钟周期概念，修正“thousands of”为“数千个”并去除“每拍磨一次”口语。）
- **`block_13`** `[terminology]`：`<span class="hl-blue">死板的专才</span>` → `<span class="hl-blue">固化的专才</span>`（原文“The Rigid Specialist”指硬件功能固化不可变，译为“固化的专才”比口语贬义词“死板”更契合芯片架构语境。）
- **`block_15`** `[style]`：`因为 Tensor Core 是个极其死板的专才。它只会干这一件事——小矩阵相乘，此外一概不会。它跑不了你的通用逻辑，处理不了条件分支，更干不了...` → `因为 Tensor Core 是高度固化的专用单元。它只会做一件事——小矩阵相乘，此外一概不会。它运行不了通用控制逻辑，处理不了条件分支，也执行...`（与小标题“固化的专才”呼应，准确还原“the thousand other operations”，消除粗糙口语感。）
- **`block_16`** `[style]`：`因此，GPU 必须两者兼备：一片灵活的通用核心海洋，扛起五花八门的日常计算；再加上一批 Tensor Core，专门收割统治 AI 的那一种核心...` → `因此，GPU 必须两者兼备：大量灵活的通用核心负责处理五花八门的常规计算，再配上一批 Tensor Core，专门加速统治 AI 负载的那一种核...`（清除网络口语“快到飞起”及欧化直译“一片灵活的通用核心海洋”（a sea of flexible general cores）。）
- **`block_19`** `[technical]`：`喂给它更小、更粗的数字，电路就能塞进更多乘加单元、跑出更高的速度，因为每个单元做的算术都更轻便。这之所以行得通，和量化（Quantization...` → `输入位宽更窄、精度更粗的数值，电路就能在同等硅片面积内排布更多乘加单元并以更高速度运行，因为每个单元执行的算术开销更低。这之所以行得通，与量化（...`（精确阐明窄位宽低精度输入缩小乘法器面积与延迟、提升单位面积算力密度的物理机制。）
- **`block_20`** `[technical]`：`为了防止误差越滚越大，电路通常会在用低精度做乘法的同时，改用更高精度的格式来累加运行总和——既吃下了低精度带来的绝大部分提速，又避开了精度崩盘的...` → `为了防止累加误差不断漂移放大，电路通常在以低精度执行乘法的同时，使用更高精度的累加器来保存运行总和——既获得了低精度带来的绝大部分提速，又避免了...`（准确表述 Tensor Core 混合精度乘累加（低精度输入相乘 + 高精度累加器抑制误差漂移）硬件机制，去除“精度崩盘”等夸张词。）
- **`block_23`** `[style]`：`这套电路吞下小矩阵、吐出乘积的速度快如闪电，意味着它对数据的饥渴程度远超普通核心。于是，“怎么喂饱它”成了整场战役的全部焦点——前面讲过的所有把...` → `这套电路吞入小矩阵、输出乘积的速率极高，意味着它对数据供给的渴求远超普通核心。于是，“如何喂饱它”成了性能优化的核心挑战——前面讲过的所有将数据...`（去除“狠狠复用”“生死攸关”“整场游戏的全部”等夸张与直译腔，清晰揭示 Tensor Core 算力飙升加剧访存受限的规律。）

### 第 46 章（共 9 处修订）
- **`block_1`** `[technical]`：`面对短小的 <code>if-else</code> 分支，GPU 会使出一招看似违背常识的妙棋：它压根拒绝跳转。硬件既不选这条路，也不选那条路...` → `处理短小的 <code>if-else</code> 分支时，GPU 有一种看似违背常识的巧妙机制：面对分支，硬件有时干脆拒绝跳转。它并不在两条...`（补回原文关键限定词“sometimes”（有时，而非无条件“压根拒绝跳转”）与“more often”，首次规范标注“Warp（线程束）”。）
- **`block_3`** `[terminology]`：`先从根本说起：为什么分支在 GPU 上如此凶险？因为 GPU 线程是以固定大小的线程束（Warp）捆绑运行的，同一组内的所有线程共享同一条指令流...` → `先从根源说起：为什么分支在 GPU 上代价高昂？因为 GPU 线程是以固定大小的 Warp 为单位捆绑运行的，同一个 Warp 内的所有线程共享...`（统一使用术语表标准词“Warp”与“分支发散（Branch Divergence）”，理顺 <code>if</code>/<code>else</code> 内联代码标签后的修饰结构。）
- **`block_5`** `[terminology]`：`下面看硬件使出的妙招。遇到短小分支时，硬件换了个思路：干脆别把这组线程拆开行不行？让每个线程把分支的两侧都算一遍，然后各自只留下符合自己条件的那...` → `再看硬件的应对妙招。遇到短小分支时，硬件换了一个思路：能不能干脆不拆分整个 Warp？让每个线程把分支两侧都算一遍，然后各自只保留符合自身条件的...`（统一术语“Warp”，将“最后落笔那一刻”精确化为寄存器“最后写回时”。）
- **`block_6`** `[technical]`：`把“默默忽略”的底层细节走一遍。针对某一条操作，每个线程都会根据条件判断结果，随身携带一枚真/假标记位（谓词）。无论标记是真是假，线程照常把运算...` → `把“默默忽略”的底层机制拆开来看。对于受条件控制的操作，每个线程都会根据条件求值结果持有一个真/假标记位（即谓词，Predicate）。无论标记...`（精准阐明谓词寄存器（Predicate）通过写回掩码（writeback mask）抑制无效结果落地的机制，并优化 <code>if</code>/<code>else</code> 标签可读性。）
- **`block_8`** `[style]`：`到这里，一个显而易见的质疑一定会冒出来——这听着也太浪费算力了吧？如果每个线程都把两条路算一遍，岂不是纯粹的重复劳动？明明每个线程只需要其中一边...` → `到这里，一个显而易见的质疑自然会冒出来——这听起来岂不是太浪费算力了？如果每个线程都把两侧算一遍，那不就是纯粹的无用功吗？明明每个线程只需要其中...`（补全 <code>if</code> 分支和 <code>else</code> 分支的自然读感，准确对应“pure wasted work”（无用功）。）
- **`block_9`** `[style]`：`没错，这正是谓词执行的本质交易：拿更多的总计算量（全员双边计算），去换取绝不拆散线程束。那么这笔交易什么时候划算？当分支两侧都很短小的时候。如果...` → `没错，这正是谓词执行的核心权衡：用更多的总计算量（全员执行两侧分支），去换取绝不拆分 Warp。那么这笔权衡在什么时候划算？当分支两侧都很短小的...`（去除“掏这点小钱”等口语俗语，统一“Warp”与“屏蔽一半线程”的精准硬件表述。）
- **`block_10`** `[style]`：`但把条件反过来，这笔买卖就瞬间亏本了。假设分支两边都非常庞大，动辄几百条指令，或者其中一边干着另一边完全不需要的重活。这时再强迫所有线程两边都算...` → `但把情况反过来，这笔账就不划算了。假设分支两侧体量很大，动辄包含数百条指令，或者其中一侧包含另一侧根本不需要的重度计算。此时若仍强迫所有线程把两...`（去除“买卖瞬间亏本”“废指令”等口语词，统一“Warp”，忠实呈现长分支下真跳转与全量双边谓词执行的指令代价权衡。）
- **`block_11`** `[terminology]`：`因此，硬件或编译器会根据分支体量做出权衡裁决：极小的分支直接编译成谓词执行——不发生真实跳转，两边齐算、按位筛选，稳稳维持一条顺滑指令流；庞大的...` → `因此，硬件或编译器会根据分支体量做出成本权衡：极小的分支直接转化为谓词执行——不发生真实跳转，两侧都算、按谓词筛选结果，保持单一连续的指令流；庞...`（统一术语“Warp”，将易误解为位运算的“按位筛选”修正为“按谓词筛选结果”。）
- *……其余 1 处标点、间距与句式洗练已同步写入 `work/ch-46.zh.json` 与对应章节 HTML。*

### 第 47 章（共 5 处修订）
- **`block_3`** `[technical]`：`先看它究竟在解决什么问题。当大量线程想要以某种复杂方式更新同一个共享变量时，经典的并发危险立刻浮现：一个线程读出当前值，据此算出新值，再写回内存...` → `先看它究竟在解决什么问题。当大量线程需要以某种非平凡的方式更新同一个共享变量时，经典的并发隐患便会出现：一个线程读出当前值，据此算出新值，再写回...`（将局限过窄的“位域打包结构”修正为涵盖 CUDA 打包半精度/复合字原子更新的“紧凑打包的复合数据结构”，去除“焊死”等口语。）
- **`block_5`** `[style]`：`那么，那把以一敌百的通用工具是什么？比较并交换（CAS）是一条不可分割的单一硬件操作，干的正是这件事：你交给它三个参数——目标内存地址、你预期那...` → `那么，这项通用的底层工具究竟是什么？比较并交换（CAS）是一条不可分割的原子硬件操作，接收三个输入：目标内存地址、你预期该地址当前存放的值，以及...`（去除“以一敌百”“原子铁幕”等评书武侠化修辞，保持精准清晰的原子原语定义。）
- **`block_10`** `[style]`：`下面这个反问直指它的真实成本：既然失败了就重来，那线程岂不是可能在循环里疯狂空转，把同一段计算翻来覆去白做无数遍？没错，这就是它实打实的代价。当...` → `下面这个反问直指它的真实成本：既然失败了就要重试，线程岂不是可能在循环里反复自旋，把同一段计算白白重做许多遍？没错，这就是它的实际代价。当大批线...`（彻底清除“死磕”“疯狂空转”“猛砸”“把把一次过关”“如鱼得水”等口语俗词，统一并发工程术语“自旋”“高强度竞争（Contention）”。）
- **`block_11`** `[style]`：`正因如此，在动辄数千线程并行的 GPU 上，能不把所有线程一股脑灌向同一个内存地址，就千万别这么干。海量线程争抢单点掀起的重试风暴，足以把整颗芯...` → `正因如此，在拥有成千上万并行线程的 GPU 上，应当尽可能避免把所有线程都汇聚到同一个内存地址上。海量线程争抢单一热点引发的重试风暴，会严重拖垮...`（去除“一股脑灌向”“千万别这么干”等口语腔调，提升并发架构分析的专业质感。）
- **`block_13`** `[style]`：`全貌已经清晰：硬件只内置了少数固定原子操作，而比较并交换（CAS）是立在它们之下的通用基石——一条不可分割的“校验并条件写入”原语。依托它，你可...` → `全貌已经清晰：硬件只内置了少数固定的原子操作，而比较并交换（CAS）是支撑所有这些操作的通用基石——一条不可分割的“检查并按条件写入”原语。依托...`（替换“千军万马抢独木桥”“随心所欲”等评书成语，保持全章收束的严谨与克制。）

### 第 48 章（共 5 处修订）
- **`block_1`** `[style]`：`有一项技术，能在“用高速共享内存暂存数据”这一常规绝招之上，把矩阵乘法的速度再硬生生拔高好几倍。它背后的点子简单到近乎不可思议：在第一层分块（T...` → `在“把数据暂存到高速共享内存”这一常规优化之上，还有一项技术能让本已很快的矩阵乘法再提速数倍，而它的核心思路简单得出人意料：在第一层分块（Til...`（彻底清除“蚊子腿般的微调”等网络俗语及“常规绝招”“硬生生拔高”“榨干硬件极限”等浮夸口语。）
- **`block_3`** `[style]`：`先从大家熟悉的第一级说起。做矩阵乘法时，每个线程都要反反复复读取相同的行和列；朴素写法会一遍又一遍把同一份数据从遥远缓慢的全局内存拖过来，整颗芯...` → `先从大家熟悉的第一级复用说起。矩阵乘法要求每个线程反复读取相同的行和列；朴素写法会一次次从遥远而缓慢的全局内存重复拉取同一份数据，使运算淹没在冗...`（去除“被全局内存活活饿死”“所有人统统”等夸张与口语表达，统一规范术语“共享内存”。）
- **`block_6`** `[style]`：`于是，撬开第二级优化的钥匙呼之欲出：芯片上还有比共享内存更快的地方吗？每个线程能不能把属于自己的那小撮数据暂存在那里反复复用？当然有。每个线程手...` → `于是，开启第二级复用的问题水落石出：芯片上还有比共享内存更快的存储吗？每个线程能不能把属于自己的那一小块数据暂存在那里反复复用？当然有。每个线程...`（去除“那小撮数据”“翻一次共享内存”“塞进”“榨干复用”等粗糙口语，清晰描述线程级寄存器微块暂存思路。）
- **`block_8`** `[style]`：`把这套倍增效应拆开看。假设每个线程不再只算 1 个结果，而是算一小方阵的输出（比如几行乘以几列）。为了算出这片小方阵，它只需从共享内存往寄存器里...` → `把这套倍增效应拆开来看。假设每个线程不再只算 1 个结果，而是计算一小块方阵的输出（比如几行乘几列）。为此，它只需从共享内存向寄存器加载一小条行...`（消除“一口气轰完”等口语词，清晰点明寄存器分块通过行条带与列条带外积实现共享内存读取复用的算术机制。）
- **`block_11`** `[translationese]`：`最后必须直面那句让工程保持清醒的反问：天底下没有免费的午餐。既然现在每个线程都要在私有寄存器里攥着一整块输出累加器、外加两段输入条带，它消耗的寄...` → `接下来必须直面那个让工程权衡保持清醒的反问：这不可能毫无代价。既然每个线程现在都要在私有寄存器中同时保存一整块输出累加结果以及两段输入条带，它占...`（修复将“threads in flight”直译为“在飞的线程”的欧化口语硬伤（规范为“在途（In-Flight）运行的线程”），并修正“平分寄存器堆”为按需共享，去除“攥着”“断粮”等口语。）

### 第 49 章（共 6 处修订）
- **`block_2`** `[style]`：`如果不懂 GPU 调度任务的一个核心机制，你会撞上一件完全反直觉的怪事：把问题规模稍微调大一点、多塞进一点点计算量，运行时间竟然和之前分毫不差；...` → `如果不了解 GPU 调度任务的一项底层机制，你很容易遇到一种看似违背直觉的现象：把问题规模稍微调大一点、增加少许工作量，运行耗时竟然与之前完全相...`（去除“猛地往上蹿了一大截”“幕后黑手”“神出鬼没”等评书化修辞。）
- **`block_5`** `[style]`：`先看 GPU 实际上如何消化一大堆任务。你把整个任务拆成许多个彼此独立的线程块（Block），而芯片上的物理执行槽位数量是写死的——每个 SM ...` → `先看 GPU 实际上如何执行大批量任务。你把整个任务切分成许多彼此独立的线程块（Block），而芯片上用于运行它们的物理槽位数量是固定的——每个...`（去除“写死的”“一股脑”“一波一波啃完”等口语俗语，保持严谨清晰的波次调度模型描述。）
- **`block_9`** `[style]`：`我们来推演一下这场灾难。假设芯片一次能同时跑满一定数量的线程块，称其为一整波的容量。如果你的任务恰好等于整整 2 波的线程块，那就再完美不过：两...` → `我们来推演一下这种极端情形。假设芯片一次能并行容纳固定数量的线程块，即一整波的容量。如果你的任务恰好等于整整两波的线程块数，那就再理想不过：两波...`（消除“干坐着发呆”“孤零零”等戏谑口语，精确呈现越过波次边界引发的量化台阶代价。）
- **`block_14`** `[style]`：`最难看的情况莫过于最后一波几乎空荡荡，工程上称之为“尾波（Tail）”。假如你的任务量是“一整波多一点”，第 1 波满载飞驰，紧接着芯片却要花一...` → `最糟糕的情形出现在最后一波几乎为空的时候，工程上称之为“尾波（Tail）”。假如你的总任务量是“一整波多一点点”，第一波满载高速完成，紧接着芯片...`（去除“惨不忍睹”“生龙活虎”等评书成语，准确阐述单波 + 尾波导致耗时翻倍且局部剖析指标不报警的现象。）
- **`block_18`** `[technical]`：`这也顺带解释了一个常让人困惑的现象：为什么大任务跑在 GPU 上的效率往往远高于小任务。一个小任务可能一共就寥寥几个线程块，甚至连第一波都填不满...` → `这也解释了一个常令人困惑的现象：为什么大规模问题在 GPU 上的运行效率往往高于小规模问题。一个小规模问题可能一共只有寥寥几个线程块，甚至连一个...`（将“rounding error”准确译为工程数学术语“舍入误差”而非“四舍五入”，去除夸张词“灭顶之灾”。）
- **`block_21`** `[style]`：`<span class="hl-green">哪怕只越过波次边界一点点，也必须为整个几乎空转的新波次买单</span>，这正是性能呈台阶状跳变、...` → `<span class="hl-green">哪怕工作量只越过波次边界一点点，也必须为整个几乎空转的额外波次买单</span>，这正是性能呈平顶...`（去除“吞噬小任务半壁耗时江山”这一油腻评书修辞，恢复利落准确的技术表述。）

### 第 50 章（共 5 处修订）
- **`block_9`** `[style]`：`现在看它如何瞬间讲透 GPU。单独拎出一个任务来看：它在 GPU 上跑得其实比在 CPU 上更慢、延迟更高，因为 GPU 核心比 CPU 核心简...` → `现在看它如何瞬间讲透 GPU 的设计逻辑。单独拎出一个任务来看：它在 GPU 上跑得其实比在 CPU 上更慢、延迟更高，因为单个 GPU 核心比...`（忠实于原文“simpler and slower”（不擅自臆加原文未提及的“主频也低得多”），去除“狠狠拉到了底”“单兵极速”等口语。）
- **`block_11`** `[style]`：`顺着往下问，就能触及 GPU 硬件最深层的设计秘密：既然吞吐量等于并发度除以延迟，而 GPU 访问全局内存的延迟又高得吓人，它究竟靠什么维持超高产出？` → `顺着往下追问，就能触及这颗硬件最深层的设计逻辑：既然吞吐量等于并发度除以延迟，而 GPU 的内存访问延迟又确实很高，它究竟靠什么维持高产出？`（将“genuinely high latency”准确还原为“确实很高”，消除夸张口语“高得吓人”。）
- **`block_12`** `[style]`：`如果并发度原地不动，GPU 确实会彻底垮掉。可整颗 GPU 的立身之本，就是把并发度疯狂拉高去对冲延迟。透过流量方程看，这就是延迟隐藏（Late...` → `如果并发度固定不变，吞吐量确实会崩溃。但 GPU 的核心设计正是把并发度大幅推高，用来匹配并对冲延迟。透过流量方程来看，这正是延迟隐藏（Late...`（去除“疯狂拉高”“顺手”“吞吐量立刻塌方”等口语词，清晰呈现利特尔法则下在途并发量覆盖访存延迟的数学关系。）
- **`block_14`** `[style]`：`它还能用一句话讲清批处理。为什么把许多请求打包成一批就能拉高吞吐量？因为批处理本质上就是刻意拉高并发度——你把更多彼此独立的请求凑在一起同时送入...` → `它同样能用一句话讲清批处理（Batching）。为什么把许多请求打包成一批就能提高吞吐量？因为批处理的本质就是主动提高并发度——收集更多彼此独立...`（清除“把分子硬顶上去”“稳赚不赔”等口语俗词。）
- **`block_16`** `[style]`：`同样重要的是，这条方程也警告了它的失效边界。你不可能无限拉高并发度。一旦撞上物理天花板——显存总线跑满饱和，或者所有计算单元全员满载——硬件里再...` → `同样重要的是，这条方程也指明了它停止生效的边界。你不可能无限制地提高并发度。到达某个临界点后，系统会触及物理天花板：内存总线已经完全饱和，或者所...`（去除“狂塞”“门外干排队”“白白买来烂延迟”等粗糙口语，严谨区分饱和前有效在途并发与饱和后队列等待延迟。）

### 第 51 章（共 5 处修订）
- **`block_2`** `[style]`：`几乎每个人在入门 GPU 时都会学到一招用来掩盖慢速显存延迟的办法：拼命堆线程。当一组线程停下来等数据时，芯片立刻切去跑另一组已经就绪的线程；只...` → `几乎每个人在学习 GPU 时都会掌握一种在慢速内存追赶期间让芯片保持忙碌的方法：堆高线程数量。当一组线程因等待数据而停顿时，芯片立即切换到另一组...`（去除“拼命堆线程”“标准剧本”等口语词，忠实还原“at full speed”（不添加原文没有的 100% 数字）。）
- **`block_9`** `[style]`：`这股力量就是第二根杠杆——指令级并行（ILP），它发生在单组线程的内部，而不是跨越多组线程。前面我们一直默认每组线程一次只发一条访存请求，发完就...` → `这股力量就是第二根杠杆——指令级并行（ILP），它发生在单组线程内部，而非跨越多组线程。前面我们一直假设每组线程一次只发出一条访存请求，随后便停...`（消除“原地傻等”“傻傻付四遍”等口语赘词，精准描述单线程内连续发射独立访存指令重叠内存延迟的机制。）
- **`block_12`** `[style]`：`答案是不需要——惊喜就在这里。真正决定能不能藏住等待的，是全芯片在途独立操作的总量，而这个总量等于“常驻线程组数量 × 每组同时在途的操作数”。...` → `答案是不需要——这正是令人意外的关键所在。真正决定能否隐藏等待延迟的，是在途独立操作的总量，而该总量等于“常驻线程组数量 × 每组同时维持在途的...`（去除“冲到”“兜住”“拉得更狠”等口语词，清晰阐述总在途并发度等于线程级并行与指令级并行之积的规律。）
- **`block_13`** `[style]`：`这意味着，被大家奉为圭臬的“常驻线程组池有多满”（占用率），其实根本不是终极目标——它只是买到并发覆盖面的其中一种手段，绝非唯一手段。于是诞生了...` → `这意味着，常被当作核心调优目标的“常驻线程组池有多满”（即占用率），本身并不是最终目的——它只是换取延迟覆盖面的一种途径，而非唯一途径。由此便引...`（彻底清除“直接飙上峰值吞吐”（“飙上”）及“没吃饱”“兜着”等口语俗词。）
- **`block_17`** `[style]`：`这恰恰串联起了人们常撞得头破血流却不知所以的深层张力：拉动第二根杠杆需要每个线程多占用片上暂存资源（尤其是寄存器），因为同时让多条操作在途，就必...` → `这也解释了工程师在调优时经常遭遇却未必明晰的一组矛盾：拉动第二根杠杆需要每个线程占用更多片上暂存资源（主要是寄存器），因为同时维持多项操作在途，...`（去除“撞得头破血流”“最典型的昏招”“拼命克扣”等情绪化口语词，准确阐明 ILP 与 TLP 在有限寄存器堆预算下的权衡。）

### 第 52 章（共 9 处修订）
- **`block_2`** `[style]`：`GPU 编程界天天都在重演同一出戏：一个 Kernel 跑得很慢，你扫了一眼代码，一眼相中某段看着挺低效的逻辑，花了一整周把它重写得漂漂亮亮，跑...` → `在 GPU 编程中，有一幕场景反复上演：某个 Kernel 运行缓慢，你审视代码，发现一处看起来效率不高的写法，于是花了一整周将它重写得十分漂亮...`（去除“一眼相中”“奇技淫巧”“卡住脖子”等评书口语，建立沉稳扎实的实证剖析语调。）
- **`block_5`** `[style]`：`先说清为什么靠直觉猜在 GPU 上十猜九错。一颗 GPU 里能卡住性能的部件多如牛毛：计算单元、内存带宽、寄存器预算、片上共享内存（Scratc...` → `先弄清楚为什么凭直觉猜测在 GPU 上极易失灵。GPU 中可能成为性能瓶颈的环节非常多：计算单元、内存带宽、寄存器预算、高速片上暂存器（Scra...`（移除原文不存在的“100%”额外数字及“十猜九错”“多如牛毛”“100% 离谱”等口语，补全原文“调度器的指令发射速率”。）
- **`block_7`** `[style]`：`第一条铁律是动手前先测量；第二条更微妙的铁律，是先在正确的层级上测量。几乎所有人都栽在同一个误区里：还没搞清某个 Kernel 到底占多少戏份，...` → `第一条原则是在修改任何代码前先测量；第二条更微妙的原则，是先在正确的层级上测量。几乎所有人都会犯同一个错误：还没确认某个 Kernel 在总耗时...`（去除“占多少戏份”“猛抠”“才配得上”等口语腔调，清晰传达先看系统级时间线再看核函数内部的自顶向下剖析纪律。）
- **`block_8`** `[style]`：`为什么这个顺序如此致命？因为一个 Kernel 完全可能内部完美无瑕，却对整体性能毫无贡献。想象你把一个 Kernel 打磨到触及硬件理论极限，...` → `为什么这一顺序如此关键？因为一个 Kernel 完全可能内部完美无瑕，却对全局耗时无关紧要。设想你把某个 Kernel 优化到了硬件允许的理论极...`（去除网络口语“神级 Kernel”“慢吞吞”“坐着发呆”“看一百年”，保持干净有力的工程类比。）
- **`block_13`** `[technical]`：`同样关键的，是动手修改时的工程纪律。一旦锁定真正瓶颈并提出假设，每次只改一件事——只改一件。因为 GPU 的各项资源紧密耦合、共用同一份有限预算...` → `同样关键的，是实施修改时的工程纪律。一旦锁定真正的瓶颈并形成原因假设，每次只修改一处——严格只改一处。因为 GPU 的各项性能因素彼此交织，所有...`（将“共享内存缓存”修正为准确的“片上暂存器分块”（避免将软件显式管理的 Scratchpad 误称为硬件自动缓存），并去除“哪一刀”“扯后腿”等口语。）
- **`block_15`** `[style]`：`紧接着是大家最爱跳过的那一步：改完立刻复测，而且要死盯你原本瞄准改善的那项具体指标。光看整个程序稍微变快了一点远远不够，你必须确认自己靶向攻击的...` → `接下来是最容易被跳过的一步：修改后再次测量，并专门核查你原本试图改善的那项具体指标。仅仅看到整个程序略微变快是不够的，你必须确认自己靶向优化的那...`（去除“死盯”“靶向攻击”“碰巧动了动”等口语词，保持克制严谨的复测规范说明。）
- **`block_17`** `[style]`：`最深刻、也最反直觉的真相藏在这里。<strong class="hl-red">当你真正修掉当前瓶颈时，一道全新的瓶颈就会立刻浮出水面</str...` → `最深刻也最反直觉的规律就在这里。<strong class="hl-red">当你真正消除当前瓶颈时，一道新的瓶颈就会立即显现</strong>...`（去除“乌托邦”“白改了”“一头撞上”等口语词，清晰呈现瓶颈迁移向更高屋顶线天花板的本质。）
- **`block_18`** `[style]`：`而它的另一面——也是最隐蔽的陷阱——在于一次看似合理的改动可能会在暗处把事情搞砸。既然所有硬件资源共享同一池预算，给这边减压，往往会把压力转嫁到...` → `而它的反面陷阱在于，某项改动可能以不易察觉的方式让性能变得更差。由于各项硬件资源共享同一份有限预算，缓解一处的压力往往会把压力转移到另一处。你可...`（去除“把事情搞砸”“赔得精光”“破案线索”等口语词，准确传达局部指标与端到端 Wall-Clock Time 的关系。）
- *……其余 1 处标点、间距与句式洗练已同步写入 `work/ch-52.zh.json` 与对应章节 HTML。*

### 第 53 章（核验无误，0 处需改）
- 标题、前后导航与占位正文 100% 同步无误。

### 第 54 章（核验无误，0 处需改）
- 标题、前后导航与占位正文 100% 同步无误。

### 第 55 章（核验无误，0 处需改）
- 标题、前后导航与占位正文 100% 同步无误。

### 第 56 章（核验无误，0 处需改）
- 标题、前后导航与占位正文 100% 同步无误。
