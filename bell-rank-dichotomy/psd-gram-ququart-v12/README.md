# PSD Gram Structure, Odd-Dimensional Maximal Entanglement, and the Positive-Map Form (V12)

This package is a **structural calibration** round: three exact propositions that pin down what a fixed-local-dimension argument can and cannot conclude, plus an honest record of non-convex searches that failed. None of the three propositions resolves $Q_n(d=4)$.

## Proposition A — full local dimension with maximal entanglement is not always sufficient

Take $R = \begin{pmatrix}1&0\\0&1\\1&1\\1&-1\end{pmatrix}$, $M = RR^{\mathsf T}$: integer, rank 2, positive semidefinite. The unrestricted quantum value is $6 + 4\sqrt2$, attained by a maximally entangled state supported on two dimensions. If one **insists** on a full $d\times d$ maximally entangled state with odd $d \ge 3$, the maximum is only
$$6 + \frac{4\bigl((d-1)\sqrt2 + 1\bigr)}{d},$$
short by $4(\sqrt2 - 1)/d$. The proof uses the CHSH Tsirelson bound, a Jordan block lemma, and explicit measurements.

**Scope that matters:** this does *not* refute the weaker claim that "some Schmidt-rank-$\le d$ maximally entangled state always attains the optimum" — the counterexample itself attains the global optimum with Schmidt rank 2. It says nothing about $d = 4$ for the $D_n$ family.

## Proposition B — rank of the PSD Gram matrix bounds the vector dimension

For any positive-semidefinite Bell matrix $M$ with $\operatorname{rank} M = r$, the quantum optimum is attained with real correlation-vector dimension at most $r$. Hence every system with $\operatorname{rank} M \le 5$ has its infinite-dimensional optimum realised by a bipartite $4\times4$ maximally entangled state with Clifford measurements. This is a direct application of Tsirelson–Clifford theory and should be read against the low-rank SDP work of Briët–de Oliveira Filho–Vallentin. It is **not** an impossibility proof for $d = 4$.

## Proposition C — a positive-map eigenvalue identity

For $M = RR^{\mathsf T}$, fix one side's Hermitian binary measurements $A_i$ and set $K_l = \sum_i R_{il} A_i$, $T_A(X) = \sum_l K_l X K_l$. Allowing all bipartite pure states,
$$Q_d(M) = \sup_A \lambda_{\max}(T_A),$$
the largest eigenvalue over the real Hilbert space of Hermitian matrices. By PSD symmetrisation the two parties may use transposed partner measurements, and the top eigenmatrix is a legal Schmidt state, so for fixed $d = 4$ the state optimisation is a $16 \times 16$ self-adjoint eigenproblem — with a still non-convex outer loop. Note that complete positivity of $T_A$ does **not** make its Hilbert–Schmidt matrix positive semidefinite.

## Numerical exploration (explicitly not optimality proofs)

- Re-optimising $D_{20}$ over 5-dimensional real vectors gives a feasible score $6913.4689033478$, matched inside $d=4$ with the five Gamma matrices on a maximally entangled state.
- 380 non-Clifford perturbations of the measurement operators, followed by fixed-state symmetric-coordinate optimisation and a two-sided pure-state seesaw, never exceed $6913.46890335$; the exact one-bit bound is $6985$. This is local-search evidence only.
- For this fixed measurement family the positive map's top eigenvalue is $6913.4689033484$ with a $d=4$ maximally entangled eigenmatrix — optimality of the *state* for the *fixed* measurements, nothing global.

## Files and running

| Path | Content | Needs |
|---|---|---|
| `V12_PSD_Gram_and_Ququart_Research_Note.tex` | Full note for Propositions A–C | — |
| `verify_psd_chsh_lift.py` | Symbolic check of Proposition A | `sympy` |
| `verify_clifford5.py` | Rank-5 → $d=4$ Clifford realisation, $n=20$ | `numpy` |
| `verify_positive_map.py` | Positive-map eigenvalue and correlations for the stored candidate | `numpy` |
| `opt_rank5_n20.py`, `opt_ququart_symmetric.py`, `ququart_targeted_seesaw.py` | Non-convex searches (slow, optional) | `numpy`, `scipy` |
| `deps/v11_ququart_seesaw.py` | Verbatim V11 dependency | `numpy` |
| `*.npz` | Stored candidate parameters, evaluable without the searchers | — |

```bash
python verify_psd_chsh_lift.py
python verify_clifford5.py
python verify_positive_map.py
```

> **Scope and publication line.** These are calibrations and verifiable derivations, not new theorems of independent weight: the odd-dimensional phenomenon is the well-known CHSH/Jordan mechanism, the low-rank lemma is a direct Tsirelson–Clifford consequence, and the positive-map expression comes from V8's PSD symmetrisation. They belong in the foundations/methods part of a larger manuscript. The real target is a **uniform global upper bound** on the $16\times16$ positive-map eigenvalue, not further random search.
