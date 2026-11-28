# V57 — Clifford 球面迹范数势的完整分级 Hessian 谱与奇偶稳定性定理

**状态**：解析证明；独立矩阵与有理系数验证通过。它严格推广 V42（`k=5`），不宣称解决物理 ququart 的全 Schmidt 态全局最优问题。

## 1. 定理

令 `k>=3`，`Γ_1,...,Γ_k` 为复 Clifford 代数的**最小不可约 Hermitian 表示**，`Γ_iΓ_j+Γ_jΓ_i=2δ_ij I_d`；`d=2^{floor(k/2)}`。当 k 为奇数时，选定其中一个不可约手征表示。令

\[
q(X)=\operatorname{tr}(X^2)/d,\qquad
U_k(X)=\mathbb E_{u\sim\operatorname{Unif}(S^{k-1})}\,\frac{\|\Gamma(u)-X\|_1}{d},
\]
\[
e_k=\mathbb E_{u\sim S^{k-1}}\|u-e_k^{\mathrm{basis}}\|_2
=\frac{2B(k/2,(k-1)/2)}{B((k-1)/2,(k-1)/2)},
\quad F_k(X)=U_k(X)-\frac{e_k}{4}\left(3+q(X)\right).
\]

这里第一个 `e_k` 是常数，`e_k^{basis}` 是坐标单位向量。固定 `X_0=Γ_k`。定义 Clifford blades

\[
H_I=i^{r(r-1)/2}\Gamma_{i_1}\cdots\Gamma_{i_r},\qquad r=|I|.
\]

对于偶数 `k`，`0<=r<=k` 的全部 blades 构成 `Herm(d)` 的正交归一实基；奇数 `k=2m+1` 则取 `0<=r<=m` 即构成这样的基。对每个 blade，`DF_k(X_0)=0`，Hessian 的**精确本征值**为

\[
\boxed{
\frac{D^2F_k(X_0)[H_I,H_I]}{e_k}=
\begin{cases}
\dfrac{r-k+1}{4(k-2)},&r\text{ 偶},\ k\in I,\\[3pt]
\dfrac{r-2(k-2)}{4(k-2)},&r\text{ 偶},\ k\notin I,\\[3pt]
\dfrac{4-k-r}{4(k-2)},&r\text{ 奇},\ k\in I,\\[3pt]
\dfrac{1-r}{4(k-2)},&r\text{ 奇},\ k\notin I.
\end{cases}}
\]

不同 blade 的 Hessian 交叉项全为零。

**奇数 `k>=5`：** Hessian 在 `Herm(d)` 上零特征值仅有 `k-1` 个，全部来自 `Γ_1,...,Γ_{k-1}` 的球面切向；其余全部严格负。更精确地，所有单位法向方向上均有

\[
D^2F_k(X_0)[H,H]\le-\frac{e_k}{2(k-2)}\|H\|_{2,n}^2,
\quad H\perp T_{X_0}\Gamma(S^{k-1}),
\]

且 `e_k/[2(k-2)]` 是**最佳法向二阶谱间隙**（`k=5` 由径向/轴向双向量达到；`k>=7` 由不含 k 的 grade-3 blades 达到）。因此整个 Clifford 球面为严格法向局部极大流形。

**偶数 `k>=4`：** Hessian 恰好有一个正特征值 `+e_k/[4(k-2)]`，其本征方向是满阶手征 blade `Ω=i^{k/2}Γ_1...Γ_k`；另有 `k-1` 个切向零特征值，其余 `d²-k` 个本征值严格负。原球面在完整矩阵空间内是鞍点。

`k=3` 是边界特例：径向方向也出现零 Hessian，不能套用上面的严格法向间隙。

## 2. 完整证明

令 `w=u-e_k^{basis}`，`ρ=||w||`，`n=w/ρ`。则 `Γ(u)-X_0=ρ Γ(n)`。在 `ρ>0` 时，Hermitian 迹范数的二阶导数只来自 `Γ(n)` 正负谱间的矩阵块：

\[
D^2U_k(X_0)[H,H]=\mathbb E\frac{\|H_-^{(n)}\|_{2,n}^2}{\rho},\quad
H_-^{(n)}=\tfrac12(H-\Gamma(n)H\Gamma(n)),
\]

其中 `||H||²_{2,n}=tr(H²)/d`。对 `k>=3`，被积上界为 `||H||²/ρ`，球面上可积，故可以合法交换微分与积分。

blades 的关键代数关系是：

- `r` 偶数时，`Γ_i` 与 `H_I` 反对易**当且仅当** `i∈I`；
- `r` 奇数时，`Γ_i` 与 `H_I` 反对易**当且仅当** `i∉I`。

因此，`||H_-^{(n)}||²` 恰等于上述反对易坐标的 `n_i²` 之和。各个 blade 的交叉项在标准化 Clifford 迹内积和轴对称球面积分下消失。

用 `z=u_k` 计算两个基本积分（可由 beta 函数精确求得）：

\[
\boxed{\mathbb E\frac{n_k^2}{\rho}=\frac{e_k}{4},\qquad
\mathbb E\frac{n_i^2}{\rho}=\frac{e_k}{4(k-2)}\quad(i<k).}
\]

代入反对易坐标集合即给出 `D²U_k` 的对角谱。另一方面，`D²[e_k(3+q)/4][H,H]=e_k||H||²/2`。两式相减得到定理全部四种 Hessian 本征值。

一阶方向：`EΓ(n)=-(e_k/2)Γ_k`，因此 `DU_k(X_0)[H]=(e_k/2)<Γ_k,H>`，恰好与切平面项的一阶导数相同，故 `DF_k(X_0)=0`。

## 3. 与 V42 的严格对齐

`k=5` 时 `e_5=48/35`。乘回 `e_5` 后，Hessian 特征值和重数为

- scalar `−24/35`（1）；
- radial Γ 和含第 5 方向的 bivectors `−8/35`（1+4）；
- 纯横向 bivectors `−16/35`（6）；
- 球面切向 `0`（4）。

与 V42 全 16D Hessian 逐项一致。

## 4. 验证边界与用途

`verify_v57_v60.py` 逐个构造 `k=3..9` 的最小矩阵 Clifford 表示（到 `d=16`），验证 blades 数量、标准化矩阵迹正交、各共轭符号、Hessian 惯性和奇数秩锐间隙。精确证明本身由上面的代数及 beta 积分承担，有限矩阵检查不是其替代品。

这一奇偶谱分类与 V56 的二向量 Casimir 恒等式兼容，但覆盖**全部 Clifford grades**。经典 Clifford 手征代数本身是已知背景；潜在新增贡献在于本项目归一化迹范数球面能量的完整 Hessian 谱与法向稳定性阈值，文献优先权尚待专门核查。
