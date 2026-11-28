# Bell A 项目 V5 — 数学物理与实验资源审计（2026-11-27）

本研究包延续 V4 的三根系数学工作，不把已知数值、未解决区间或经典的 Clifford/Tsirelson 定理冒充原创。

## 相比 V4 新增

1. **精确量子最优值需要的局域 Hilbert 维数**：通过 V4 的量子关联唯一性证明其为暴露极点，再使用 Tsirelson–Clifford 的已知极值关联维数下界，得 A 家族 >=2^floor((n-1)/2)、D/B 家族 >=2^floor(n/2)。D/B 的标准 Clifford 实现达到此量级。只适用于精确实现 Q，不能推断一般发生违反的策略所需维数。
2. **D 家族的有限维非渐近 visibility 包络**：eta_inf+(1-eta_inf)/(n-1) <= L/Q <= eta_inf+eta_inf/(2(n-1)), eta_inf=2sqrt(2)/3。
3. **一个不依赖 D28/D29 最优值闭合的临界定理**：在全关联共同乘以 0.96 的明确模型下，D29 是 D4 起首次出现严格量子超过一比特经典最优的维数。D28: 25*19598 - 24*20412 = +62；D29: 25*21816 - 24*22736 = -264。
4. **显式稳健性定理**：对得分亏损 epsilon=Q-beta，r=sqrt(2 epsilon/(n-1)), m=n(n-1), lambda=n-1，有 ||C-M||_F <= (2lambda+sqrt(lambda)+2sqrt(m)) r +(lambda+sqrt(lambda)+1)r^2，证明使用根系二次测量的完备性。只能用于关联矩阵稳定性，不等于设备级 self-testing。
5. **重要性抽样的严格独立样本充分上界**：S=sum_ij |M_ij|=n(n-1)(2n-3)。给定理想差值 Delta=beta-L，Hoeffding 保证样本数 K >= 8S^2 log(2/delta)/Delta^2。在 D29、eta=.96、delta=.05，保守充分值为 527,829,978 次。不是最低资源需求，也不包含漏洞关闭。

## 尚未解决

- D28: [19598,19599]；D29: [21815,21816]；D30: [24194,24195]。本轮重新验证，但未闭合。四分部线性规划放松也没排除最优上界。
- 鲁棒自检验、固定局域维数下的精确量子上界、稀疏设置/随机切边后的一比特经典界，都还没有证明。
- 将其投至 Science / Science Advances 所需要的跨学科科学实证与有效的新实验协议，目前没有。

## 文件

- `Root_Bell_Three_Families_V5.pdf` / `.tex`：16 页英文 V5 工作稿；数学新定理和已有理论迁移在正文区分。
- `verify_science_v5.py`：标准库验证能见度、D28/D29 临界整数算式、矩阵系数绝对值和抽样预算。
- `verify_robust_Dn.py`：numpy 随机扰动下复核鲁棒不等式及谱平方恒等式；数值自检不代替证明。
- `verify_dn.py`, `verify_dn_v4.py`, `verify_dn_open.py`：来自 V4 的证书，须保持同一目录。

## 执行

```bash
python3 verify_dn.py
python3 verify_dn_v4.py
python3 verify_dn_open.py
python3 verify_science_v5.py
python3 verify_robust_Dn.py  # 需要 numpy
```

## 投稿方向

保持 JPA 首选、PRA 为需物理增强的冲刺。Science 主刊当前明显不合适。新增加的科学价值是严格资源/鲁棒性分析，不是更低成本的量子优势实验。
