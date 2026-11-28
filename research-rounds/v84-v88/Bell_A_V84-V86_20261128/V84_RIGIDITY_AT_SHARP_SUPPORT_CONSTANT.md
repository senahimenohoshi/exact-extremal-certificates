# V84 — 锐有限支撑阈值的精确亏损恒等式与渐近刚性

**研究定位：** 基于 V67、V72、V75、V80 的同一球面核，提炼出任何渐近达到锐阈值的构造所必需的几何条件。以下是带显式非负项的**精确恒等式**；它比仅有支持数下界更具判别力。尚未完成对全球文献首创性的审计。

## 1. 定义

令 `d≥3`，`u_1,...,u_N∈S^{d−1}`，权重 `p_i≥0, Σp_i=1`。定义

\[
 f(z)=\sqrt{1+\sqrt{1-z}},\quad
 E=\sum_{i,j}p_ip_j f((u_i\cdot u_j)^2).
\]

设

\[
 A=\frac{\sqrt2}{8},\quad B=\frac{5\sqrt2}{128},\quad
 H=\frac{107\sqrt2}{128}-1,\quad
 P_2(z)=\sqrt2-Az-Bz^2.
\]

由 V80 的全局 Taylor 余量性质，`R(z)=P₂(z)−f(z)≥0` (`0≤z≤1`)；`R(1)=H`，且更强地

\[
 R(z)\ge \frac{21\sqrt2}{1024}z^3.
\]

定义二阶和四阶张量（在标准欧氏张量 Hilbert 空间中取 Frobenius 范数）

\[
 T_2=\sum_i p_i u_i^{\otimes2},\quad
 T_4=\sum_i p_i u_i^{\otimes4},
 \quad S_2=\frac{I_d}{d},\quad S_4=\mathbb E_{v\sim S^{d-1}}v^{\otimes4}.
\]

定义连续球面参照上界

\[
 B_d=\sqrt2-\frac A d-\frac{3B}{d(d+2)},\qquad
 e_{d-1}=\mathbb E_{v,w\in S^{d-2}}f((v\cdot w)^2),
\]

其中由 BLRS 的已知定理，在 `d−1≥3` 时 `e_{d−1}` 同时是所有二阶矩归一化概率分布的最大距离能量。

## 2. 主定理：精确非负亏损恒等式

\[
\boxed{
\begin{aligned}
 B_d-E
={}&A\left\|T_2-S_2\right\|_F^2
+B\left\|T_4-S_4\right\|_F^2
+H\sum_{i=1}^N p_i^2\\
&+\sum_{i\ne j}p_ip_j R\left((u_i\cdot u_j)^2\right).
\end{aligned}}
\tag{V84.1}
\]

进一步，`Σp_i²=1/N+Σ(p_i−1/N)²`，因此

\[
\boxed{\begin{aligned}
 B_d-e_{d-1}-H/N
={}&(E-e_{d-1})+A\|T_2-S_2\|_F^2
+B\|T_4-S_4\|_F^2\\
&+H\sum_i(p_i-1/N)^2
+\sum_{i\ne j}p_ip_jR((u_i\cdot u_j)^2).
\end{aligned}}
\tag{V84.2}
\]

**证明：** 直接展开 `E=√2−A M₂−B M₄−Σp_i p_j R(z_ij)`。其中对角 `R(1)=H`。

`M₂=tr(T₂²)` 且 `tr(T₂ S₂)=tr(S₂²)=1/d`，所以 `M₂=1/d+||T₂−S₂||²`。

同样 `M₄=||T₄||²`；球面旋转不变性给出对每个单位 `u`：`⟨u^{⊗4},S₄⟩=3/[d(d+2)]`，于是 `⟨T₄,S₄⟩=||S₄||²=3/[d(d+2)]`。所以 `M₄=3/[d(d+2)]+||T₄−S₄||²`。带入即得。∎

## 3. 锐极限强制的四种渐近刚性

设 `k=d−1→∞`、`N/k²→c₀=H/A=107/16−4√2`，并假设每项 `E>e_k`。从 V67 的球面渐近式，

\[
 B_d-e_k=\frac{A}{k^2}+O(k^{-3}),\quad H/N=\frac{A}{k^2}+o(k^{-2}).
\]

V84.2 左侧为 `o(k⁻²)`；右侧每项非负（第一项严格正）。故：

1. `||T₂−S₂||²=o(k⁻²)`，即二阶协方差张量必须渐近各向同性；
2. `||T₄−S₄||²=o(k⁻²)`，即必须逼近实射影 2-design 的四阶张量；
3. `Σ_i(p_i−1/N)²=o(k⁻²)`，所以 `NΣ_i(p_i−1/N)²→0`；
4. `Σ_{i≠j}p_ip_j |u_i·u_j|^6=o(k⁻²)`。

特别地，在等权情形，每个固定 `ε>0` 都有

\[
 \#\{(i,j):i\ne j,\ |u_i\cdot u_j|\ge\varepsilon\}
 \le\frac{N^2}{(21\sqrt2/1024)\varepsilon^6}
 \left(B_d-e_k-H/N\right)=o(N).
\]

即即使每个方向平均只有**常数个**固定角度的高关联伙伴，也会留下不可消除的 `Θ(k⁻²)` 能量亏损，无法在锐临界系数处完成严格分离。

## 4. 研究含义与范围

* V75 的 Sidon–Walsh 构造同时满足低阶矩和非相干性，不是技术上的多余要求；V84 证明了它们在临界系数处是必要的。
* 非等权选择无法在 `N∼c₀ k²` 时产生显著偏离均匀权重的优势。
* 该恒等式可作为严格有限框架排除证书的基础，尤其适合后续 12 点、19 点的全局优化；**本轮没有解决这两个临界问题**。
* 证明依赖 BLRS 已知最优球面能量与 V80 的核负 Taylor 系数，不应把 BLRS 本身作为本轮原创结果。
