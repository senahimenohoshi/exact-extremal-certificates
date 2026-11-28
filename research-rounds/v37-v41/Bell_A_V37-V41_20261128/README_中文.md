# Bell A 研究续推：V37–V41 新增成果总览

日期：2026-11-28。**本包只归档 V37–V41 新材料，不重复打包 V1–V36。**

## 本轮确证的结果

| 版本 | 新增结论 | 状态 | 核验 |
|---|---|---|---|
| V37 | 对全部 `X=bI+v·Γ` 的 ququart Clifford 球面，建立严格二次切平面，上界含 `(13/140)b²+Δ(||v||)` 正余量 | 解析定理；涵盖非平坦谱 | 一维积分及因式分解，SymPy 精确复核 |
| V38 | 所有 4×4 Hermitian 对合矩阵及所有幅度 h 的交叉势闭式公式，三种签名分类；饱和点仅原 Clifford 单位球面 | 解析定理 | Spin(5) 规范形和纯 spinor Pauli 恒等式、SymPy 积分 |
| V39 | 五个 2×2 Pauli 型实对称对合矩阵使 Schatten-1 距离 CND 失败，`cᵀDc=4/5`；保距提升为五个 4×4 rank-2 投影 | **严格精确有理反例**；点数达到普遍最少五点 | Python 标准库 `Fraction/isqrt` 全逐项精确验证 |
| V40 | 三个等谱对合矩阵已使 V31 的 `κ` 概率分布能量严格非凹：`E(t)=1+t²/5` | **严格精确有理反例**；在 flat unit involutions 中三点最少 | 与 V39 同一精确核验证 |
| V41 | 对任意 `k≥3` Clifford 表示，标量身份方向具有至少 `(e_k−1)b²/4` 的一阶惩罚 | 解析推广，引用 BLRS (1994) 已有欧氏定理 | 解析变分与超调和势；k=3..17 的数值一致性测试 |

## 对前期 V36 的主要提升

V36 曾提供八个 4×4 有理无迹对合矩阵的 CND 失败，依赖嵌套平方根区间。V39 将其简化为：

`Z=diag(1,−1)`，`X=[[0,1],[1,0]]`，`W=(7Z+24X)/25`，

`H=(Z,−I,I,−W,−Z)`，`c=(−2,2,2,−1,−1)`，

`cᵀ[||H_i−H_j||₁/2]c = 4/5 >0`。

所有条目均为有理数。提升 `B_i=H_i⊕(−H_i)` 后仍得同一数值，且 `P_i=(I+B_i)/2` 是秩2投影。点数达到任何度量空间发生 CND 失败的通用下限五个点。此证明无需浮点、无需随机搜索、无需优化器。

## 对物理 d=4 主目标的作用

前期 V31 的关键数值是 `Λ_crit=sqrt(4sqrt2/3)≈1.3731781`，而五维 Clifford 标准球面为 `48/35≈1.3714286`。V37、V38 与 V41 扩大了**可严格排除一阶改善**的算符方向；V39–V40 则证明 CND/全局能量凹性并不存在，不能用单纯局部最优推导全局禁阻。

物理 d=4 完整优化仍是**开放问题**：尚未证明所有 `Herm(4)` 算符分布及任意 Schmidt 谱下 `Λ_4` 与上述临界值的大小关系；也没有找到超越临界值的严格 ququart 分布证书。

## 本包文件与运行

- `V37_SCALAR_CLIFFORD_STABILITY.md`：原始六维 scalar+spin-factor 定理及证明。
- `V38_ALL_INVOLUTIONS_POTENTIAL.md`：签名分类、径向积分与纯态 spinor 完整论证。
- `V39_FIVE_POINT_MINIMAL_SCHATTEN_COUNTEREXAMPLE.md`：最简五点反例及秩二投影提升。
- `V40_QUANTUM_ENERGY_NONCONCAVITY.md`：V31 符号对称核的三点非凹性。
- `V41_UNIVERSAL_SPIN_FACTOR_SCALAR_BARRIER.md`：全部 `k≥3` 的一般定理。
- `verify_rational_five_points.py`：纯标准库有理数证书。
- `verify_symbolic_potentials.py`：SymPy 精确积分与多项式校验。
- `verify_universal_constants.py`：k=3..17 数值一致性检查（不替代 BLRS 解析证明）。
- `VERIFY.log`：三份脚本实际执行输出。
- `HIGH_IMPACT_AND_NEXT.md`：论文价值、尚缺的关键步骤及防止夸大声明。
- `SHA256SUMS.txt`：新增文件哈希。

所有脚本在当前会话实际执行并通过。尚未进行 Lean 内核端到端验算；V41 的引用理论也不是本轮原创。
