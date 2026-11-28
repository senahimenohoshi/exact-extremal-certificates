# V22 — Exact communication-cost transitions on a diagonal-perfect E7 quantum correlation path

Date: 2026-11-28. **New:** the exact thresholds for a continuous diagonal-preserving quantum correlation family, and a general symmetry-saturation transfer theorem. **Dependencies:** the explicit V21 protocol A; an independently restated E7 zonotope/Weyl arithmetic argument underlying the earlier V1 563 bound. This is not a proof of the still-open *uniform visibility* threshold of `eta*G`.

## 1. Model and exact theorem

Let `rho_0,...,rho_62` be the 63 oriented E7 positive roots of squared norm 8, explicitly enumerated in `verify_v22.py`, and let

`G_ij = rho_i · rho_j / 8`, `C_beta = (1-beta)I_63 + beta G`, `0 <= beta <= 1`.

Thus `(C_beta)_ii=1` for **every** beta; for `i != j`, `(C_beta)_ij=beta G_ij`. With fair individual binary outcomes the desired entire behavior is `P(a,b|i,j)=(1+ab (C_beta)_ij)/4`. All randomness described below is preshared and does not count as communication.

**Theorem (exact communication hierarchy).**

* A zero-communication (Bell-local) simulation exists **if and only if** `0 <= beta <= 2/3`.
* A shared-random, **Alice-to-Bob one-bit** exact simulation exists **if and only if** `0 <= beta <= 125/126`.
* For `2/3 < beta <= 125/126`, one bit is necessary and sufficient. For `125/126 < beta <= 1`, at least two bits of classical one-way communication are necessary. We do **not** claim two bits suffice in this last region.
* Every `C_beta` on this path is a mathematically valid binary-output quantum correlation. No **fixed** small local Hilbert dimension is claimed for the whole path.

The two thresholds correspond to exact E7 Bell scores `L_0(G)=399` and `L_1(G)=563`, **with a matching deterministic strategy at every threshold whose 63 diagonal correlations are all +1**. All 3969 entries of each endpoint construction are verified exactly in `verify_v22.py`.

## 2. Generic symmetry-saturation transfer theorem

Let G be a symmetric m×m unit-diagonal real Gram matrix, let H be a finite signed-permutation group satisfying `hGh^T=G` for every `h in H`, and assume that its invariant real matrix subspace (under simultaneous signed conjugation) is precisely `span{I,G-I}`. Let `K=||G||_F^2-m>0`. For some classical communication resource R, assume that its correlation set is convex and H-invariant, and the optimum `L_R(G)=max_E <G,E>` is achieved by a *deterministic* R-admissible strategy E with **all** `E_ii=1`. Then the threshold of that resource on `C_beta=I+beta(G-I)`, `0<=beta<=1`, is exactly

`beta_R = (L_R(G)-m)/K`, provided `0<=beta_R<=1` and the diagonal-only table I is admissible to resource R.

**Proof.** Group average `T_H(E)` remains admissible, retains the unit diagonal, and lies in the 2-dimensional invariant subspace; hence `T_H(E)=I+b(G-I)`. Since G is H-invariant, `<G,T_H(E)>=<G,E>=L_R(G)`, so `b=(L_R(G)-m)/K`. For every `beta<=b`, mixing that twirled E with I realizes `C_beta`. Conversely every resource-R table F satisfies `<G,F><=L_R(G)`; applying this to `C_beta` gives `m+K beta<=L_R(G)`. QED.

**Why I is zero-bit local:** preshare 63 independent fair signs `z_i`, and output `z_i` for input i. Then `E[z_i z_j]=delta_ij`, and marginals are zero. The theorem applies to zero-bit and any fixed number of one-way bits. This general criterion is a mathematical transfer observation; the group-average and association-scheme ideas themselves are established methods, and independent priority research is needed before claiming this criterion as new.

For E7, the signed Weyl pair orbits have sizes 63 (diagonal, consistent), 2016 (nonorthogonal, consistent), and 1890 (orthogonal, sign-frustrated). Therefore the H-invariant subspace **is** `span{I,G-I}` and `K=2016*(1/2)^2=504`.

## 3. Zero-bit transition: beta = 2/3

The 63 E7 vectors form a tight frame and, after scaling the roots by sqrt(8), their root zonotope's vertices form one Weyl group orbit of squared norm `H=3192`. Any signed root sum `u=sum_i a_i rho_i` lies in this zonotope and thus satisfies `||u||²<=3192`. Every zero-bit deterministic correlation is `E_ij=a_i b_j`, giving

`<G,E>=(sum_i a_i rho_i)·(sum_j b_j rho_j)/8 <=3192/8=399`.

The all-ones strategy `E_ij=1` attains 399 because `B=sum_i rho_i` has `||B||²=3192`. It has diagonal sum `D=63` and signed nonorthogonal off-diagonal sum `T=672`. Exact Weyl twirling therefore gives diagonal coefficient 1 and signed nonorthogonal coefficient `672/2016=1/3`, equal to `(2/3)G_ij` for nonzero off-diagonal `G_ij=±1/2`. Orthogonal entries vanish. Hence `T_H(E)=C_(2/3)`.

For every beta below 2/3, mix with local I. For any beta above 2/3, its Bell score `63+504 beta` exceeds 399. This proves the **exact zero-bit threshold**.

## 4. Rigorous 563 one-bit bound, independently reconstructed

The exact root system uses 28 integer roots `2(e_j-e_i)` with i<j and 35 half-type roots in `{±1}^8` with four plus signs including coordinate 7. All 126 signed roots are reflection-closed, all have norm squared 8 and coordinate sum 0. Explicit chamber vector `x=(0,1,2,3,4,5,6,100)` has positive dot product with every root. The standard chamber-transitivity theorem of finite real reflection groups implies every vertex of the signed-root zonotope is a Weyl transform of

`B=(-19,-15,-11,-7,-3,1,5,49)`, `||B||²=3192`.

A useful elementary modular fact, not requiring chamber enumeration, is that **every signed sum of the 63 oriented roots has all eight coordinates odd and equal modulo 4**. To see this, take any two coordinate positions. Exactly 32 of the 63 roots have coordinate difference congruent to 2 mod 4, and the other 31 have difference 0 mod 4. A signed sum therefore has coordinate differences divisible by 4, independently of its 63 signs. All its coordinates are odd since 35 half-type roots contribute odd parity.

The one-bit optimization can be written as

`16 L_1(G) = max_{P,Q,S,T in Vert(Z)} [ P·(S+T) + Q·(S-T) ]`.

To verify the equality, let P,Q be Bob's two signed root sums; Alice's output and message are equivalent to two independent signed sums S,T after the substitution `c_i=a_i(-1)^{msg_i}`. The objective is separately linear in all four signed sums, so the maximum is attained at zonotope vertices.

Each vertex has squared norm H. Hence the exact Euclidean identity is

`||5(S+T)-7P||² + ||5(S-T)-7Q||² = 198 H -1120 L_1(G)`.

By independent Weyl transformations sending P and Q to B, and because Weyl maps signed root sums to signed root sums, both transformed `(S+T)` and `(S-T)` have all coordinates congruent to 0 or 2 modulo 4. A coordinate-by-coordinate nearest-residue calculation gives, for `u` in either uniform even residue class,

`||5u-7B||² >= 248`.

The two residue choices `0 mod 4` and `2 mod 4` each have **exact minimum 248**, checked by the 8 residuals in `verify_v22.py`. Thus

`198*3192 -1120 L_1(G) >= 496`, i.e. `L_1(G) <= 3947/7 < 564`.

The score of every deterministic one-bit strategy is an **integer**, because its 2016 half-integer off-diagonal contributions sum to an integer (even count), while all diagonal terms are integral. Hence `L_1(G)<=563`. The explicit signed-sum witnesses

`P=B`, `Q=(-39,9,21,13,-15,-3,25,-11)`

are self-consistent Bob best responses and yield `sum_i max(|rho_i·P|,|rho_i·Q|)/8=563`. Consequently **`L_1(G)=563`**. This arithmetic result was already present in the V1 archive, with a partial Lean certificate; V22 restates and independently checks the chain, **not** claiming this number itself as a fresh discovery. The finite code does not mechanically formalize the standard chamber-transitivity theorem.

## 5. Exact one-bit transition: beta = 125/126

`strategy_A.json` contains **one** explicit deterministic one-bit protocol extracted verbatim from V21: Alice has 63 output signs and 63 one-bit messages, Bob has two 63-sign response tables. Its exact statistics are

`D=sum_i E_ii=63`, `T=sum_{i!=j,G_ij!=0} sign(G_ij) E_ij=1000`.

Thus every same-input correlation is +1, and the Weyl twirl gives off-diagonal signed coefficient `1000/2016=125/252=(125/126)*(1/2)`, while orthogonal entries vanish. Its twirled table is **exactly** `C_(125/126)`. The group action is local relabeling and output-sign flipping, leaving the one-bit communication resource unchanged. A shared global output flip balances both marginals, giving the complete joint distribution. All entries are checked with exact fractions and signed-pair orbit BFS.

The full Gram Bell score on `C_beta` is

`<G,C_beta>=63+504 beta`.

The proven bound 563 implies `beta <=(563-63)/504=125/126`. The endpoint strategy realizes equality, and mixing with local I realizes all smaller beta. Therefore the exact one-bit threshold equals `125/126`.

## 6. Quantum validity, ranks, and a quantitative robustness corollary

The integer-root tight frame identity is `sum_i rho_i rho_i^T=72 I_8-9 J_8`. Therefore G has eigenvalue 9 of multiplicity 7 and eigenvalue 0 of multiplicity 56. The family `C_beta=(1-beta)I+beta G` has eigenvalues `1+8 beta` (multiplicity 7) and `1-beta` (multiplicity 56). Thus `C_beta` is a real unit-diagonal PSD Gram matrix for every `beta in [0,1]` and realizes a valid quantum binary-output correlation by Tsirelson's vector characterization. In particular `rank(C_beta)=63` for beta<1 and `rank(C_1)=7`. This is a mathematical dimension distinction and **does not** assert a specific small-d implementation for all beta.

For beta>125/126, every one-bit model F obeys a **quantitative** correlation-error lower bound

`max_ij |(C_beta)_ij-F_ij| >= (504 beta-500)/1071`,

because `<G,C_beta-F> >=504 beta-500` and `sum_ij |G_ij|=63+2016/2=1071`. For the full binary probability behavior, at least one input pair has total-variation distance from any one-bit simulator at least `(504 beta-500)/2142` (using bounded correlation test `ab`). No numerical solver or sampling error enters this bound.

## 7. Distinction from the open V21 white-noise problem

The V21 *uniform* attenuation family is `eta G`, in which **diagonal** correlations also equal eta. The V22 path instead fixes all diagonal correlations to one; the exact rational endpoint does NOT close the uniform problem. V21 gives the uniform exact-simulation lower bound `eta >=125/126`, while the reconstructed exact Bell upper 563 yields `eta <=563/567`; the remaining visibility gap is **1/1134**. The candidate global inequality `max_{one-bit E}<2G-2I,E> <=1000` would close the uniform threshold at 125/126, but is still NOT proved.

## 8. Files and provenance

- `verify_v22.py`: standard-library, exact integer/Fraction checks for root closure, modular class, the 563 bound, both deterministic endpoint witnesses, the signed Weyl orbits, and **3969** exact entries of *each* endpoint twirl.
- `strategy_A.json`: **only** the one newly reused deterministic V21 strategy, embedded for standalone reproducibility; V1–V21 are not redundantly archived.
- `sample_v22.py`: runnable exact-law simulator for rational beta<=125/126. It constructs the 23040-element D6 root stabilizer and 63 projective coset representatives, samples a uniform signed Weyl pair action, and physically transmits 0 or 1 bit depending on beta. Monte Carlo trials illustrate the law, **not** the proof.
- `HIGH_IMPACT_BRANCH.md`: larger conjecture and next exact-certificate priorities.
- `VERIFICATION.log`, `CORE_SHA256.txt`: actual verification outputs and file hashes.

Reference/priority anchor: I. Márton, E. Bene, P. Diviánszky, T. Vértesi, *Beating one bit of communication with and without quantum pseudo-telepathy*, npj Quantum Information **10**, 79 (2024), DOI `10.1038/s41534-024-00874-1`. The original 63-E7 construction, its quantum value 567, exact local 399, and one-bit **feasible** candidate 563 are prior work. Standard Coxeter chamber theory, finite group twirling, PSD Gram representations and Tsirelson's theorem also predate this note. Exact local- and one-bit-cost thresholds **along this explicitly specified C_beta path** and their paired explicit simulator certificates are the contribution currently being evaluated. Independent novelty audit remains necessary before journal claims.
