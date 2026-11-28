# V24 新增：D_n 一比特最优值的渐近定理

本轮在 V23 完整关联可模拟性推广的基础上，进一步闭合了一个**无限维数极限定理**。

对于 D_n 根系 Gram Bell 泛函，前期资料已有的 Cauchy 上界为 `L_n <= 2*sqrt(2)*N_n`。V24 新构造了来自 **S² 球面均匀分布的秩次配对（spherical quantile coupling）**，严格证明这一上界是渐近可达到的：

`lim_{n->infty} L_n/(2*sqrt(2)*N_n) = 1`。

因此，对角始终为 1、非对角按 beta 缩放的 D_n 量子关联，单向一比特模拟精确临界值满足

`lim_{n->infty} beta_n = 2*sqrt(2)/3 ≈ 0.94280904158`。

这不是数值拟合。`V24_PROOF.md` 给出完整的概率法证明与 DKW 有限 n 误差界；`spherical_quantile.py` 生成有效的具体整数见证，`verify_v24_finite.py` 独立检查见证分数与原 Bell 式相等。**尚没有 Lean 内核形式化，也未完成全球首创性审计。**

执行：

```bash
python spherical_quantile.py
python verify_v24_finite.py
```
