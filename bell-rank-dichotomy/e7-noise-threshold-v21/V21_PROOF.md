# V21: Exact one-bit simulation of noisy complete E7 root correlations

**Date:** 2026-11-28. **Status:** Constructive theorem with exact independent integer/rational verification. **No claim of optimality.**

## Setting

Let `r_0,...,r_62` be the 63 projective unit root directions of E7 as explicitly built in `verify_v21.py`; all have inner products in `{0, ±1/2, 1}`. Write `G_ij=r_i·r_j`. Let `C_1bit` denote correlations generated using shared randomness, binary outputs and **one bit from Alice to Bob**.

For a uniform-visibility Bell experiment on the maximally entangled root strategy, the target is `P_η(a,b|i,j)=[1+ab ηG_ij]/4`, `a,b∈{±1}`.

### Main theorem

**The full 63×63 behavior at visibility `η=125/126` admits an exact one-bit classical simulation:**

`(125/126) G ∈ C_1bit`.

The same holds for every `0≤η≤125/126` by additional shared-random independent-output mixing.

### The explicit finite certificate

A deterministic one-bit protocol is described by Alice's sign outputs `a_i∈{±1}`, Alice's message `m_i∈{0,1}`, and Bob's two response strings `b_j^0,b_j^1∈{±1}`, so that `E_ij=a_i b_j^{m_i}`. Full arrays for **two** protocols are in `witness_v21.json`.

Define the diagonal sum `D(E)=∑_i E_ii` and the signed nonorthogonal sum `T(E)=∑_{i≠j, G_ij≠0} sign(G_ij) E_ij`. Exact integer evaluation gives:

| Protocol | D | T | Shared-random mixture weight |
|---|---:|---:|---:|
| A | 63 | 1000 | 11/12 |
| B | 57 | 1000 | 1/12 |

The Weyl group of E7 acts on projective lines as a **signed** permutation group. Its action on ordered pairs has three signed orbital classes:

1. 63 diagonal pairs (consistent),
2. 2016 nonorthogonal off-diagonal pairs with inner products ±1/2 (consistent),
3. 1890 orthogonal pairs (sign-frustrated).

Consequently, the simultaneous Weyl twirl of an arbitrary correlation matrix `E` is completely determined by `(D(E),T(E))`: its diagonal coordinate equals `D(E)/63`, its nonorthogonal signed coordinate equals `T(E)/2016`, and its orthogonal coordinate is identically zero.

For the convex mixture `E=(11/12)E_A+(1/12)E_B`, these coordinates become

- diagonal: `(11·63+57)/(12·63)=125/126`,
- nonorthogonal: `1000/2016=125/252=(125/126)·(1/2)`,
- orthogonal: `0`.

Hence the twirl equals `(125/126)G` entrywise. Weyl relabeling and sign flips preserve the one-way one-bit communication class; choosing a random group element and the base protocol only requires **shared randomness**. A further shared fair simultaneous sign flip yields zero marginals and thus the entire claimed binary-output joint probability table.

`verify_v21.py` re-derives all 63 roots, all root-reflection generators, all signed orbit classes and all 3969 final correlations *without floating point or any external package*. It reads the raw two deterministic protocols and exact weights from `witness_v21.json` and prints PASS only if all equalities hold.

## Rigorous bounds on the unknown critical visibility

Define `η_* = max {η∈[0,1] : ηG∈C_1bit}`. Compactness and convexity ensure the maximum exists and lower visibilities are simulable. Our theorem proves

`125/126 ≤ η_*`.

The original **2024 npj Quantum Information** paper proves an E7-root Bell quantum value `Q=567`, an exact *local (zero-bit)* value `L_local=399`, and the general bound `L_1bit≤√2 L_local=399√2<565`. Crucially, **the E7 Bell score is an integer** for every deterministic one-bit protocol: its 63 diagonal coefficients are 1; its 2016 nonzero off-diagonal coefficients are ±1/2, and the sum of an even number of ±1/2 terms is an integer. Every shared-random mixture therefore has a maximum attained at an integer deterministic value. Since `564²=318096 < 2·399²=318402 < 565²=319225`, it follows rigorously that `L_1bit≤564` without invoking the unfinished V1 proof. Hence

`η_* ≤ 564/567 = 188/189`, i.e. `0.992063492… ≤ η_* ≤0.994708995…`. The gap is exactly `1/378≈0.002645503` in visibility.

The earlier V1 research package contains an integer/modular route towards `L_1bit≤563`, which, **if its geometric reduction receives independent full verification**, would improve the right endpoint to `563/567=0.992945326…`. This stronger right endpoint is deliberately not treated as an externally established fact here.

This is not an experimentally measured threshold: `η` models equal attenuation of **every** ideal correlator, including diagonal input pairs, and assumes the shared-random one-way one-bit model.

## Independent secondary theorem: erasure-extension lemma

Suppose an `m×m` balanced binary-output correlation table `C` has a one-bit exact simulation whenever both parties jointly remove **any one** input label. Then the full table at uniform visibility `(m−2)/m` also has an exact one-bit simulation. Choose a shared-random missing label `r` uniformly from `{1,...,m}`. If neither party is asked `r`, run the one-bit simulator for that joint restriction. If exactly one party gets `r`, make that party output an independent fair random sign (the other party may follow the simulator). If both get `r`, output a balanced shared pair with correlation `−C_rr`. For `i≠j`, the probability that both inputs survive the deletion is `(m−2)/m`, and any partial deletion contributes zero; for `i=j`, the correlation is `((m−1)/m)C_ii+(1/m)(−C_ii)=((m−2)/m)C_ii`. Shared fair flips supply zero marginals. Thus the full target correlation is simulated.

With V20 (`m=63`), this gives an independent but weaker baseline of `61/63=0.968253968…`. The new two-protocol Weyl construction upgrades it to `125/126=0.992063492…`.

This generic lemma is a derivation in this research note; prior art for probabilistic erasure constructions must be searched before calling it a novel general theorem.

## Unresolved, genuinely high-impact candidate

Define the **off-diagonal** signed coefficient matrix `S=2G−2I`. `S_ij=sign(G_ij)` when `i≠j` is nonorthogonal, and zero otherwise. For the ideal root correlation, `∑_ij S_ij G_ij=1008`. The explicit protocol A has `∑_ij S_ij E^A_ij=1000`. We conjecture:

`max_{E∈C_1bit} ⟨S,E⟩ ?= 1000`.

**If** a valid global upper certificate `≤1000` is obtained, then every `η>1000/1008=125/126` violates this off-diagonal one-bit Bell inequality. In combination with the above exact simulation, it would establish the **exact** full-behavior one-bit noisy-simulation threshold `η_*=125/126`, without relying on the original diagonal-bearing Bell bound. That would be a more significant publishable result. At present, the upper bound is **NOT proved**. Multiple randomized local optimizations and a 1,680,000-flip annealing experiment found `1000` but search failure to exceed it is not a proof; the exploratory MILP also did not supply an optimality certificate.

A separate unsolved question is whether the noiseless `62×63` one-sided E7 restriction lies in the exact one-bit classical set. V20 verified `62×62` exact simulation but did **not** resolve `62×63`.

## Source attribution and novelty scope

- The E7 root construction, full ideal value `567`, heuristic 1-bit candidate `563`, and certified upper bound `565` were published in *Beating one bit of communication with and without quantum pseudo-telepathy*, npj Quantum Information 10, 79 (2024), https://www.nature.com/articles/s41534-024-00874-1 .
- Weyl group averaging, correlation-polytope arguments, and erasure/randomization are general pre-existing techniques.
- The new **candidate contribution** is the explicit two-strategy exact simulation at `125/126`, plus the strictly validated three-orbital reduction on this specific E7 behavior. Searches for the exact fraction did not reveal a directly identical precedent, but this is **not** a guarantee of publication priority.

## Minimal reproducibility

`python verify_v21.py`

The file `witness_v21.json` contains the complete arrays and the exact weights. No optimisation dependencies, no randomized computations and no tolerance parameter enter the final proof verification. `search_visibility.py`, `anneal_offdiag.py` and `milp_offdiag_bound.py` are only exploratory provenance and should **never** be cited as optimality proof.
