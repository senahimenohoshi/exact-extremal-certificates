# V18 — Three root families plus an exceptional 63-setting E7 Schmidt-number witness

**Date:** 2026-11-28. **Status:** research proof and executable certificates; not peer reviewed; priority audit incomplete. No PDF. All new numerical inequalities are checked in exact rationals or in Q(sqrt(2)), with no numerical optimization invoked by the final verifiers.

## Main statements

Write `L_1bit(M)` for the classical optimum allowing *one-way one-bit communication* in a binary-outcome correlation Bell game, `Q_{SN<=3}(M)` for the optimum among arbitrary bipartite states of Schmidt number at most 3 and arbitrary dichotomic local measurements, and `Q(M)` for the unrestricted quantum value. With the Gram normalizations below:

| Root directions / Gram matrix | Settings per party | Proven range of `Q_{SN<=3}<L_1bit<Q` |
|---|---:|---|
| `D_n`: `(e_i+e_j)/sqrt(2)` and `(e_j-e_i)/sqrt(2)` | `n(n-1)` | all `n>=10` (V17, recovered as a dependency) |
| `A_{n-1}`: `(e_j-e_i)/sqrt(2)` | `n(n-1)/2` | **all `n>=17` (new)** |
| normalized `B_n`: `e_i`, `(e_i+e_j)/sqrt(2)`, `(e_j-e_i)/sqrt(2)` | `n^2` | **all `n>=10` (new)** |
| `E7`: 63 positive unit root directions (integer vectors of squared norm 8 divided by sqrt(8)) | `63` | **single new strict five-/six-vector bound** |

The `A` and `B` starting dimensions coincide with the already derived first *unrestricted* quantum-over-one-bit crossover dimensions (V3). This does **not** mean the threshold is universal across all PSD Gram Bell matrices. The `E7` construction and its previously proposed one-bit classical candidate are from Márton et al., *npj Quantum Information* 10, 79 (2024), DOI 10.1038/s41534-024-00874-1; the original V1 certificate upgrades the old heuristic 563 to a rigorous one-bit bound under standard Weyl-chamber root geometry. The **new** `E7` result is a low-dimensional quantum upper bound and an analytic 63-input Schmidt-number witness.

## 1. Shared PSD Gram duality and dimension reduction

For an `m×p` matrix `R` with unit-vector rows `r_x` and `M=R R^T`, the real correlation-vector optimum of rank at most `k` is

\[
\mathcal V_k(M)=\sup_{B\in\mathbb R^{p\times k},\,B\ne0}
\frac{(\sum_{x=1}^m\|r_x B\|)^2}{\|B\|_F^2}.
\]

This follows by taking the Frobenius dual norm of `R^T U` and optimizing each unit row of `U` independently. V13 establishes a general PSD dimension comparison (using PSD symmetrization and a commutator defect): for *all* PSD correlation Bell matrices,

\[
Q_{\mathrm{SN}\le d}(M)\le\mathcal V_{2d-1}(M).
\]

In particular, proving `V_5(M)<L_1bit(M)` is enough to exclude every Schmidt-number-3 strategy, including arbitrary nonmaximally entangled states and all mixed states with Schmidt number ≤3. The PSD comparison has possible prior-art overlap and needs independent review.

## 2. A universal five-dimensional finite-atom energy lemma

Let `mu` be an equally weighted probability measure on `N` points in `R^5`, possibly repeated, with `E_mu ||X||^2=1`. Write `q=E_mu ||X||<=1`, `e=48/35`, and let `sigma` be the uniform probability measure on the unit four-sphere. The V8 exact radial sphere-potential inequality and V17 projected-CDF grid discrepancy imply

\[
\boxed{
\mathbb E_{X,X'\sim\mu}\|X-X'\|
\le \frac{48}{35}-\frac4{35}(1-q)-\frac{16}{27N^2}.}
\tag{F}
\]

The last term is **not** a new estimate of sphere design quality. It follows from the classical univariate energy-distance/CDF identity and the fact that an empirical CDF takes values in `(1/N)Z`, while the `S^4` projection density is `3(1-t^2)/4<=3/4` on `[-1,1]`. Because the average projection absolute value is `3/8`, the multivariate energy distance is at least `16/(27N^2)` (check the energy-distance coefficient in V17_PROOF.md). Lemma (F) allows arbitrary atom radii.

## 3. Type A: rank-five upper and complete window closure

Write `H=Σ_i||b_i||²` for `b_i ∈ R^5`. The root Gram duality gives

\[
\mathcal V_5(A_{n-1})=
\sup_{b\ne0}\frac{[\sum_{i<j}\|b_i-b_j\|]^2}{2H}.
\]

Take `x_i=\sqrt{n/H}b_i` and `mu=(1/n)Σ_i δ_{x_i}`. Then `Σ_{i<j}||b_i-b_j||=(n^{3/2}\sqrt H/2) E_{mu×mu}||X-X'||`. The finite-atom bound (F), discarding the favorable radial penalty, proves

\[
\boxed{\mathcal V_5(A_{n-1})\le U_A(n):=
\frac{n^3}{8}\left(\frac{48}{35}-\frac{16}{27n^2}\right)^2.}\tag{A1}
\]

The exact one-bit classical objective of any ordinary permutation `p` is

\[
W_A(p)=\sum_{i<j}\max(j-i,|p_i-p_j|).
\]

`A_17_to_344_witnesses.json` contains **328 actual permutations** for `17<=n<=344`. The independent verifier evaluates every `W_A(p)` in integers and checks `W_A(p)>U_A(n)` in exact rational arithmetic. No claim of their global optimality is needed.

For the infinite tail, V3's sphere-rank construction proves the classical feasible-score lower bound

\[
L_A(n)\ge \frac{n(n^2-1)}{3\sqrt2}-\left(\frac1{\sqrt2}-\frac12\right)n(n-1)
=n(n-1)\left(\frac{\sqrt2}{6}(n-2)+\frac12\right).
\]

Let `G_A(n)` be this lower bound minus `U_A(n)`. Its quotient by `n` is exactly

\[
\frac{G_A(n)}{n}=
\left(\frac{\sqrt2}{6}-\frac{288}{1225}\right)n^2
+\frac{1-\sqrt2}{2}n+\frac{\sqrt2}{3}-\frac12+\frac{64}{315}
-\frac{32}{729n^2}.
\]

The coefficient of `sqrt(2)` is `(n-1)(n-2)/6 >=0`; the corresponding coefficients in the first two derivatives are positive for `n>=345`. Using the exact rational Pell lower bound `1607521/1136689<sqrt(2)`, `verify_v18.py` checks `G_A(345)>0`, `(G_A/n)'(345)>0`, `(G_A/n)''(345)>0`; and `(G_A/n)'''=768/(729n^5)>0`. Therefore `G_A(n)>0` for **all real n>=345**. This is a genuine infinite statement, not finite extrapolation.

`Q_A(n)=n²(n-1)/4` and the universal orbit-Cauchy upper bound `L_A(n)<=n(n²-1)/(3sqrt(2))` show `Q_A(n)>L_A(n)` for all `n>=17`. Thus `Q_SN<=3<L_1bit<Q` holds *without gaps* from the sharp quantum crossover `n=17` onward.

## 4. Normalized type B: rank-five upper and complete window closure

For unit short roots `e_i` and unit long roots `(e_i±e_j)/sqrt(2)`, the Gram dual objective is

\[
\sqrt{\mathcal V_5(B_n)}=
\sup_{b\ne0}\frac{\sum_i\|b_i\|+\frac1{\sqrt2}\sum_{i<j}(\|b_i+b_j\|+\|b_i-b_j\|)}{\sqrt H}.
\]

Normalize as in type D, now using the antipodal `2n`-atomic law. The exact self-pair count gives `S_D/\sqrt{nH}=n E_{mu×mu}||X-X'||-q`, and the finite-atom bound (F) gives an additional `4/(27n²)` discrepancy correction. For `n>=9`, the coefficient of `q` in the combined expression is nonnegative, so setting `q<=1` yields

\[
\boxed{\mathcal V_5(B_n)\le U_B(n):=
 n\left[1+\frac1{\sqrt2}\left(\frac{48n}{35}-1-\frac4{27n}\right)\right]^2.}\tag{B1}
\]

The one-bit Bob zonotope vertices are the signed permutations of `(1,1+sqrt(2),...,1+(n-1)sqrt(2))`. Take the sorted positive vertex `s_i=1+i sqrt(2)` and a signed permutation `t_i=sign(p_i)[1+abs(p_i)sqrt(2)]`. The following expression is a **feasible one-bit classical score**:

\[
W_B(p)=\sum_i\max(|s_i|,|t_i|)+\frac1{\sqrt2}\sum_{i<j}
\left[\max(|s_i+s_j|,|t_i+t_j|)+\max(|s_j-s_i|,|t_j-t_i|)\right].
\]

`B_10_to_165_witnesses.json` stores **156 actual signed permutations** that satisfy `W_B(p)>U_B(n)` in **exact Q(sqrt(2)) arithmetic**. For 155 of these, a previous type-D signed-permutation certificate already sufficed when transferred to `B`. The sole failed transferred case was `n=12`; a new independent local search found

`(-8,0,10,-7,11,9,4,-6,3,-2,-5,-1)`.

It gives `W_B12=1437+194sqrt(2)≈1711.3574`, versus `U_B12≈1705.3575`. All exact comparisons are verified without float decisions.

For the tail, the V3 random-rank 3-sphere strategy yields

\[
L_B(n)\ge\frac{2\sqrt2}{3}n(n-1)(n-2)+3n^2-2n.
\]

Subtracting `U_B` gives, exactly,

\[
G_B(n)=\left(\frac{2\sqrt2}{3}-\frac{1152}{1225}\right)n^3
+\left(\frac{153-118\sqrt2}{35}\right)n^2
+\left(-\frac{2077}{630}+\frac{7\sqrt2}{3}\right)n
+\frac4{27}(\sqrt2-1)-\frac8{729n}.
\]

The coefficient of `sqrt(2)` in `G_B`, and its first two derivatives, are strictly positive for `n>=166`. In `verify_v18.py`, replace `sqrt(2)` by the exact rational lower bound `1607521/1136689`, verify `G_B(166)>0` and its first two derivatives >0, and use `G_B'''=6(2sqrt(2)/3-1152/1225)+48/(729n^4)>0`. Thus `G_B(n)>0` for every real `n>=166`.

The unrestricted quantum maximum is `Q_B(n)=n³`. For `n>=11`, the orbit-Cauchy upper `L_B<=sqrt(2)H_B` is below `Q_B(n)`; `n=10` uses the separate V3 exact algebraic lattice bound `L_B(10)<=780+311sqrt(2)/2<1000=Q_B(10)`. As a result all normalized `B_n` for `n>=10` have a quantum-over-one-bit separation and exclude Schmidt number <=3.

## 5. Exceptional E7: a short general 4-design vector-rank obstruction

This **separate, more experimentally compact** result uses only 63 settings per party. The 63 positive E7 integer roots `r` are given in `verify_E7_4design.py`; they have `||r||²=8` and lie in `sum_i r_i=0` in `R^8`. The script symbolically verifies the full **210-coefficient quartic polynomial identity**

\[
\sum_{r\in E_7^+}(r\cdot x)^4=192\|x\|^4,
\qquad \sum_i x_i=0.
\]

After unit normalization, the 63 roots form a half-antipodal spherical 4-design in real dimension 7, and `R^T R=9P`, with `P` the projection onto the 7D zero-sum hyperplane. The 4-design fact is established root-system mathematics and NOT new.

Let `H>=0`, `tr H=1`, `rank H<=k` on that seven-dimensional space and `λ=||H||_op∈[1/k,1]`. Set `q_i=r_i^T H r_i`. Exact second and fourth moments imply

\[
\frac1{63}\sum_i q_i=\frac17,
\qquad
\frac1{63}\sum_i(q_i-\tfrac17)^2=
\frac2{63}\left(\operatorname{tr}H^2-\frac17\right).
\]

The exact tangent remainder for the square-root function gives

\[
\sum_i\sqrt{q_i}\le\sqrt{567}-
\frac{\operatorname{tr}H^2-1/7}
{(1/\sqrt7)(\sqrt\lambda+1/\sqrt7)^2}.
\]

Rank `<=k` implies `tr H²>=λ²+(1-λ)²/(k-1)`. There is also a completely *interval-free* shorter proof sufficient for the Schmidt-number-four witness: for `k<=5`, let `λ` denote the top eigenvalue. If `λ<=1/2`, then `tr(H²)-1/7>=2/35`, while the denominator is strictly smaller than `(19/50)(71/100+19/50)^2` using `1/sqrt7<19/50` and `1/sqrt2<71/100`. A rational comparison shows the quotient exceeds `1/8`. If `λ>=1/2`, then `tr(H²)-1/7>=19/112`, while the denominator is smaller than `(19/50)(1+19/50)^2`; again the quotient exceeds `1/8`. Thus **without any interval checker** one already has `V_5(E7)<=(sqrt567-1/8)^2≈561.06<563`. The stronger `1/5` statement below improves the experimental threshold and is independently certified.

For **k=5**, 80 exact rational λ-intervals prove the last deficit is at least `1/5`; for **k=6**, 100 exact rational λ-intervals prove it is at least `19/200`. The interval certificates use exact integer-square-root ceiling bounds, and all inequalities are strict with no floating-point decisions. Consequently,

\[
\boxed{\mathcal V_5(E_7)\le(\sqrt{567}-1/5)^2\approx557.5153<563,}
\]
\[
\boxed{\mathcal V_6(E_7)\le(\sqrt{567}-19/200)^2\approx562.48<563.}
\]

The original E7 one-bit strict classical value is `L_1bit(E7)=563` (the V1 root-orbit modular proof is a dependency), while the unrestricted quantum value is `Q(E7)=567` (seven real root directions, with local dimension 8 Clifford realization). Thus any E7 Bell score > `(sqrt567−1/5)^2` certifies Schmidt number >=4 in the standard no-communication quantum model; a score >563 simultaneously beats a classical protocol assisted by one bit. **Real vector rank seven is necessary and sufficient to beat the one-bit bound** in this E7 family, but this is NOT a proof that four-dimensional quantum Hilbert spaces are impossible.

The **Schmidt-number-only** visibility threshold in the uniform-correlation attenuation model is `(sqrt567−1/5)^2/567≈98.327%`; to *also* exceed the one-bit classical bound, the threshold is `563/567≈99.295%`. Both assume ideal realization of the `Q=567` strategy and homogeneous visibility; these are not detection-efficiency or finite-statistics claims.

### General 4-design lemma (candidate transferable mathematical contribution)

For an antipodal spherical 4-design, choose `m` unit directions in `R^r`, one per antipodal pair, forming a tight frame `R^T R=(m/r)I`. Then any rank-`k<r` vector Gram strategy satisfies

\[
\mathcal V_k(RR^T)\le
\left[\frac{m}{\sqrt r}-\frac{m}{r(r+2)}
\min_{\lambda\in[1/k,1]}
\frac{\lambda^2+(1-\lambda)^2/(k-1)-1/r}
{(1/\sqrt r)(\sqrt\lambda+1/\sqrt r)^2}
\right]^2.
\]

When the bracket is negative, use its nonnegative part before squaring. For E7, `m=63,r=7`, the prefactor is exactly one. This is a synthesis of established frame-design and square-root concavity facts; its novelty as an abstract theorem needs independent priority review. Its **specific 63-input Schmidt-number threshold** is the new target result.

## 6. Verification, dependencies and boundary

Run:

```bash
python verify_v18.py
python verify_E7_4design.py    # needs sympy for a 210-coefficient symbolic audit
```

All finite type-A and type-B witnesses are STATIC. The search code, `optimize_typeA.cpp` and `optimize_typeB.cpp`, is preserved separately but never invoked by the final theorem verifiers. The V3/V13/V17 source theorems are inspected dependencies, not silently relabeled as newly proved in this note.

**Unresolved:** actual ququart-local optimum for these Bell families; improving E7's statistical sample efficiency; proving the complete E7 orbit statement from first principles or in Lean; independent peer review and exhaustive novelty check. In particular, no claim is made that Schmidt rank 4 **suffices** for the violations.

**Sources for priority audit:** Márton et al. (2024) DOI 10.1038/s41534-024-00874-1; Tsirelson vector correlations; Briët–de Oliveira Filho–Vallentin (2014) rank-constrained Grothendieck problems; 2019 *Euclidean Design Theory* (E7 5-design); recent Schmidt-number-witness work in *Phys. Rev. A* (2026); E7 4-design and spherical moments are NOT claimed as first discoveries.
