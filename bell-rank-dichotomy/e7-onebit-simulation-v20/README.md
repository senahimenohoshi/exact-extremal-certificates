# Exact One-Bit Classical Simulation of the 62×62 $E_7$ Correlations (V20)

V19 showed that deleting one setting kills the one-bit *advantage of the Gram functional*. V20 proves something stronger and more useful: the remaining $62\times62$ **correlation matrix itself** is exactly one-bit-classically simulable — as a full binary-output distribution, not merely up to one linear functional. Consequently no re-weighting of those coefficients, and no Bell inequality built on them, can ever separate quantum from one bit of classical communication.

## Main theorem (certified)

Let $G$ be the $62\times62$ Gram correlation matrix of the $E_7$ root directions after deleting any single direction common to both parties. Then the **complete** binary-output quantum behaviour with that correlation matrix admits an exact simulation by shared randomness plus one bit of Alice-to-Bob classical communication. Moreover, for **any** input subsets $A, B$ with $A \cup B$ not covering all 63 original directions, the corresponding behaviour is one-bit simulable. **No assignment of Bell coefficients to such a submatrix can restore a super-one-bit separation.**

The full $63\times63$ $E_7$ behaviour remains non-simulable: the 2024 paper bounds the classical one-bit value of the original Gram functional by $565$ against the quantum value $567$. So what is established is a **support-criticality statement for this fixed $E_7$ quantum behaviour**, not an input-count lower bound for all Bell problems.

## How the certificate works

- Seven explicit deterministic one-bit protocols, mixed with **exact positive rational weights** $46779/530066$, $78135/2120264$, $1847835/4240528$, $308715/2120264$, $429379/4240528$, $334765/2120264$, $36463/1060132$, then averaged over the signed Weyl group.
- The average reproduces all $3844$ entries of the $62\times62$ Gram table exactly. The Gram table is shown to lie in the 8-dimensional invariant subspace, with 8 valid signed orbitals and 4 forced-zero orbitals.
- A **global shared output flip** then sets both marginals to zero without touching the correlations, converting a correlation-matrix simulation into a full joint-distribution simulation.
- `verify_group_twirl_independent.py` re-derives the same conclusion by enumerating all **23040** group elements directly, without using the orbital projection algorithm — a genuinely independent second certificate.

## Files

| Path | Content |
|---|---|
| `V20_PROOF.md` | Formal theorem, proof, and applicability boundary |
| `verify_v20_stdlib.py` | **Stdlib.** Independent theorem certificate: orbitals, seven protocols, twirl, marginals |
| `verify_group_twirl_independent.py` | **Stdlib.** Second certificate via explicit 23040-element enumeration |
| `model_exact.json` | The seven deterministic protocols and their exact rational weights |
| `sample_protocol.py` | **Stdlib.** Executable sampler of the actual one-bit protocol |
| `orbits.py`, `sym_lp.py`, `column_gen.py` | Optimisation path that found the 7 protocols (NumPy/SciPy) |
| `orbits_rect.py`, `column_gen_rect.py`, `column_rect_log.txt`, `partition_scan.py` | Exploration records: 62×63 one-sided deletions, and asymmetric partitions covering all 63 — no separation found |
| `column_log.txt` | Search log |

```bash
python verify_v20_stdlib.py
python verify_group_twirl_independent.py
python sample_protocol.py
```

## Exploration record (NOT to be read as proof)

The asymmetric scans — including partitions such as 31×32 whose union covers all 63 — found no separation in the original Gram coefficients. That is a failed search, **not** a proof that no other coefficient matrix works.

> **Next branch.** The productive direction is **new measurement directions and new correlation matrices**, not the $E_7$ root frame. Any re-weighting of an arbitrary common 62-element root subset is now excluded at the level of the full probability distribution. The 62×63 one-sided (transpose) presentation, and asymmetric settings whose union exactly covers all 63 with non-Gram coefficients, remain untouched.
