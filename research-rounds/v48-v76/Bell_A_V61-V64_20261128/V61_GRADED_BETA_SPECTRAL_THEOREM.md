# V61 — Clifford blade 平均反对易谱的完整 Beta 阶梯

**状态：解析定理 + 实际矩阵代数核验。原创性尚未经系统审计。**

设 Hermitian 算符 Γ₁,…,Γₖ 满足 {Γᵢ,Γⱼ}=2δᵢⱼI，k≥3。对包含 r 个不重复生成元的指标集 J，令

\[
H_J=i^{r(r-1)/2}\prod_{j\in J}\Gamma_j,\quad H_J^2=I,\quad T_J(u)=\tfrac12\{\Gamma(u),H_J\},\quad u\sim\operatorname{Unif}(S^{k-1}).
\]

定义 j=r（r 为奇数），j=k−r（r 为偶数）。则平均经验谱的概率律是

\[
\mu_j=\operatorname{Law}(\varepsilon\sqrt{B}),\qquad B\sim\operatorname{Beta}(j/2,(k-j)/2),\quad \varepsilon\in\{\pm1\}\text{ 独立公平}.
\]

对 0<j<k，其密度为

\[
\frac{|x|^{j-1}(1-x^2)^{(k-j)/2-1}}{\mathrm B(j/2,(k-j)/2)}\,1_{|x|<1}\,dx.
\]

端点 j=0 给出 δ₀，j=k 给出 (δ₋₁+δ₁)/2。对于所有 m≥1，

\[
\int x^{2m}\,d\mu_j=\frac{(j/2)_m}{(k/2)_m};\qquad\int x^{2m+1}\,d\mu_j=0.
\]

**证明：** r 奇数时 Γᵢ 与 H_J 对易当且仅当 i∈J；r 偶数时对易当且仅当 i∉J。记对易指标集 C，则 T_J(u)=Γ(u_C)H_J，故 T_J(u)²=||u_C||²I。球面坐标平方的 Dirichlet 分布保证 ||u_C||² 服从 Beta(j/2,(k−j)/2)。因为 T_J(−u)=−T_J(u)，平均谱关于零对称；偶数矩决定紧区间概率律。

**凸序升级：** 在同一个球面随机向量 u 下，R_j=(u₁²+⋯+uⱼ²)^{1/2} 非降。对于任何凸 φ，函数 r↦[φ(r)+φ(−r)]/2 非降，因此

\[\mu_0\preceq_{\rm cx}\mu_1\preceq_{\rm cx}\cdots\preceq_{\rm cx}\mu_k.\]

对于严格凸 φ，相邻不同等级严格；相应凹函数的期望反向单调。特别地，单一 blade 的迹范数径向势

\[
U_j(h)=\int\sqrt{1+h^2-2hx}\,d\mu_j(x)
\]

对任何 h>0 随 j 严格下降。四维 k=5 的 V60 两种密度分别为 j=1 和 j=3。因此这不是仅重复 V60，而是把它提升到全部生成元数量与全部 Clifford grades。

**边界：** 本定理适用于单个标准 Clifford blade 的平均谱；没有证明任意 blade 线性组合也遵循相同 Beta 混合律。核验代码 `verify_v61_v64.py` 对 k=3,…,9 全部 blade 检查了 T² 等式。
