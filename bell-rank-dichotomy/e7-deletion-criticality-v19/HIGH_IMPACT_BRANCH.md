# High-impact branch, updated after V19

The original target remains unresolved: an explicitly certified **finite-input, binary-output, local-dimension-4** quantum violation of a one-bit classical communication bound with meaningful noise and sampling margin, aiming for roughly 20–30 measurements per party.

## V19 negative result changes search design

* 63-setting E7 Gram: quantum 567, known one-bit candidate 563 (prior work; exactness argued by V1).
* Dropping **any one** setting from one party while retaining the other 63 yields quantum ≤559.725 and classical ≥562.
* Dropping any one setting from **each** party, same or different, yields quantum ≤558 and classical ≥559.5.
* Therefore **do not use unweighted E7 setting deletion as the main PRL-oriented program**. Reweight surviving coefficients, change the Bell functional, optimize a non-PSD functional, or use a distinct low-input construction. These variations are *not ruled out*.

## Next testable problems, evidence status

1. **Reweighted E7 submatrices**: optimize the Bell coefficient matrix for a *fixed explicit 8-dimensional* quantum strategy under strict one-bit bounds. Need new certified quantum > certified classical before claiming a discovery. Possible approach: alternating optimization plus exact dual/MILP certification.
2. **Different root design / non-symmetric, non-PSD inequalities**: seek 20–30 binary inputs on both parties with local Hilbert dimension four and >1% visibility slack. Numerically promising candidates are NOT theorems.
3. **General deletion stability of root-tight-frame Bell witnesses**: derive quantitative orbit/dual criteria. V19 supplies a 5-variable rational certificate for E7; extending it to entire new families may be an independent mathematical result, but the generic spectral/SDP tools are known.
4. **Publication priority**: original `Plato_E7` and FR10, as well as E7 modified diagonals and local-bound exact optimization, have prior literature. Only the strictly new deletion-criticality or new optimized strategies could be claimed as increments after a proper citation audit.

**No new PRL-scale theorem is claimed in V19.** The result is a rigorous and useful *no-go* that changes the strategy-selection decision.
