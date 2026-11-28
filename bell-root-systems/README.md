# Exact One-Bit Classical Bell Bounds for Root Systems ($D_n$, $A_{n-1}$, $B_n$, and $E_7$)

This module consolidates our exact finite certificates, four-partite hypermatching reduction, spherical-rank asymptotics, crossover theorems, and spectral correlation rigidity for Gram-type correlation Bell matrices of crystallographic root systems.

## Main Results

### 1. Orbit-Lattice Defect Theorem & 26 Exact $D_n$ Bounds + Exact $E_7$ Bound ($563$)
For any centrally symmetric root zonotope $Z = \sum_i [-r_i, r_i]$ whose vertices form a single orthogonal orbit of common squared norm $H$, lifting $2\max(|a|,|b|) = |a+b| + |a-b|$ and replacing $\sqrt{2}$ by any rational convergent $b/a$ yields
$$L_{1\mathrm{bit}}(M) \le \frac{(2a^2 + b^2)H - \Delta_{a,b}}{2\gamma ab}, \qquad \Delta_{a,b} = \min_{U \in \mathcal{V}+\mathcal{V}} \|aU - b v_0\|^2.$$

- **Exceptional $E_7$ (63 directions):** Using $(a,b) = (5,7)$ and the uniform mod-4 coordinate coset ($u_i \equiv 0$ or $2 \pmod 4$) gives $\Delta_{5,7} \ge 248$ modulo $20$, closing the single remaining integer gap $564$ from Márton et al. (*npj Quantum Information* 10, 79, 2024) and proving **$L_{1\mathrm{bit}}(E_7) = 563$** (`lean/E7Certificate.lean`, `scripts/check_bell.py`).
- **Type $D_n$ (26 exact dimensions):** Combining the lattice-defect upper bound with signed-permutation witnesses (discovered via a lossless four-partite hypermatching reduction with nonnegative edge excess) proves exact one-bit optima for **all $4 \le n \le 27$**, plus **$n = 31$ and $n = 32$** (`scripts/verify_dn.py`, `scripts/verify_dn_v4.py`), including $D_{10} = FR_{10} = 805$.
- **Honest open cases:** $D_{28} \in [19598, 19599]$, $D_{29} \in [21815, 21816]$, and $D_{30} \in [24194, 24195]$ remain verified 1-unit open intervals (`scripts/verify_dn_open.py`).
- **Where the $563$ value is used downstream:** the $E_7$ one-bit bound feeds the support-criticality line in [`../bell-rank-dichotomy/e7-deletion-criticality-v19/`](../bell-rank-dichotomy/e7-deletion-criticality-v19/), [`../bell-rank-dichotomy/e7-onebit-simulation-v20/`](../bell-rank-dichotomy/e7-onebit-simulation-v20/), and [`../bell-rank-dichotomy/e7-noise-threshold-v21/`](../bell-rank-dichotomy/e7-noise-threshold-v21/). Those packages are built to stand **without** it: V19/V20 use only explicit strategies and a universal quantum upper bound, and V21 certifies the interval $\eta_* \in [125/126,\,564/567]$ from the 2024 bound plus integrality — reaching $563/567$ requires accepting the argument on this page.

### 2. Three Infinite Root Families: Universal $3/(2\sqrt{2})$ Ratio & Sharp Crossovers
Sampling $n$ i.i.d. uniform points on $S^2$ and evaluating exact signed/centered rank cross-moments proves explicit $O(n^2)$-tight two-sided bounds for all three infinite families:

| Root family | Exact quantum $Q_F(n)$ | Asymptotic $Q_F/L_F$ | Limiting critical visibility $\eta_c$ | Sharp crossover ($Q > L$) | Certificate |
|---|---|---:|---:|---|---|
| **$D_n$** | $n(n-1)^2$ | $3/(2\sqrt{2})$ | $2\sqrt{2}/3 \approx 0.9428$ | **$n = 10$** ($Q_9 = L_9 = 576$) | `verify_dn.py` |
| **$A_{n-1}$** | $n^2(n-1)/4$ | $3/(2\sqrt{2})$ | $2\sqrt{2}/3 \approx 0.9428$ | **$n = 17$** ($A_{16}$; $Q_{16} = L_{16} = 960$) | `verify_typeA.py` |
| **Normalized $B_n$** | $n^3$ | $3/(2\sqrt{2})$ | $2\sqrt{2}/3 \approx 0.9428$ | **$n = 10$** ($\mathbb{Z}[\sqrt{2}]$ defect: $780 + \frac{311}{2}\sqrt{2} < 1000$) | `verify_typeB10.py` |

### 3. Spectral Sum-of-Squares & Correlation Rigidity
For all three families ($M = RR^{\mathsf T} = \lambda P$),
$$Q - \operatorname{tr}(U^{\mathsf T} M V) = \frac{\lambda}{2}\bigl(\|(I-P)U\|_F^2 + \|(I-P)V\|_F^2 + \|P(U-V)\|_F^2\bigr),$$
forcing $UU^{\mathsf T} = VV^{\mathsf T} = UV^{\mathsf T} = M$ at optimality and establishing minimal real-vector dimensions $n-1$, $n$, and $n$ for saturating the unbounded quantum optimum of $A_{n-1}$, $D_n$, and normalized $B_n$, respectively.

## Files & Reproducing

- [`paper.tex`](./paper.tex) — Complete consolidated manuscript (three classical families + $E_7$).
- [`lean/E7Certificate.lean`](./lean/E7Certificate.lean) — Lean 4.19.0 + Mathlib v4.19.0 formal certificate for $E_7 = 563$ (zero `sorry`, standard axioms only).
- [`scripts/`](./scripts/) — 6 standalone Python 3 stdlib exact integer / $\mathbb{Z}[\sqrt{2}]$ verification scripts.
- [`verification.txt`](./verification.txt) — Lean 4.19.0 axiom audit and captured Python outputs.

```bash
# Exact integer & Z[sqrt(2)] verification (Python 3 stdlib only)
python3 scripts/check_bell.py
python3 scripts/verify_dn.py
python3 scripts/verify_dn_v4.py
python3 scripts/verify_dn_open.py
python3 scripts/verify_typeA.py
python3 scripts/verify_typeB10.py

# Lean 4 verification (from a Mathlib v4.19.0 checkout with cache)
lake env lean /absolute/path/to/bell-root-systems/lean/E7Certificate.lean
```
