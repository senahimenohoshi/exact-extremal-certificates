# Exact Extremal Certificates

**Closing Continuous-to-Discrete Gaps in Quantum Information and Chemical Graph Theory with Lean 4 & Exact Integer Arithmetic**

[![Python Verification](https://github.com/senahimenohoshi/exact-extremal-certificates/actions/workflows/verify-python.yml/badge.svg)](https://github.com/senahimenohoshi/exact-extremal-certificates/actions/workflows/verify-python.yml)
[![Lean 4.19.0](https://img.shields.io/badge/Lean-4.19.0%20%7C%20Mathlib%20v4.19.0-blue)](https://lean-lang.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)

Continuous relaxations and $n \to \infty$ asymptotics routinely bring an extremal problem within a hair's breadth of the truth—leaving behind a stubborn integer gap, a finite-size rounding transition, or a critical dimension threshold. This repository brings together **three consolidated, self-contained manuscripts** and their **100% reproducible Lean 4 and pure-Python exact integer/rational certificates**:

---

## Three Consolidated Manuscripts

### 1. Sharp Real-Vector Rank Dichotomy ($k_{\min} = 6$) for Type-$D_n$ Bell Inequalities
📁 [`bell-rank-dichotomy/`](./bell-rank-dichotomy/) · 📄 [`paper.tex`](./bell-rank-dichotomy/paper.tex)

- **Main Theorem (Sharp Phase Transition):** For the type-$D_n$ Gram correlation Bell family $M = RR^{\mathsf T}$ benchmarked against one bit of one-way classical communication ($L_n$):
  - **Rank $\le 5$ Obstruction ($n \ge 190$):** Using a radial-stability refinement of the 5D Euclidean distance-energy bound on $\mathbb{R}^5$, $\mathbb{E}\|X-Y\| \le \frac{48}{35} - \frac{4}{35}(1-\mathbb{E}\|X\|)$, we prove $\mathcal{Q}_{n,5} \le \frac{n}{2}(\frac{48n}{35}-1)^2$ ($n\ge 9$) and hence $\mathcal{Q}_{n,k} < L_n$ for every $k \le 5$ and every $n \ge 190$.
  - **Rank $= 6$ Sufficiency ($n \ge 20$):** Uniform-$S^5$ sampling proves violation analytically for $n \ge 54$; eight exact integer witnesses ($20\le n\le 27$) plus a single $28\times 6$ integer seed certified by **28 strictly positive integer quartics** prove $\mathcal{Q}_{n,6} > L_n$ for **all $n \ge 20$**.
  - **Dichotomy:** For every $n \ge 190$, the minimum real-vector rank beating one bit of communication for $D_n$ is **precisely $k_{\min} = 6$** (Clifford local dimension $d = 8$).
  - **Finite Rank-5 / Schmidt-Number-$\le 3$ Certificates ($D_{13}, D_{14}, D_{15}$):** [`bell-rank-dichotomy/finite-rank5-d13-d15/`](./bell-rank-dichotomy/finite-rank5-d13-d15/) certifies $\mathcal{Q}_{n,5} < L_n$ (and hence $Q_n(\mathrm{SN}\le 3) < L_n$) for $D_{13}$ (14 rational intervals), $D_{14}$ (60 rational intervals), and $D_{15}$ (1,707 exact rational rectangles audited across 61 $x$-slabs via weighted Jensen + rank-5 spectral + fourth-order angular deficits).
  - **Gap-Free $A_{n-1}$ ($n\ge 17$), $B_n$ ($n\ge 10$), and 63-Setting $E_7$ 4-Design Witnesses (V18):** [`bell-rank-dichotomy/three-families-and-e7-v18/`](./bell-rank-dichotomy/three-families-and-e7-v18/) extends $Q_{\mathrm{SN}\le 3} < L_{1\mathrm{bit}} < Q$ to all $A_{n-1}$ ($n\ge 17$, 328 static permutations + $n\ge 345$ Pell tail) and all normalized $B_n$ ($n\ge 10$, 156 $\mathbb{Q}(\sqrt{2})$ signed permutations + $n\ge 166$ Pell tail), and proves via the $E_7$ spherical 4-design identity (210 quartic terms) that $\mathcal{V}_5(E_7)\le(\sqrt{567}-\frac{1}{5})^2\approx 557.515 < 563$ and $\mathcal{V}_6(E_7)\le(\sqrt{567}-\frac{19}{200})^2\approx 562.48 < 563$ (establishing rank 7 as necessary and sufficient for $E_7$, with $\mathrm{SN}\ge 4$ visibility threshold $\approx 98.33\%$).
- **Fixed Local Dimension $d=8$ Coverage & Noise Tolerance:** At rank $k=7$ (still $d=8$), eight finite integer witnesses ($13 \le n \le 20$) and a single $20\times 7$ seed certified by **20 strictly positive integer quartics** prove $\mathcal{Q}_{n,7} > L_n$ for all $n \ge 13$ and $\frac{399}{400}\mathcal{B}_n^{(8)} > L_n$ (99.75% uniform visibility) for **all $n \ge 20$**.
- **General-State Variational Outlook:** Derives the exact state-weighted Schatten-1 duality $Q_n(d)$ for arbitrary bipartite Schmidt states of local Hilbert dimension $d$, cleanly separating real-vector rank $k=5$ from the open noncommutative optimization problem $Q_n(d=4)$.

---

### 2. Exact One-Bit Classical Bell Bounds for Root Systems ($D_n$, $A_{n-1}$, $B_n$, and $E_7$)
📁 [`bell-root-systems/`](./bell-root-systems/) · 📄 [`paper.tex`](./bell-root-systems/paper.tex)

- **Orbit-Lattice Defect Theorem:** Lifts one-bit strategies to four zonotope vertices in a single Weyl orbit and replaces $\sqrt{2}$ in the Cauchy–Schwarz defect by rational convergents $b/a$, turning the gap into modular lattice residues.
- **Exact Finite Optima:**
  - **$E_7$ (63 directions):** Proves **$L_{1\mathrm{bit}}(E_7) = 563$**, closing the final integer gap $564$ left open by Márton et al. (*npj Quantum Information* 10, 79, 2024). Arithmetic upper bound and 63-root witness formally verified in Lean 4 ([`E7Certificate.lean`](./bell-root-systems/lean/E7Certificate.lean)).
  - **Type $D_n$ (26 exact dimensions):** Proves exact optima for **every $4 \le n \le 27$** (including $D_{10} = FR_{10} = 805$), plus **$n = 31$ and $n = 32$**, via a four-partite signed-permutation hypermatching equivalence with lossless edge pruning. ($D_{28}\text{--}D_{30}$ are reported transparently as verified 1-unit open intervals.)
- **Three Infinite Families & Universal $3/(2\sqrt{2})$ Ratio:** Spherical-rank couplings prove explicit $O(n^2)$-tight two-sided bounds for $D_n$, $A_{n-1}$, and unit-normalized $B_n$, showing all three share the limiting quantum-to-one-bit ratio **$3/(2\sqrt{2})$** (limiting critical visibility $2\sqrt{2}/3 \approx 0.942809$), determining all three sharp crossover dimensions (**$D_{10}$**, **$A_{16}$** at $n=17$, and **$B_{10}$** via an exact $\mathbb{Z}[\sqrt{2}]$ certificate), and establishing spectral sum-of-squares correlation rigidity.

---

### 3. Ten-Carbon Periodicity of Extremal Alkane Skeletons & Sharp Finite-Size Threshold for Modified Total $\sigma$-Irregularity
📁 [`alkane-trees-sigma/`](./alkane-trees-sigma/) · 📄 [`paper.tex`](./alkane-trees-sigma/paper.tex)

Studying $F_p(G) = \sum_{\{v,w\}\subset V(G)} |d(v)-d(w)|^p$ on chemical graphs ($\Delta(G) \le 4$):

1. **Alkane Skeletons (Chemical Trees) 10-Carbon Periodicity:** For every $n = 10q + r \ge 2$, the unique degree multiplicity vector maximizing $F_{1/n}$ is $(4q+k_r,\; 3q+r+2-2k_r,\; 2q+k_r-2,\; q)$ with $(k_0,\dots,k_9)=(1,1,2,2,2,3,3,3,4,4)$—adding $(4,3,2,1)$ every ten carbons and $\lfloor n/10\rfloor$ quaternary carbons. Certified for all $n \ge 2$ (including the infinite tail) by **13 rational interval boxes** on a 2D parity lattice in Lean 4 ([`Carbon.lean`](./alkane-trees-sigma/lean/Carbon.lean), [`Cells.lean`](./alkane-trees-sigma/lean/Cells.lean)), with a 10-carbon growth operator and generating-function enumeration of the **17 extremal decane isomers** (out of 75).
2. **Sharp Finite-Size Threshold $c_n$ & End-to-End Lean Counterexample to Dimitrov et al. (2026) Theorem 2.2:** Determines the exact threshold $c_n = nt_n$ ($(3/2)^{t_n}-(1/2)^{t_n}=4/(n+2)$), proves $c_n \uparrow 4/\log 3$ strictly, and identifies the sharp uniform infimum **$c_8 \approx 3.05477642$**. An explicit 8-vertex counterexample at $c = 16/5 < 4/\log 3$ is formalized **end-to-end with zero gaps** in Lean 4 ([`EightVertices.lean`](./alkane-trees-sigma/lean/EightVertices.lean)).

---

## Verification Boundary & Academic Integrity

Every Lean 4 file was verified with **Lean 4.19.0** and **Mathlib v4.19.0** (`c44e0c8ee63ca166450922a373c7409c5d26b00b`) with **zero `sorry`**, **zero custom axioms**, and **zero `native_decide`** (standard axioms `[propext, Classical.choice, Quot.sound]` only). Every Python verifier uses **Python 3 standard library exact integer / `Fraction` / $\mathbb{Z}[\sqrt{2}]$ arithmetic** with zero floating-point checks and zero external solvers.

| Module | Lean 4.19.0 Verified | Python Exact Verified (stdlib only) | Proved in Prose (`paper.tex`) |
|---|---|---|---|
| **[`bell-rank-dichotomy/`](./bell-rank-dichotomy/)** | — | 13 scripts + 21 JSONs: $n\ge 190$ rank-5 threshold, $D_{13}\text{--}D_{15}$ finite $\mathrm{SN}\le 3$ certificates (14 / 60 intervals & 1,707 rectangles), gap-free $A_{n-1}$ ($n\ge 17$, 328 perms) & $B_n$ ($n\ge 10$, 156 $\mathbb{Q}(\sqrt{2})$ perms) + Pell tails, $E_7$ 210-term 4-design + 80/100 intervals (SymPy), rank-6 ($n\ge 20$) & $d=8$ ($n\ge 13$) quartics | PSD Gram duality, 5D radial-stability & finite-atom projection discrepancy, 4-design tangent remainder, state-weighted Schatten-1 duality |
| **[`bell-root-systems/`](./bell-root-systems/)** | `E7Certificate.lean`: $E_7$ defect identity, mod-20 gap ($248$), $L\le 563$, 63-root witness | 6 scripts: $E_7$ reflections/mod-8, 26 exact $D_n$ ($4\le n\le 27, 31, 32$), open $D_{28}\text{--}D_{30}$, $A_2\text{--}A_{17}$ (with $9!$ check), $B_1\text{--}B_{10}$ in $\mathbb{Z}[\sqrt{2}]$ | Weyl-chamber gallery transitivity, hypermatching pruning, spherical-rank moments, spectral SOS rigidity |
| **[`alkane-trees-sigma/`](./alkane-trees-sigma/)** | `Carbon.lean` (diagonalization + Voronoi), `Cells.lean` (13 boxes), `EightVertices.lean` (**complete end-to-end 8-vertex counterexample**) | 2 scripts: 13 rational boxes (`check.py`), exhaustive isomer check through $n=13$ (`isomers.py`) | Real-series enclosures, Prüfer realizability, growth operator, decane GF, $c_n \uparrow 4/\log 3$ |

> **Explicit scope & prior-work disclosures:**
> - In `bell-rank-dichotomy/`, the $n \ge 190$ impossibility is for **real-vector rank $k \le 5$** (which includes 5-generator Clifford strategies in $d=4$), **not** general non-Clifford or partially entangled $d=4$ quantum strategies.
> - In `bell-root-systems/`, $D_{28} \in [19598, 19599]$, $D_{29} \in [21815, 21816]$, and $D_{30} \in [24194, 24195]$ are open 1-unit intervals, not claimed as exact values.
> - In `alkane-trees-sigma/`, Conjecture 10 of Knor et al. (2025) for unrestricted $c=1$ chemical graphs ($n \ge 7$) was previously proved and formalized in Lean by [`Aurantium-47/chemical-graph-sigma-extremizers`](https://github.com/Aurantium-47/chemical-graph-sigma-extremizers) (Oct 2026); this repository makes no priority claim on that case and focuses exclusively on chemical trees and the finite-size threshold $c_n$.

---

## Quick Reproduction

### Python (21 exact scripts, automated on every push via GitHub Actions; stdlib-only except `verify_E7_4design.py` which uses `sympy`)
```bash
# Paper I: Sharp real-vector rank dichotomy (D_n), D_13..D_15, A/B gap-free & E_7 4-design
python3 bell-rank-dichotomy/scripts/verify_v8.py
python3 bell-rank-dichotomy/scripts/verify_analytic_bounds.py
python3 bell-rank-dichotomy/scripts/verify_rank6.py
python3 bell-rank-dichotomy/scripts/verify_fixed_dim.py
python3 bell-rank-dichotomy/scripts/verify_infinite_d8.py
python3 bell-rank-dichotomy/scripts/verify_gaussian_projection.py
python3 bell-rank-dichotomy/finite-rank5-d13-d15/verify_v15.py
python3 bell-rank-dichotomy/finite-rank5-d13-d15/verify_d15.py
python3 bell-rank-dichotomy/finite-rank5-d13-d15/verify_d15_independent.py
python3 bell-rank-dichotomy/three-families-and-e7-v18/verify_v18.py
python3 bell-rank-dichotomy/three-families-and-e7-v18/verify_crossroot_tail.py
python3 bell-rank-dichotomy/three-families-and-e7-v18/verify_E7_4design.py
python3 bell-rank-dichotomy/three-families-and-e7-v18/verify_E7_statistics.py

# Paper II: Three root families (D_n, A_{n-1}, B_n) & E_7
python3 bell-root-systems/scripts/check_bell.py
python3 bell-root-systems/scripts/verify_dn.py
python3 bell-root-systems/scripts/verify_dn_v4.py
python3 bell-root-systems/scripts/verify_dn_open.py
python3 bell-root-systems/scripts/verify_typeA.py
python3 bell-root-systems/scripts/verify_typeB10.py

# Paper III: Alkane 10-carbon periodicity & isomers
python3 alkane-trees-sigma/scripts/check.py
python3 alkane-trees-sigma/scripts/isomers.py
```

### Lean 4 + All Python Checks Together
```bash
./verify_all.sh /path/to/mathlib4-v4.19.0
```

## Citation

If you use these manuscripts, Lean certificates, or exact integer scripts, please cite this repository via [`CITATION.cff`](./CITATION.cff).
