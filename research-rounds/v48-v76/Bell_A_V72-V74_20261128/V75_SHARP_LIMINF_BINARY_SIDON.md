# V75 — 重要突破：实向量能量维数见证的精确渐近下极限（有限域 Sidon–Walsh 构造）

**状态：完整解析构造和严格上下界；初等有限域／Walsh 证明，附独立小维与精确整数证书。**

## 主定理

沿用 V67 的 `N_min(k)`：它是使 `R^(k+1)` 的 `N` 个**等权**单位向量的平均核能量

\[
E_N=\frac1{N²}\sum_{i,j}\frac{\|u_i-u_j\|+\|u_i+u_j\|}{2}
\]

严格超过低一维 `R^k` 中**允许任意概率分布及半径、二阶矩归一化**的最优欧氏距离能量 `e_k` 所需的最少方向数。V67 已证普适下界

\[
\liminf_{k\to\infty}\frac{N_{\min}(k)}{k²}\ge c_0,\qquad c_0=\frac{107}{16}-4\sqrt2.
\]

本轮证明匹配的无条件上界：

\[
\boxed{\liminf_{k\to\infty}\frac{N_{\min}(k)}{k²}
=\frac{107}{16}-4\sqrt2
=1.0306457505076\ldots}\tag{V75}
\]

**对 V72 的非等权最少支持数 `N^w_min(k)`，其 `liminf/k²` 也等于同一个常数**，因为等权构造本身是合法的非等权模型策略，而 V72 的下界不变。

这是 `liminf` 的精确求解；不是宣称对所有整数维数 `lim N_min(k)/k²` 存在。原 V68 对所有充分大维数的统一 `limsup≤7−4√2` 仍然是有效记录。

## 构造第 1 步：有限域中的最大 Sidon 图

令 `q=2^r`，`G=(F_q,+)²` 是大小 `q²` 的初等二群。考虑

\[
\Phi(x)=(x,x^3),\quad x\in\mathbb F_q.
\]

**Sidon 性质：** 若 `x≠y, u≠v` 且 `Φ(x)+Φ(y)=Φ(u)+Φ(v)`，则无序对 `{x,y}={u,v}`。证明：记 `s=x+y=u+v≠0`。固定第一坐标和立方和，`x` 必须满足

\[
(x+s)^3+x^3=s^3+s^2x+sx^2=C.
\]

即 `x²+sx` 固定。特征二下线性映射 `x↦x²+sx` 的核只有 `{0,s}`，所以它恰有两个原像 `x,x+s`，就是同一个无序对。

任取大小 `d` 的子集 `T⊂F_q`，则 `A=Φ(T)⊂G` 也为 Sidon 集。

## 构造第 2 步：由 2^r × 2^r 个字符形成实单位向量

对每个加法字符 `χ∈\widehat G`，定义 `d` 维实向量

\[
u_\chi=\frac1{\sqrt d}(\chi(\Phi(x)))_{x\in T}\in\mathbb R^d,
\qquad N=|\widehat G|=q².
\]

其中字符只有 `+1`、`−1` 两种值。任意两行都为单位向量，且由字符正交关系立即得到**精确**的二、四阶平方内积矩

\[
\boxed{\frac1{N²}\sum_{\chi,\chi'}\langle u_\chi,u_{\chi'}\rangle²=\frac1d,}\tag{1}
\]

\[
\boxed{\frac1{N²}\sum_{\chi,\chi'}\langle u_\chi,u_{\chi'}\rangle⁴
=\frac{3d²-2d}{d⁴}=\frac3{d²}-\frac2{d³}.}\tag{2}
\]

第二式来自 Sidon 性：`a+b+c+d=0` 的有序四元组只能由成对重复组成，共 `d+6 binom(d,2)=3d²−2d` 个。均匀球面的相应四阶矩是 `3/[d(d+2)]=3/d²+O(d⁻³)`，所以两者相差 `O(d⁻³)`，比所需的 `o(d⁻²)` 更精确。

## 构造第 3 步：不用 Weil 定理的初等一致非相干性

对非零 `(a,b)∈F_q²`，定义整个图的 Walsh 和

\[
W(a,b)=\sum_{x\in F_q}(-1)^{\operatorname{Tr}(ax+bx³)}.
\]

若 `b=0,a≠0`，字符正交性给出 `W=0`。若 `b≠0`，令 `\psi(z)=(-1)^{Tr(z)}`，再令 `t=x+y`，计算

\[
W(a,b)^2=\sum_t\psi(at+bt³)
\sum_x\psi(b(t²x+tx²)).
\]

内层是特征二中的线性字符和，只有在

\[
bt²+(bt)^{q/2}=0
\iff t=0\text{ 或 }bt³=1
\]

时才等于 `q`，其他时候为 0。非零方程 `bt³=1` 最多三个根，因此

\[
\boxed{|W(a,b)|\le2\sqrt q\quad\text{对所有非零 }(a,b).}\tag{3}
\]

这个 `2√q` 界只用平方和线性化，不需代数几何的 Weil 指数和界。

固定任意 `c>c_0`，取 `d=⌊q/√c⌋`，从 `F_q` 均匀随机选择 `d` 个互异元素形成 `T`。对每个非零字符，部分和 `W_T(a,b)` 的均值是 `(d/q)W(a,b)`；无放回 Hoeffding 界与对 `q²−1` 个字符的并集界，保证存在一个子集 `T`，使

\[
\max_{(a,b)\ne(0,0)}|W_T(a,b)|
\le 2\sqrt q+\sqrt{8d\log q}.
\]

因此所有不同的行向量（取绝对内积）满足

\[
\max_{\chi\ne\chi'}|\langle u_\chi,u_{\chi'}\rangle|
\le\frac{2\sqrt q+\sqrt{8d\log q}}d
=O\!\left(\sqrt{\frac{\log q}{q}}\right)=o(1).\tag{4}
\]

当 `q` 足够大时，行向量彼此也不是相同或相反的方向。

## 构造第 4 步：精确配平渐近常数

设 `f(z)=sqrt(1+sqrt(1-z))`，`z=|<u,v>|²`。将对角项 `f(1)=1` 保留，非对角利用 (4) 做一致 Taylor 展开，再用 (1),(2)，有

\[
E_N=\sqrt2\left(1-\frac1{8d}-\frac{15}{128d²}\right)
+\frac{1-107\sqrt2/128}{N}+o(d^{-2}).\tag{5}
\]

高阶余项确实为 `o(d⁻²)`：`max_off z=o(1)`，且 `N⁻²Σ_{off}z²=O(d⁻²)`，故 `N⁻²Σ_{off}z³=o(d⁻²)`。

已有 BLRS 的连续最优能量公式给出

\[
e_d=\sqrt2\left(1-\frac1{8d}-\frac{15}{128d²}+O(d^{-3})\right),\qquad
e_d-e_{d-1}=\frac{\sqrt2}{8d²}+O(d^{-3}).
\]

由 `N=q²`、`d=⌊q/√c⌋` 推出 `N/d²→c`，从而

\[
\boxed{d²(E_N-e_{d-1})\longrightarrow
\frac{\sqrt2}{8}\left(1-\frac{c_0}{c}\right)>0.}\tag{6}
\]

于是**每个固定 `c>c0`** 都有无限多个 `k=d−1` 满足 `N_min(k)≤q²=(c+o(1))k²`。令 `c↓c0`，得到 `liminf≤c0`；与 V67 普适下界结合，完成主定理。

## 有限规模计算与证书

独立纯整数有限域 Walsh 程序 `verify_v75_sidon_walsh.py` 在 `q=8,16,32,64,128,256` 验证：

- `x↦(x,x³)` 的 Sidon 两和唯一性（小规模直接枚举）；
- Walsh 列范数、全部行的二、四阶矩恰好等于 (1),(2)；
- `q²` 个实 ±1 签名向量的能量可用一个长为 `q²` 的 Walsh–Hadamard 变换计算，而不是生成 `q²×q²` 关联矩阵；
- 使用独立高精度检查显示 `q=256,d=251,N=65536` 已严格高于 `e_250`；若使用纯有理内外平方根及 Machin 公式的 π 区间，可将这一有限证书完全有理化（见独立程序日志）。

**前人依赖与优先权：** 原 MUB、Sidon 集／APN Gold 映射、Walsh 二次谱性质以及 1994 年球面最优距离能量是已有数学工具。本轮声称的新贡献是**用这条构造精确闭合本项目 V67 的 `liminf` 常数**。是否已有等价的球面能量设计结论，还必须专门检索并审阅文献；不能未经审计宣称全球首次。
