# Sparse $D_n$ Bell Game: Sampling Protocol and Experimental Resource Accounting (V16)

A statistics-and-resources companion round. It answers the question the rank-dichotomy sequence raises but never addresses: *if one actually wanted to certify a violation, what would it cost?* No new Bell inequality is claimed here, and the $\mathrm{SN}\le3$ gap for $D_{16}$–$D_{19}$ is **not** closed by this package (it is closed later, by [`../complete-dimension-theorem-v17/`](../complete-dimension-theorem-v17/)).

## 1. Sparse-game combinatorics (exact, proved)

With $m = n(n-1)$ settings per party, roots $r_{ij}^{\pm} = (e_i \pm e_j)/\sqrt2$, and $M_{xy} = r_x \cdot r_y$, every row has exactly one entry with $|M| = 1$, exactly $4(n-2)$ entries with $|M| = 1/2$, and zeros elsewhere. Hence
$$\#\text{nonzero} = n(n-1)(4n-7), \qquad W = \sum_{xy}|M_{xy}| = n(n-1)(2n-3), \qquad \sum_{xy} M_{xy}^2 = Q = n(n-1)^2,$$
verified element-wise with exact `Fraction`s for $n = 4,\dots,12$ in `code/verify_sparse_game.py`.

Sampling $P(x,y) = |M_{xy}|/W$ and scoring $ab = \operatorname{sign}(M_{xy})$ on nonzero positions gives
$$p(\text{win}) = \frac12\Bigl(1 + \frac{B}{W}\Bigr), \qquad p_0 = \frac12\Bigl(1 + \frac{L}{W}\Bigr), \qquad p_{Q,\eta} = \frac12\Bigl(1 + \frac{\eta Q}{W}\Bigr).$$
**Direct sampling is cheap:** draw $x$ uniformly; with probability $1/(2n-3)$ take $y = x$, otherwise draw $y$ uniformly from the $4(n-2)$ roots sharing exactly one vertex with $x$. The $m \times m$ matrix is never materialised.

## 2. Guaranteed separation and sample complexity

From the classical upper bound $U_n = (\sqrt2/3)\,n(n-1)(2n-1)$: if $\eta > 2\sqrt2/3$ and
$$n \;>\; \frac{\eta - \sqrt2/3}{\eta - 2\sqrt2/3},$$
then $\eta Q$ necessarily exceeds the one-bit bound — $n \ge 10$ at $\eta = 1$, $n \ge 29$ at $\eta = 0.96$. These are **sufficient** conditions, not minimal thresholds.

## 3. Same-$d=8$ resource comparison (the practically useful part)

At $n = 20$, both constructions use local Hilbert dimension 8:

| Construction | Certified score | Visibility | Margin over $L_{20} = 6985$ | Hoeffding rounds (5%, at mean) | 95%-power rounds |
|---|---:|---:|---:|---:|---:|
| V11 rank 6 | $\ge 6989.7388395$ | $0.99933$ | $\ge 0.0557144$ | $\approx 3.82\times10^{11}$ | $\approx 1.53\times10^{12}$ |
| V6 rank 7 | $\ge 7037.167330$ | $0.9975$ | $\ge 34.5744$ | $\approx 9.91\times10^{5}$ | $\approx 3.97\times10^{6}$ |

At equal $\eta = 1$ the two differ by more than a factor 121 in sufficient rounds ($52{,}742{,}370$ vs $435{,}218$). The full root-direction strategy has $Q = 7220$ at $n = 20$ and far lower sampling cost, but it needs local dimension $\ge 1024$, so its shot count is **not** an experimental cost for the $d=8$ schemes.

**Reading:** if the goal is an experiment, prioritise normalised Bell advantage, noise tolerance and test power; minimum real-vector rank is neither the only nor the leading figure of merit. All quoted numbers are conservative *sufficient* rounds for a plain Hoeffding test — not measured data, and not minimal rounds.

## 4. The $D_{16}$–$D_{19}$ gap at this stage

Re-running both V15 rational checkers confirms the $D_{15}$ certificate. Numerically minimising the V15 $(v,z)$ two-variable relaxation at $n = 16,\dots,19$ falls short of the deficit needed for a proof at **every** trial point, so further subdivision of the same inequality cannot close these four cases. That is a **method limitation**, not evidence that a rank-5 strategy violates the classical bound; 24 random-start 5-dimensional searches likewise prove nothing global.

## Files

| Path | Content |
|---|---|
| `V16_Sparse_Dn_Bell_Game.tex` | 3-page mathematical and statistical supplement |
| `code/verify_sparse_game.py` | **Stdlib.** Exact `Fraction` identities for $n=4,\dots,12$ |
| `code/science_statistics.py` | **Stdlib.** Crossover dimensions and sample counts |
| `code/compare_d8_strategies.py` | **Stdlib.** The V6 / V11 / ideal comparison above |
| `code/simulate_sparse_game.py` | **Stdlib.** Sampler stress test only |
| `code/screen_rank5_old_bound.py` | SciPy. Numerical screen of the V15 relaxation; explicitly not a verifier |
| `data/` | CSVs and the four 5-dimensional float candidates |

```bash
cd code
python verify_sparse_game.py
python science_statistics.py
python compare_d8_strategies.py
python simulate_sparse_game.py --n 29 --eta 0.96 --shots 100000
```

> **Originality audit.** V16 is root-specific combinatorics plus resource analysis and should not be submitted as a new sampling method on its own; it belongs as a methods/experiment appendix. Prior art that must be cited: Márton et al. (2024) for the root construction; "(Nearly) optimal $P$ values for all Bell inequalities", *npj Quantum Information* (2016), DOI 10.1038/npjqi.2016.26 for Bell-game statistical testing; Barg, Boyvalenkov, Stoyanova, *Discrete Mathematics* (2023), DOI 10.1016/j.disc.2023.113346 for distance-sum bounds on finite spherical point sets.
