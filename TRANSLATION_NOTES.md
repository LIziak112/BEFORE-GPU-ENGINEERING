# BEFORE-GPU-ENGINEERING 中文版翻译说明与使用指南

本项目是开源 GPU 体系结构教程 [BEFORE-GPU-ENGINEERING](https://github.com/BEFORE-GPU-ENGINEERING/BEFORE-GPU-ENGINEERING)（原作者 Ranjan Yadav，MIT 协议）的完整简体中文静态站点版本，涵盖全部 **4 个阶段、15 个专题、56 个章节**以及 **114 张内联手绘 SVG 架构图**（2,393 个图内文本节点）。

## 本地离线阅读与部署
- **本地阅读**：解压后直接用现代浏览器双击打开根目录下的 `toc.html` 即可开始按顺序阅读（无需任何构建工具或后端服务）。
- **GitHub Pages 部署**：将纯净站点包内的全部文件推送至任意 GitHub 仓库的 `main` 分支，在仓库 **Settings → Pages** 中选择从根目录部署，访问 `/toc.html` 即可作为中文数字手账主入口（根目录 `index.html` 为原作者个人主页封包文件，保持原字节完整未动）。
- **字体与排版**：`style.css` 已接入霞鹜文楷（LXGW WenKai）Webfont，并严格锁定 `32px` 垂直方格纸网格韵律；离线环境下会自动回退至系统楷体/黑体且不破坏行高对齐。

## 核心术语对照表

| 英文原词 | 中文标准译名 | 备注 |
| :--- | :--- | :--- |
| Streaming Multiprocessor (SM) | SM（流式多处理器） | 每章首次可括注，后续统一用 SM |
| Warp | Warp（线程束） | 首次可括注，正文与窄图表统一保留 Warp |
| Thread Block / Block | 线程块（Block） | 软件逻辑分组，完整落在单个 SM 上 |
| Grid | 线程网格（Grid） | 单次 Kernel 启动的全部线程块集合 |
| Kernel | Kernel（核函数） | 非普通函数，而是异步网格启动契约 |
| Compute-Bound / Memory-Bound | 算力受限 / 访存受限 | Roofline 模型两侧瓶颈 |
| Memory Hierarchy | 内存层次结构 | 寄存器 → 共享内存/L1 → L2 → HBM/全局内存 |
| Latency Hiding | 延迟隐藏 | 靠多 Warp 快速切换掩盖访存延迟 |
| Occupancy | 占用率 | 活跃 Warp 与硬件上限之比 |
| Memory Coalescing | 内存合并访问 / 合并访存 | 32 线程连续访存合并为单次事务 |
| Strided Access | 跨步访存 | 非连续访存，浪费缓存行带宽 |
| Arithmetic Intensity | 算术强度 | 每搬运 1 字节对应的浮点运算次数（FLOPs/Byte） |
| Register File / Register Spilling | 寄存器堆 / 寄存器溢出 | 超出寄存器配额溢出至片外本地内存 |
| Local Memory / Shared Memory / Global Memory | 本地内存 / 共享内存 / 全局内存 | 严格区分逻辑私有与物理位置 |
| Row-Buffer Thrashing | 行缓冲颠簸 | DRAM 行缓冲频繁失效导致带宽暴跌 |
| Branch / Warp Divergence | 分支发散 / Warp 发散 | 同 Warp 内走不同分支被迫串行化 |
| Predication | 谓词执行（Predication） | 用掩码屏蔽而非跳转指令处理短分支 |
| Compare-and-Swap (CAS) | 比较并交换（CAS） | 通用硬件原子原语 |
| Tiling / Register Tiling | 分块（Tiling）/ 寄存器分块 | 提升片上数据复用的核心优化手法 |
| Wave Quantization | 波次量化效应（Wave Quantization） | 尾波不满导致的 SM 空转损耗 |
| Reduction Tree | 归约树（Reduction Tree） | 并行汇总规约算法 |
| Instruction-Level Parallelism (ILP) | 指令级并行（ILP） | 单线程内隐藏延迟的第二根杠杆 |
