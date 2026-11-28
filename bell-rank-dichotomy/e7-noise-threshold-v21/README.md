# One-Bit Simulation of the Full $E_7$ Behaviour at Visibility $125/126$ (V21)

V20 simulated every $62\times62$ root submatrix exactly. V21 goes to the **complete $63\times63$** behaviour and pushes the uniform visibility down to $\eta = 125/126 = 99.206349\%$ — the strongest noise-tolerant classical simulation in the $E_7$ line so far.

## Result

The **entire** $63\times63$ ideal $E_7$ binary-output quantum behaviour, uniformly attenuated to visibility
$$\eta = \frac{125}{126} = 0.99206349\ldots,$$
admits an exact simulation by shared randomness plus one bit of one-way classical communication.

- Two complete deterministic one-bit protocols with integer statistics $(D,T) = (63,1000)$ and $(57,1000)$, mixed with exact weights $11/12$ and $1/12$, then averaged over the Weyl group, reproduce all $3969$ entries of $\eta G$ exactly.
- A simultaneous shared random output flip zeroes both marginals without altering correlations, so the simulation covers the full joint distribution, not just the correlation matrix.
- Every signed Weyl pair orbit is classified exactly (diagonal, nonorthogonal, frustrated orthogonal) and verified by independent standard-library code.

## Certified range for the critical visibility

$$\frac{125}{126} \;\le\; \eta_* \;\le\; \frac{564}{567} = \frac{188}{189} = 0.99470899\ldots$$
The upper end uses the 2024 bound $L_{1\mathrm{bit}} \le 399\sqrt2 < 565$ together with integrality of the Bell score for deterministic strategies, which tightens $565$ to $564$. The $563$ bound established in [`../../bell-root-systems/`](../../bell-root-systems/) would in principle push the right end to $563/567$, *conditional on* independent acceptance of that geometric proof.

## General lemma

If an $m\times m$ correlation becomes classically $k$-bit simulable after deleting any single common input, then the full correlation is simulable at uniform visibility $(m-2)/m$. For $E_7$ this only gives $61/63$, which the explicit protocol above beats.

## Files

| Path | Content |
|---|---|
| `V21_PROOF.md` | Formal statement, protocol, orbit classification, proof, and the open conjecture |
| `verify_v21.py` | **Stdlib.** Orbit classification, both protocols, $\eta G$ reconstruction, marginal flip |
| `witness_v21.json` | The witness data used by the verifier |
| `full_group_orbits.py`, `full_group_orbits.json` | Full Weyl signed-orbit classes $(63, 2016, 1890)$, summing to $3969$ |
| `check_extension.py` | **Stdlib.** Tests whether the V20 protocol alone extends to $63\times63$ — it does not (gap $3194649/16962112$); a documented negative result |
| `search_visibility.py`, `anneal_offdiag.py`, `milp_offdiag_bound.py` | Search provenance (SciPy MILP / annealing); **not** optimality proofs |
| `deps/model_exact.json` | V20 dependency used by `check_extension.py` |

```bash
python verify_v21.py
python check_extension.py     # needs deps/model_exact.json
```

## The open target

**Conjecture.** For $S = 2G - 2I$ — the $E_7$ Gram Bell matrix with the diagonal cleared to zero and off-diagonal coefficients $\pm 1$ — the **global** one-way one-bit classical bound equals exactly $1000$. Combined with the construction above this would pin the exact critical visibility at
$$\eta_* = \frac{125}{126}.$$
At present only the feasible value $1000$ is certified; **the global upper bound is unproved and must not be stated as a theorem.**

Other open items: exact noiseless one-bit simulation in the $62\times63$ one-sided presentation; new root directions and non-Gram reweightings; literature priority audit.

> **Scope boundary.** The verifier uses only the Python 3 standard library and no optimiser; the remaining scripts are search provenance and must not be read as optimality certificates. The $\eta_*$ range is a certified interval, not a determination.
