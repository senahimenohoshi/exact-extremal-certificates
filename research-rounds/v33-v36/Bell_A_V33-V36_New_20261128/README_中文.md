# Bell A V33–V36｜2026-11-28 本轮新增数学成果

这一轮在先前 V30–V32 基础上继续推进，共形成四个独立阶段。归档**只包含本轮新增文件**与有限个必需的经典证书数据，不重复 V1–V32 全部内容。

| 阶段 | 结论 | 证据等级 |
|---|---|---|
| V33 | D10–D19 的十个严格低秩违反证书，合并 V32 推出全部 n≥13 由局域 d8 可实现违反，全部 n≥10 由局域 d16 可实现违反 | 全整数逐项证书 + 旧 V3/V4 经典上界 |
| V34 | 任何 flat-spectrum Hermitian 对合矩阵的 V8 加权 Schmidt 能量在最大纠缠态下最优；给出严格的几何平均惩罚因子 | 任意 d 的解析定理 |
| V35 | **四维 Clifford 球面与任意无迹 Hermitian 对合矩阵的精确交叉能量** `44/35+(4/35)r²`；非 Clifford 对合分布的严格一阶稳定性 | Clifford grade 分类 + 球面积分解析证明 + SymPy 精确端点核验 |
| V36 | 8 个有理 4×4 实对称对合矩阵使 Schatten-1 距离违反条件负定性，提供严格正有理数下界 | 全有理矩阵与 `isqrt` 区间证书 |

## 文件与一键验算

- `V33_FINITE_LOW_RANK.md` — 十个 D10–D19 证书和无限家族 d8/d16 推论
- `FINITERANK_WITNESSES_10_19.json` — 十个整数矩阵，配合 `verify_new.py`
- `CLASSICAL_DEPENDENCY_10_19.json` — 所需 V3/V4 经典 signed-permutation 见证，避免重打包旧版本
- `V34_SCHMIDT_FLAT_SPECTRUM.md` — 非均匀 Schmidt 的严格几何平均惩罚定理
- `V35_CLIFFORD_POTENTIAL.md` — 精确 Clifford–非 Clifford 交叉势积分
- `V36_NEGATIVE_TYPE_COUNTEREXAMPLE.md` — 八点有理矩阵严格反例
- `CND_DISCOVERY.json` — 八个有理正交旋转的全部五步参数及整数零和系数
- `verify_CND.py` — 仅 Python 标准库的严格有理区间证明
- `verify_symbolic.py` — Clifford 代数以及 44/35、48/35 两个精确积分的 SymPy 核验
- `verify_clifford.py` — d=8 的7个与 d=16 的9个生成元的精确反对易核验
- `search_candidate.py` — 可选的浮点候选搜索，不进入严格证明
- `VERIFY_ALL.log` — 本轮综合复核运行记录
- `HIGH_IMPACT_NEXT.md` — 下一步可能真正突破的方向、边界与投稿评估

复核命令（进入此目录后）：

```bash
python3 verify_new.py
python3 verify_CND.py
python3 verify_symbolic.py
python3 verify_clifford.py
```

V33、V34、V35、V36 全部是**项目内部新得到的可检查内容**，不是已确认全球原创。V34/V35 为书面解析证明（不是 Lean 核验）；V33/V36 有独立有限算术证书。物理 d=4 全局 `Λ_4` 与经典临界 `sqrt(4sqrt(2)/3)` 的比较尚未解决。
