# $D_{12}$: 17 Rational Intervals Close the Schmidt-Number-$\le 3$ Case (V14)

V13 left $D_{12}$ open because its variance-interval argument was too weak. V14 adds a **pair-sum projection bound** that does not assume equal vector lengths and closes the case with 17 abutting rational intervals.

## Result

For the standard $D_{12}$ positive-root Gram matrix, let $p_i = \|b_i\|^2/H$ with $H = \sum_i \|b_i\|^2$ and $v = \sum_i (p_i - 1/12)^2$. Projecting the deviation onto two coordinates and using the weighted Welch potential together with strong concavity of the square root gives
$$p_i + p_j \;\le\; \frac16 + \sqrt{\frac{5v}{3}},$$
which yields the V14 deficit function $g_{12}(v)$. Seventeen abutting exact rational intervals certify
$$g_{12}(v) > \frac{9}{20} \quad\text{for all } v, \qquad\text{hence}\qquad
Q_{D_{12}}(\mathrm{SN}\le3) \;\le\; V_5(D_{12}) \;\le\; \frac12\Bigl(11\sqrt{24}-\frac{9}{20}\Bigr)^2 \approx 1427.85130155 \;<\; 1430 .$$
And $1430 = L_{1\mathrm{bit}}(D_{12}) < 1452 = Q_{\text{unrestricted}}(D_{12})$.

- Every interval endpoint and every lower bound is an **exact fraction**; no floating-point comparison decides anything. The tightest certified bound over the 17 intervals is $9462500000000000/21027021782842159$.
- The original V4 explicit classical permutation and lattice upper bound for $D_{12}$ are recomputed by the same independent program and again give $1430$.

## Why it matters, and what it does not do

Together with V13's $D_{10}, D_{11}$ and V10+V13's $n \ge 20$, the consecutive closed range becomes $D_{10}$–$D_{12}$. For $D_{12}$ (132 inputs per party) the uniform-correlation visibility needed to cross the one-bit bound is $\eta > 1430/1452 \approx 98.4848\%$ — looser than $D_{10}$'s $99.3827\%$, at the price of far more settings.

**Not** established here: $\mathrm{SN}\le3$ impossibility for $D_{13}$–$D_{19}$ (the single-variable pair-sum bound is genuinely insufficient for $D_{13}$; treating a failed search as impossibility would be wrong), and anything about general $d=4$ local dimension.

## Files

| Path | Content |
|---|---|
| `V14_D12_rank5_note.tex` | 2-page note: pair-sum bound, deficit function, 17-interval certificate |
| `verify_d12_compact.py` | **Stdlib.** Interval coverage, the certified upper bound, and the exact $L_{12}=1430$ witness + lattice upper certificate |

```bash
python3 verify_d12_compact.py
```

> **Prior art, stated plainly.** Márton et al., *npj Quantum Information* **10**, 79 (2024), DOI 10.1038/s41534-024-00874-1 (original $E_7$/FR10 root-system construction and the one-bit comparison; FR10's 805 is a heuristic candidate there, with upper bound 806). Briët, de Oliveira Filho, Vallentin, *Theory of Computing* **10**, 77–105 (2014) (rank-constrained Grothendieck/PSD optimisation). Sidajaya, Scarani, *Physical Review A* **109**, 062408 (2024) (separations with fewer settings — so no minimal-setting claim may be made). Schmidt-number and device-independent dimension witnessing are established subjects; the term itself is not original. What a targeted search did **not** find is the specific combination "$D_{12}$ pair-sum length-difference bound + 17 rational intervals + classical-bound comparison"; absence of a precedent is not a priority claim. These results are self-consistent derivations with exact certificates, not externally refereed theorems.
