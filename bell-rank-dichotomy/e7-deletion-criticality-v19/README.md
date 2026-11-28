# The 63-Setting $E_7$ Construction Is Deletion-Critical (V19)

The natural way to look for a smaller $E_7$-flavoured inequality is to delete a measurement setting from the $63 \times 63$ Gram matrix and keep the remaining coefficients. V19 proves that this route **cannot work**: after any single one-setting deletion, the quantum advantage over one-bit classical communication disappears — and it disappears even if one setting is deleted from *each* side.

This is a standalone addendum to [`../three-families-and-e7-v18/`](../three-families-and-e7-v18/).

## Main theorem

Take the 63 unoriented positive root directions of the projective $E_7$ root system and the **unweighted** Gram coefficients $M_{ij} = \langle r_i, r_j\rangle$ with $\|r_i\| = 1$. For a root direction $a$, let $M_{-a,*}$ be the $62\times63$ matrix with Alice's setting $a$ removed, $M_{*,-b}$ the transpose analogue, and $M_{-a,-b}$ the $62\times62$ matrix with $a$ and $b$ both removed. Then

1. **One-sided deletion:**
$$Q(M_{-a,*}),\; Q(M_{*,-a}) \;\le\; \frac{22389}{40} = 559.725 \;<\; 562 \;\le\; L_{1\mathrm{bit}}(M_{-a,*}),\; L_{1\mathrm{bit}}(M_{*,-a}).$$
2. **Two-sided deletion**, for *any* pair $a,b$ — whether $a = b$, $r_a \perp r_b$, or $|\langle r_a, r_b\rangle| = 1/2$:
$$Q(M_{-a,-b}) \;\le\; 558 \;<\; L_{1\mathrm{bit}}(M_{-a,-b}),$$
with explicit classical lower bounds $562$, $560$, and $1119/2 = 559.5$ respectively.

Both no-separation statements are **independent of the claimed exact value $L_{1\mathrm{bit}}(E_7) = 563$**: each uses only explicit strategies on the classical side and a universal quantum upper bound. What is covered is *deleting whole settings while keeping the remaining Gram coefficients unchanged* — not a re-weighted 62-setting functional, not other measurements, not non-Gram coefficients, not deletion of many settings.

## How the bounds are obtained

**Orbit reduction.** Using integer roots $\rho_i \in \mathbb{Z}^8$ with $\|\rho_i\|^2 = 8$ ($28$ vectors $2(e_j - e_i)$ and $35$ vectors with a $+1$ in coordinate 7 and exactly three more $+1$'s among coordinates $0$–$6$), all roots satisfy $\sum_k \rho_{ik} = 0$ and
$$\sum_{i=1}^{63} r_ir_i^{\mathsf T} = 9P, \qquad P = I - \tfrac18\mathbf{1}\mathbf{1}^{\mathsf T}.$$
For a deleted direction, exactly **30** surviving lines are orthogonal to it and **32** have absolute inner product $1/2$, with exact orbit-frame identities
$$\sum_{r_i \perp r_0} r_ir_i^{\mathsf T} = 5P_\perp, \qquad \sum_{|r_i\cdot r_0| = 1/2} r_ir_i^{\mathsf T} = 4P_\perp + 8P_\parallel .$$
Weyl reflections in perpendicular roots have orbits of sizes $1, 30, 32$ on the 63 lines, while general $E_7$ reflections act transitively, so one representative per deletion class suffices — all checked by exact finite reflections.

**Two-sided case: operator norm.** Any submatrix $C$ of $M = RR^{\mathsf T}$ has $\|C\|_{op} \le \|M\|_{op} = 9$, so in the vector representation of arbitrary bipartite binary-output quantum correlations,
$$\sum_{ij} C_{ij}\, u_i \cdot v_j \;\le\; \|C\|_{op}\sqrt{\sum_i \|u_i\|^2 \sum_j \|v_j\|^2} \;\le\; 9\sqrt{62\cdot62} = 558,$$
covering **every** state, Schmidt rank and local Hilbert dimension. The classical side is certified by integer signed root sums $p = \sum_{j\ne b} b^0_j\rho_j$, $q = \sum_{j \ne b} b^1_j\rho_j$ with $b^0_j = \operatorname{sgn}(\rho_j\cdot p)$, $b^1_j = \operatorname{sgn}(\rho_j\cdot q)$ — reconstructible without a 62-entry lookup, and self-consistency is verified exactly.

**One-sided case: a 5-parameter rational SDP dual.** For $C = R_AR_B^{\mathsf T}$ of size $62\times63$, any strictly positive diagonal $D_A, D_B$ with $\begin{pmatrix}D_A & -C\\ -C^{\mathsf T} & D_B\end{pmatrix} \succeq 0$ gives $Q(C) \le \frac12(\operatorname{tr}D_A + \operatorname{tr}D_B)$. With weights $a_\perp = 93/10$, $a_\circ = 35/4$ on Alice's side, $b_\perp = 93/10$, $b_\circ = 43/5$, $b_0 = 25/4$ on Bob's, the block is PSD exactly when
$$\Bigl(\frac{5}{a_\perp} + \frac{4}{a_\circ}\Bigr)\Bigl(\frac{5}{b_\perp} + \frac{4}{b_\circ}\Bigr) = \frac{2596876}{2603349} < 1, \qquad \Bigl(\frac{8}{a_\circ}\Bigr)\Bigl(\frac{1}{b_0} + \frac{8}{b_\circ}\Bigr) = \frac{37504}{37625} < 1,$$
hence $Q(M_{-a,*}) \le \frac12(30a_\perp + 32a_\circ + 30b_\perp + 32b_\circ + b_0) = 22389/40 = 559.725$.

**Conditional exactness.** *Granting* the independently obtained full $E_7$ bound $L_{1\mathrm{bit}}(M_{63\times63}) = 563$, one also gets $L_{1\mathrm{bit}}(M_{-a,-a}) = 562$: appending independent random signs at the deleted Bob input and using convexity of $(x,y)\mapsto\max(|x|,|y|)$ gives $L_{63} \ge L_{62} + 1$, matched by the explicit witness. The no-separation theorem above does **not** need this upgrade.

## A small extra no-go

For uniform nonnegative diagonal shifts $M(t) = M + tI$, $t \ge 0$: the unit-root quantum strategy gives $567 + 63t$ exactly, while the original two-message classical witness has diagonal correlation $+1$ in every setting, giving $L_{1\mathrm{bit}} \ge 563 + 63t$. Hence $Q - L \le 4$ and $L/Q \ge 563/567$ for all $t \ge 0$ — this tempting reweighting **cannot** improve the certified one-bit noise threshold. A diagnostic for this shift family only, not a general impossibility.

## Files

| Path | Content |
|---|---|
| `V19_PROOF.md` | Full theorem, orbit identities, dual certificates, scope |
| `verify_v19.py` | **Stdlib.** Exact reflections, orbit frames, all three classical witnesses, both rational PSD products, the shift no-go |
| `HIGH_IMPACT_BRANCH.md` | Where this leaves the search programme |

```bash
python verify_v19.py
```

> **What this does and does not say.** The 2024 construction is deletion-critical *in the one-setting sense* with unchanged Gram coefficients. It says nothing about global minimality among all Bell inequalities or all input subsets. The practical consequence is concrete: obtaining 20–30 inputs by principal-submatrix pruning of the $E_7$ Gram matrix is a dead end; a genuinely better test must re-optimise the coefficients, go asymmetric/non-Gram, or use a different root or design frame. No 2024–2026 publication found in the targeted search states this deletion-criticality, but priority is not claimed. Note also that the 2026 "Exact classical bounds…" preprint computes *no-communication local* bounds for $E_7$ and diagonal variants, which is a different optimisation from the one-bit communication problem here.
