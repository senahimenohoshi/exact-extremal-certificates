# Bell A high-impact branch: separate from the V22 proven theorem

## Closed in this cycle

**Exact two-step communication-cost transition** along `C_beta=(1-beta)I+beta G_E7`: zero-bit threshold `2/3`, one-bit threshold `125/126`, quantum-valid path for the whole unit interval. The transfer criterion from an invariant two-dimensional signed action plus a diagonal-perfect optimizer gives the same mechanism for other symmetric frames, provided its hypotheses hold. This is a genuinely new direction relative to white-noise eta*G, but PRL-scale impact/publication priority is **not established**.

## Highest-priority unsolved claim

`L_1bit(2G-2I) ?= 1000` where the 63x63 off-diagonal coefficient has entries `sign(G_ij)` or 0. Exact witness value 1000 is known, **no global upper certificate**. Proving it gives the exact *uniform* one-bit visibility threshold `eta_*=125/126`. Failing to improve heuristics is not an upper bound.

In general, for any real coefficient matrix M, a useful exact equivalent one-bit support formula is

`L_1bit(M) = max_{x,y in {-1,0,1}^n, |x_j|+|y_j|=1} (||M x||_1+||M y||_1)`.

Proof: Bob's two +/-1 response strings `b0,b1` yield the disjoint-support signed columns `x=(b0+b1)/2`, `y=(b0-b1)/2`. Alice's output sign and choice of message independently optimize both row-sign variables; the row-wise maximum of the two Bob responses equals `|Mx|+|My|`. This identity is likely elementary/prior art; its value is as a solver reformulation, not as a standalone high-impact claim.

A possible exact route uses the rank-seven decomposition `S=2G-2I=18 P_7-2I`, the 63-root modular structure, and branch-and-bound or a sum-of-squares certificate reduced by the signed group. No optimality was proved here.

## Alternate high-impact questions

1. **Small-input, fixed-d quantum vs 1-bit separation**: choose entirely new vector sets/Bell coefficients; V20 excludes pruning any proper shared subset of the original 63 roots.
2. **One-sided 62x63 exact behavior**: find explicit one-bit convex mixture or a rigorous Bell hyperplane separation. V20's 62x62 mixture is not trivially extendable to this rectangle; column generation failure is not proof.
3. **Other rank-two signed Weyl actions**: evaluate when the symmetry-saturation transfer theorem applies to E8/other root frames; identify exact diagonal-preserving communication thresholds from certified optimizer strategies.
4. **Quantum dimension cost of diagonal-preserving perturbation**: rank(C_beta) jumps from 7 at beta=1 to 63 for beta<1. This supplies an elementary rank lower bound on implementation dimension, but NOT a new dimensional separation or self-testing theorem.

## Priority discipline

Do not claim that the 2024 original E7 Bell inequality, its quantum 567, local 399, or the numerical one-bit candidate 563 are new. V1's arithmetic proof of 563 is already present in the uploaded archive and only independently reconfirmed here. V22's exact thresholds rely on combining that proof with the explicit V21 simulator. Prior-art equivalence under alternative noise parameterizations remains to be checked.
