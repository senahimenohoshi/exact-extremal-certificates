# V31 — 任意物理局域维数的全态非交换矩阵能量渐近原理

状态：由 V8 的固定 Schmidt 态精确 Schatten-1 变分式推导的数学定理；任意 Hermitian 4×4 矩阵和不等 Schmidt 谱的有限样本恒等式已数值验证。**此归约本身不等于解决 ququart 的全局优化。**

## 定义与精确定理

`Q_n^phys(d)` 表示 D_n Gram Bell 泛函在本地复 Hilbert 空间 `C^d ⊗ C^d`、任意态以及二值局域量子测量下的最优值。极值可以取纯态与二值 Hermitian involutions。

记 `D=diag(λ_1,...,λ_d)`，`λ_i>0`，`sum λ_i²=1`，令 `X,Y` 为独立同分布的 d×d Hermitian 随机矩阵，定义

`kappa(X,Y)= (||X+Y||_1+||X−Y||_1)/2`，

`J_D(X)=tr(D^(−1) X D^(−1) X)`，

`Lambda_d = sup_{D, μ: E_μ J_D(X)=1} E_{X,Y iid μ} kappa(X,Y)`。

所有 supremum 允许取极限；`||.||_1` 为 Schatten trace norm。归一化后 `Lambda_d` 是有限实数。

**定理 31A：** 对每一个 `d≥1`、`n≥4`，

`(n(n−1)²/2) Lambda_d² ≤ Q_n^phys(d) ≤ (n³/2) Lambda_d²`，

特别地 `lim_{n→∞} Q_n^phys(d)/n³=Lambda_d²/2`。

**证明。** V8 已给出任意 D 上的精确变分：

`Q_n(D)=sup_{H_i=H_i†,J>0} S_1(H)²/(2J)`，

`J=sum_i J_D(H_i)`，`S_1(H)=sum_{i<j}(||H_i+H_j||_1+||H_i−H_j||_1)`。

给任意 H_i，令 `X_i=sqrt(n/J) H_i`，`μ_n=(1/n)sum_i δ_{X_i}`，则 `E_μ_n J_D(X)=1`，且由双和的对角扣除，**完全精确**地有

`S_1(H)=sqrt(J/n) [n² E_{μ_n × μ_n} κ(X,Y)−n E_{μ_n}||X||_1]`。

换言之

`S_1(H)²/(2J)=(n³/2) [E κ(X,Y)−(1/n)E||X||_1]²`。

括号中非负（因为左侧 S1≥0）。于是它不超过 `Lambda_d`，得上界。

对下界，固定任意 D 和二阶矩归一化 μ，独立取 `H_1,...,H_n~μ`。则 `E S_1=n(n−1) E κ(X,Y)` 和 `E J=n`。由 Cauchy–Schwarz 得存在一个 n 点数组使 `S_1²/(2J)≥(n(n−1)²/2)(Eκ)²`。依次对 μ、D 取上确界，即得下界。一般纯 Schmidt 谱可能秩亏，用满秩谱趋近即可；混态不能改善线性 Bell 泛函在固定测量下的纯态极值。

## V31 对 d=4 完整问题的可检验转化

一比特经典值的 V24 严格渐近常数为 `2sqrt(2)/3`。因此

`Lambda_crit=sqrt(4sqrt(2)/3)≈1.373178095938`。

- 若能证 `Lambda_4 < Lambda_crit`，则所有充分大的 n 物理 d=4 无法超过一比特 Bell 界；
- 若找到严格 `Lambda_4 > Lambda_crit` 的矩阵分布，则所有充分大的 n 物理 d=4 可超过一比特 Bell 界；
- 等号案例需另做次阶渐近分析。

Clifford 5 元 Hermitian 生成元在 d=4 且 D=I/2 上给出 `Lambda_4≥M_5=48/35≈1.371428571429`。它与 `Lambda_crit` 只差约 `0.00174952451`。因此 d=4 的关键是 *所有* 4×4 Hermitian 矩阵概率分布和所有 D 上的全局极值，而不是只优化 Clifford 五维向量。

## 补充结构与验证

- κ 对 X、Y 各自作 `X→−X` 均不变。因此将任意 μ 中心对称化不会改变目标和二阶矩，可以限制到 `μ(X)=μ(−X)` 的分布。
- 将局域小维度嵌入大维度并使用秩亏 Schmidt 极限，`Lambda_d` 对 d 非降。
- D=I_d/sqrt(d) 时 `J_D(X)=d tr(X²)`，回到 V7 的最大纠缠态公式。
- `verify_v30_v31.py` 直接构造随机 Hermitian 矩阵及不等 Schmidt 谱，将原始 pair-trace-norm 变分值与 empirical-energy 恒等式在双精度下比对；又用五个 4×4 Clifford γ 验证精确缩放因子。此代码只证明计算实现一致，不是对 `Lambda_4` 的全局最优化证明。

## 拟解决的具体数学命题

提出待证或待否的明确不等式：对任意满秩 ququart D 与任意二阶矩归一化 Hermitian 矩阵概率分布 μ，

`E κ(X,Y) < sqrt(4sqrt(2)/3)`。

**严格 '<' 的均匀间隔**才有上述无穷维禁阻含义。如果出现构造超过该常数，则给出反向突破。任何数值优化产出的矩阵概率分布，需要做有理区间算术以证明下界严格成立。
