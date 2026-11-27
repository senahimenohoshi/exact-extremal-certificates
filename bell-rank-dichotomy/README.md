# Sharp Real-Vector Rank Dichotomy ($k_{\min} = 6$) for Type-$D_n$ Root-System Bell Inequalities

This module consolidates our dimension- and rank-restricted quantum resource results for the type-$D_n$ Gram correlation Bell family $M = RR^{\mathsf T}$ against one bit of classical communication.

## Main Theorems

### 1. Sharp Real-Vector Rank Phase Transition (Theorem 1)
Let $\mathcal{Q}_{n,k}$ be the maximum Bell score over rank-$k$ real unit-vector strategies ($u_r, v_r \in S^{k-1}$) and $L_n$ the optimal one-bit classical bound for $D_n$. By positive-semidefinite Gram duality,
$$\mathcal{Q}_{n,k} = \max_{\substack{b_0,\dots,b_{n-1}\in\mathbb{R}^k \\ H(B) > 0}} \frac{S(B)^2}{2H(B)}, \qquad H(B)=\sum_i \|b_i\|^2, \quad S(B) = \sum_{i<j}\bigl(\|b_i+b_j\|+\|b_i-b_j\|\bigr).$$

- **Rank-5 Obstruction ($n \ge 190$):** Proving a radial-stability refinement of the 5D Euclidean distance-energy bound on $\mathbb{R}^5$,
  $$\mathbb{E}\|X-Y\| \le \frac{48}{35} - \frac{4}{35}\bigl(1 - \mathbb{E}\|X\|\bigr) \qquad (\mathbb{E}\|X\|^2 = 1),$$
  and retaining the antipodal diagonal term yields $\mathcal{Q}_{n,5} \le \frac{n}{2}(\frac{48n}{35}-1)^2$ for $n \ge 9$. Combined with the spherical-rank classical lower bound $L_n \ge n(n-1)[1 + \frac{2\sqrt{2}}{3}(n-2)]$, this proves
  $$\mathcal{Q}_{n,k} < L_n \qquad \forall\, k \le 5,\; \forall\, n \ge 190.$$
- **Rank-6 Sufficiency ($n \ge 20$):** Uniform sampling on $S^5$ ($e_6 = \frac{4096}{945\pi}$) proves existence analytically for $n \ge 54$; eight explicit integer matrices ($n=20\text{--}27$) plus a single $28\times 6$ integer seed certified by **28 strictly positive integer quartics** $P_s(1+u)$ prove
  $$\mathcal{Q}_{n,6} > L_n \qquad \forall\, n \ge 20.$$
- **Sharp Dichotomy:** For every $n \ge 190$, the minimum real-vector rank beating one bit of communication for $D_n$ is **precisely $k_{\min} = 6$** (Clifford local Hilbert dimension $d=8$).
- **Finite Small-$n$ Rank-5 / Schmidt-Number-$\le 3$ Obstructions ($D_{13}, D_{14}, D_{15}$):** See [`finite-rank5-d13-d15/`](./finite-rank5-d13-d15/), which certifies $\mathcal{Q}_{n,5} < L_n$ (and hence $Q_n(\mathrm{SN}\le 3) < L_n$, witnessing Schmidt number $\ge 4$ whenever $L_n$ is exceeded) for $D_{13}$ (14 rational intervals), $D_{14}$ (60 rational intervals), and $D_{15}$ (1,707 exact rational rectangles audited across 61 $x$-slabs).
- **Three Root Families ($A_{n-1}$, $B_n$, $D_n$) & 63-Setting $E_7$ 4-Design Theorem (V18):** See [`three-families-and-e7-v18/`](./three-families-and-e7-v18/), certifying $Q_{\mathrm{SN}\le 3} < L_{1\mathrm{bit}} < Q$ without gaps for all $A_{n-1}$ ($n\ge 17$, 328 static permutations + $n\ge 345$ Pell tail) and all normalized $B_n$ ($n\ge 10$, 156 $\mathbb{Q}(\sqrt{2})$ signed permutations + $n\ge 166$ Pell tail), plus the 63-setting $E_7$ spherical 4-design theorem proving $\mathcal{V}_5(E_7) \le (\sqrt{567}-1/5)^2 \approx 557.515 < 563$ and $\mathcal{V}_6(E_7) \le (\sqrt{567}-19/200)^2 \approx 562.48 < 563$ (so rank 7 is necessary and sufficient for $E_7$).

### 2. Fixed Local Dimension $d = 8$ for All $n \ge 13$ with Uniform Visibility Tolerance (Theorem 2)
At rank $k=7$ (still Clifford local dimension $d=8$):
- Eight explicit $n\times 7$ integer matrices certify $\mathcal{Q}_{n,7} > L_n$ for every $13 \le n \le 20$ (`scripts/verify_fixed_dim.py`).
- A single $20\times 7$ integer seed certified by **20 strictly positive integer quartics** proves $\frac{399}{400}\mathcal{B}_n^{(8)} > L_n$ (99.75% uniform visibility tolerance) for **every $n \ge 20$** (`scripts/verify_infinite_d8.py`).
- An independent Gaussian-projection argument gives an analytic proof for $n \ge 197$ (`scripts/verify_gaussian_projection.py`).

### 3. State-Weighted Schatten-1 Duality for Arbitrary Schmidt States (Proposition 1 & Open Problem)
For any bipartite state $|\psi_D\rangle = \sum_{a=1}^d \lambda_a |a,a\rangle$ ($D=\operatorname{diag}(\lambda_1,\dots,\lambda_d)$),
$$Q_n(D) = \sup_{H_i = H_i^\dagger,\, H\ne 0} \frac{\left[\sum_{i<j}\bigl(\|H_i+H_j\|_1 + \|H_i-H_j\|_1\bigr)\right]^2}{2\sum_{i=0}^{n-1}\operatorname{tr}(D^{-1}H_i D^{-1}H_i)}.$$

> **Important scope boundary:** Theorem 1 rules out all rank-$\le 5$ real-vector strategies (including 5-generator Clifford spin factors in $d=4$) for $n \ge 190$, **not** arbitrary non-Clifford or partially entangled $d=4$ quantum strategies. Evaluating $Q_n(d=4)$ via the state-weighted Schatten-1 formula above remains an open problem.

## Files & Reproducing

- [`paper.tex`](./paper.tex) — Complete self-contained consolidated manuscript.
- [`certificates/`](./certificates/) — 17 exact integer JSON matrices (`finite_D20_k6.json`..`finite_D27_k6.json`, `seed_D28_k6.json`, `witness_D13_d8.json`..`witness_D20_d8.json`).
- [`scripts/`](./scripts/) — 6 standalone Python 3 stdlib exact integer/rational verification scripts.
- [`verification.txt`](./verification.txt) — Captured verification outputs.

```bash
python3 scripts/verify_v8.py
python3 scripts/verify_analytic_bounds.py
python3 scripts/verify_rank6.py
python3 scripts/verify_fixed_dim.py
python3 scripts/verify_infinite_d8.py
python3 scripts/verify_gaussian_projection.py
```
