# V53 — 全四维 Hermitian 势函数的精确角度加权谱惩罚

**状态：解析恒等式 + 严格改进的全局上界，已核验；不等同于完整物理 ququart 最优解。**

## 对象

固定五个 `4×4` Clifford 生成元 `Γ_i`，令 `u` 为 `S⁴` 上均匀分布，定义

\[
U(X)=\mathbb E_u\|\Gamma(u)-X\|_1/4,\quad q=\operatorname{tr}X^2/4.
\]

使用 V43 的六参数标准型（本篇不重复证明群作用归约）

\[
X=bI+p\Gamma_1+h\Gamma_3+r\Gamma_5+a\,i\Gamma_1\Gamma_2+c\,i\Gamma_3\Gamma_4,
\quad q=b^2+p^2+h^2+r^2+a^2+c^2,\quad t=\sqrt{p^2+h^2+r^2}.
\]

令 `M=X²−qI`，`N_i={Γ_i,X}−2v_iI`，其中 `v=(p,0,h,0,r)`；定义

\[
R(u)=\frac14\operatorname{tr}\left[M-\sum_i u_iN_i\right]^2.
\]

这个量逐点非负，并且等于 `A(u)=Γ(u)−X` 的归一化四阶谱方差。

## 新的条件球面平均恒等式

当 `t>0` 时，取 `z=u·v/t`，则 `z` 在 `[-1,1]` 上具有密度 `ρ(z)=3(1−z²)/4`。设

\[
\begin{aligned}
m_2&=\operatorname{tr}M^2/4=4R_7,\\
K&=20b^2+12(a^2+c^2),\\
K_\parallel&=4\left[b^2+\frac{c^2p^2+a^2h^2+(a^2+c^2)r^2}{t^2}\right],\\
A_\parallel&=\frac4t\left[b^2t^2+c^2p^2+a^2h^2+(a^2+c^2)r^2+3abcr\right],
\end{aligned}
\]

`R₇` 为 V52 精确的七平方和。则有全局恒等式

\[
\boxed{\mathbb E[R(u)\mid z]
=m_2-2zA_\parallel+z^2K_\parallel+
\frac{1-z^2}{4}(K-K_\parallel)=:P_X(z).}
\]

证明：`tr(MN_i)/4` 的五个分量依次为

\[
(4p(b^2+c^2),0,4h(a^2+b^2),0,4[r(a^2+b^2+c^2)+3abc]),
\]

而矩阵 `tr(N_iN_j)/4` 为对角阵，对角元依次为

\[
4(b^2+c^2),4(b^2+c^2),4(a^2+b^2),4(a^2+b^2),4(a^2+b^2+c^2).
\]

固定 `z` 后，横向四维球面变量均值为零，协方差为 `(1−z²)(I−vvᵀ/t²)/4`，代入即得。所有等式都由独立 SymPy `4×4` Clifford 乘法核对。

## 严格增强 V52 的全局势函数上界

设 `C₄` 为 V48 证明的四维最佳谱稳定常数，`α=1+q`。则

\[
\boxed{U(X)\le\frac34\int_{-1}^1 (1-z^2)
\left[\sqrt{\alpha-2tz}
-\frac{P_X(z)}{2C_4(\alpha-2tz)^{3/2}}\right]dz.}
\]

这是逐方向使用 V48 后、**先按固定余弦做条件平均**的结果；没有用最大分母替换。积分只含一次根式、三次倒数根式与至多四次多项式，故均可化成端点处半整数幂的代数表达式。当 `t=0`，定义修正为 `(m₂+K/5)/(2C₄(1+q)^{3/2})`，连续无歧义。对纯向量且 `q=t²=1` 的端点，可以按积分极限处理（此时惩罚项恒零）。

V52 使用的修正量为

\[
\frac{m_2+K/5}{2C_4(\alpha+2t)^{3/2}}.
\]

由于 `P_X(z)=E[R(u)|z]≥0` 且 `α−2tz≤α+2t`，新修正量不小于旧修正量。当 `t>0` 且存在任何非零标量或双向量系数时，提升严格。因此这是一个**在整个 16 维空间有效、不会使原上界变差的解析改进**。

## 验证与限制

- `verify_v53_v56.py`：全符号核对七平方、`N_i` Gram、全部交叉项与条件平均系数。
- `verify_numeric_independent.py`：150 个随机四维 Hermitian 标准型与十点球面 2-design 核对，使用 Gauss–Legendre 积分确认新上界不大于 V52 上界。
- 本结果是单点 `U(X)` 的上界；尚未完成对所有 `X` 的切平面严格证明，也尚未证明全 Schmidt 谱下的最佳 Bell 值。
