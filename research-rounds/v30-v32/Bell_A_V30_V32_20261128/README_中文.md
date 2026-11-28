# Bell A · V30–V32 本轮阶段性新增成果（2026-11-28）

本包只保留 V30、V31、V32 新推导、170 个可独立验证的有限维整数见证及必要的旧 V7/V8 依赖，不重打包 V1–V29 完整档案。所有关键结论必须与其 **物理/数学优化类别** 一起引用。

## 最重要的新定理：V32

对完整 D_n 根方向 Gram Bell 泛函，令 `L_1bit(D_n)` 表示共享随机数加单向一比特的经典最优值，令 `Q_{n,k}` 表示最优化范围仅为**实单位向量维数 k** 的关联。则严格成立：

`∀n≥20: Q_{n,5} < L_1bit(D_n) < Q_{n,6}`。

也就是说，**第一个有能力违反一比特经典界的实向量维数，恰为 6**，对 n≥20 的每一个整数均成立。完整证明分为 `20≤n≤189` 的 170 个显式整数 signed permutation 见证、`n≥190` 的解析不等式、以及旧 V7 的 rank 6 无限家族证书；全部均使用任意精度整数/分数检验。首个边界 n=20 的严格差额为 `15/49`。

证明文件：`V32_RANK6_ALL_N_GE20.md`；证书：`RANK5_20_189_WITNESSES.json`；验证器：`verify_rank5_20plus.py`；V7 依赖及其有限整数数据置于 `DEPENDENCIES_V7_V8/`。

## V30：所有固定实向量秩的渐近谱

`Q_{n,k}/n³ → c_k=M_k²/2`，其中 `M_k` 是单位二阶矩概率分布的欧氏两点平均距离最大值：

- `M_1=2/sqrt(3)`；
- `M_2=pi/sqrt(6)`；
- `M_k=2^(k−1)Γ(k/2)²/(sqrt(pi)Γ(k−1/2))`，`k≥3`。

并对任意 `n≥4,k≥1` 得到双边界 `c_k n(n−1)² ≤ Q_{n,k} ≤ c_k n³`。结合经典一比特渐近常数 `2sqrt(2)/3`，临界恰位于实向量秩 5 和 6 之间。

**原创范围界定：** 最大平均欧氏距离定理及低维极值分布源于 Buja–Logan–Reeds–Shepp，*Annals of Statistics* 22 (1994) 406–438；本项目的新增工作是与 D_n 变分恒等式的结合及其 Bell 推论。尚需全球系统查新确定独立新颖性。

证明：`V30_VECTOR_RANK_SPECTRUM.md`。

## V31：任意 Schmidt 谱、任意局域物理维数 d 的渐近非交换能量归约

定义 `Λ_d` 为任意概率分布于 d×d Hermitian 矩阵的加减 Schatten-1 两点核最大平均值，二阶矩按相应 Schmidt D 加权归一化。则：

`n(n−1)² Λ_d²/2 ≤ Q_n^phys(d) ≤ n³ Λ_d²/2`，因此 `Q_n^phys(d)/n³ → Λ_d²/2`。

真正的物理 d=4 无通信模拟禁阻问题，转化为验证 `Λ_4` 与 `sqrt(4sqrt(2)/3) ≈1.3731780959` 的关系；当前已知 Clifford 5 的下界 `Λ_4≥48/35≈1.3714285714`。**尚未判定四维完整量子策略；不能声称 V32 证明了物理 d=4 no-go。**

证明：`V31_PHYSICAL_DIMENSION_CONSTANT.md`。

## 一键复核

在本目录内运行：

```bash
python3 verify_rank5_20plus.py
python3 verify_v30_v31.py
cd DEPENDENCIES_V7_V8 && python3 verify_rank6.py
```

其中 `verify_rank5_20plus.py` **不需 NumPy**，逐项验证 170 份完整证书和无限尾部的有理二次多项式。`verify_v30_v31.py` 包含关键系数的严格整数区间比较和随机矩阵恒等式数值单元测试；后者仅为单元测试，不替代数学证明。原 V7/V8 `.tex` 是完整解析证明的必要依赖（不是本轮新发明）。

运行记录在 `VERIFY_V32.log`、`VERIFY_V30_V31.log`、`V7_RANK6_DEPENDENCY_RECHECK.log`。

## 后续独立高影响力主线

1. 物理 ququart 全 Schmidt 谱的 `Λ_4` 上下界或显式非 Clifford 反例。
2. 将 V32 无限族 rank 6 准确分界写成精简论文；与 V30 的全秩渐近谱形成理论闭环。
3. 用新的最大化 / 最小化证书检查 `n<20` 是否存在更早的 rank 6 违反，以及独立的文献优先权查核。

`HIGH_IMPACT_AND_D4_NEXT.md` 给出精确投稿主张与禁止过度声明的边界。
