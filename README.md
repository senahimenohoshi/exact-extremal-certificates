# Exact Extremal Certificates

**Closing Continuous-to-Discrete Gaps in Quantum Information and Chemical Graph Theory with Lean 4 & Exact Arithmetic**

[![Python Verification](https://github.com/senahimenohoshi/exact-extremal-certificates/actions/workflows/verify-python.yml/badge.svg)](https://github.com/senahimenohoshi/exact-extremal-certificates/actions/workflows/verify-python.yml)
[![Lean 4.19.0](https://img.shields.io/badge/Lean-4.19.0%20%7C%20Mathlib%20v4.19.0-blue)](https://lean-lang.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)

Continuous relaxations and $n \to \infty$ asymptotics routinely carry an extremal problem to within a fraction of a unit of the truth—only to leave a stubborn final integer gap or finite-size rounding shift. This repository brings together **two self-contained, publication-ready manuscripts** and their **machine-checked Lean 4 / Python certificates** where discrete lattice geometry closes those continuous-to-discrete gaps completely:

---

## Overview of Results

### 1. Quantum Information: Exact One-Bit Classical Bounds for $E_7$ ($563$) and $FR_{10}$ ($805$)
📁 Directory: [`bell-e7-fr10/`](./bell-e7-fr10/) · 📄 Manuscript: [`bell-e7-fr10/paper.tex`](./bell-e7-fr10/paper.tex)

- **Problem:** Márton, Bene, and Vértesi (*Platonic Bell inequalities*, [arXiv:2308.10771](https://arxiv.org/abs/2308.10771)) showed that for the 63-direction $E_7$ correlation Bell inequality, the local bound is $399$, the continuous Cauchy–Schwarz one-bit upper bound is $399\sqrt{2} \approx 564.27$, and a deterministic one-bit strategy attains $563$—leaving open the single integer gap **$564$**. The analogous 90-direction $D_{10}$ inequality ($FR_{10}$) has local bound $570$ and Cauchy–Schwarz bound $570\sqrt{2} \approx 806.10$.
- **Result:** We prove the exact one-bit classical bounds
  $$L_{1\text{-bit}}(E_7) = 563, \qquad L_{1\text{-bit}}(FR_{10}) = 805.$$
- **Key Idea:** Rewrite $2\max(|a|,|b|) = |a+b|+|a-b|$ to lift the score to a bilinear optimization over four vertices of the root zonotope, use Weyl-chamber gallery transitivity to put all vertices in a single orthogonal orbit, and replace $\sqrt{2}$ in the Cauchy–Schwarz defect by its rational convergent $7/5$. Evaluating $\|5(S+T)-7P\|^2 + \|5(S-T)-7Q\|^2$ modulo $20$ (for $E_7$, uniform mod-4 coordinate parity gives gap $248+248=496 > 336$) and modulo $5$ (for $FR_{10}$, gap $40+40=80 > 20$) eliminates $564$ and $806$ by pure integer arithmetic.
- **Machine Verification:** [`E7Certificate.lean`](./bell-e7-fr10/lean/E7Certificate.lean) verifies the defect identity, modular gap ($248$), upper bound $F \le 563$, and explicit 63-root witness achieving $563$ in Lean 4.19.0; [`check_bell.py`](./bell-e7-fr10/scripts/check_bell.py) verifies all root reflections, mod-8 integrality, and witnesses for both $E_7$ and $FR_{10}$.

---

### 2. Chemical Graph Theory: Ten-Carbon Periodicity of Extremal Alkane Skeletons & Sharp Finite-Size Threshold for Modified Total $\sigma$-Irregularity
📁 Directory: [`alkane-trees-sigma/`](./alkane-trees-sigma/) · 📄 Manuscript: [`alkane-trees-sigma/paper.tex`](./alkane-trees-sigma/paper.tex)

Studying the modified total $\sigma$-irregularity $F_p(G) = \sum_{\{v,w\}\subset V(G)} |d(v)-d(w)|^p$ on chemical graphs ($\Delta(G) \le 4$), we prove two exact finite-size theorems:

1. **Ten-Carbon Periodicity Theorem for Alkane Skeletons (Chemical Trees):**
   For every $n = 10q + r \ge 2$ ($0 \le r < 10$), the unique degree multiplicity vector maximizing $F_{1/n}$ among all chemical trees of order $n$ is
   $$(x_1, x_2, x_3, x_4) = (4q + k_r,\; 3q + r + 2 - 2k_r,\; 2q + k_r - 2,\; q), \qquad (k_0,\dots,k_9) = (1,1,2,2,2,3,3,3,4,4).$$
   - Increasing $n$ by $10$ adds exactly $(4,3,2,1)$, so every maximizer has $\lfloor n/10\rfloor$ quaternary carbons.
   - Handshaking diagonalization reduces the objective to finding the nearest point of a **2D same-parity lattice**, certified across all $n \ge 2$ (including the infinite tail) by **13 rational interval boxes** verified by Lean kernel reduction ([`Carbon.lean`](./alkane-trees-sigma/lean/Carbon.lean), [`Cells.lean`](./alkane-trees-sigma/lean/Cells.lean), [`check.py`](./alkane-trees-sigma/scripts/check.py)).
   - Includes a 10-carbon leaf-attachment growth operator and a generating-function proof that exactly **$17$ of the $75$ decane skeletons** are extremal, independently checked through $n=13$ by canonical tree enumeration ([`isomers.py`](./alkane-trees-sigma/scripts/isomers.py)).

2. **Sharp Finite-Size Threshold $c_n$ & End-to-End Lean Counterexample to Dimitrov et al. (2026) Theorem 2.2:**
   For connected chemical graphs of order $n = 4k \ge 8$ at $p = c/n$, Dimitrov et al. (*Discrete Mathematics Letters* 18, 2026, [doi:10.47443/dml.2026.041](https://doi.org/10.47443/dml.2026.041)) used the $n \to \infty$ rounding limit to propose the uniform threshold $c < 4/\log 3 \approx 3.6410$ for balanced multiplicities $(k,k,k,k)$.
   - We prove the exact finite-size threshold $c_n = n t_n$, where $(3/2)^{t_n} - (1/2)^{t_n} = 4/(n+2)$, show via an integral representation $I(t)=\int_{-\log 2}^{\log(3/2)} e^{tx}\,dx$ that $c_n$ increases strictly to $4/\log 3$, and determine the sharp uniform open interval $(0, c_8)$ with **$c_8 \approx 3.05477642$**.
   - At $n=8, c=16/5 < 4/\log 3$, [`EightVertices.lean`](./alkane-trees-sigma/lean/EightVertices.lean) provides a **complete, zero-gap end-to-end Lean 4 formalization** of two concrete 8-vertex connected chemical graphs proving $F_{2/5}(G_{\text{balanced}}) + \frac{1}{12} < F_{2/5}(G_{\text{competitor}})$.

---

## Verification Boundary & Academic Integrity

Every Lean 4 file in this repository was verified with **Lean 4.19.0** and **Mathlib v4.19.0** (`c44e0c8ee63ca166450922a373c7409c5d26b00b`) with **zero `sorry`**, **zero custom axioms**, and **zero `native_decide`** (all theorems depend strictly on `[propext, Classical.choice, Quot.sound]`). We state clearly which parts are machine-checked and which parts live in the prose manuscripts:

| Result | Formalized in Lean 4 | Checked in Python (exact int / `Fraction`) | Proved in Prose (`paper.tex`) |
|---|---|---|---|
| **$E_7$ 1-bit Bell bound ($563$)** | Defect identity, mod-20 gap ($248$), $F \le 563$, 63-root witness (`E7Certificate.lean`) | All $63\times 126$ root reflections, mod-8 divisibility, gap & witness (`check_bell.py`) | Zonotope 4-vertex lifting, Weyl-chamber gallery transitivity, mod-8 & mod-4 lemmas |
| **$FR_{10}$ 1-bit Bell bound ($805$)** | — | 90-root signed-permutation witness ($805$) & mod-5 gap ($40$) (`check_bell.py`) | Full proof via $W(D_{10})$ & $7/5$ defect |
| **Alkane 10-carbon periodicity** | Handshaking diagonalization, parity-lattice Voronoi lemma (`Carbon.lean`), 13 rational boxes (`Cells.lean`) | 13 rational boxes + $\log 2, \log 3$ series (`check.py`), exhaustive isomer check $n\le 13$ (`isomers.py`) | Real-series enclosures for $(b^t-1)/t$, Prüfer realizability, growth operator & decane GF |
| **Dimitrov et al. Thm 2.2 threshold & 8-vertex erratum** | **Complete end-to-end proof** of 8-vertex counterexample: simplicity, connectivity, $\Delta\le 4$, $16/5 < 4/\log 3$, strict score gap (`EightVertices.lean`) | — | Exact finite-size threshold $c_n = n t_n$ and strict monotonicity $c_n \uparrow 4/\log 3$ |

> **Prior-work disclosure:** For unrestricted connected chemical graphs at $c=1$ ($p=1/n$), Conjecture 10 of Knor et al. (2025) for all $n \ge 7$ was previously proved and formalized in Lean by [`Aurantium-47/chemical-graph-sigma-extremizers`](https://github.com/Aurantium-47/chemical-graph-sigma-extremizers) (October 2026). This repository makes no priority claim on unrestricted $c=1$ Conjecture 10 and focuses exclusively on the independent chemical-tree (alkane) and finite-size $c_n$ threshold theorems above.

---

## Quick Reproduction

### Python (standard library only, ~2 seconds)
```bash
python3 bell-e7-fr10/scripts/check_bell.py
python3 alkane-trees-sigma/scripts/check.py
python3 alkane-trees-sigma/scripts/isomers.py
```

### Lean 4 (Lean 4.19.0 + Mathlib v4.19.0)
```bash
./verify_all.sh /path/to/mathlib4-v4.19.0
```

## Repository Layout

```text
exact-extremal-certificates/
├── README.md
├── LICENSE
├── CITATION.cff
├── verify_all.sh
├── .github/workflows/verify-python.yml
├── bell-e7-fr10/
│   ├── README.md
│   ├── paper.tex
│   ├── verification.txt
│   ├── lean/E7Certificate.lean
│   └── scripts/check_bell.py
└── alkane-trees-sigma/
    ├── README.md
    ├── paper.tex
    ├── verification.txt
    ├── lean/
    │   ├── Carbon.lean
    │   ├── Cells.lean
    │   └── EightVertices.lean
    └── scripts/
        ├── check.py
        └── isomers.py
```

## Citation

If you use these proofs, Lean certificates, or scripts, please cite this repository via [`CITATION.cff`](./CITATION.cff).
