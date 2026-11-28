# V24 — Asymptotically sharp one-bit value for the entire D_n root Bell family

Date: 2026-11-28. **Status: closed human-readable asymptotic theorem** (probabilistic existence argument + analytic upper bound); valid exact integer signed-permutation witnesses generated for arbitrarily large finite n by a runnable script. This is a new result *relative to the uploaded research archive*, not a claim of literature priority.

## Theorem

Let `R_n={e_i+e_j, e_i-e_j : 0<=i<j<n}` be the `m=n(n-1)` projective D_n root representatives with norm squared 2, and let `G_n[r,s]=r·s/2`. Define `L_n` as the one-way, shared-random, one-bit classical maximum of the correlation Bell functional with coefficient matrix G_n. Let

`N_n = n(n-1)(2n-1)/6`.

Then

**`lim_{n->infinity} L_n/(2 sqrt(2) N_n)=1`,**

and, more quantitatively, every integer n>=4 satisfies

`2 sqrt(2) N_n - (2+sqrt(2)) n^2 (n-1) (sqrt(log(16)/(2n))+1/n) <= L_n <= 2 sqrt(2) N_n`.

Consequently, along the diagonal-preserving quantum correlation path `C_beta^(n)=(1-beta)I+beta G_n`, the exact one-bit visibility threshold `beta_n=(L_n-m)/(m(n-2))` has the limit

**`lim_{n->infinity} beta_n = 2 sqrt(2)/3 = 0.942809041582...`.**

This is an *exact mathematical asymptotic*, not a numerical fit. For each fixed `n`, precise finite-n values may differ. The zero-bit threshold on this same path is `2/3` for all n>=4 (V23).

## Prior algebra: signed-permutation root reduction

The projective D_n roots give the exact max representation from the earlier V1 work:

`L_n = max_{s,t in P_n} F_n(s,t)`

where `P_n` consists of all signed permutations of `0,1,...,n-1`, and

`F_n(s,t) = sum_{i<j} [max(|s_i+s_j|,|t_i+t_j|) + max(|s_i-s_j|,|t_i-t_j|)]`.

The zonotope support formula and `max(|a|,|b|)=(|a+b|+|a-b|)/2` equivalently give

`F_n(s,t) = sum_{k=0}^{n-1} k [ |s+t|_(k) + |s-t|_(k) ]`,

where vertical bars with subscript (k) mean absolute coordinate values ordered increasingly, k=0,..,n−1. This is the starting point of the new asymptotic proof.

**Upper bound.** The original V1 Cauchy–Schwarz argument gives `L_n<=2 sqrt(2) N_n`, since all signed permutations have Euclidean squared norm `N_n` and `||s+t||²+||s-t||²=4N_n`. No probabilistic step is used for this upper bound.

## New lower construction: spherical quantile coupling

Sample n independent points `U_i=(X_i,Y_i,Z_i)` uniformly from the two-dimensional unit sphere S² embedded in R³. (One implementation normalizes iid standard Gaussian triples.) Rotational invariance of S² implies that the four scalars

`|X_i|, |Y_i|, |(X_i+Y_i)/sqrt(2)|, |(X_i-Y_i)/sqrt(2)|`

are **each** marginally uniform on `[0,1]`. The four measurements within a sample need not be independent; across i the samples are iid.

Let `rank_x(i)` be the rank 0,..,n−1 of `|X_i|` among its n magnitudes (ties have zero probability), and similarly `rank_y(i)`. Define

`s_i = sign(X_i) rank_x(i)`, `t_i = sign(Y_i) rank_y(i)`.

Then `s,t` are *exact signed permutations* of the integers 0,..,n−1. By empirical uniform-quantile convergence, `s_i/n` uniformly approximates `X_i` and `t_i/n` uniformly approximates `Y_i` as n grows. It follows that the ordered values of `|s_i+t_i|/sqrt(2)n` and `|s_i-t_i|/sqrt(2)n` both uniformly approach the uniform quantiles k/n. Consequently

`F_n(s,t) = 2 sqrt(2) sum_{k=0}^{n-1} k² + o(n³) = 2 sqrt(2) N_n + o(n³)`.

This is the missing lower bound. Combining it with the universal upper proves asymptotic sharpness.

## Quantitative finite-n proof using DKW (no heuristic step)

Let `delta>0`. Apply the Dvoretzky–Kiefer–Wolfowitz empirical-CDF inequality to each of the four uniform `[0,1]` marginal samples above. A union bound, *not requiring mutual independence of the four projections*, shows that with probability at least

`1-8 exp(-2 n delta²)`

all four empirical distribution functions are within delta of the true uniform CDF. Choose `delta=sqrt(log(16)/(2n))`; the simultaneous event has probability at least `1/2`, so such a finite sample exists for every n.

On this event, each absolute-value rank divided by n differs from the corresponding sample magnitude by at most `epsilon=delta+1/n`. Thus, for all i,

`|s_i/n-X_i|<=epsilon`, `|t_i/n-Y_i|<=epsilon`.

Consequently each normalized sum/difference magnitude `|s_i +/- t_i|/(sqrt(2)n)` differs from `|(X_i +/- Y_i)/sqrt(2)|` by at most `sqrt(2) epsilon`. Sorting is 1-Lipschitz in the sup norm, and the sorted *true* uniform projection sample is within epsilon of the quantiles `k/n`. Hence for either sign,

`||s +/- t|_(k) - sqrt(2) k| <= sqrt(2)n(1+sqrt(2))epsilon`.

Multiply by k, sum both signs and all k, and use `sum k=n(n-1)/2`:

`F_n(s,t) >= 2 sqrt(2)N_n - (2+sqrt(2))n²(n-1)(delta+1/n)`.

This is an actual deterministic **existence bound** produced by a positive-probability event. It implies `L_n/(2 sqrt(2)N_n)->1`, with a rigorous O(n^(-1/2)) relative gap. The software's pseudorandom samples are exploratory constructive witnesses, not the logical justification for the infinite-n existence theorem.

## Communications consequence from V23 symmetry saturation

For D_n, m=n(n−1); the tight frame has eigenvalue n−1 with multiplicity n; `K=||G_n||_F²-m=m(n−2)`. The Weyl signed pair action has one diagonal orbit, one nonorthogonal signed orbit, and only sign-frustrated orthogonal orbitals. Each optimal Bob zonotope vertex is a chamber sign sum, and Alice's maximizing output matches Bob's selected same-input sign; thus the optimal deterministic one-bit strategy has `E_ii=+1` for all i. Group twirling it produces exactly

`I + ((L_n-m)/K)(G_n-I)`.

The Gram Bell upper `m+K beta<=L_n` and this explicit group-twirled optimal protocol prove the exact resource threshold `beta_n=min(1,(L_n-m)/K)` in the physical beta interval `[0,1]`. For sufficiently large n, `(L_n-m)/K<1`, so its asymptotic limit equals `2 sqrt(2)/3`.

Thus, for every fixed visibility beta strictly larger than `2 sqrt(2)/3`, the D_n quantum behavior cannot be simulated with one bit for all sufficiently large n; for every beta strictly smaller than this constant, it can be simulated with one bit for all sufficiently large n. The critical point itself is **not** asserted to be one-bit simulable for all finite n.

## Finite numerical validation (not substituted for proof)

`spherical_quantile.py` generates signed permutations by seeded normalized Gaussian triples and calculates the lower-witness F in O(n log n) time. It prints integer certificates for n=30,100,300,1000,3000,10000. Typical verified values show `F/(2sqrt(2)N)` increasing toward 1 and corresponding feasible beta approaching `0.942809...`. They support the analytic proof but are not used by it.

The asymptotic construction and sphere-coupling argument were **not** present in the supplied V1–V21 packages. Existing source foundations such as the D_n zonotope reduction, the Cauchy upper bound, DKW inequality, and S² projection uniformity are classical; novelty of this particular combination still requires literature review.
