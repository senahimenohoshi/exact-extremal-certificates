# Three Root Families ($A_{n-1}$, $B_n$, $D_n$) & 63-Setting $E_7$ 4-Design Schmidt-Number Witnesses (V18)

This module extends the rank-5 / Schmidt-number-$\le 3$ obstruction from $D_n$ to **all three classical root families** ($A_{n-1}$, unit-normalized $B_n$, $D_n$) without gaps from their exact quantum-over-one-bit crossover dimensions onward, and proves a sharp **spherical 4-design rank-5 and rank-6 obstruction** for the 63-setting $E_7$ Bell inequality.

## Main Results

| Root family | Settings / party | Proven gap-free range of $Q_{\mathrm{SN}\le 3} < L_{1\mathrm{bit}} < Q$ | Exact certificate structure |
|---|---:|---|---|
| **$A_{n-1}$** | $n(n-1)/2$ | **All $n \ge 17$** | 328 static integer permutations ($n=17\text{--}344$) + Pell-rational tail ($n\ge 345$) via `verify_v18.py` |
| **Normalized $B_n$** | $n^2$ | **All $n \ge 10$** | 156 static $\mathbb{Q}(\sqrt{2})$ signed permutations ($n=10\text{--}165$) + Pell-rational tail ($n\ge 166$) via `verify_v18.py` |
| **$E_7$** | **63** | **$Q_{\mathrm{SN}\le 3} \le (\sqrt{567}-\frac{1}{5})^2 \approx 557.515 < 563 = L_{1\mathrm{bit}} < 567 = Q$** | 210-monomial symbolic 4-design identity + 80 rational $\lambda$-intervals (`verify_E7_4design.py`) |

### Highlight: Exact Vector-Rank Threshold for $E_7$ (63 Settings)
Using the exact 4-design identity $\sum_{r\in E_7^+} (r\cdot x)^4 = 192\|x\|^4$ ($\sum x_i = 0$) and the exact square-root tangent remainder:
- **Rank $\le 5$ (and all $\mathrm{SN}\le 3$ states):** $\mathcal{V}_5(E_7) \le (\sqrt{567}-\frac{1}{5})^2 \approx 557.5153 < 563$ (80 exact rational intervals; also an interval-free 2-case proof gives $(\sqrt{567}-\frac{1}{8})^2 \approx 561.06 < 563$).
- **Rank $\le 6$:** $\mathcal{V}_6(E_7) \le (\sqrt{567}-\frac{19}{200})^2 \approx 562.48 < 563$ (100 exact rational intervals).
- **Rank $7$ (local Hilbert dimension $d=8$):** Attains $Q(E_7) = 567 > 563$. Thus **real-vector rank $7$ is both necessary and sufficient** to beat $L_{1\mathrm{bit}}(E_7) = 563$.
- Under uniform visibility attenuation, the theoretical $\mathrm{SN}\ge 4$ threshold is $\approx 98.327\%$ (versus $\approx 99.380\%$ for $FR_{10} = D_{10}$).

## Files & Reproducing

- [`PROOF_V18.md`](./PROOF_V18.md) — Complete derivation of the $A_{n-1}$, $B_n$, and $E_7$ 4-design theorems (including the general spherical 4-design lemma).
- [`V17_FINITE_ATOM_LEMMA.md`](./V17_FINITE_ATOM_LEMMA.md) — Proof of the finite-atom projection/CDF discrepancy correction $\mathfrak{D}(\mu,\sigma) \ge \frac{16}{27N^2}$.
- [`A_17_to_344_witnesses.json`](./A_17_to_344_witnesses.json) & [`B_10_to_165_witnesses.json`](./B_10_to_165_witnesses.json) — 484 static exact witnesses.
- [`verify_v18.py`](./verify_v18.py) & [`verify_crossroot_tail.py`](./verify_crossroot_tail.py) — Python 3 stdlib exact integer / $\mathbb{Q}(\sqrt{2})$ / Pell-rational verifiers.
- [`verify_E7_4design.py`](./verify_E7_4design.py) — Exact 210-coefficient SymPy 4-design identity + rational spectral interval verifier.
- [`verify_E7_statistics.py`](./verify_E7_statistics.py) — Exact $63\times 63$ Gram entry counts and visibility/Hoeffding comparison.
- [`verification.txt`](./verification.txt) — Captured verification outputs.

```bash
python3 verify_v18.py                # Python 3 stdlib only
python3 verify_crossroot_tail.py     # Python 3 stdlib only
python3 verify_E7_4design.py         # Requires sympy for the 210-term symbolic identity
python3 verify_E7_statistics.py      # Python 3 stdlib only
```

> **Scope boundary:** Proving $\mathcal{V}_5(M) < L_{1\mathrm{bit}}(M)$ excludes all bipartite states with Schmidt number $\le 3$ (via the PSD $2d-1$ comparison theorem), and proving $\mathcal{V}_6(E_7) < 563$ rules out rank-$\le 6$ real-vector strategies; neither is a general impossibility proof for arbitrary local Hilbert dimension $d=4$ quantum strategies.
