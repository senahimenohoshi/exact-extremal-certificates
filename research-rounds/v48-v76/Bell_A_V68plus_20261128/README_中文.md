# Bell A V68–V71 — 本轮增量研究（不重复旧版本）

本轮首先按 V61–V67 原文重新检查了有限维能量目标与验证器；然后建立两条新的概率构造上界、一条精确小维数分类以及一条设计理论条件定理。核心资源完全沿用原项目定义，未把向量秩自动等同于物理局域 Hilbert 维数。

| 版本 | 核心结果 | 证据级别 |
|---|---|---|
| V68 | 全部大 k：limsup N_min(k)/k² ≤7−4√2≈1.34314575 | 解析期望公式＋渐近证明 |
| V69 | k=4^r−1 子序列：liminf N_min(k)/k² ≤1.0422410998… | 已知实 MUB 构造＋精确期望＋渐近证明 |
| V70 | N_min(1)=2、N_min(2)=4、N_min(3)=7；后者使用七个非常小的整数四维向量 | 完整上下界＋纯有理标准库证书 |
| V71 | 非相干实射影2-design若存在，则阈值常数恰为 V67 下界 c0 | 条件定理，未声称全 c 存在性 |

数值检查使用修正后的有限能量优化梯度。V67 旧的 `search_minimal_witness.py` / `search_rank6_witness.py` 将对称 Jacobian 的贡献额外乘以 2；这影响优化器线搜索，但不影响原来的整数见证验证。修正后重跑：N=12,d=5 最好约1.358024215、N=19,d=6最好约1.371311036，均未越过原目标。**搜索失败不等于严格排除，12和19仍开放**。

文件：
- `V68_ORTHOGONAL_BLOCKS.md` 严格全维概率构造
- `V69_REAL_MUB_BUNDLES.md` 子序列最强上界
- `V70_EXACT_SEVEN_POINT_RANK4.md` 完整七点证明
- `V71_PROJECTIVE_DESIGN_THRESHOLD.md` 高阶设计条件定理
- `verify_v70_7_exact.py` 纯标准库无浮点证明证书；另有 verify_v70_low_dims.py
- `verify_v68_v69_analytic.py` 期望与有限维交叉检查
- `optimize_critical.py`, `critical_optimization.json`, `critical_search.log` 修正梯度后的数值搜索（非证明）
- `HIGH_IMPACT_NEXT.md` 研究价值与下一步

外部基础文献：Buja–Logan–Reeds–Shepp (1994), 实互无偏基的 Kerdock 构造及有限框架理论。尚未完成针对本轮结论的全面首创性检查，也未执行 Lean 内核形式化。
