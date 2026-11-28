#!/usr/bin/env python3
"""Build complete lossless research snapshot and focused source/certificate bundle.
Only reads files under /mnt/data; does not execute untrusted research scripts.
"""
from __future__ import annotations
import os, sys, csv, json, hashlib, shutil, zipfile, collections, datetime
from pathlib import Path
from io import StringIO
ROOT=Path('/mnt/data')
WORK=ROOT/'bell_archive_work'
INDEX=WORK/'index'
INDEX.mkdir(parents=True, exist_ok=True)
FULL=ROOT/'Bell_A_全版本_完整研究归档_V1-V8_20261127.zip'
CORE=ROOT/'Bell_A_论文源码代码证书_精简归档_V1-V8_20261127.zip'
rootfiles=[]
for p in ROOT.rglob('*'):
    if not p.is_file() or p.is_symlink(): continue
    rel=p.relative_to(ROOT)
    if p==FULL or p==CORE or rel.parts[0] == WORK.name or rel.parts[0].startswith('user-'): continue
    rootfiles.append((p,rel))
rootfiles.sort(key=lambda x:str(x[1]))

def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for c in iter(lambda:f.read(1024*1024),b''): h.update(c)
    return h.hexdigest()

rows=[]
for f,rel in rootfiles:
    ext=f.suffix.lower() or '(none)'
    category=('original_zip' if ext=='.zip' else 'working_copy')
    rows.append(dict(kind=category,path=str(rel),size_bytes=f.stat().st_size,sha256=sha256(f),extension=ext,archive_path=('02_旧版原始ZIP/' if category=='original_zip' else '01_原始工作区/')+str(rel)))

hash_groups=collections.defaultdict(list)
for row in rows: hash_groups[row['sha256']].append(row['path'])
dupl=[v for v in hash_groups.values() if len(v)>1]

with (INDEX/'FILE_MANIFEST_SHA256.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['kind','path','archive_path','extension','size_bytes','sha256']);w.writeheader();w.writerows(rows)
(INDEX/'SHA256SUMS.txt').write_text(''.join(f"{r['sha256']}  {r['archive_path']}\n" for r in rows),encoding='utf-8')
(INDEX/'DUPLICATE_CONTENT_GROUPS.json').write_text(json.dumps({'groups':dupl,'group_count':len(dupl)},ensure_ascii=False,indent=2),encoding='utf-8')
ext_counts=dict(collections.Counter(r['extension'] for r in rows))
summary={'source_file_count':len(rows),'source_bytes':sum(r['size_bytes'] for r in rows),'old_zip_count':sum(r['kind']=='original_zip' for r in rows),'extensions':ext_counts,'duplicate_hash_groups':len(dupl),'test_count':len(list((WORK/'test_logs').glob('*.log'))),'note':'Archive reproduces all accessible unique source-path files under /mnt/data, except duplicate UI cached copies with user-specific directory IDs.'}
(INDEX/'ARCHIVE_STATS.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf-8')

readme=f'''# Bell A 全版本研究档案 V1–V8（2026-11-27）

这是**文件快照**与复算材料集合，不是已经通过同行评审的论文，也不是模型历史聊天记录的完整导出。

## 先看什么

1. `03_目录与研究记录/研究脉络_发现与未解问题.md`：V1–V8 主要结果、适用范围、遗留问题。
2. `03_目录与研究记录/验证方法和边界.md`：程序验证与数学证明的界限。
3. `03_目录与研究记录/FILE_MANIFEST_SHA256.csv`：每一个文件的大小、路径和 SHA-256。
4. `04_本次复跑日志/`：本次实际重新运行的验证器输出及退出码。
5. `01_原始工作区/`：逐路径保存工作目录中可访问的程序、研究稿、图、编译产物、候选数据；不覆盖旧版。
6. `02_旧版原始ZIP/`：用户上传的两轮原始研究材料及各轮旧版 ZIP，原样保存。

**本次清点**：原始文件 {len(rows)} 个；历史 ZIP {summary['old_zip_count']} 个；原始文件总计 {summary['source_bytes']:,} 字节（包括重复版本与备份）。

`Bell_A_论文源码代码证书_精简归档_V1-V8_20261127.zip` 为另一个便于跨机器接手的轻量包，只选研究稿、源代码、文本记录、JSON/NPZ 和主要 PDF，不含渲染缓存、编译日志及旧压缩包。若要完整保留研究现场，请以**本 ZIP** 为准。

## 目录与溯源

- `bell_advance/`：Bell V1–V4 的初稿、多根系证明、整数证书、超图匹配、搜索代码，包含初始两轮研究的独立副本。
- `bell_v5/`：科学资源、实验可见度与关联稳定性。
- `bell_v6/`：固定 8 维的量子策略、见证与无限复制证书。
- `bell_v7/`：六维实向量与五维障碍、矩阵变分、优化工具。
- `bell_v8/`：五维门槛进一步收紧、任意 Schmidt 态的矩阵化简。
- `review_20261127/` 与原始 `两轮研究成果.zip`：原始跨领域数学题（还包含化学树、Riesz 链、Lean 等非 Bell 材料），为完整性保留。
- 根目录 `.npz` 和 `.py`：早期低维、量子态或随机搜索中间数据，**不是严格最优性证明**。

本档案保存完整可访问的旧版工作文件，不自动纠正原稿中的公式、术语、历史猜测、未解区间；版本间冲突必须以具体证书和独立数学证明核对。原文件的二进制编译产物、LaTeX build 日志和截图保存在全量版中，不必用于复现。

## 完整性说明

自动上传/UI 暂存路径 `user-.../` 中的图像经识别为工作目录下渲染文件的镜像，不作为新的研究成果独立打包，避免把用户标识混入公开的文件路径。除此之外，从本次可访问的 `/mnt/data` 原始工作区收集全部常规文件（不包含此归档程序自身生成的 ZIP）。

压缩包不包括未存盘的聊天内部推理、未开放的云端数据、未获得的外部论文全文，不能据此认为这些材料已经完成文献优先权审计。
'''
(INDEX/'README_开始这里.md').write_text(readme,encoding='utf-8')

history='''# Bell A 研究线完整脉络（基于本次可访问文件及本会话说明）

以下为研究产出与主张的**追踪索引**；即使验证程序通过，也不意味着完整定理已完成同行评审、无漏洞或具有明确学术优先权。

## 原始两轮成果（Bell 之外也保留）
- 最初研究：E₇ / FR10 的一比特经典界证书，化学树顶点度数指标十碳递推、八顶点反例、交替链 Riesz 结论及 Lean 代码。早期研究中的部分结论经讨论可能与公开文献直接重合，因此原始资料须归档但不自动视为原创。
- 源材料：`两轮研究成果.zip`、`review_20261127/`、`bell_advance/crossfield_20261127/`、`bell_advance/chemical_trees_20261127/`。

## Bell 各轮
- **V1** (`Root_Bell_Manuscript_Draft`)：Dₙ 格点上界和 D₄–D₁₈ 的有限维证书；E₇、FR10 证明迁移。初始 `verify_dn.py`。
- **V2** (`Root_Bell_Three_Families_V2`)：D、A、归一化 B 三族的球面随机秩构造与渐近。保存旧稿供比较。
- **V3** (`Root_Bell_Three_Families_V3`)：三个家族的交叉维数；A 家族排列优化；B₁₀ 的 Z[√2] 证书；关联刚性/SOS 候选定理。
- **V4** (`Root_Bell_Three_Families_V4`)：四分部带符号排列/超图匹配的精确转换；D₁₉–D₂₇、D₃₁–D₃₂ 新增整数证书。D₂₈ [19598,19599]，D₂₉ [21815,21816]，D₃₀ [24194,24195] 尚未闭合（按所保存版本）。
- **V5** (`Root_Bell_Three_Families_V5`)：精确量子最优关联的 Clifford 表示资源、统一可见度 η 的分离阈值、量子关联扰动界、独立采样的保守充分样本数与 Science/PRA/JPA 定位。
- **V6** (`V6_fixed_dimension_note`)：局域 d=8（Clifford 实向量 k=7）对 Dₙ 的可行构造；n≥13 无噪声分离，n≥20 在 η=399/400 的统一衰减模型下分离，采用 JSON 整数见证及余数多项式证书。该结论不是 d=8 最优值。
- **V7** (`V7_rank_threshold_note`)：k=5 实向量渐近障碍；k=6 在 n≥20 存在分离；最大纠缠态的 Schatten-1 矩阵变分式。**不等同于一般局域 Hilbert d=4 量子策略不可能分离**。
- **V8** (`V8_stability_and_general_state`)：将 k≤5 不分离的解析充分门槛由 n≥762 收紧至 n≥190；构造任意 Schmidt 系数的迹范数变分式。D₁₉ 的 k=6 最好搜索候选仍低于经典界，仅为数值记录。

## 公开的研究边界／待解问题
1. 任意局域 Hilbert 空间维数 d=4 的 Bell 最优值是否可超过一比特经典界：**未解决**；任意 Schmidt 态变分表达式不是对最优值的闭式解。
2. D₂₈、D₂₉、D₃₀ 的整数最优值仍是各差 1 的严格区间（见 V4 的 open checker），未发现全局最优见证或否定证书。
3. k=5 是否可在较小 n 分离、k=6 在 D₁₉ 是否可分离、固定局域维数策略的真正最优性：尚未证明。
4. 三根系的普适结构、球面距离极值、量子关联刚性与矩阵变分的文献先例还需逐篇审计；Tsirelson–Clifford、Toner–Bacon、球面距离能量、线性/多维指派等属于已知工具。
5. 本轮重新运行的脚本检验了数值与有限证书，但没有使用 Lean 或其他形式证明器覆盖整套 V1–V8 解析数学推导；证明审计与同行评审仍待完成。

## 投稿定位（仅为研究计划）
- 理论数学物理主线：Journal of Physics A 或 Journal of Mathematical Physics。
- 如能得到固定 d=4 的严格维数受限结论以及显著物理优势：再考虑 Physical Review A。
- 暂无支持 Science 主刊级实际实验/物理突破的结果。
'''
(INDEX/'研究脉络_发现与未解问题.md').write_text(history,encoding='utf-8')

log_status=(WORK/'test_logs'/'STATUS.csv').read_text(encoding='utf-8') if (WORK/'test_logs'/'STATUS.csv').exists() else ''
verification=f'''# 重新验证及其边界

本次在独立目录下运行了以下现存 Python 脚本（未修改原始程序）并保存每次 stdout/stderr 和退出码。所有标记为 0 的执行均成功退出，但运行成功不等同于整个论文或一般解析定理已被形式证明。

`工作区/` 中包括解析证明 LaTeX、严格整数证书与仅供候选搜索的数值程序。需将三类证据分开：
- **闭合的有限证书**：程序复核整数上界与显式下界见证；若证明其 Bell 约化的数学推导正确，则可作为严格结果。
- **无限家族的证书**：程序检查余数类的整数多项式系数；还依赖从问题到多项式的解析恒等式成立。
- **优化搜索和 NPZ 候选**：记录可行策略、未找到反例或局部最优；不能推出全局不可能性。

## 脚本退出码（0=成功）
```
{log_status.strip()}
```

本次特别保留以下未解区间及命名限制：
- `D28 ∈ [19598,19599]`、`D29 ∈ [21815,21816]`、`D30 ∈ [24194,24195]` 均未闭合；
- `rank k=5` 是**实向量关联维数**，不是对所有 Hilbert d=4 系统的维数证明；
- V6/V7 的 8 维局域策略是达到某个量子下界，不是计算出量子最优值；
- V8 的非最大纠缠态 toy cross-check 只是构造不等式方向检查（日志中 quotient 与 explicit score 并不要求数值相等）。

可以复制源代码与见证到同一目录，使用 README 给出的命令逐项复现。如论文推导修改，所有证书与日志需要重新审计，不可因为旧文件名或同样的数值就认定证明仍成立。
'''
(INDEX/'验证方法和边界.md').write_text(verification,encoding='utf-8')

# Store the exact archiving recipe as documentation.
shutil.copy2(__file__,INDEX/'build_archive.py')
idxfiles=sorted(p for p in INDEX.iterdir() if p.is_file())
logs=sorted(p for p in (WORK/'test_logs').iterdir() if p.is_file())
all_additions=[]
for p, rel in rootfiles:
    all_additions.append((p,('02_旧版原始ZIP/' if p.suffix.lower()=='.zip' else '01_原始工作区/')+str(rel)))
all_additions += [(p,'03_目录与研究记录/'+p.name) for p in idxfiles]
all_additions += [(p,'04_本次复跑日志/'+p.name) for p in logs]

def build_zip(path, items):
    with zipfile.ZipFile(path,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7,allowZip64=True) as z:
        for p, arcn in items:
            z.write(p, arcname='Bell_A_研究档案/'+arcn)
    with zipfile.ZipFile(path,'r') as z:
        names=z.namelist()
        assert len(names)==len(set(names))
        corrupt=z.testzip()
        assert corrupt is None, f'CRC error: {corrupt}'
        assert len(names)==len(items)
    return path.stat().st_size,len(items)

fullsize,full_count=build_zip(FULL,all_additions)
# Focused bundle preserves sources, witnesses, original texts, papers, and curated manifest/logs.
source_suffixes={'.py','.tex','.cpp','.c','.cc','.h','.lean','.json','.md','.txt','.csv','.sh','.npz','.pdf','.toml','.yaml','.yml','.bib','.rst'}
coreitems=[]
for p,rel in rootfiles:
    if p.suffix.lower() not in source_suffixes: continue
    # omit intermediate PDF text dumps, keep if plain text; true original content retained
    coreitems.append((p,'01_原始工作区/'+str(rel)))
coreitems += [(p,'03_目录与研究记录/'+p.name) for p in idxfiles]
coreitems += [(p,'04_本次复跑日志/'+p.name) for p in logs]
coresize,corecount=build_zip(CORE,coreitems)
print(json.dumps({'full_path':str(FULL),'full_archive_entries':full_count,'full_size_bytes':fullsize,'core_path':str(CORE),'core_archive_entries':corecount,'core_size_bytes':coresize,'input_files':len(rows),'historical_zips':summary['old_zip_count'],'test_logs':summary['test_count']},ensure_ascii=False,indent=2))
