# V26–V29: exact one-way message complexity of the complete simply-laced ADE Gram correlations

**Research date:** 2026-11-28.  **Scope:** exact full bipartite *correlation tables* under shared randomness, binary Alice/Bob outputs, and a fixed finite one-way Alice-to-Bob **message alphabet**.  Evidence: analytical proofs below + exact arithmetic checker `verify_new.py` + symbolic checker `verify_symbolic.py`.  Abstract Weyl twirl/zonotope theorem imported from the earlier V25 theorem, not Lean formalized here.  These are mathematical findings relative to the supplied project materials, not certified literature-priority claims.

## Theorems (new)

Let `R` be one unit vector per antipodal root pair in an irreducible ADE root system, `m=|R|`, `G=(r_i·r_j)`, `K=||G||_F²−m`.  The target is the full table `E_ij=G_ij` and optionally unbiased marginals. Let `q_min(G)` be the least number `q` of possible one-way classical messages, with unrestricted preshared randomness. Sending one binary bit means `q=2`; a **trit** means `q=3` and requires two bits in a fixed-length binary implementation.

**Theorem 1 — Complete classification.**

| irreducible root system | exact `q_min(G)` |
|---|---:|
| A1 | 1 |
| A_n, 2≤n≤15 | 2 |
| A_n, n≥16 | 3 |
| D_n, 4≤n≤9 | 2 |
| D_n, n≥10 | 3 |
| E6 | 2 |
| E7, E8 | 3 |

Equivalently, the full ADE family has exact worst-case communication alphabet size **three**, independent of rank, even though the number of settings and physical quantum Hilbert dimension can grow without bound.

**Corollary — Reducible simply-laced root systems.** If `R=R_1 ⊕ ... ⊕ R_k` is an orthogonal direct sum of irreducible ADE components, then `q_min(G_R)=max_i q_min(G_Ri)≤3`. The lower bound follows by restriction to any one component. For the upper bound, use the component protocol independently, padding the smaller alphabets to the common `q`; multiply outputs associated with each component by an independent preshared fair sign `ξ_c`. Within-component correlations are preserved (`ξ_c²=1`), while for distinct components the independent signs force all cross-block correlations to zero. Thus the classification also covers every *finite simply-laced crystallographic root system*, including reducible ones.

**Theorem 2 — Exact E8 one-bit value and noise threshold.** For the full 120×120 E8 Gram Bell functional, `L_2(G_E8)=1753` exactly. Consequently on the diagonal-preserving family `C_beta=I+beta(G−I)` (`0≤beta≤1`), the largest exactly one-bit-simulable beta is **1633/1680**. This does **not** settle the different uniform visibility path `eta G`.

**Theorem 3 — Pure Weyl trit simulation of E7 and E8.** In both cases there exists a deterministic q=3 protocol with every diagonal entry one and Bell score exactly `Q=||G||_F²` (E7: 567; E8: 1800). Uniform signed Weyl twirling of this single protocol produces **the entire exact Gram correlation table directly**, without a second identity-protocol mixture. Full 63² and 120² entries checked in `verify_new.py`.

## A. General bridge from witness to exact full-table simulation (V25 dependency)

For a simply-laced irreducible ADE root system, `L_q(G) = max_{B_1,...,B_q in Z} sum_i max_t |r_i·B_t|`, where the zonotope is `Z=sum_j[-r_j,r_j]`. Separate convexity gives an optimal tuple of Weyl-chamber vertices. For a vertex `B_t`, the sign vector `b_j^t=sign(r_j·B_t)` is self-consistent (`B_t=sum_j b_j^t r_j`) and all pairings are nonzero. Alice selects a message maximizing `|r_i·B_t|` and sets her outcome to `b_i^t`. Hence all diagonal terms equal 1.

Under signed Weyl twirling, the only nonzero invariant signed pair-orbit coordinates are the diagonal and the nonorthogonal orbit (`G_ij=±1/2`). Orthogonal pairs are sign-frustrated and average to zero. A deterministic diagonal-perfect q-message protocol with score `s` therefore twirls to `C_gamma` with `gamma=(s−m)/K`. When `s≥Q=m+K`, `gamma≥1`; a shared-random mixture of this twirled protocol with the no-message identity table `I` in weights `1/gamma` and `1−1/gamma` reproduces `G`. When `s=Q`, Weyl twirling alone reproduces `G`.

The converse is immediate: any classical q-message table obeys `<G,E>≤L_q(G)`. If `L_q(G)<Q`, exact simulation of `G` is impossible. The zero-bit bound is `L_1=m+(2/3)K<Q` (V23); so `q_min≥2` for rank ≥2.

The signed-orbital, vertex, and root-pair transitivity facts are classical Weyl group statements; computer orbit checks are for finite certificates, not a substitute for the general theorem.

## B. A_n: exact one-bit transition at n=15/16

Write `N=n+1`, roots `e_j−e_i` for `0≤i<j<N`, with root norm squared 2. A chamber vertex is the coordinate sequence `B_i=2i−N+1`. Let `m=N(N−1)/2`. The Gram quantum score and local optimal score are

`Q=m N/2`,  `H=m (N+1)/3`.

The universal two-message Cauchy bound `L_2≤sqrt(2)*H` yields `L_2<Q` whenever `8(N+1)^2<9N^2`, which holds for **all `N≥17`**, since it is equivalent to `N²−16N−8>0`.

For `N=16` use the explicit permutation

`π=[10,7,3,8,12,1,15,0,6,11,14,2,5,13,9,4]`.

Choose the two Bob Weyl vertices `B_i=2i−15` and `B'_i=2π(i)−15`. Alice sends the index of the vertex maximizing its root pairing and sends the matching sign as output. Its exact Bell score is

`Σ_{0≤i<j<16} max(|j−i|, |π(j)−π(i)|)=960=Q(A15)`.

The `A15` Gram table is thus simulated exactly by its Weyl twirl. For **every** `2≤n<15`, take the submatrix indexed by roots supported on the first `n+1` coordinates of `A15`: the same protocol restricted to those settings reproduces `G(An)`. Thus one bit works for all `A2,...,A15`, and fails for `A16,...`.

## C. A_n: why three messages suffice in every rank

Let `N=n+1`; draw three independent uniform random permutations of `0,...,N−1` and form their Weyl vertices. For any fixed root `e_j−e_i` the three absolute root pairings divided by the root squared length have the laws of three independent variables `Y_t=|K_t−L_t|`, where each `(K_t,L_t)` is an ordered pair of distinct uniform integers in `0,...,N−1`. Write `M_N=E max(Y_1,Y_2,Y_3)`. Its CDF is exactly

`P(Y≤z)=z(2N−z−1)/(N(N−1)),  0≤z≤N−1`.

By the tail-sum formula and finite power-sum identities,

`M_N= (N+1)(57N^4−147N³+120N²−42N+8)/(105N²(N−1)²)`.

More decisively, the **exact positive factorization** is

`M_N−N/2 = (N−2)(3N−2)(3N³+18N²−9N+4)/(210N²(N−1)²) > 0` for `N≥3`.

The third factor is positive as `3N³+18N²−9N+4=3N(N²+6N−3)+4` and `N≥3`. The expected deterministic q=3 Bell score is `m M_N > m N/2=Q`. Some triple of Weyl vertices therefore has score `>Q`, and Section A converts it to an exact full-table three-message protocol. The displayed formula and factorization are independently verified symbolically using `verify_symbolic.py`.

## D. D_n: a three-message probability theorem for every n≥4

The projective roots are `e_i±e_j` with squared norm 2. A chamber vertex has coordinates `2s_i k_i`, where `(k_i)` is a permutation of `0,...,n−1` and the signs form an even signed permutation. Since one coordinate is always zero, the signs on the nonzero coordinates are jointly uniform; parity can always be adjusted at the zero coordinate.

Let `m=n(n−1)`, `Q=n(n−1)²`. Draw three independent uniform chamber vertices. For each pair `i<j`, the mean of its two root contributions is twice `M_n`, where `M_n=E max(Y_1,Y_2,Y_3)` and each `Y=|sK+tL|` for independent fair signs `s,t` and distinct uniform ordered `K,L∈{0,...,n−1}`. Consequently the **mean** q=3 Bell score is `n(n−1)M_n`. We need `M_n>n−1`.

**For n≥24:** Couple the discrete pair to independent continuous `U,V~Uniform[0,1]` via `K=floor(nU)`, `T=floor((n−1)V)`, `L=T+1_{T≥K}`. This is exactly a uniform ordered pair of *distinct* discrete ranks, and `|K−nU|<1`, `|L−nV|<2`. Therefore the discrete signed `Y` differs by at most three from `nY_cont`, where `Y_cont=|sU+tV|`. The same Lipschitz bound holds for the maximum of three i.i.d. draws.

The continuous CDF is

`F(y)=y−y²/4` for `0≤y≤1`; `F(y)=1−(2−y)²/4` for `1≤y≤2`.

Direct rational polynomial integration gives `E max(Y_cont,1,Y_cont,2,Y_cont,3)=38/35`. Thus

`M_n ≥ 38n/35−3 > n−1` for all `n≥24` (indeed `3n>70`).

**For 4≤n≤23:** Enumerate only the `(k,l)` *two-coordinate* distribution, not enormous Weyl groups. At each `z=0,...,2n−4`, count

`A_z = #{k≠l: k+l≤z}`,  `D_z = #{k≠l: |k−l|≤z}`.

Then the CDF of `Y` is `(A_z+D_z)/(2n(n−1))`, and

`M_n=Σ_{z=0}^{2n−4} [1−((A_z+D_z)/(2n(n−1)))³]`.

`verify_new.py` computes each term as `Fraction` and proves `M_n>n−1` for all 20 integers `4,...,23` (minimal finite gap is `359/864` at n=4). Hence q=3 works in **all D_n**.

**Exact one-bit boundary:** V23 supplies a signed permutation `t=(4,-1,-8,5,-7,-3,6,0,2)` for `D9` with deterministic two-message score `576=Q(D9)`; all `D4..D8` are root subsystems and inherit exact one-bit simulation. For all n≥10,

`L_2≤sqrt(2)*H`, `H=n(n−1)(2n−1)/3 < Q/sqrt(2)`,

since `2(2n−1)^2 < 9(n−1)^2` is equivalent to `n²−10n+7>0` for `n≥10`. Therefore `q_min=3` exactly for all D_n of rank≥10.

## E. E6, E7, E8: finite certificates, no high-cost group enumeration needed

E6's one-bit full-table simulation is from the earlier V25 certificate (`L_2=220 > Q=216`). Its exact 36² table was checked there and is deliberately not repeated.

For E7 use integer roots squared length 8 (the projective 63-root realization in V22) and three Weyl vertices:

```
[-19,-15,-11,-7,-3,1,5,49]
[-7,33,1,-11,21,-19,13,-31]
[25,5,21,-7,9,1,-11,-43]
```

For E8 (120 integer roots of squared length 8) use:

```
[0,4,8,12,16,20,24,92]
[20,4,68,0,8,-44,24,-48]
[-28,-16,-72,20,0,44,-8,36]
```

For each row (root) choose the vertex maximizing `|r_i·B_t|`, use Bob's chamber signs, and output Alice's same-setting Bob sign. Integer scores are respectively `567=Q(E7)` and `1800=Q(E8)`, with all diagonal entries 1. A **single signed Weyl twirl** therefore gives `G` exactly. `verify_new.py` independently builds Weyl root reflections, finds all signed ordered-pair orbits including frustration, and verifies every full Gram entry exactly.

One bit is impossible by previous E7 bound `563<567` (V22) and the new E8 exact `1753<1800`.

For E8 with two messages, use the original chamber vertex `B0=(0,4,8,12,16,20,24,92)` and

`B1=(24,4,72,-44,12,-20,40,-8)`.

All 120 root pairings with both vertices are nonzero, each vertex equals its chamber signed-root sum, and the deterministic one-bit objective is **1753 exactly**. The previous V25 Cauchy inequality gives

`L_2(E8) ≤ floor(sqrt(2)*H_E8) = floor(1240 sqrt(2)) = 1753`.

Thus `L_2(E8)=1753` and the diagonal-preserving visibility is `(1753−120)/1680=1633/1680`. The standard full-correlation Weyl twirl plus marginal-flipping shared sign recovers unbiased Alice/Bob marginals.

## Proof/evidence limits

* Exact computer checks validate the finite arithmetic, deterministic strategies, and orbit projections. The infinite Weyl-zonotope correspondence and signed pair transitivity are proved mathematically in the V25 dependency, not mechanically verified by a Lean kernel.
* The three-message protocols reproduce the **specific full-root finite Gram table**, not arbitrary measurements in the same Hilbert space; these facts are compatible with the 2026 impossibility of bounded finite communication for *all* continuous ququart correlations.
* `q_min=3` concerns a three-symbol message, equivalent to a fixed-length two-bit message but not identical to three binary bits.
* All statements refer to ideal target correlators, with zero marginals achieved by one shared global output sign. Shared randomness may use very large support; it is not included in communicated bit cost.
* References from supplied earlier work: V22–V25 proof and exact certificates, including V25 complete-slice theorem; Márton et al., *npj Quantum Information* (2024), DOI: 10.1038/s41534-024-00874-1. External novelty review remains necessary before publication.
