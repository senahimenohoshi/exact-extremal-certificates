# Bell A V26–V29 新增研究归档

本档案仅保存继 V25 之后的新证明和证书，不重复打包 V1–V25 的大体积旧文件。

## 最重要的新发现

**ADE 完整根系 Gram 关联的最小单向经典消息种类数完全分类：**

- A1：1；A2–A15：2；A16 及以上：3。
- D4–D9：2；D10 及以上：3。
- E6：2；E7、E8：3。

正交直和推论：可约的有限单根长度根系最少消息数等于各不可约分支中最大的消息数，因而仍不超过三种。

此外，求得 **E8 完整一比特经典 Bell 最优值 1753**，因此对角保持噪声阈值为 **1633/1680**。E7/E8 均找到三消息策略，经 Weyl 群平均无需额外混合即可精确重构目标关联。

### 文件

- `V26_V29_THEOREMS.md`：完整数学证明、参数定义及证据边界。
- `WITNESSES.json`：A15、D9、E7、E8 的全部新增有限顶点/排列见证。
- `verify_new.py`：独立整数/有理数核对，包含 E7 3969、E8 14400、A15 14400 个关联条目，有限 Dn 三消息期望检查；仅标准库。
- `verify_symbolic.py`：使用 SymPy 精确证明 A_n 三消息期望闭式及正因式分解、D_n 连续积分；可选独立核验。
- `PUBLICATION_AND_D4.md`：论文路线、PRL/PRA/npj 定位和物理 d=4 完整问题分析。
- `VERIFICATION.log` / `SYMBOLIC_VERIFICATION.log`：实际复跑结果。
- `D_FINITE_GAPS.json`：D4–D23 的完整严格有理数差值。

### 复算

```bash
python3 verify_new.py
python3 verify_symbolic.py  # 需要 sympy
```

必须连同先前的 `V25_THEOREM.md` 阅读：其中包含用来从单个 Bell 得分转化为整个 Gram 关联可模拟性的 Weyl-zonotope 完备判别定理。此处不宣称已经完成 Lean 内核形式化，也不宣称已经完成系统性文献优先性审计。当前计算检查及人类数学证明与同行审阅是不同阶段。
