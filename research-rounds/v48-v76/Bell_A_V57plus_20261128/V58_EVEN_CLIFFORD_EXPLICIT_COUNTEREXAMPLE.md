# V58 — 偶数 Clifford 生成元的全维势函数切平面反例（显式有理幅度与有理缺口）

**状态**：完整解析证书，`k=4,6,8,...` 全部成立。这是对**偶数 k 的推广切平面猜想**的反例；与物理四维 `k=5` 完整切平面猜想不冲突。

延续 V57，令 `k>=4` 为偶数、`Γ_i` 为最小复表示，取

\[
\Omega=i^{k/2}\Gamma_1\Gamma_2\cdots\Gamma_k,
\quad \Omega^\dagger=\Omega,\quad \Omega^2=I,\quad \{\Omega,\Gamma_i\}=0.
\]

对**显式有理数** `a=1/(4k)`，定义

\[
X_k=\Gamma_k+a\Omega,\quad q(X_k)=1+a^2.
\]

因为 `Ω` 与每个生成元反对易，`Γ(u)-X_k` 的平方恰是

\[
(\Gamma(u)-X_k)^2=(\|u-e_k^{basis}\|^2+a^2)I.
\]

故对任意 `k`，定义 `ρ=||u-e_k^{basis}||`、`e=Eρ=e_k`，有

\[
U_k(X_k)=\mathbb E\sqrt{\rho^2+a^2}.
\]

由 `sqrt(ρ²+a²) <= ρ+a` 和 `x↦(2x+a)^{-1}` 的凸性，

\[
U_k(X_k)-e=\mathbb E\frac{a^2}{\sqrt{\rho^2+a^2}+\rho}
\ge a^2\mathbb E\frac1{2\rho+a}
\ge\frac{a^2}{2e+a}.
\]

同时，由球面坐标 `z=u_k` 的对称性、`Ez²=1/k` 和初等不等式

\[
\frac{\sqrt{1+z}+\sqrt{1-z}}2\le1-\frac{z^2}{8},
\]

可得 `e <= sqrt(2)*(1−1/(8k)) < 3/2`，从而

\[
4-2e^2\ge\frac1k-\frac1{16k^2},\qquad
4-e(2e+a)\ge\frac9{16k},\qquad
4(2e+a)\le\frac{49}{4}.
\]

于是严格得到

\[
\boxed{F_k(X_k)=U_k(X_k)-\frac{e_k}{4}(3+q(X_k))
\ge\frac{9}{3136\,k^3}>0.}
\]

这给出了**所有偶数 `k>=4` 的显式非局部、纯有理严格正缺口证书**。这里的有理性指 `a` 和正缺口下界有理；矩阵条目可取高斯有理数 `Q(i)`。

V57 Hessian 发现的唯一正手征方向不仅仅是无穷小数值信号，而能够沿显式有理幅度真正违反整个偶数 `k` 的切平面不等式。

**边界说明**：不能把此反例直接套到 `k=5` 的 ququart 原问题。奇数 `k` 的最小不可约 Clifford 表示没有独立的、与全部 `k` 个生成元同时反对易的手征矩阵。这正是两类情况的关键区别。
