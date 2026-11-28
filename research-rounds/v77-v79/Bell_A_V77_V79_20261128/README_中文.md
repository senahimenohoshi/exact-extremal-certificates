# Bell A 新增阶段 V77–V79（不含此前 V1–V76）

这轮最值得记录的进展，是把 V75 的锐 `liminf` 从“随机选子集存在”变成了**无需随机数、可按有限域公式生成的显式序列**。

- **V77**：定义 `T_q={x: Trace(γ_j x^5) 位掩码 < s}`，在 `(x,x³)` Sidon 图上选择密度任意逼近 `1/sqrt(107/16−4sqrt(2))` 的子集。Walsh 二次型核空间至多 16 点，得统一 `4sqrt(q)` 界，从而消除随机 Hoeffding 步骤。
- **V78**：实际生成并校验 `q=32,64,128,256,512` 的全部 Walsh 数据，得到精确有理比较。最大例有 `N=262144`、`d=504`，严格超过低一维任意分布的 BLRS 最优值 `>5e-9`。去掉固定常数列后仍有 `N=262144,d=503` 的严格见证。
- **V79**：去掉零列的矩阵恰是强度 4 的二元正交阵列，原来的投影核族可共享同一确定性显式设计。

## 仍然开放

1. 所有维数的 `lim`／`limsup`；本轮仅去随机化已有精确 `liminf`，没有宣称解决完整极限。
2. 12 点和 19 点的最小方向数临界问题。
3. 物理局域 Hilbert `d=4` 的完整 Schmidt 优化。
4. 与已有 BCH/APN/正交阵列文献的原创性边界。

## 文件

- `V77_DETERMINISTIC_SHARP_LIMINF.md` — 定理及逐项数学证明
- `V78_FINITE_EXPLICIT_CERTIFICATES.md` — 精确有限证书及构造参数
- `V79_FOUR_WISE_INDEPENDENCE_AND_KERNELS.md` — 4-wise 码与通用核推论
- `verify_v77_v79.py` — 完整自动生成、整数 Walsh、纯有理能量比较
- `VERIFY.log` — 验证程序实际运行记录
- `HIGH_IMPACT_NEXT.md` — 可能的更高层次突破路线
