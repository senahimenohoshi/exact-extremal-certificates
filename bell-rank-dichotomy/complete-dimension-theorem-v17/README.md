# Finite-Atom Projection Discrepancy Closes the Entire Schmidt-Three Gap: All $n \ge 10$ (V17)

This is the round that removes the last four holes. Earlier packages closed $D_{10}$–$D_{15}$ individually with hand-built rational interval families and explicitly left $D_{16}$–$D_{19}$ open, with the honest note that *further subdivision of the same inequality cannot close them*. V17 instead strengthens the global five-dimensional bound itself, and the gap disappears for all $n$ at once — no new search, no per-$n$ case work.

## Result 1 — a stronger global bound for all $n \ge 9$

Let $R_n$ have rows the positive $D_n$ roots $(e_i \pm e_j)/\sqrt2$, $0 \le i < j < n$, and $M_n = R_nR_n^{\mathsf T}$. Let $L_n$ be the one-way one-bit classical optimum, $Q_n(\mathrm{SN}\le3)$ the supremum over bipartite states of Schmidt number at most 3 with arbitrary binary local measurements, and $V_5(n)$ the rank-five real-unit-vector Gram optimum. V13 gives $Q_n(\mathrm{SN}\le3) \le V_5(n)$, and for **every integer $n \ge 9$**
$$\boxed{\;V_5(n) \;\le\; \frac{n}{2}\left(\frac{48n}{35} - 1 - \frac{4}{27n}\right)^{2}.\;}\tag{1}$$
The improvement over V8 is the explicit finite-size correction $-4/(27n)$ inside the square: the V8 bound treated the empirical antipodal measure as if it were the uniform sphere, while (1) charges the unavoidable **finite-atom projection discrepancy**. Concretely, the projected empirical CDF of $2n$ antipodal atoms lives on the grid $\frac{1}{2n}\mathbb{Z}$, so for every direction
$$\int_{\mathbb R}\bigl(F_{\mu,\theta} - F\bigr)^2 dt \;\ge\; \frac{4}{3}\int_0^1 \operatorname{dist}\Bigl(u,\tfrac{1}{N}\mathbb{Z}\Bigr)^2 du \;=\; \frac{1}{9N^2}, \qquad N = 2n,$$
using only the semicircle density bound $f \le 3/4$. Quantifying the squared energy distance $\mathfrak D(\mu,\sigma) = 2\mathbb E\|X-Y\| - \mathbb E\|X-X'\| - e$ with $e = 48/35$ then yields (1).

## Result 2 — $D_{14}$ and $D_{15}$–$D_{19}$ are closed

| $n$ | Certified $V_5(n)$ upper bound | $L_n$ | Exact gap | Source |
|---:|---:|---:|---:|---|
| 14 | $2314.929292643\ldots$ | 2315 | $0.0707073566$ | 64 rational projection-density intervals |
| 15 | $2869.907383145\ldots$ | 2870 | $0.0926168547$ | inequality (1) |
| 16 | $3505.724162817\ldots$ | 3506 | $0.2758371826$ | (1) |
| 17 | $4229.077274399\ldots$ | 4230 | $0.9227256005$ | (1) |
| 18 | $5045.609165974\ldots$ | 5047 | $1.3908340254$ | (1) |
| 19 | $5960.962285814\ldots$ | 5964 | $3.0377141855$ | (1) |

$D_{14}$ is closed twice over: 64 positive-half rational intervals give a marginally sharper bound than (1).

## Combined conclusion

With V10's infinite one-seed certificate handling $n \ge 20$, V13 covering $D_{10}, D_{11}$, V14 covering $D_{12}$, and V15 covering $D_{13}$:
$$\boxed{\;Q_n(\mathrm{SN}\le 3) \;<\; L_n \;<\; Q_n(\text{unrestricted}) = n(n-1)^2 \qquad \text{for every integer } n \ge 10.\;}\tag{2}$$
The second inequality is the pre-existing quantum advantage of the root family. The new content is that the Schmidt-number-three obstruction now holds **without gaps for all $n \ge 10$**, replacing six separate finite certificates plus four open cases.

## Files

| Path | Content |
|---|---|
| `V17_PROOF.md` | Full derivation: dual reduction, antipodal energy identity, CDF discrepancy, (1), all attributions |
| `verify_v17.py` | **Stdlib.** $D_{14}$–$D_{19}$ exact rational checks, plus automatic re-run of all V10 residue classes |
| `run_complete_audit.py` | **Stdlib.** Runs $n = 10,11,12,13,14$ and every historically important integer certificate in order |
| `quantile_grid.py`, `verify_projection_gap.py` | Independent numeric support for the grid/discrepancy constants (not part of the proof) |
| `early/` | The earlier independent $D_{10}$–$D_{13}$ verifiers and their integer data |
| `deps/` | $D_{14}$–$D_{19}$ classical upper bounds and optimal strategies, plus the $n\ge20$ one-seed tail |
| `theory_dependencies/` | V7, V8, V10, V13, V14, V15 LaTeX sources for line-by-line review |
| `RUN_LOG.txt` | Captured run record (`COMPLETE_AUDIT.log` output is in `verification.txt`) |

```bash
python run_complete_audit.py
```

Python 3 standard library only — no NumPy, no SciPy, no optimiser, no Lean, no PDF toolchain. All runs pass.

> **Scientific boundary, restated.** (i) What is proved is a statement about Schmidt number $\le 3$; **nothing** is asserted about whether a $d = 4$ quantum system can or cannot violate the $D_n$ one-bit bound. (ii) Cramér energy distance, spherical distance energy, the Stolarsky invariance principle and quantisation error of empirical CDFs are established mathematics; the candidate contribution is the quantitative bound for this specific Bell family and the all-$n$ physical corollary, not the toolkit. (iii) `verify_v17.py` checks arithmetic, interval endpoints and the complete classical integer certificates — it does **not** replace independent line-by-line review of `V17_PROOF.md`.
