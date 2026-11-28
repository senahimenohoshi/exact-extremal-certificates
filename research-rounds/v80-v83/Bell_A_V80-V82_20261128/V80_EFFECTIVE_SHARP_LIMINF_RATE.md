# V80 — 锐 liminf 的有效去随机化：显式序列与 O(log k / sqrt(k)) 收敛率

**来源链**：沿用 V75 的 Sidon–Walsh 图、V77 的 quintic-trace 筛选、V67 的 BLRS 欧氏最优值。**本轮新增**：使用二进制前缀函数的 Walsh 代数范数控制（而非一般 L2–L1 界），得到通用的定量非相干性、完全指定的密度选择方案、一个对**每个 r≥50** 都有效的闭式分离保证，以及显式逼近率。

## 1. 定义

令

\[
c_0=\frac{107}{16}-4\sqrt2>1,\qquad \alpha_0=c_0^{-1/2},\qquad q=2^r.
\]

每个整数 `r≥50`，指定

\[
m=\lfloor r/2\rfloor-\lceil\log_2 r\rceil-10,\qquad
s=\lfloor\alpha_0 2^m\rfloor-1,\qquad\alpha=s/2^m.
\]

取有限域 `F_q` 的任意一组固定、可计算的 `m` 个 F2 线性无关元 `γ_j`，令

\[
T_q=\{x\in F_q:\;\sum_{j=1}^m2^{j-1}\operatorname{Tr}(\gamma_jx^5)<s\},\quad d=|T_q|,\quad k=d-1.
\]

对 `(a,b)∈F_q²` 定义 `d` 维实单位向量

\[
u_{a,b}=d^{-1/2}\big((-1)^{\operatorname{Tr}(ax+bx^3)}\big)_{x\in T_q};\qquad N=q^2.
\]

原来的 Sidon 图保证全部行对的准确平方内积矩

\[
M_2=1/d,\qquad M_4=3/d^2-2/d^3.
\]

## 2. 新引理：前缀筛选的 Walsh–Wiener 范数至多 m

令 `h:{0,1}^m→{0,1}` 是数字前缀 `h(z)=1_{integer(z)<s}`，写 `h=Σ_λ \widehat h(λ)χ_λ`，Fourier 归一化为 `2^{-m}`。按 `s` 的二进制展开，前缀 `[0,s)` 可划分为至多 `popcount(s)≤m` 个互不相交的二进制子立方体。任一子立方体指示函数的归一化 Walsh Fourier 系数绝对值总和恰好为 1，因此三角不等式得

\[
\boxed{\sum_{\lambda\in F_2^m}|\widehat h(\lambda)|\le\operatorname{popcount}(s)\le m.}
\]

与 V77 的二次 Boolean Walsh 界 `|W(a,b,c)|≤4√q` 合并，得到全部非零 `(a,b)` 的**统一估计**

\[
\boxed{|W_{T_q}(a,b)|\le4m\sqrt q,\qquad |d-\alpha q|\le4m\sqrt q.}\tag{1}
\]

这比 V77 对相同前缀函数使用的 `4 sqrt(q 2^m α)` 在 `m→∞` 时明显更紧。

## 3. 新引理：根式核的全局三阶余量控制

令 `f(z)=sqrt(1+sqrt(1−z))`，`0≤z≤1`。记

\[
A=\frac{\sqrt2}{8},\quad B=\frac{5\sqrt2}{128},\quad H=\frac{107\sqrt2}{128}-1,\quad P_2(z)=\sqrt2-Az-Bz^2.
\]

函数 `f(z)/sqrt2` 是 `sqrt(1−w(z))`，其中 `w(z)=(1−sqrt(1−z))/2` 的幂级数非负；因此 `f` 在 0 点的全部正阶 Taylor 系数均非正。由 `f(1)=1`，三阶及之后系数绝对值之和为 `H`。故在**整个 [0,1]** 上

\[
\boxed{P_2(z)-H z^3\le f(z)\le P_2(z).}\tag{2}
\]

这是解析的逐点不等式，不是 Taylor 余项的数值估计。

设全部不同向量间的绝对相关上界为 `μ`。利用 (2)、Sidon 二、四阶矩和 `z^3≤μ²z²`（仅在非对角项使用），及对角 `f(1)=P_2(1)-H`，得到

\[
E_N\ge \sqrt2-\frac{A}{d}-B\left(\frac3{d^2}-\frac2{d^3}\right)-\frac HN-\frac{3H\mu^2}{d^2}.
\]

由 BLRS 连续最优值 `e_{d-1}` 和 `f≤P_2`，且 `3/d²−2/d³<3/(d²−1)`，推出

\[
\boxed{E_N-e_{d-1}\ge\frac{A}{d(d-1)}-\frac HN-\frac{3H\mu^2}{d^2}.}\tag{3}
\]

注意 `H/A=c0`。因而只需验证

\[
\boxed{\frac d{d-1}>c_0\frac{d^2}{q^2}+3c_0\mu^2}\tag{4}
\]

便严格得到有限维数分离。

## 4. 每个 r≥50 均严格成立

记 `δ=α0−α`，其满足 `2^-m<δ<2^(1−m)`。由 `m= floor(r/2)−ceil(log2 r)−10`，

\[
2^{-m}\ge \frac{1024r}{\sqrt q},\qquad
\frac{4m}{\sqrt q}\le\frac{2r}{\sqrt q}\le\frac\delta{512}.
\]

由 (1)，有

\[
\frac dq\le\alpha_0-\delta+\frac\delta{512}\le\alpha_0-\frac\delta2,
\qquad \frac dq>\frac9{10}.
\]

由于 `c0=1/alpha0²`、`1<c0<1.04`、`0.98<alpha0<1`，

\[
c_0\frac{d^2}{q^2}\le\left(1-\frac\delta{2\alpha_0}\right)^2\le1-\frac\delta2.
\]

同时 `μ≤4m√q/d`，故

\[
3c_0\mu^2\le\frac{48c_0m^2 q}{d^2}<16\frac{r^2}{q}<\frac\delta4.
\]

最后一个严格不等式对 `r≥50` 明显成立，因为 `δ≥1024r/√q` 且 `√q>r/16`。故 (4) 有严格正余量，而且 (3) 直接给出

\[
\boxed{E_N-e_{d-1}>\frac{A\delta}{4d^2}>\frac{\sqrt2}{32}\frac{2^{-m}}{d^2}>0.}\tag{5}
\]

## 5. 显式逼近率

取 `k=d−1`。由前述参数边界及 `m` 的定义，`k/q>0.9` 且

\[
0<\alpha_0-\frac{k}{q}<8195\frac r{\sqrt q}.
\]

在 `[0.9,1]` 内函数 `x↦x^{-2}` 导数绝对值小于 3，得

\[
\boxed{0<\frac{N}{k^2}-c_0<25000\frac r{2^{r/2}}\quad\forall r\ge50.}\tag{6}
\]

由于 `k=(α0+o(1))2^r`，于是定量上是 `O(log k / sqrt(k))`。**这里仍是某一条显式维数子序列的锐 liminf，不是证明所有整数 k 的 lim 存在。**

## 6. 独立复核与限制

`verify_v80.py` 用纯整数与 `Fraction` 精确确定 `s`，并用 `sqrt2` 的有理下界严格检验 (4) 对多个 `r` 的成立；同时对小型前缀筛选直接计算 Walsh 变换验证第 2 节。第 4 节给出的所有 `r≥50` 解析证明不依赖逐个检查。这个 `r` 门槛是便于严证而选的保守充分条件，不是最小可行 r；V78 已存在更小维数的严格证书。

**文献界线：** dyadic 前缀的 Walsh–Fourier 范数与 Walsh–Dirichlet Lebesgue 常数属于已有调和分析工具；新增研究主张是将其嵌入 V77 的特殊有限域 trace-thinning，并得到了此前未提供的显式二阶资源收敛率与全 r≥50 保证。原创性仍需专业审计。
