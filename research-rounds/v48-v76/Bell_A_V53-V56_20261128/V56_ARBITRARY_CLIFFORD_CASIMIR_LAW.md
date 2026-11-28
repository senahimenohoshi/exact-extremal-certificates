# V56 — 顺手跨维数推广：Clifford 二向量 Casimir 迹能量定理

**状态：解析定理；对 k=5、7、9 的独立 Clifford 表示已数值交叉核验。**

## 定理

取 `k≥5` 个两两反对易的 Hermitian Clifford 生成元 `Γ_i`，维度 `d`，归一化迹 `tr_d=tr/d`。对它们的标量、grade-1 和 grade-2 扇区取

\[
X=bI+\Gamma(v)+B,\qquad
B=\sum_{1≤i<j≤k}\omega_{ij}(i\Gamma_i\Gamma_j),\quad
q=\operatorname{tr}_d(X^2)=b^2+\|v\|^2+\sum\omega_{ij}^2.
\]

记 `u` 在 `S^{k−1}` 上均匀，`A(u)=Γ(u)−X`，`s(u)²=tr_d A(u)²`，`M=X²−qI`，`N_i={Γ_i,X}−2v_iI`，以及 `t=||v||`、`w²=Σω²`。则

\[
\boxed{\quad
\mathbb E_u\operatorname{tr}_d[(A(u)^2-s(u)^2I)^2]
=\operatorname{tr}_d(M^2)+4b^2+\frac{4(k-2)}{k}w^2.
\quad}
\]

这同时给出一般 k 的非交换谱方差强制惩罚项。与 k=5 的 V44 恒等式一致。

## 证明

因为 `A(u)²−s(u)²I=M−Σu_iN_i`，且 `Eu_i=0`、`Eu_i u_j=δ_ij/k`，左侧等于

\[
\operatorname{tr}_d(M^2)+\frac1k\sum_i\operatorname{tr}_d(N_i^2).
\]

对 grade-2 基元 `iΓ_jΓ_l`，它与 `Γ_j,Γ_l` 反对易，且与另外 `k−2` 个 `Γ_i` 对易，因此相应 `N_i` 的 grade-3 贡献在恰好 `k−2` 个位置出现，各个归一化平方迹为 4。Grade-1 与 grade-3 的交叉迹为零（对 k≥5 的 Clifford 表示），不同 grade-3 基元亦正交。标量项给出 `4kb²`，二向量项给出 `4(k−2)w²`，即得公式。

由 V48 的任意维数最佳谱常数 `C_d`，可直接导出

\[
U_k(X)=\mathbb E_u\operatorname{tr}_d|\Gamma(u)-X|
\le\sqrt{1+q}-\frac{t^2}{2k(1+q)^{3/2}}
-\frac{2b^2+2(k-2)w^2/k}{C_d(1+q+2t)^{3/2}}.
\]

最后使用 `Eu_i²=1/k` 和偶对称平方根的二次下降式。该界适用于任意标量、向量、二向量系数；当 `k=5,d=4`，即为 V55 二参数估计的来源。

**使用边界：** 对 k≥7，完整 Hermitian 代数还含有 grade-3 等额外方向，所述结论目前仅覆盖写出的标量+向量+二向量空间。若 Clifford 表示是可约直和，仍要求所用归一化迹在这些 Clifford 单项式上满足通常的 grade 正交性（标准不可约表示与其复制均满足）。

## 验证

`verify_numeric_independent.py` 对 `k=5,d=4`、`k=7,d=8`、`k=9,d=16` 的实际 Clifford 生成元分别构造随机 `X`，通过全部 `2k` 个 `±Γ_i` 对应的二阶球面 design 核对积分恒等式，全部通过。该数值交叉检查不是解析证明的替代。
