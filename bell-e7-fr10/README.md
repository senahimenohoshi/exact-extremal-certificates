# Exact One-Bit Classical Communication Bounds for the $E_7$ and $FR_{10}$ Bell Inequalities

This module proves the exact classical one-bit communication bounds for two root-system correlation Bell inequalities studied by Márton, Bene, and Vértesi (*Platonic Bell inequalities*, [arXiv:2308.10771](https://arxiv.org/abs/2308.10771)):

| Inequality | Root system | Directions | Local bound | Continuous CS bound | **Exact 1-bit bound (proved)** |
|---|---|---:|---:|---:|---:|
| $\mathrm{Plato}_{E_7}$ | $E_7$ | 63 | $399$ | $399\sqrt{2} \approx 564.27$ | **$563$** (closes the final gap $564$) |
| $FR_{10}$ | $D_{10}$ | 90 | $570$ | $570\sqrt{2} \approx 806.10$ | **$805$** (closes the final gap $806$) |

## The Story in Four Steps

1. **Four-vertex linearization.** Using $2\max(|a|,|b|) = |a+b|+|a-b|$, the one-bit Bell score $F(S,T) = \frac{1}{\lambda}\sum_{R\in\Phi^+} \max(|R\cdot S|, |R\cdot T|)$ lifts to a separately affine optimization over four points of the root zonotope $Z$:
   $$2\lambda F = \max_{P,Q,S,T \in \operatorname{ext}(Z)} \bigl(P\cdot(S+T) + Q\cdot(S-T)\bigr).$$
2. **Single Weyl orbit.** Every vertex of $Z$ corresponds to a Weyl chamber; any two chambers are connected by a finite gallery of single-wall crossings (avoiding codimension-2 intersections of root hyperplanes), and each wall crossing acts by a root reflection $s_R \in W(\Phi)$. Hence all vertices lie in $W(\Phi)\cdot B$ and share the same norm $\|B\|^2$.
3. **Integrality & congruence class.**
   - For $E_7$ ($\lambda=8$), the base vertex $B = (-19,-15,-11,-7,-3,1,5,49)$ has $\|B\|^2 = 3192$, $B\cdot R \equiv 0 \pmod 8$ for every root $R$, and every vertex has all coordinates uniformly $\equiv 1$ or $\equiv 3 \pmod 4$. Therefore $F \in \mathbb{Z}$, and for any $g \in W(E_7)$, $g(S\pm T)$ has all coordinates uniformly $\equiv 0$ or $\equiv 2 \pmod 4$.
   - For $FR_{10}$ ($\lambda=2$, unit coordinates), the base vertex is $B_0 = \sqrt{2}(0,1,\dots,9)$ with $\|B_0\|^2 = 570$, every vertex is $\sqrt{2}$ times a signed permutation of $(0,\dots,9)$, and $F \in \mathbb{Z}$.
4. **Replacing $\sqrt{2}$ by $7/5$ turns the defect into a modular lower bound.**
   Define $D(x,y) = \|5x - 7y\|^2$. Rotating $P$ and $Q$ independently to the base vertex via $W(\Phi)$:
   - **$E_7$:** $D(S+T,P) + D(S-T,Q) = 198\times 3192 - 1120 F$. Each term is $\ge 248$ by taking centered residues mod $20$ (both $c=0$ and $c=2$ give $248$). Hence $496 \le 632016 - 1120 F$, ruling out $F \ge 564$ (which leaves at most $336 < 496$). The witness pair $S=B$, $T=(-39,9,21,13,-15,-3,25,-11)$ achieves $563$.
   - **$FR_{10}$:** $D(S_0+T_0,P_0) + D(S_0-T_0,Q_0) = 198\times 570 - 140 F$. Each term is $\ge 2\sum_{j=0}^9 \operatorname{dist}(7j, 5\mathbb{Z})^2 = 40$. Hence $80 \le 112860 - 140 F$, ruling out $F \ge 806$ (which leaves at most $20 < 80$). The witness pair $s=(0,1,2,3,4,5,6,7,8,9)$, $t=(9,2,8,-1,7,-5,6,0,-3,-4)$ achieves $805$.

## Files & Verification Boundary

- [`paper.tex`](./paper.tex) — Complete self-contained LaTeX preprint including the full Weyl-chamber gallery proof, mod-8 integrality proof, and both theorems.
- [`lean/E7Certificate.lean`](./lean/E7Certificate.lean) — Lean 4.19.0 + Mathlib v4.19.0 formal verification of `E7Bell.energy_identity`, `E7Bell.even_class_gap`, `E7Bell.score_le_563`, and `E7Bell.witness` (zero `sorry`, standard axioms only).
- [`scripts/check_bell.py`](./scripts/check_bell.py) — Python standard-library exact integer checker for all 63 $E_7$ root reflections, mod-8 divisibility, modular gaps, and witnesses for both $E_7$ (563) and $FR_{10}$ (805).
- [`verification.txt`](./verification.txt) — Recorded Lean 4.19.0 axiom audit and Python output.

**Explicit verification boundary:** Lean checks the $E_7$ arithmetic defect identity, the mod-20 lower bound ($248$), the implication $F \le 563$, and the explicit 63-root witness achieving $563$. The zonotope four-vertex linearization, Weyl-chamber gallery transitivity, and the $FR_{10}$ derivation are proved in [`paper.tex`](./paper.tex) and cross-checked in [`scripts/check_bell.py`](./scripts/check_bell.py).

## Reproducing

```bash
# Exact integer verification (Python 3 stdlib only)
python3 scripts/check_bell.py

# Lean 4 verification (from a Mathlib v4.19.0 checkout with cache)
lake env lean /absolute/path/to/bell-e7-fr10/lean/E7Certificate.lean
```
