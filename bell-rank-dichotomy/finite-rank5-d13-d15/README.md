# Finite Rank-5 & Schmidt-Number-$\le 3$ Certificates for $D_{13}$, $D_{14}$, and $D_{15}$

This subdirectory provides exact rational interval and rectangle certificates proving that for $n \in \{13, 14, 15\}$, no rank-5 real-vector strategy—and, via the PSD Schmidt-number $2d-1$ comparison theorem, no bipartite quantum state of Schmidt number at most $3$—can exceed the one-bit classical bound $L_n$ of the $D_n$ positive-root Gram Bell functional:

| $n$ | Settings / party | Certified rank-5 / $\mathrm{SN}\le 3$ upper bound | Exact one-bit $L_n$ | Unrestricted $Q_n$ | Certificate structure |
|---:|---:|---|---:|---:|---|
| **13** | 156 | $\frac{1}{2}\bigl(12\sqrt{26} - \frac{3}{5}\bigr)^2 < 1837$ | $1837$ | $1872$ | 14 exact rational intervals (`verify_v15.py`) |
| **14** | 182 | $\frac{1}{2}\bigl(13\sqrt{28} - \frac{3}{4}\bigr)^2 < 2315$ | $2315$ | $2366$ | 60 exact rational intervals (`verify_v15.py`) |
| **15** | 210 | $\frac{1}{2}\bigl(14\sqrt{30} - \frac{919}{1000}\bigr)^2 < 2870$ | $2870$ | $2940$ | High-variance tail ($v \ge 1/50$) + **1,707 exact rational rectangles** (3,412 node tests, independently audited across 61 $x$-slabs in `verify_d15_independent.py`) |

Together with the explicit $d=8$ quantum strategies in `../certificates/witness_D13_d8.json`..`witness_D15_d8.json` (which strictly exceed $L_n$), any Bell score above $L_n$ for $D_{13}, D_{14}, D_{15}$ strictly certifies **Schmidt number at least $4$** in the standard no-communication quantum model.

## Mathematical Ingredients

1. **$D_{13}$ and $D_{14}$ (`V15_D13_D14_Tangent_Deficit.tex`):** Replaces a uniform second-derivative square-root estimate with the **exact tangent-remainder identity** $\sqrt{\mu}+\frac{a-\mu}{2\sqrt{\mu}}-\sqrt{a}=\frac{(a-\mu)^2}{2\sqrt{\mu}(\sqrt{a}+\sqrt{\mu})^2}$, combined with the rank-5 weighted Welch bound $\sum_{i<j} t_{ij}^2 \ge \frac{1}{2}(\frac{1}{5}-\frac{1}{n}-v)_+$, valid for arbitrary unequal vector norms.
2. **$D_{15}$ (`V15_D15_Spectral_Quartic_Certificate.tex`):** Couples three refinements:
   - Weighted Jensen third-moment tightening of the tangent deficit $J(v)$ (proving $J(v) \ge J(1/50) > 919/1000$ for $v \ge 1/50$);
   - Rank-5 frame-operator spectral bound $\lambda_{\max}(\mathsf{S}) \le \frac{1}{5}+\sqrt{\frac{4}{5}(z-\frac{1}{5})}$ controlling $\sum_{i<j} t_{ij}^2 a_{ij} \le \Lambda p_2 - p_2^2$;
   - Nonnegative fourth-order angular remainder $\frac{5t^4}{4a^{7/2}}$ bounded via Cauchy–Schwarz and Jensen, certified globally on $[0, 1/50]\times[1/5, 1]$ by 1,707 exact rational rectangles.

> **Scope boundary:** At the time of this round the finite gap $D_{16}\text{--}D_{19}$ for $\mathrm{SN}\le 3$ was open — the joint spectral/quartic scalar bound used here is genuinely insufficient for $D_{16}$. It is **superseded**: [`../complete-dimension-theorem-v17/`](../complete-dimension-theorem-v17/) replaces the underlying five-dimensional bound by $V_5(n) \le \frac{n}{2}\bigl(\frac{48n}{35}-1-\frac{4}{27n}\bigr)^2$ and closes $D_{14}$–$D_{19}$ at once, giving $Q_n(\mathrm{SN}\le3) < L_n$ for every $n \ge 10$. The general $d=4$ quantum optimum $Q_n(d=4)$ remains open. All three verification scripts use only the Python 3 standard library (`fractions.Fraction` and `math.isqrt`, zero floating-point comparisons).

## Reproducing

```bash
python3 verify_v15.py
python3 verify_d15.py
python3 verify_d15_independent.py
```
