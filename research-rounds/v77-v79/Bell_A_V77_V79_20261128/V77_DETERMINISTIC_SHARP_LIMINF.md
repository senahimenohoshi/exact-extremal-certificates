# V77 — 无随机抽样的锐 liminf：Gold–quintic trace thinning

**地位：本轮新增的显式构造及完整解析证明。** 沿用 V75 的量、核和 BLRS 基准。此定理加强 V75 的**可构造性**，不改变 V75 已证明的数值 `liminf`，也不主张所有维数的 `lim` 已解决。

## 定理

取任意有理二进制密度 `α=s/2^m`，其中 `0<s<2^m`，固定 `m,s`，令 `q=2^r`、`r>=m`。在 `F_q` 中选取 F₂ 线性无关的 `γ_1,...,γ_m`，定义

\[
T_q=\left\{x\in\mathbb F_q:\ \sum_{j=1}^m2^{j-1}\operatorname{Tr}(\gamma_jx^5)<s\right\}.
\]

构造 `q²` 个实单位向量

\[
u_{a,b}=|T_q|^{-1/2}\big((-1)^{\operatorname{Tr}(ax+bx^3)}\big)_{x\in T_q},\quad (a,b)\in\mathbb F_q^2.
\]

则：

1. `d_q=|T_q|=αq+O_m(√q)`，可逐项以有限域乘法和绝对迹生成，不含随机抽样。
2. 两个不同索引的内积一致满足 `|⟨u_{a,b},u_{a',b'}⟩|=O_m(q^{-1/2})`。
3. 精确二、四阶矩（**无误差项**）：
   \[
   \frac1{q^4}\sum_{a,b,a',b'}\langle u_{a,b},u_{a',b'}\rangle^2=\frac1{d_q},\qquad
   \frac1{q^4}\sum_{a,b,a',b'}\langle u_{a,b},u_{a',b'}\rangle^4=\frac3{d_q^2}-\frac2{d_q^3}.
   \]
4. 对任何 `α` 使 `1/α²>c₀=107/16−4√2`，当 `r` 充分大时，上述显式有限点集的距离能量严格大于 BLRS 的低一维全局最优值 `e_(d_q−1)`；且 `N/d_q²→1/α²`。

二进制有理数从下方逼近 `α₀=1/√c₀` 即给出**完全确定性的** V75 锐下极限见证：

\[
\liminf_{k\to\infty} \frac{N_{\min}(k)}{k^2}
=\frac{107}{16}-4\sqrt2.
\]

## 关键独立引理：两个二次 Boolean 单项式的 Walsh 上界

任意 `a,b,c∈F_q` 且 `(b,c)≠(0,0)`，令

\[
W(a,b,c)=\sum_{x\in\mathbb F_q}(-1)^{\operatorname{Tr}(ax+bx^3+cx^5)}.
\]

因为 `Q(x)=Tr(bx³+cx⁵)` 是二次 Boolean 函数，其极化形式的根空间满足

\[
bx^2+cx^4+(bx)^{q/2}+(cx)^{q/4}=0.
\]

两边四次 Frobenius 方得到

\[
c^4x^{16}+b^4x^8+b^2x^2+cx=0.
\]

这是一个次数至多 16 的非零多项式（`b,c` 不全为零），根空间至多有 16 个元素。平方 Walsh 和并按极化根空间归组，得

\[
\boxed{|W(a,b,c)|\le4\sqrt q.}
\]

若 `b=c=0,a≠0`，则 `W(a,0,0)=0`。此证明仅使用有限域 Frobenius 及字符正交，无需 Weil 定理。

## 确定性截取的 Fourier 控制

设 `h:F₂^m→{0,1}` 为前 `s` 个位模式的指示函数；标准 Fourier 展开 `h(z)=Σ_λ ĥ(λ)(−1)^{λ·z}` 中

\[
\sum_\lambda|\widehat h(\lambda)|\le\sqrt{2^m\alpha}.
\]

将 `h(Tr(γ_jx⁵))` 代入，可得对全部非零 `(a,b)`：

\[
\boxed{\Big|\sum_{x\in T_q}(-1)^{Tr(ax+bx^3)}\Big|
\le4\sqrt{q\,2^m\alpha}.}
\]

零频率同理给出 `|d_q−αq|≤4√(q2^mα)`。所以固定 `m,s` 时相干性为 `O_m(q⁻¹/²)`，且 `N/d_q²→α⁻²`。

## 为什么完全匹配 V75 渐近能量

`x↦(x,x³)` 是二元 Sidon 图。任意子集仍保持 Sidon 性，因而第 3 条恒等式严格成立。固定非对角最大内积趋零，允许对 `f(z)=sqrt(1+sqrt(1−z))` 在 `z=0` 作统一二阶展开，对角项保持 `f(1)=1`，于是

\[
d_q^2(E_N-e_{d_q-1})\to\frac{\sqrt2}{8}\left(1-\frac{c_0}{\alpha^{-2}}\right)>0.
\]

这消除了 V75 中“随机子集加并集 Hoeffding”那一步，剩余下界完全复用 V67/V72 的二、四阶矩证书。

## 边界与可发表贡献

APN/Gold 图、BCH 正交阵列、二次 Boolean Walsh 技术属于已有理论。本轮新增是将一个**显式、确定性的 quintic-trace 稀疏化**与本项目的锐能量临界值衔接，并给出无随机数的生成和严格有限实例。该联系的文献原创性仍须独立审计。不能把 `liminf` 写成 `lim`，也不能把实向量维数直接等同局域量子 Hilbert 维数。
