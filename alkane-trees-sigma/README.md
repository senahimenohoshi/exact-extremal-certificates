# Ten-Carbon Periodicity of Extremal Alkane Skeletons & Sharp Finite-Size Threshold for Modified Total $\sigma$-Irregularity

This module presents two exact finite-size extremal results for the modified total $\sigma$-irregularity
$$F_p(G) = \sum_{\{v,w\} \subset V(G)} |d(v)-d(w)|^p$$
on chemical graphs (connected simple graphs with $\Delta(G) \le 4$).

## Main Results

### 1. Ten-Carbon Periodicity Theorem for Alkane Skeletons (Chemical Trees)
Among all chemical trees (hydrogen-suppressed alkane carbon skeletons) of order $n = 10q + r \ge 2$ ($0 \le r < 10$), the unique maximizing degree multiplicity vector of $F_{1/n}$ is
$$(x_1, x_2, x_3, x_4) = (4q + k_r,\; 3q + r + 2 - 2k_r,\; 2q + k_r - 2,\; q),$$
where $(k_0, \dots, k_9) = (1, 1, 2, 2, 2, 3, 3, 3, 4, 4)$.

- **Exact 10-carbon recurrence:** Increasing the carbon count by $10$ adds exactly $(4, 3, 2, 1)$ to $(x_1, x_2, x_3, x_4)$, so every maximizer has exactly $\lfloor n/10 \rfloor$ quaternary carbons (first appearing at decane, $n=10$).
- **Proof technique:** Using the handshaking identity $a+2b+3c+4d=2n-2$, we diagonalize $4F_{1/n}$ in symmetric/antisymmetric coordinates $(s,z) = (x_1+x_4, x_1-x_4)$, reducing maximization to finding the unique nearest point of the 2D same-parity lattice $s \equiv z \pmod 2$. All $n \ge 2$ (including the infinite tail) are certified uniformly by **13 rational interval boxes** (10 infinite residue intervals $0 \le 1/n \le 1/m_r$ plus singletons $n \in \{2, 4, 11\}$) with slack $> 1/50$.
- **Growth operator & decane isomer count:** Attaching a 10-carbon branched motif to any leaf preserves extremality. For decane ($n=10$), the generating function $[z^3]\frac{1}{(1-z)^3(1-z^2)^2(1-z^3)} = 17$ counts the exact number of maximizing constitutional isomers out of $75$ (verified through $n=13$ by canonical unrooted tree enumeration in `scripts/isomers.py`).

### 2. Sharp Finite-Size Threshold $c_n$ & Machine-Checked 8-Vertex Erratum to Dimitrov et al. (2026) Theorem 2.2
Dimitrov, Filipovski, Knor, and Škrekovski (*Discrete Mathematics Letters* 18, 2026, [doi:10.47443/dml.2026.041](https://doi.org/10.47443/dml.2026.041)) stated in Theorem 2.2 that for connected chemical graphs of order $n=4k \ge 8$ and $p = c/n$, balanced degree multiplicities $(k,k,k,k)$ are optimal for all $0 \le c < 4/\log 3 \approx 3.6410$.

We prove the **exact finite-size threshold**: letting $h(t) = (3/2)^t - (1/2)^t$ and $h(t_n) = 4/(n+2)$, balanced multiplicities uniquely maximize $F_{c/n}$ in multiplicity space for $c < c_n = n t_n$, tie with $(k+1,k-1,k-1,k+1)$ at $c = c_n$, and lose for $c > c_n$. Furthermore, $c_n$ is strictly increasing with $\lim_{n\to\infty} c_n = 4/\log 3$, so the sharp uniform open interval valid for all $n=4k \ge 8$ is $(0, c_8)$ where
$$c_8 = 8 t_8 \approx 3.05477642, \qquad h(t_8) = \frac{2}{5}.$$

At $n=8$ and $c=16/5 = 3.2 < 4/\log 3$ ($p = 2/5$), two concrete connected chemical graphs—one balanced $(2,2,2,2)$ and one competitor $(3,1,1,3)$—satisfy $F_{2/5}(G_{\text{comp}}) > F_{2/5}(G_{\text{bal}}) + \frac{1}{12}$. This entire counterexample (connectivity, $\Delta \le 4$, parameter validity $16/5 < 4/\log 3$, and the strict score inequality) is **end-to-end formalized with zero gaps in Lean 4** (`lean/EightVertices.lean`).

> **Literature note on Conjecture 10 ($c=1$, unrestricted chemical graphs):** Conjecture 10 of Knor et al. (2025) for all $n \ge 7$ in unrestricted chemical graphs was proved and formalized in Lean by [`Aurantium-47/chemical-graph-sigma-extremizers`](https://github.com/Aurantium-47/chemical-graph-sigma-extremizers) (Oct 2026). This repository explicitly credits that prior work and focuses exclusively on our two independent results: the **chemical tree (alkane) 10-carbon periodicity theorem** and the **sharp finite-size threshold $c_n$ / 8-vertex erratum** for general $c = np$.

## Files & Verification Boundary

- [`paper.tex`](./paper.tex) — Revised, self-contained LaTeX preprint covering both main theorems.
- [`lean/Carbon.lean`](./lean/Carbon.lean) — Lean 4.19.0 proof of `Carbon.diagonal` and `Carbon.parity_voronoi`.
- [`lean/Cells.lean`](./lean/Cells.lean) — Lean 4.19.0 kernel-reduced verification of all 13 rational interval boxes (`CarbonCells.thirteen_boxes`).
- [`lean/EightVertices.lean`](./lean/EightVertices.lean) — End-to-end zero-gap Lean 4.19.0 formalization of the 8-vertex counterexample to Dimitrov et al. (2026) Theorem 2.2.
- [`scripts/check.py`](./scripts/check.py) — Exact rational interval verifier (Python 3 stdlib only).
- [`scripts/isomers.py`](./scripts/isomers.py) — Independent unlabelled chemical-tree enumeration through $n=13$ with exact integer root brackets.
- [`verification.txt`](./verification.txt) — Recorded Lean 4.19.0 axiom audit and Python outputs.

**Explicit verification boundary:** `EightVertices.lean` is completely end-to-end formalized in Lean 4. For the alkane 10-carbon theorem, Lean checks the quadratic diagonalization, the strict parity-lattice Voronoi lemma, and the 13 rational box comparisons; the Taylor enclosures for $\log 2, \log 3$, Prüfer-word realizability, and the analytic monotonicity proof of $c_n$ are proved in [`paper.tex`](./paper.tex).

## Reproducing

```bash
# Python 3 stdlib verification (assertions enabled)
python3 scripts/check.py
python3 scripts/isomers.py

# Lean 4 verification (from a Mathlib v4.19.0 checkout with cache)
lake env lean /absolute/path/to/alkane-trees-sigma/lean/Carbon.lean
lake env lean /absolute/path/to/alkane-trees-sigma/lean/Cells.lean
lake env lean /absolute/path/to/alkane-trees-sigma/lean/EightVertices.lean
```
