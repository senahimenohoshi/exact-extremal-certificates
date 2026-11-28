# Bell 根系精确界：2026-11-27 当轮推进包

## 本轮经过数学推导与整数复算的结果

研究对象：标准 $D_n$ 根系 $\{e_i+e_j,e_j-e_i:0\le i<j<n\}$ 的 Gram 型相关 Bell 矩阵 $M_{rr'}=(r\cdot r')/2$，Alice 向 Bob 发送一比特的确定性经典策略；共享随机数不增加最优值。

1. **一般轨道—格点定理**：只要根向量生成的 Zonotope 顶点构成有限正交群的单个轨道，就可通过根系顶点长度和格点平方距离 $\Delta_{a,b}$ 给出一比特 Bell 界的显式上界（详见稿件 Proposition 2）。
2. **$D_n$ 格点上界**：设 $N_n=n(n-1)(2n-1)/6$、$\delta_{a,b}(n)=\sum_{j=0}^{n-1}\min_{k\in\mathbb Z}(ak-bj)^2$，则对任意正整数 $a,b$，有

   $$L_n\le\left\lfloor\frac{(2a^2+b^2)N_n-\delta_{a,b}(n)}{ab}\right\rfloor.$$

3. **闭合的精确界**：$n=4,\ldots,18$ 全部找到匹配的策略与上界：`39, 84, 155, 256, 395, 576, 805, 1088, 1430, 1837, 2315, 2870, 3506, 4230, 5047`。
4. **量子最优值和严格临界维数**：$Q_n=n(n-1)^2$；$4\le n\le9$ 时 $Q_n\le L_n$，其中 $Q_9=L_9=576$；全部 $n\ge10$ 时 $Q_n>L_n$。这个临界性仅属于本标准 $D_n$ Gram 矩阵族，并不能推广到任意 Bell 场景。
5. **原 E7 论证的纳入**：原包中的 E7 $563$ 最优值来自同一种平方距离排除法，但使用更精细的同余类（模 4）。没有把 E7/FR10 两个已出现的数值当作新发现。

## 文件用途

- `Root_Bell_Manuscript_Draft.pdf`：六页英文数学稿，含完整 $D_n$ 定理、人类可读证明、15 组上下界证书、量子最优界、格点迁移命题和 E7 连接。
- `Root_Bell_Manuscript_Draft.tex`：LaTeX 可编辑源文件，可用 `pdflatex` 编译。
- `verify_dn.py`：**证明验证核心**；仅依赖 Python 3 标准库，对每个维数检查候选向量确实为带符号排列、直接求一比特 Bell 策略值、检查有理整数上界与其相等、复核量子阈值。
- `anneal.cpp`：用于探索候选排列的随机搜索源代码；**不是证明**，发表时可列为 discovery code，不需要运行它才能复验证明。

## 复算命令

```bash
python3 verify_dn.py
# 最后一行预期：PASS: all n=4..18 tight integer certificates, witnesses, and quantum threshold.

# 选做：复现随机搜索（运行结果与随机种子有关）
g++ -O3 -std=c++17 anneal.cpp -o anneal
./anneal 12 100 20000

# 排版
pdflatex Root_Bell_Manuscript_Draft.tex
pdflatex Root_Bell_Manuscript_Draft.tex
```

## 优先权与证据边界（投稿前必须保留）

- E7 的数值 563、FR10 的数值 805：2024 年 Márton 等在 *npj Quantum Information* 已用启发式策略得到。本轮原始成果与本次推广证明的是严格最优性。引用：DOI 10.1038/s41534-024-00874-1。
- 根系—置换多面体对应关系是成熟数学，参见 Martin Winter 2021, DOI 10.1007/s00454-021-00303-6。不可冒充创新。
- 2026-11 arXiv:2611.22893 处理的是经典**无通信 local bound**，不能误认为一比特最优界。此前是否存在 $D_4$–$D_{18}$ 个别一比特最优界仍需进一步系统核查。
- Python 成功复核的是整数见证及推导后的通式实例；全文证明目前是**纸笔推导与有限证书**，**尚未**在本环境获得端到端 Lean 形式化编译验证。
- 当前可以作为完整数学初稿，**并不等于已达到 JPA/PRA 的录用标准**。最有价值的进一步提升是强化轨道—格点定理为可推广到多个无限根系族的结论，或建立无限维数子族的显式闭式最优值。
