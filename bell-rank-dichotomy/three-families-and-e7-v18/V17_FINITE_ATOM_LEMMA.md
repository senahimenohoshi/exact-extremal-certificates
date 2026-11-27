# V17 — finite-atom projection discrepancy closes the entire Schmidt-three gap

**Status (28 Nov 2026):** New derived Bell-family implication, with exact-rational comparison certificates. The distance-energy, 1D energy-distance, and CDF quantization ingredients are established mathematics. The claimed *combination for the specified Bell family* needs a final independent proof and priority review before submission. No PDF is required.

## The result

Let the rows of `R_n` be the positive `D_n` roots `(e_i ± e_j)/sqrt(2)` for `0 ≤ i < j < n`, and `M_n=R_n R_n^T`. Let `L_n` be the one-way one-bit-assisted classical optimum, `Q_n(SN≤3)` the supremum over any bipartite quantum state with Schmidt number at most three and arbitrary binary local measurements, and `V_5(n)` the rank-five real-unit-vector Gram optimum.

The V13 PSD quantum-to-vector theorem gives `Q_n(SN≤3) ≤ V_5(n)`. For **all integers n ≥ 9** the new elementary global bound is

\[
\boxed{V_5(n)\le \frac n2\left(\frac{48n}{35}-1-\frac4{27n}\right)^2.} \tag{1}
\]

For `n=14`, a stronger *rational* projection-density certificate with only 64 positive-half intervals gives `V_5(14) ≤ 2314.929292643... < L_14=2315`. For `n=15,...,19`, (1) is already smaller than the respective previously verified one-bit optimum. For `n≥20`, V10 already proves a classical score strictly larger than the **weaker** V8 bound `n(48n/35-1)^2/2`, and hence also larger than (1). The pre-existing V13–V15 certificates cover `10≤n≤13`.

**Combined conclusion:** under the specified Bell and no-communication quantum models, for every integer `n≥10`,

\[
\boxed{Q_n(\mathrm{SN}\le3)<L_n<Q_n(\mathrm{unrestricted})=n(n-1)^2.} \tag{2}
\]

The second strict inequality is the pre-existing quantum advantage of this root family; the new contribution is the closed *Schmidt-number-three* obstruction without gaps. This **does not** show that a Schmidt-four (local dimension four) strategy can violate the classical one-bit bound.

## Proof of the finite-atom distance-energy correction

Let `b_1,...,b_n ∈ R^5`, `H=Σ||b_i||²>0`, and

\[
S(b)=\sum_{i<j}(\|b_i+b_j\|+\|b_i-b_j\|).
\]

The PSD root-Gram dual reduction from V7 is `V_5(n)=sup_b S(b)^2/(2H)`. Normalize `x_i=\sqrt{n/H}\,b_i` and form the **uniform 2n-atomic antipodal law**

\[
\mu=\frac1{2n}\sum_i(\delta_{x_i}+\delta_{-x_i}), \qquad \mathbb E_\mu\|X\|^2=1.
\]

Let `σ` be the uniform probability law on `S^4`. Set

\[
e=\mathbb E_{Y,Y'\sim\sigma}\|Y-Y'\|=48/35,\qquad
q=\mathbb E_\mu\|X\|\le1.
\]

An exact count (including the antipodal self-pairs) yields

\[
S(b)/\sqrt{nH}=n\,\mathbb E_{X,X'\sim\mu}\|X-X'\|-q. \tag{3}
\]

Define the nonnegative **squared energy distance**

\[
\mathfrak D(\mu,\sigma)=2\mathbb E\|X-Y\|-\mathbb E\|X-X'\|-e.
\]

### Quantitative 1D projection/CDF discrepancy

For any fixed direction `θ∈S^4`, the projection of the uniform sphere has density and CDF

\[
f(t)=\tfrac34(1-t^2)\mathbf 1_{[-1,1]}(t),\qquad
F(t)=\tfrac12+\tfrac34t-\tfrac14t^3\ \ (|t|\le1).
\]

The empirical projected CDF `F_{μ,θ}` only takes values on the grid `(1/N)Z`, where `N=2n`, even if some projected atoms coincide or lie outside `[-1,1]`. Therefore

\[
\begin{aligned}
\int_{\mathbb R}(F_{\mu,\theta}-F)^2dt
&\ge\int_{-1}^1\operatorname{dist}(F(t),(1/N)\mathbb Z)^2dt\\
&=\int_0^1\frac{\operatorname{dist}(u,(1/N)\mathbb Z)^2}{f(F^{-1}(u))}\,du\\
&\ge\tfrac43\int_0^1\operatorname{dist}(u,(1/N)\mathbb Z)^2du
=\frac1{9N^2}. \tag{4}
\end{aligned}
\]

The last integral is exactly `1/(12N²)` before multiplication by `4/3`; the inverse CDF substitution uses `f≤3/4` (endpoints are interpreted a.e.).

For a uniform `θ∈S^4`, `E_θ |θ·z|=(3/8)||z||`. The familiar **univariate energy-distance/Cramér-distance identity** is

\[
2\mathbb E|U-V|-\mathbb E|U-U'|-\mathbb E|V-V'|
=2\int_{\mathbb R}(F_U-F_V)^2dt.
\]

Average this identity over directions and use (4):

\[
\boxed{\mathfrak D(\mu,\sigma)
=\tfrac{16}{3}\,\mathbb E_\theta\int(F_{\mu,\theta}-F)^2dt
\ge\frac{16}{27N^2}=\frac4{27n^2}.}\tag{5}
\]

The projection argument works for **arbitrary radii**, not only points lying exactly on the sphere.

### Combine with the established radial stability inequality

The V8 proof computes the sphere potential `U(r)=E_{Y~σ}||r e_1-Y||` explicitly and proves for all `r≥0`:

\[
U(r)\le \frac{36+12r^2}{35}-\frac{(r-1)^2}{35}.
\]

Using `E||X||²=1` and `E(||X||-1)²=2(1-q)` gives

\[
\mathbb E\|X-X'\|=2\mathbb E U(\|X\|)-e-\mathfrak D
\le e-\frac4{35}(1-q)-\frac4{27n^2}.
\]

Substitute in (3):

\[
\frac{S(b)}{\sqrt{nH}}
\le ne-\frac{4n}{35}+\left(\frac{4n}{35}-1\right)q-\frac4{27n}.
\]

For `n≥9`, the coefficient of `q` is nonnegative, and `q≤1`. Hence

\[
\frac{S(b)}{\sqrt{nH}}\le\frac{48n}{35}-1-\frac4{27n}.
\]

Squaring the **nonnegative** sides and taking `S²/(2H)` proves (1).

## A stronger, wholly rational D14 certificate (no floating-point dependence)

For `n=14`, `N=28`, take rational positive-half bins `[j/K,(j+1)/K]` with `K=64`. As `f(t)` decreases for `0≤t≤1`, `1/f(t)≥1/f(j/K)` on each bin. By `F(-t)=1-F(t)` and the symmetry of distance to the `1/N` grid,

\[
J_{14,64}:=2\sum_{j=0}^{63}
\frac{\displaystyle\int_{F(j/64)}^{F((j+1)/64)} \operatorname{dist}(u,(1/28)\mathbb Z)^2du}
{\frac34(1-(j/64)^2)}
\le \int_{-1}^1\operatorname{dist}(F(t),(1/28)\mathbb Z)^2dt.
\]

Every summand is rational: for nonnegative rational `y`, define

\[
\Phi(y)=\frac{\lfloor y+1/2\rfloor}{12} +\frac{(y-\lfloor y+1/2\rfloor)^3}{3},
\]

so

\[
\int_{a}^{b}\operatorname{dist}(u,(1/N)\mathbb Z)^2du
=\frac{\Phi(Nb)-\Phi(Na)}{N^3}.
\]

Apply (5) with `D≥(16/3)J_{14,64}` in (3); `verify_v17.py` checks exactly

\[
\boxed{\frac{14}{2}\bigl(14e-1-14\cdot\tfrac{16}{3}J_{14,64}\bigr)^2<2315=L_{14}.}
\]

It also verifies `L14` via independent integer signed-permutation witnesses and the rational-grid Bell upper bound.

## Exact-rational finite result summary

| n | certified rank-5 upper | exact 1-bit L | margin L−U |
|---:|---:|---:|---:|
| 14 | 2314.9292926 (64-bin density bound) | 2315 | 0.0707074 |
| 15 | 2869.9073831 | 2870 | 0.0926169 |
| 16 | 3505.7241628 | 3506 | 0.2758372 |
| 17 | 4229.0772744 | 4230 | 0.9227256 |
| 18 | 5045.6091660 | 5047 | 1.3908340 |
| 19 | 5960.9622858 | 5964 | 3.0377142 |

All decimals are **display only**; the script checks the corresponding strict rational inequalities. Results for n≥20 depend on V10's independently stored infinite integer-polynomial certificate, not a finite numerical extrapolation. Results for n=10,...,13 retain their earlier rational interval certificates.

## Known prior art and originality boundary

This is a **mathematical migration**, not a claim that the Euclidean energy distance identity, Cramér–von Mises distance, 1D empirical quantization, or Stolarsky's invariance principle is new. Relevant precedents include Stolarsky (1973), Björck (1956), general energy statistics / Cramér distance, and contemporary spherical point-discrepancy work. The original D10/FR10 root Gram Bell coefficients and classical candidate originate from Márton et al., *npj Quantum Information* **10**, 79 (2024), DOI 10.1038/s41534-024-00874-1.

Candidate distinct contribution: an **explicit all-radii finite-atom projection correction for the rank-five Gram Bell optimization**, the resulting **short rigorous closure of all four previously open D16–D19 gaps**, and the continuous Schmidt-number-four witness theorem for all n≥10 after integration with the older certificates. Confirm novelty against prior Bell **and discrepancy theory** publications before submission. Nothing in (1) resolves `Q_n(local Hilbert d=4)` or demonstrates a ququart violation.

## Run

```bash
python verify_v17.py
```

The script includes: (i) fully rational CDF-bin integrals, (ii) all n=14,...,19 comparisons, (iii) independent signed-permutation classic optima and (iv) V10's already validated one-seed all-n certificate. All saved dependencies are under `deps/`. No numerical optimizer, NumPy, PDF generator, or solver is required.
