# V69 — 最大实互无偏基簇的子序列极限常数 1.042241...

状态：严格解析存在性 + 已发表的最大实 MUB 构造。不同于 V68 的全维度 limsup，本结果是沿 d=4^r 的 liminf / 子序列上界。

设 d=4^r (r→∞)。已知在 R^d 中存在 `g=d/2+1` 个两两实互无偏正交基（Kerdock 构造）。同一簇中不同基的任意两个基向量满足 `|u·v|²=1/d`，所以此类配对能量精确为

```
f_d = sqrt(1+sqrt(1−1/d)).
```

选 m 个正交基，划分为不同的 MUB 簇，每簇至多 g 个基。各簇整体以相互独立的 Haar 正交变换随机旋转。簇大小为 `g_1,...,g_q`，`sum g_j=m`。同簇、异基的有序基对共有 `sum_j g_j(g_j−1)`；其他异基对的期望能量为 e_d。因此精确公式为

```
E[E_md] = (1−1/m)e_d + B_d/m
        + [sum_j g_j(g_j−1)/m²] * (f_d−e_d).         (2)
```

由于 `f_d>e_d`（严格 Jensen 不等式），在簇数给定且每簇容量≤g时，(2) 的簇配置最优化就是最大化平方和 `sum_j g_j²`，故应先填满簇，再使用余数簇。

取 `m=ceil(αd)`，其中 `1<α<3/2`。对充分大 d 取两簇各 `g=d/2+1` 个基，第三簇填满剩余 `m−2g` 个基（若整数边界差 2 不影响极限），则

```
(sum_j g_j(g_j−1))/d² → 1/2+(α−1)².
```

并且

```
f_d−e_d = (5√2/64)/d² + O(d⁻³).
```

结合 V68 得到

```
E[E_md]−e_(d−1) = (√2/8d²) * H(α)/α² + O(d⁻³),
H(α) = α² − (7−4√2)α + (5/8)[1/2+(α−1)²]
     = (13/8)α² − (33/4−4√2)α + 15/16.
```

注意 `7−4√2+5/4=33/4−4√2`。方程 H(α)=0 在 (1,3/2) 中具有唯一根

```
α* = (4/13)[ 33/4−4√2 + sqrt((33/4−4√2)²−195/32) ]
   = 1.042241099822979...
```

对所有 `α>α*` 且 α<3/2，H(α)>0；于是沿 `k=4^r−1` 的子序列，N_min(k)≤α(k+1)²+o(k²)。因此

```
liminf_(k→∞) N_min(k)/k² ≤ α* =1.0422410998...
```

结合 V67 对所有 k 的严格下界

```
1.0306457505... ≤ liminf N_min(k)/k² ≤1.0422410998...
```

这个区间相对差约 1.1%。不能据此断言普通所有整数维度的 limsup 也为 α*。

**已知前人构造引用：** 
- P. J. Cameron, J.-M. Goethals, J. J. Seidel 类实 MUB／Kerdock 构造，见 [On the equivalence between real mutually unbiased bases and a certain class of association schemes](https://doi.org/10.1016/j.ejc.2009.11.014) 对 d=4^r 的说明。
- BLRS (1994) 的最优连续距离能量：[Inequalities and Positive-Definite Functions Arising from a Problem in Multidimensional Scaling](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Positive-definite-functions.pdf)。

实际公式检查、d=4 显式三 MUB 验证、d=16 至4096 的有限维阈值计算见 `verify_v68_v69_analytic.py`。本阶段没有声称 MUB 构造本身是新的。
