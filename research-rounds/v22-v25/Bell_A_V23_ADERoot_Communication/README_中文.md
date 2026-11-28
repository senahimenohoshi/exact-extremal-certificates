# V23 新增 ADE / Dn 定理与证书

- `V23_PROOF.md`：ADE 统一零比特阈值 **2/3** 的解析论证；任意固定消息数 q 的群平均 Bell 完备性；Dn 的完整关联可模拟性。
- `verify_ade_local.py`：A2–A8、D4–D10、E6、E7、E8 所有根对的局部反射群有理数检查。
- `verify_v23.py`：Dn（4–18）一比特最优分数、对角完全一致策略及有理临界值的独立整数验算，D4–D8 签名根对轨道检查。
- `V23_DN_THRESHOLDS.json`：所有有限维精确证书与策略顶点。
- `VERIFICATION.log`、`ADE_LOCAL.log`：实际运行输出。

运行：`python verify_v23.py`，`python verify_ade_local.py`。

E6 与 E8 的额外一比特结论在 V25；无穷大 Dn 的精确渐近结论在 V24。
