# V25 — A single Gram Bell witness completely controls ADE diagonal-preserving communication models

Date: 2026-11-28. Status: human-readable theorem + finite exact protocol certificates (E6), rigorous norm obstruction (E8), exhaustively enumerated E6 chamber orbit. **No claim of literature priority or fully Lean-formal proof.**

## Main theorem (all simply-laced irreducible ADE, any finite one-way message alphabet)

Let `R={r_1,...,r_m}` be one choice of unit vector from every antipodal root pair of a simply-laced irreducible A,D,E root system of rank at least 2. Set `G_ij=r_i·r_j`, `K=||G||_F²-m>0`, and `C_beta=I+beta(G-I)` for beta∈[0,1]. Let `L_q(G)` be the maximum of `<G,E>` over deterministic protocols where Alice has q possible messages to Bob (q=1 means no communication, q=2 one bit, q=2^k k bits), and allow unlimited pre-shared randomness in full simulation.

**Theorem:**

`C_beta is exactly simulable using at most q one-way classical messages + shared randomness` **iff** `m+beta K<=L_q(G)`.

In particular, the root Gram Bell functional `G` is a **complete witness along this one-parameter slice** of the full correlation polytope for EVERY finite q, not simply q=2. This claim is NOT that a single Bell witness characterizes the full q-message correlation polytope in arbitrary directions.

### Proof

1. **Necessity:** `<G,C_beta>=m+beta K`, and every q-message protocol obeys `<G,E><=L_q` by the definition of its support function.
2. **Vertex reduction:** For deterministic Alice output `a_i∈{±1}`, message `μ_i∈[q]` and Bob responses `b_j^t∈{±1}`, put `B_t=sum_j b_j^t r_j`. Optimizing Alice first yields the exact expression

   `L_q(G)=max_{B_1,...,B_q ∈ Z} sum_i max_t |r_i·B_t|`, where `Z=sum_j [-r_j,r_j]` is the root zonotope.

   This is separately convex in each B_t, so there is an optimum with all B_t vertices of Z. The root hyperplane arrangement equals the Weyl chamber arrangement; all zonotope vertices are Weyl transforms of the positive-root sum `B=sum_i r_i`. Moreover, each such vertex lies strictly within its defining Weyl chamber and is **self-consistent**: `B_t=sum_j sign(r_j·B_t)r_j`.
3. **Perfect diagonal optimum:** Let each Bob bit string be `b_j^t=sign(r_j·B_t)`. For each Alice input i choose t maximizing `|r_i·B_t|` and set `a_i=sign(r_i·B_t)=b_i^t`. Then `E_ii=1` for every i with no loss of Bell score; all chosen B_t are unchanged.
4. **Signed Weyl twirl:** For any Weyl transformation `w`, each line representative is mapped to `w r_i=σ(w,i)r_{π_w(i)}`. Acting simultaneously on the whole deterministic table, including its sign cocycle, preserves the Bell score and q-message implementability. Average uniformly over the finite Weyl group. For an irreducible ADE system the signed pair orbitals have exactly two unfrustrated sectors: diagonal and nonorthogonal; orthogonal pair sectors are sign-frustrated by the reflection in the first root. The nonorthogonal sector is a signed Weyl orbit. Consequently the twirled table with every diagonal 1 must be `I+gamma(G-I)` for some real gamma. Its Bell score equals L_q, giving **`gamma=(L_q-m)/K`**.
5. **Interpolate to any smaller beta:** A zero-message shared-random lookup table `ξ_i` with iid uniform independent signs gives exactly `I`, since `E[ξ_iξ_j]=δ_ij`. Mixing this I-table and the twirled optimal q-message table with coefficient `beta/gamma` gives `C_beta` whenever `0<=beta<=min(1,gamma)`. Necessity and sufficiency match.

The result is a statement about full correlation matrices. If one additionally requires zero Alice/Bob marginals, multiply both parties' outputs by one additional shared uniform sign. It does not require reproducing any arbitrary nonspecified marginals.

## Complete zero-bit threshold: universal ADE 2/3

A chamber sign strategy under rank-two Weyl twirling produces diagonal 1, orthogonal correlations zero, and for a nonorthogonal root pair `(r_i,r_j)` of inner product ±1/2, the six-element local `A2` subgroup average of sign products is ±1/3. Thus this twirl yields exactly `C_(2/3)`. Since the chosen chamber sign vector maximizes the zero-bit Gram value, by the main theorem `L_1=m+(2/3)K` and the zero-bit threshold is exactly **2/3 for all ADE**.

## Exceptional hierarchy E6 / E7 / E8

All three take the full projective root-line Gram matrix (no settings discarded). The exact arithmetic certificates and communication classification are:

| Root | settings m | K=||G||²-m | H=local Bell optimum | one-bit Bell bound/value | quantum Bell Q=m+K | ideal G exactly one-bit simulable? |
|---|---:|---:|---:|---:|---:|---|
| E6 | 36 | 180 | 156 | **L₂=220 exactly** | 216 | **Yes** |
| E7 | 63 | 504 | 399 | **L₂=563 exactly** (V22) | 567 | **No** |
| E8 | 120 | 1680 | 1240 | **L₂≤1753** | 1800 | **No** |

### Uniform Cauchy upper on one-bit Bell values

For any root zonotope (all vertices have common norm squared H), the one-bit support function obeys

`L₂=1/2 max_{B0,B1∈Z} ( h_Z(B0+B1)+h_Z(B0-B1) )`

`<= (sqrt(H)/2) max_{B0,B1∈Z}(||B0+B1||+||B0-B1||) <= sqrt(2) H`.

Here unit roots are used throughout; h_Z denotes the zonotope support function, and `||B0||,||B1||<=sqrt(H)`. Since Gram coefficients are 1 on diagonal, 0 on orthogonal off-diagonal, and ±1/2 on the remaining *even number* of ordered off-diagonal pairs, every deterministic Bell value is integer. Thus **`L₂<=floor(sqrt(2)H)`**.

E6: H156 gives `floor(sqrt(2)*156)=220`. `verify_v25.py` checks a concrete second vertex

`B0=(0,0,0,0,4,8,12,32), B1=(10,10,10,-2,10,18,-22,6)`

in an 8D integer-scaled E6 embedding (root squared length8), each is an actual chamber sign sum. Alice chooses Bob message t maximizing `|r_i·B_t|` and outputs Bob's same-setting sign. Direct integer scoring gives **220**, hence the upper is exact. E6 Gram quantum score is **216**, but the optimal strategy has every diagonal value 1. Its signed Weyl twirl produces exactly `C_(46/45)` (a classically admissible correlation table, not claimed to be quantum when beta>1). Mix that one-bit protocol with the zero-message identity table in probabilities **45/46** and **1/46**, respectively, and all **36²=1296** entries equal the original E6 Gram matrix exactly. `verify_v25.py` checks all entries in rational arithmetic. Independently `search_E6_onebit.py` enumerates the whole 51,840-element E6 Weyl orbit and confirms no higher score exists. The finite enumeration is extra validation, not needed for the simple analytic upper.

E7: H399 yields `L₂<=564`, improved by the previous V22 modular-gap proof to **563**, less than quantum Q567. Therefore not one-bit simulable; exact diagonal-preserving visibility is `(563−63)/504=125/126`.

E8: H1240 yields `L₂<=floor(1240sqrt(2))=1753`, strictly smaller than Q1800; hence the entire 120×120 E8 Gram correlation is not one-bit simulable. The one-bit diagonal-preserving visibility satisfies the **rigorous upper bound** `beta_E8<=1633/1680` (not an established exact threshold). The zero-bit threshold is precisely 2/3. Obtaining E8's exact one-bit Bell maximum remains open in these artifacts.

## Sources and evidence scope

- Prior: Márton et al., “Beating one bit of communication with and without quantum pseudo-telepathy,” *npj Quantum Information* (2024), https://doi.org/10.1038/s41534-024-00874-1 ; original E7 Bell hierarchy and one-bit Cauchy bound.
- Earlier uploaded Bell A V1–V21 supplies exact E7 refinement and D-family work; V22 revisits E7 exact L₂=563.
- `verify_v25.py`: self-contained exact integer/fraction E6 1296-entry Weyl-twirl certificate and E8 rigorous inequality preconditions.
- `search_E6_onebit.py`: independent exhaustive 51,840 E6 chamber vertex enumeration.
- V23 `verify_ade_local.py` checks all rank-two pairs for A2–A8, D4–D10, E6, E7, E8.
- Weyl chamber / zonotope vertex and signed orbit-transitivity steps are standard *mathematical* statements in the proof, not yet machine-checked in Lean. Full research priority not established by a preliminary web search.

## Next open problems

1. Determine exact E8 one-bit maximum L₂ and hence its exact diagonal-perfect β threshold. The present [bound 1753, Q1800] does not determine it.
2. Apply the universal q-message saturation theorem to q>=4 with exact root-system q-message Bell maximization.
3. Finish V21's **different** uniform-visibility eta G threshold: diagonal drops along eta G, so V22/V25 diagonal-preserving theorems do not solve that question.
4. Reduce chamber geometry / Weyl orbital action to Lean-friendly finite algebraic certificates, with clearly separated abstract assumptions.
5. Establish novelty by a systematic comparison with literature on Platonic Bell matrices, one-way classical communication and Weyl root polytopes.
