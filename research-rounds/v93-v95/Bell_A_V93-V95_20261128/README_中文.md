# Bell A：V93–V95 连续子空间精确相变、120 点有理见证与 65/66 整数相变

本轮仅包含 V92 之后的新增研究，不重复此前 V1–V92 的大包。

## 已严格证明

**V93** — 维数 d_j≥3 的任意若干线性子空间（允许不正交、允许概率分布连续）若在总维数 Σd_j 的空间中共同优化子空间位置与分布，项目距离核 `f(z)=sqrt(1+sqrt(1-z))` 的最大能量为

`E*=sqrt(2)-[Σ_j 1/(sqrt(2)-e_(d_j))]^{-1}`。

相应最优策略是正交直和、每块球面射影均匀分布、解析唯一的块权重。对于固定 s、所有 d_j→∞ 且 Σd_j=d，精确差值满足

`lim d²(E*−e_(d−1))=sqrt(2)(31−15s)/128`。

因此连续模型 s≤2 最终确有分离，s≥3 最终严格禁止；这把 V89 的必要禁阻变为双向相变。

**V94** — 明确给出了 R^8 两个正交 4D 块内的 **120 个等权有理单位向量**，严格超过 e7=320/231。原始 12 点实 MUB 种子只用 `I_4`、`H_4/2`、`H_4 diag(-1,1,1,1)/2`，其余仅由 4 套有理 Householder 旋转产生。纯 `Fraction`/`isqrt` 程序认证

`E_120−e7 > 0.00008867085096`。

此前 V87 在不限制两块结构时已有 48 点实 8D 见证，因此本轮没有刷新无约束最小方向数；这次贡献是**用确切有限点打破两块直和禁阻猜测**。

**V95** — 在每个正交 m 维块中取 t 套完整的实最大 MUB，m=4^r，全部点等权，得到 `N=t m(m+2)`。在允许对这些 MUB 套施加不同正交旋转的框架类中，最优能量满足：

`lim m²(E*_(m,t)−e_(2m−1))=sqrt(2)/512−H/t`，`H=107sqrt(2)/128−1`。

随 m 趋于无穷，**t≤65 全部不可能，t≥66 必然存在**。临界值 `428−256sqrt(2)=65.961328...`，t=66 的正性可由整数 `256²−2×181²=14>0` 认证。该架构的方向数系数趋于 16.5，距 V89 两块通用必要下界约 16.490332 仅 0.059%。

程序还使用纯有理计算证明：m=1024、t=66 时 Haar 期望超过 `e_2047`；对全部 m≥2^20 且 m=4^r，66 复制构造存在；对 m≥2^16，65 复制或以下被 V89 硬上界排除。

## 文件入口

- `V93_EXACT_ORTHOGONAL_BLOCK_PHASE.md` — 精确最大值、等号结构、双向相变证明
- `V94_EXPLICIT_120_POINT_TWO_BLOCK_WITNESS.md` — 120 点整数反射参数、严格证书解释
- `V94_5copy_params.json` — 完整有理构造的 48 个旋转整数参数及随机搜索出处
- `search_v94_heuristic.py` — 可选的数值发现过程，**不作为数学证明**
- `verify_v93_exact_blocks.py` — V93 的 8D 可行性与 20D 严格禁阻（精确连续上界）
- `verify_v94_120.py` — **无第三方库**的全部 120 点严格能量证书
- `V94_VERIFIED_ENERGY.json` — 上述脚本自动计算的精确有理下界
- `V95_SHARP_65_66_REAL_MUB_COPY_PHASE.md` — 精确整数相变证明
- `verify_v95_phase.py` — **纯有理**的渐近阈值、有限 m=1024 和有效维数验证
- `verify_all.sh` — 一键完整复核入口
- `HIGH_IMPACT_AND_OPEN.md` — 独立高影响力候选与开放问题
- `VERIFY_ALL.log` — 两个独立验证脚本实际运行输出
- `SHA256SUMS.txt` — 内容校验清单

## 高影响力评估与下一步

目前最强的新结构结论是 V93（连续策略的可达到最优值与相变）及 V95（有限帧复制数 65/66 精确相变）。它们仍需要与现有 fusion frame、spherical design、real MUB 文献进行完整原创性审计；这里不宣称 PRL 级别已经成立。

**下一步潜在突破**：消除 V95 中「完整 MUB t 套」的架构限制，尝试对一切双块有限方向集合证明真实 sharp 系数 `107−64sqrt(2)` 可达到；或者证明非正交块没有额外资源优势。另一独立高影响力线仍是任意 Schmidt 谱、任意四维 Hermitian 测量的 Bell 优化（此轮没有解决）。

### 已知基础文献

- Buja, Logan, Reeds, Shepp (1994): https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Positive-definite-functions.pdf
- Real MUB maximality and constructions: https://arxiv.org/abs/quant-ph/0502024
- Fusion frame potential background: https://arxiv.org/abs/0811.3159
