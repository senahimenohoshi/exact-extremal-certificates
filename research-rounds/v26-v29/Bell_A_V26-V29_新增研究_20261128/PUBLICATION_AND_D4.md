# 投稿选择与物理局域维数 d=4 研究定位（2026-11-28）

## 一、目前最完整、最适合形成论文的主结果

**新标题建议：** *Exact One-Way Classical Communication Complexity of ADE Root Correlations*.

主定理是 ADE 全家族完整 Gram 关联的最小消息种类数精确分类，最大只需一个 trit、仅有临界秩处从 1 bit 升至 trit；辅以 E8 的严格 L₂=1753 与 E7/E8 无额外噪声混合的群平均协议。这是一个单一、连贯的数理物理命题，比把每个根系当作独立数值报告有说服力。

**目前优先目标：** *Physical Review A* / *npj Quantum Information*，先做同行专家的数学审阅与完整先例核对；若能够再加一个普适抽象刻画、非 Weyl 推广、有限共享随机数上界或实验可执行的小规模分离，才更值得按照 *Physical Review Letters* 的跨领域影响门槛组织投稿。PRL 的官方选稿强调可跨分支引起兴趣的重大科学推进，不能用“刚好算出一个新整数”代替。

**论文结构：** 1) 引言与已有 E7 one-bit barrier；2) 根 zonotope–Weyl 群投影的精确判别；3) A_n 的 15/16 一比特相变；4) D_n 任意秩的随机三腔室概率证明与 9/10 相变；5) E6/E7/E8 三段式分类及 E8=1753；6) 有限设置/无限测量的区别；7) 完整开源证书和补充材料。

**应优先安排的审计：** (i) 外部专家独立复核 V25 通用 Weyl 判别引理，特别是 signed orbital；(ii) 查重发表/预印本；(iii) 从 abstract 到 supplementary 统一 q 为“消息种类数”、将一比特与三元消息严格分开；(iv) 明确 full correlation vs full arbitrary joint measurement behavior 及 unbiased marginals；(v) Lean 内核能复核的独立有限定理先从 A15、E8 正整数格点与差分多项式开始。

## 二、物理 d=4 的完整优化：仍是独立开放方向

早期 V7/V8/V15 的成功定理是 **rank≤5 实向量策略**的排除或 Schmidt≤3 的一些有限维证书，不等于排除任意物理局域 Hilbert 维数 4 的策略。四维局域系统可能使用一般 4×4 Hermitian 测量和任意 Schmidt 谱，不限于五个反交换 Clifford 生成元张成的欧氏空间。

真正要证明的（以 D_n Bell 泛函为例）是

`max_{Schmidt rank≤4, all binary local observables} <M_Dn,E> ≤ L_2(D_n)`

针对至少某个具有八维见证分离的 n（最好无限 n 家族）。这需要对所有 Schmidt 系数和 Hermitian contractions/observables 得到**严谨的统一上界**，或者找到一个严格高于 L₂ 的 d=4 反例以否证该目标。随机非凸优化没有找到 d=4 违反，仅属启发式现象，不是阴性证明。

已经有可供分析的精确归约（V8 的全 Schmidt 加权 Schatten-1 变分式），但这是一种重参数化，非所需全局最优解。比较有希望的技术路线：

1. **从一般 Schmidt 谱入手**，固定 `D=diag(λ)`，把主导函数写成 `Σ(||H_i+H_j||_1+||H_i−H_j||_1)` 与加权 quadratic form 的比值，尝试可求证的全局能量不等式。必须覆盖全谱、rank-deficient 极限。
2. **试图构建正式上界层级**，例如非交换多项式 SOS / 状态受限 NPA、Schatten norm 的可验证 SDP 外界，并给出能跨所有 n 的解析或多项式余项证书。数值解需转化为可复核的有理外界。
3. **反例分支同步开放**：允许所有一般 4×4 Hermitian 测量和非最大纠缠态，搜索 `Q_d4>L_2(D_n)` 的严格构造。若找到，只要显式谱/有理矩阵和界上误差足够小，也构成真成果。

**投稿价值分歧：**

- 如果只闭合某一个 n 的 d=4 非违反界，且测量设置太多，通常更偏 *PRA* 级别的强数学技术结果。
- 如果证明全 D_n/无限家族 ququart 的严格禁阻，同时 d=8 有明确违反，形成可计算的装置无关 Schmidt-number ≥5 检验，*npj Quantum Information* / *Physical Review Research* 会比较合适；若定理提供一条解决广泛开放问题的新通用机制，同时设置数目和鲁棒性具物理可行性，才考虑 *PRL*。
- 如果找到 d=4 违反 D_n，一定要区别于早已存在的“有些四维量子关联不能用一比特模拟”文献；创新是 **这条根系家族的具体新现象** 而非四维资源的首次存在性证明。

**与2026文献的区别：** 2026 年 de Gois 等的预印本说明，要对物理 ququart 的 *所有可选测量* 进行统一精确经典模拟，没有任何固定有限通信上界。这与本轮“某个有限的 ADE 根系测量集合可以用三元消息”不冲突，也不能直接解决“D_n Bell 泛函的 d=4 最大值”问题。具体参考：arXiv:2609.04182；2024 年 E7 根系原始 one-bit 工作参见 npj Quantum Information 10,79。

## 三、优先建议

**先把已经闭合的 ADE 消息复杂性定理作为一篇完整预印本独立推进，d=4 保持为高影响力分支**；不要等 d=4 难题才发布 ADE，也不要把“实向量秩 5 排除”包装成“ququart 排除”。对高水平投稿，最重要的是全模型正确性、先例审计、清楚的物理问题与可重用的严格算法。
