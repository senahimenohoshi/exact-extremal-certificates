# Research Rounds V1–V98 — raw working notes

This directory is the **working trail**, not the results. It carries every round of the `Bell_A` line as it was produced: proofs-in-progress, verifiers, logs, figures, and the occasional dead end. The curated, CI-verified statements live one level up in [`../bell-rank-dichotomy/`](../bell-rank-dichotomy/) and [`../bell-root-systems/`](../bell-root-systems/).

Read the difference before citing anything from here:

| | Curated packages (`../bell-rank-dichotomy/…`) | This directory |
|---|---|---|
| Scope statement per result | yes, mandatory | often implicit in prose |
| Verifier reproduced in CI | yes, every push | no — run it yourself |
| Superseded claims | replaced, with a note | kept in place, uncorrected |
| Terminology | `rank k` / `d` / `SN` kept distinct | occasionally conflated |
| Peer review | none | none |

## Layout

```
v<bucket>/<original package name>/…
```

The bucket is the version range; the sub-directory keeps the name the round was shipped under, so every file can be traced back to the package it came from. Ranges that were nested inside a larger range (e.g. a standalone `V22` package inside `V22–V25`) are folded into the larger bucket rather than duplicated.

## Round index

| Bucket | Rounds | What the round contains |
|---|---|---|
| [`v1-v8/`](./v1-v8/) | V1–V8 | Original working area: LaTeX sources of the two consolidated papers, the older ZIPs, rerun logs, early numeric candidates. Distilled into [`../bell-rank-dichotomy/paper.tex`](../bell-rank-dichotomy/paper.tex) and [`../bell-root-systems/paper.tex`](../bell-root-systems/paper.tex). |
| [`v15/`](./v15/), [`v19/`](./v19/), [`v20/`](./v20/), [`v21/`](./v21/) | V15, V19–V21 | Original packages behind the curated Schmidt-number and $E_7$ results: tangent-deficit and spectral-quartic certificates, the one-setting deletion obstruction, the exact $62\times62$ one-bit simulation, the $125/126$ visibility protocol. |
| [`v22-v25/`](./v22-v25/) | V22–V25 | Exact communication-cost layering on a diagonal-perfect $E_7$ correlation path; $ADE$/$D_n$ theorems; asymptotic proof; complete $ADE$ one-way message complexity. |
| [`v26-v29/`](./v26-v29/) | V26–V29 | Exact one-way message complexity of the complete simply-laced $ADE$ Gram correlations; includes a separate note on publication strategy and where physical $d=4$ stands. |
| [`v30-v32/`](./v30-v32/) | V30–V32 | Asymptotic spectrum over all real-vector dimensions for $D_n$; a noncommutative matrix-energy principle at arbitrary physical local dimension; rank-six coverage for $n\ge20$. |
| [`v33-v36/`](./v33-v36/) | V33–V36 | Strict integer certificates for finite-dimensional violation at $D_{10}$–$D_{19}$; Schmidt spectral penalty for flat-spectrum Schatten involutions. |
| [`v37-v41/`](./v37-v41/) | V37–V41 | The $d=4$ operator space: exact quadratic tangent plane and its unique saturating orbit; classification of the Clifford cross potential over *all* Hermitian involutions; a five-point Schatten-1 negative counterexample. |
| [`v42-v47/`](./v42-v47/) | V42–V47 | Exact Hessian spectrum of the Clifford sphere potential on the full 16-dimensional Hermitian space; exact $16\to6$ orbit reduction; local stability in all dimensions. |
| [`v48-v76/`](./v48-v76/) | V48–V76 | The largest block: sharp spectral constants, stability regions across dimensions, parity Hessian theorems, spectral distributions and chiral energy, MUB and design thresholds, exact liminf with Sidon–Walsh verification. Sub-packages retain their own names. |
| [`v77-v79/`](./v77-v79/) | V77–V79 | Sharp liminf **without random sampling** (Gold–quintic trace thinning); finite explicit rationally certified dimension witnesses. |
| [`v80-v83/`](./v80-v83/) | V80–V83 | Effective derandomisation of the sharp liminf with an explicit $O(\log k/\sqrt{k})$ rate; orthogonal-array energy transfer. |
| [`v84-v88/`](./v84-v88/) | V84–V88 | Exact deficit identity and asymptotic rigidity at the sharp finite-support threshold; complete three-point spectral law for Gold–Walsh coset deletion. |
| [`v89-v92/`](./v89-v92/) | V89–V92 | Subspace fragmentation as a phase transition in dimension witnessing (one, two, and at least three subspaces); overlap dimension budget for a universal projection kernel. |
| [`v93-v95/`](./v93-v95/) | V93–V95 | Exact phase transition over continuous probabilistic subspace strategies; an explicit 120-direction rational witness; the sharp 65/66 integer threshold. |
| [`v96-v98/`](./v96-v98/) | V96–V98 | Sharp two-fermion purity inequality $\operatorname{tr}\gamma^2-2\operatorname{tr}\rho^2\le\frac{n-2}{n-1}$ via the clique problem on $L(K_n)$ and Motzkin–Straus, sharp for every $n\ge4$; global ququart anticommutator capacity $\mathbb{E}\operatorname{tr}(ABAB)/4 \ge -3/5$ with its Majorana-bilinear extension $-(n-3)/(n-1)$; pairwise trace-norm defect for two traceless ququart involutions. |

## Status of the mathematics

Every round states its own limits in its own README; the ones worth repeating here:

- **Physical $d=4$ is not solved.** Rounds V37–V47 build the operator-space machinery for it (tangent planes, Hessian spectra, orbit reductions) and V96–V98 supply second-moment resource bounds. None of them closes the global ququart optimisation. Where a note drifts towards claiming otherwise, treat it as a research programme, not a theorem.
- **Rank is not dimension.** A statement about real correlation-vector rank $k$ is not a statement about local Hilbert dimension $d$, and neither is a statement about Schmidt number. The curated packages keep these separate; older notes here sometimes do not.
- **Asymptotic limits are not sharp limits.** V77–V88 chase a sharp $\liminf$ for finite measurement support; the corresponding full-$\lim$ statement is a different and still open problem.
- **Verification performed for this import:** the V96–V98 verifiers were re-run and reproduce their claimed constants exactly ($-3/5$, $64/5$, $\mathbb{E}c^2+\mathbb{E}v = 1/5$). No other round was re-executed during the import; their logs are as-shipped.

## What was kept, and what was not duplicated

The import expanded every nested ZIP and de-duplicated byte-identical files. Nothing that carried content was discarded:

- **627 files, 29.9 MiB** are stored here.
- `_manifests/files-sha256.json` — path, size and SHA-256 for every stored file.
- `_manifests/duplicate-map.json` — for each file that appeared in more than one place, every location it appeared at.
- `_manifests/already-in-repo.json` — 46 files byte-identical to curated material, not stored twice; the record says where they live.
- `_manifests/excluded-containers.json` — the ZIP containers and build artifacts that were *not* stored: every member was expanded into this tree, and the original containers ship unchanged in the [release asset](https://github.com/senahimenohoshi/exact-extremal-certificates/releases/tag/archive-20261129).

So the full vault is recoverable two ways: from this tree (readable, searchable, diffable) or from the release asset (the original bytes, exactly as produced).

## Reproducing a round

Most rounds are self-contained: `cd` into the round directory and run its `verify_*.py`. Only Python 3 is needed for the majority; a few need `numpy`, `scipy` or `sympy`. Unlike the curated packages, **these scripts are not exercised by CI** — a failure here usually means a moved input file or a missing optional dependency, not a false theorem, but it does mean nothing here is automatically re-checked.
