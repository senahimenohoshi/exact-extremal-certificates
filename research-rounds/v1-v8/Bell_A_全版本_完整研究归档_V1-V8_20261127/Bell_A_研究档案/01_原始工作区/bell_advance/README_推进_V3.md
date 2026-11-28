# Bell 根系数学迁移：三族严格界与临界维数（V3）

本研究包在 2026-11-27 的 E7 / FR10 / D4–D18 材料基础上继续推导。**V3 是研究初稿和可复算证书，不代表同行评审通过或确认全球首次发现。**

## 核心新结果（均附可阅读证明）

1. **通用四顶点约化与有理格点缺口**：标准 D_n Gram 矩阵，n=4..18 均有精确一比特经典界。与原材料一致：39,84,155,256,395,576,805,1088,1430,1837,2315,2870,3506,4230,5047。
2. **三个无限家族的球面秩构造及渐近精确界**：A_(n−1)、D_n、单位归一化根方向的 B_n。利用 S² 的均匀投影和精确符号相关期望，构造一比特可行策略，证明三族的 Cauchy 上界与真值误差 O(n²)。三族 `Q_n/L_n` 均趋向 `3/(2 sqrt(2)) ≈ 1.06066017`。
3. **A_(n−1) 的精确临界维数 n=17**：n=3..18 精确一比特经典界；其中 n=9 用全部 9! 排列整数穷举，其他维数均有有理整数上界与见证。n=16 时 Q=L=960；全部 n>=17 时 Q>L。
4. **单位归一化 B_n 的精确临界维数 n=10**：n=1 时 Q=L，n=2..9 均有代数数精确可行见证使 L>Q。B10 使用 Z[sqrt(2)] 坐标缺口证书证明：`L_B(10) <= 780 + 311 sqrt(2)/2 < 1000 = Q_B(10)`。更短的独立论证只用 j=2,7,9 三个坐标即可给出 `L_B(10)<=464 + 379 sqrt(2)<1000`。
5. **量子关联刚性**：三个家族最大量子值所对应的相关矩阵唯一；同时获得精确平方和亏损恒等式。仅为实向量关联唯一性，**并未**宣称完整设备自检验。
6. **潜在物理含义**：统一衰减系数下的根方向量子关联相对于一比特经典界的渐近临界可见度为 `2 sqrt(2)/3 ≈ 94.2809%`。

## 使用文件

- `Root_Bell_Three_Families_V3.pdf`：11页英文研究稿，含完整数学推导与证明边界。
- `Root_Bell_Three_Families_V3.tex`：可编辑 LaTeX。
- `verify_dn.py`：全部 D4-D18 的整数证明证书。
- `verify_typeA.py`：A2-A17 对应 n=3..18 精确证明证书，n=9 使用全排列穷举。
- `verify_typeB10.py`：使用纯整数对表示 Q(sqrt(2))，计算十个坐标最小缺口与三坐标简证，验证 B1-B9 精确见证与 B10 严格分离。
- `spherical_lower.py`, `spherical_typeA.py`, `spherical_typeB.py`：三家族球面采样示例（**仅为演示，不是渐近定理的证明**）。
- `exact_typeA_small.cpp`: 小维度全排列程序。
- `anneal_typeA.cpp`, `anneal_typeB.cpp`, `anneal.cpp`：启发式发现程序（不承担严格证明）。

## 复核命令

```bash
python3 verify_dn.py
python3 verify_typeA.py
python3 verify_typeB10.py
python3 spherical_lower.py
python3 spherical_typeA.py
python3 spherical_typeB.py
pdflatex -interaction=nonstopmode Root_Bell_Three_Families_V3.tex
pdflatex -interaction=nonstopmode Root_Bell_Three_Families_V3.tex
```

三个严格验证程序只用 Python 标准库，无第三方依赖。原文通用/概率证明属于纸笔数学推导，并非 Lean 核内验证。

## 仍未解决的事项

- D19、D20 目前分别有显式下界 5963、6984 与有理格点上界 5964、6985，最后一分尚未严格排除。奇偶耦合的最小费用匹配松弛未改善这两个上界。
- B10 的**精确** L_B(10) 未求出；现有结果已经严格解决量子优势起始维数。
- 当前数学结果还未做同行专家独立证明复核，也没有完成对所有相关预印本的穷尽式优先权审计，尤其需留意排列优化、有限维量子关联、根系 Bell 工作。
- 未重新编译整篇的 Lean 形式化；此前存档只有原 E7 相关的有限整数证书。

## 参考框架

- P. C. Fishburn and J. A. Reeds, SIAM J. Discrete Math. 7 (1994) 48–56. DOI 10.1137/S0895480191219350。早已研究根构造相关的经典/量子常数，**不可当作新发现**。
- I. Márton et al., npj Quantum Information (2024). DOI 10.1038/s41534-024-00874-1。已给出 FR10=805 的启发式值及量子优势，本文提升为严格界及扩展到家族。
- M. Winter, Discrete Comput. Geom. (2021). DOI 10.1007/s00454-021-00303-6。根系与轨道置换多面体理论已知。
