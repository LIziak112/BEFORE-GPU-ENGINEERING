<div align="center">
  <h1>Before GPU Engineering（中文版）</h1>
  <p><em>从硬件最底层的晶体管出发，沿第一性原理一路攀登至现代 GPU 架构之巅。</em></p>
  <br>
  <strong><span style="color: #ff0000; font-size: 1.2em; text-decoration: underline;">
    <a href="toc.html" style="color: #ff0000;">点此打开中文数字手账主目录（toc.html）</a>
  </span></strong>
</div>

<br>

> **<span style="color: #ff0000;">刚入门 GPU 工程？从这里开始。</span>**
> 如果你正准备切入 CUDA、核函数（Kernel）编程或大模型（LLM）推理，可以把这套笔记当作你的终极先修课。在研读晦涩教材或高密度论文之前，先通读这个系列，用第一性原理打牢底层硬件根基，让你真正看懂前沿文献、写出极致性能的代码。

---

### 📖 编写理念
本仓库记录了作者公开学习 GPU 工程的全过程——一页笔记接一页笔记，从零开始搭建体系。**不玩概念跳跃，不堆砌抽象黑话。** 只有逻辑门、内存总线与第一性原理。

### 🎯 适合谁看？
适合具备基础编程能力、想弄明白 GPU 为何在 AI 与重度计算上如此之快的**开发者、学生和自学者**，而不必一上来就陷入繁琐的 CUDA 语法或图形 API 细节。如果你懂基础编程，却总觉得 GPU 像一团黑魔法，这套手账就是为你准备的。

### 🚀 你将收获什么？
<span style="color: #eab308; font-weight: bold;">读完整个系列后，GPU 对你将不再是黑盒。你将能够：</span>
- **从第一性原理推演架构**：真正理解 Warp、SM、内存层次结构与 Tensor Core 背后的物理权衡。
- **凭直觉诊断性能瓶颈**：一眼看穿算力受限与访存受限，理解延迟隐藏的运作机理。
- **更高效地掌握 CUDA / Triton**：先明白线程块（Block）和内存合并访问“为什么存在”，再写代码事半功倍。
- **带着对硬件的机械共鸣优化 AI 负载**：让算法设计顺应芯片物理规律，而不是与硬件对抗。

### 💡 使用建议
请把它当成一本结构严谨的书来读。**<span style="color: #ff0000; font-weight: bold;">从第 1 章开始按顺序阅读。</span>** 各章概念层层递进：不理解内存墙，就很难理解共享内存；不理解共享内存，就看不透矩阵分块（Tiling）。

---

## 📚 全书目录（Syllabus）

> 🚧 **持续更新中：** 原系列仍在不断连载更新。全书共规划 **5 个阶段（Phase）**，目前已上线 **第一至第四阶段共 56 章**，第五阶段正在编写中。

### 第一阶段（Phase 1）

#### 第一部分：芯片架构

- [第 1 章：为什么 CPU 不能拥有 10,000 个核心](architecture/chapter-1.html)
- [第 2 章：为什么 GPU 做矩阵乘法更快](architecture/chapter-2.html)
- [第 3 章：“可并行化”究竟意味着什么](architecture/chapter-3.html)

#### 第二部分：喂饱算力巨兽

- [第 4 章：为什么 GPU 如此看重内存带宽](feeding-the-beast/chapter-4.html)
- [第 5 章：算力受限 vs. 访存受限](feeding-the-beast/chapter-5.html)
- [第 6 章：GPU 的内存层次结构](feeding-the-beast/chapter-6.html)

#### 第三部分：深入硅片内部

- [第 7 章：Warp 究竟解决了什么问题？](inside-the-silicon/chapter-7.html)
- [第 8 章：为什么分支语句对 GPU 不友好](inside-the-silicon/chapter-8.html)
- [第 9 章：什么是 SIMT？（以及它与 SIMD 的区别）](inside-the-silicon/chapter-9.html)
- [第 10 章：为什么占用率如此重要](inside-the-silicon/chapter-10.html)

#### 第四部分：融会贯通

- [第 11 章：为什么 AI 跑在 GPU 上，而数据库却不行](putting-it-together/chapter-11.html)
- [第 12 章：什么是延迟隐藏](putting-it-together/chapter-12.html)
- [第 13 章：如果 GPU 装上 CPU 风格的大缓存会怎样](putting-it-together/chapter-13.html)
- [第 14 章：内存墙与 HBM](putting-it-together/chapter-14.html)
- [第 15 章：设计一颗大模型（LLM）训练处理器](putting-it-together/chapter-15.html)

### 第二阶段（Phase 2）

#### 代码转译的鸿沟

- [第 16 章：为什么 C++ 代码无法自动编译到 GPU 上运行](the-translation-barrier/chapter-16.html)
- [第 17 章：Kernel 不是普通函数](the-translation-barrier/chapter-17.html)
- [第 18 章：为什么需要线程索引](the-translation-barrier/chapter-18.html)

#### 硬件层次结构

- [第 19 章：为什么线程要分组为线程块（Block）](the-hardware-hierarchy/chapter-19.html)
- [第 20 章：为什么共享内存如此之快](the-hardware-hierarchy/chapter-20.html)
- [第 21 章：为什么主机内存（RAM）对 GPU 不可见](the-hardware-hierarchy/chapter-21.html)
- [第 22 章：Kernel 启动开销](the-hardware-hierarchy/chapter-22.html)

#### 同步与并发冒险

- [第 23 章：__syncthreads() 究竟在保护什么](synchronization-hazards/chapter-23.html)
- [第 24 章：为什么会发生竞态条件](synchronization-hazards/chapter-24.html)
- [第 25 章：什么才算“正确”的 CUDA 代码](synchronization-hazards/chapter-25.html)

#### 规模与性能

- [第 26 章：为什么 GPU 上下文切换几乎零开销，而 CPU 却很慢](scale-and-performance/chapter-26.html)
- [第 27 章：一步步解剖一次 Kernel 启动全流程](scale-and-performance/chapter-27.html)
- [第 28 章：为什么 NVIDIA 要把 CUDA 设计成异步的](scale-and-performance/chapter-28.html)
- [第 29 章：合并访存 vs. 跨步访存](scale-and-performance/chapter-29.html)
- [第 30 章：为什么 GPU 程序反而会变慢](scale-and-performance/chapter-30.html)
- [第 31 章：为什么矩阵加法能线性扩展，链表却寸步难行](scale-and-performance/chapter-31.html)
- [第 32 章：什么时候不该用 GPU——以及归约树（Reduction Tree）](scale-and-performance/chapter-32.html)

### 第三阶段（Phase 3）

#### 内存墙

- [第 33 章：你的 ALU 正在空转：内存才是真正的瓶颈](the-memory-wall/chapter-33.html)
- [第 34 章：什么是算术强度？GPU 性能优化的硬通货](the-memory-wall/chapter-34.html)
- [第 35 章：两道硬天花板：一道让你优化算力，另一道让你优化访存](the-memory-wall/chapter-35.html)

#### 寄存器的物理约束

- [第 36 章：为什么不用寄存器造出一整颗 GPU？](the-register-physics/chapter-36.html)
- [第 37 章：数据该放在哪里？寄存器与占用率的权衡](the-register-physics/chapter-37.html)
- [第 38 章：占用率究竟是什么？它是比值而非绝对数量，100% 并非目标](the-register-physics/chapter-38.html)
- [第 39 章：为什么更高的占用率反而会让性能变差](the-register-physics/chapter-39.html)

#### 寄存器溢出

- [第 40 章：什么是寄存器溢出？从 1 ms 跌到 50 ms 的性能悬崖](register-spilling/chapter-40.html)
- [第 41 章：拆分庞然大物](register-spilling/chapter-41.html)
- [第 42 章：寄存器溢出何时可以接受，何时又是性能杀手](register-spilling/chapter-42.html)

#### 全局内存与合并访存

- [第 43 章：为什么全局内存延迟高达 350 到 1,000 个周期：距离的物理学](global-memory-and-coalescing/chapter-43.html)
- [第 44 章：什么是内存合并访问？32 个线程：1 次事务 vs. 32 次事务](global-memory-and-coalescing/chapter-44.html)
- [第 45 章：DRAM 行缓冲颠簸：为什么离散访存在结构上就注定崩溃](global-memory-and-coalescing/chapter-45.html)

#### 共享内存与分块（Tiling）

- [第 46 章：什么是谓词执行（Predication）？为什么 GPU 拒绝跳转分支](shared-memory-and-tiling/chapter-46.html)
- [第 47 章：比较并交换（CAS）：通用的原子操作原语](shared-memory-and-tiling/chapter-47.html)
- [第 48 章：寄存器分块（Register Tiling）：块中之块](shared-memory-and-tiling/chapter-48.html)

#### GEMM 与综合融会

- [第 49 章：波次量化效应（Wave Quantization）：最后一波的隐性代价](gemm-and-the-synthesis/chapter-49.html)
- [第 50 章：流量方程：吞吐量、延迟与并发](gemm-and-the-synthesis/chapter-50.html)
- [第 51 章：第二根杠杆：在单个线程内部隐藏延迟](gemm-and-the-synthesis/chapter-51.html)
- [第 52 章：去测量，别瞎猜：自顶向下的性能剖析纪律](gemm-and-the-synthesis/chapter-52.html)

### 第四阶段（Phase 4）

#### 测量铁律

- [第 53 章：消失的 91 TFLOPS](the-measurement-mandate/chapter-53.html)
- [第 54 章：去观测，别假设](the-measurement-mandate/chapter-54.html)
- [第 55 章：Nsight Systems vs. Nsight Compute](the-measurement-mandate/chapter-55.html)
- [第 56 章：Kernel 耗时究竟在测量什么](the-measurement-mandate/chapter-56.html)

### 第五阶段（Phase 5）

> 🚧 即将推出，敬请期待。

---

### 💬 加入讨论
学习 GPU 架构并不容易，不必单打独斗。欢迎加入原项目的 **[GitHub Discussions](https://github.com/BEFORE-GPU-ENGINEERING/BEFORE-GPU-ENGINEERING/discussions)**，提问交流、分享顿悟时刻，或展示你自己写的 Kernel。

## 🤝 如何参与贡献

这是一个持续演进的公开学习资源，**<span style="color: #ff0000; font-weight: bold;">非常欢迎社区贡献！</span>**

你可以通过以下方式帮助改进项目：
- **补充或优化图示**：部分章节还缺少示意图，或现有图示可以更清晰，欢迎提交高质量图解。
- **改进笔记与校对**：如果发现笔误、技术表述偏差，或有更直白的解释方式，欢迎提 PR 修正。
- **优化阅读界面**：数字手账的前端样式、响应式体验与可读性均欢迎持续打磨。

### 提交流程：
1. Fork 本仓库。
2. 创建新分支（`git checkout -b feature/improve-diagram`）。
3. 提交修改（`git commit -m "Add coalescing diagram to Chapter 44"`）。
4. 推送分支（`git push origin feature/improve-diagram`）。
5. 发起 Pull Request！

---

## 📜 开源协议

本项目基于 [MIT License](LICENSE) 开源。英文原版由 [BEFORE-GPU-ENGINEERING](https://github.com/BEFORE-GPU-ENGINEERING/BEFORE-GPU-ENGINEERING)（Ranjan Yadav）创作。
