# One Seed Instead of 170 Witnesses: A Cubic Newton Certificate for All $n \ge 20$ (V10)

V9 closed $20 \le n \le 189$ with 170 separate classical strategies and left the tail $n \ge 190$ to the analytic V8 bound. V10 replaces **the whole finite window** by a single seed plus convexity, and produces a **uniform, $n$-independent margin**.

## Result A — the one-seed theorem

Let $D_{31}$ supply one signed-permutation seed, let 18 explicit small strategies cover $n = 20,\dots,37$, and let block inflation add one extra position per block. Because the block-pair score is **convex** in the block count, the pairwise score admits a Jensen lower bound; fixing each of the $31 \times 31$ affine branches turns it into a cubic $C_s(m)$ for $n = 31m + s$. Writing $C_s(2+u)$ in the Newton basis of binomials leaves $31 \times 4$ integer coefficients, each verified strictly positive. Hence

$$\boxed{\;L_n - \mathcal{Q}_{n,5} \;\ge\; \frac{15}{49} \;>\; 0 \qquad \text{for every integer } n \ge 20.\;}$$

Together with the V7 rank-6 family this again gives $\mathcal{Q}_{n,5} < L_n < \mathcal{Q}_{n,6}$ for all $n \ge 20$ — the same dichotomy as V9, now with

- **no** enumeration of the window $20 \dots 189$,
- an explicit uniform margin $15/49$ instead of an $n$-by-$n$ certificate,
- a genuinely symbolic infinite-family argument (a cubic identity plus 31 sign-definite certificates), not a finite trial up to some large $N$.

The smallest certified Newton differences over the 31 residue classes are $492612,\ 2469409,\ 1987828,\ 264116$ for the four forward differences.

## Result B — Schmidt weights are a convex subproblem

For a general pure Schmidt state, V8's matrix optimisation gives a state-weighted Schatten-1 quotient. Fixing the matrix entries $H_i$ and writing $G_{ab} = \sum_i |H_i(ab)|^2$, $p_a = \lambda_a^2$, one must minimise
$$J(p) = \sum_{ab} \frac{G_{ab}}{\sqrt{p_a p_b}}, \qquad p_a > 0,\quad \textstyle\sum_a p_a = 1 .$$
Since $(xy)^{-1/2}$ is jointly convex, $J$ is convex; at an interior minimum $J(p)\,p_a^{3/2} = \sum_b G_{ab}/\sqrt{p_b}$. For diagonal $G$, $p_a \propto \sqrt{G_{aa}}$ and $\min J = \bigl(\sum_a \sqrt{G_{aa}}\bigr)^2$.

**Exact example:** for $\operatorname{diag} G = (16,9,4,1)$ the optimum is $J_{\mathrm{opt}} = 100$ against $J_{\mathrm{uniform}} = 120$ — a 20% quotient gain purely from optimising the Schmidt weights. The remaining matrix search stays non-convex.

## Files

| Path | Content |
|---|---|
| `V10_One_Seed_Theorem.tex` | 3-page statement and full proof of both results |
| `certificates/v10_small_seeds.json` | 18 low-dimensional signed permutations plus the $D_{31}$ master seed |
| `certificates/newton_certificates.json` | The $31 \times 4$ integer Newton coefficients |
| `certificates/verify_v10.py` | **Stdlib.** Finite witnesses, Jensen lower bound, all 31 cubics, independent cross-checks |
| `certificates/verify_schmidt.py` | **Stdlib.** Independent $4 \times 4$ diagonal Schmidt-weight check |
| `history/` | V8/V9 sources, the original 170 V9 witnesses, the V7 rank-6 construction, and the previously unclosed $D_{19}$ rank-6 candidate |

```bash
cd certificates
python3 verify_v10.py
python3 verify_schmidt.py
```

> **Scope boundary.** $n = 19$ is *not* resolved: the best non-convex rank-6 search reaches about $5963.611410$ against the exact classical $5964$, which is a feasible strategy value and **cannot** serve as an impossibility proof. General ququart ($d=4$) quantum strategies remain open. V8's five-dimensional bound and V4's classical reduction are accepted analytic inputs; no Lean formalisation or external refereeing was performed for this round. Jensen's inequality, block inflation, forward differences and convex optimisation are standard tools — priority for their use in this specific Bell family still needs an independent literature audit.
