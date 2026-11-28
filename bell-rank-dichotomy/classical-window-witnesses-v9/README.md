# Closing the $D_n$ Rank Window for $20 \le n \le 189$: 170 Explicit One-Bit Strategies (V9)

This package supplies the **finite-$(n)$ half** of the sharp rank-5 obstruction for the type-$D_n$ positive-root Gram Bell family. V8 proved the analytic tail $\mathcal{Q}_{n,5} \le U_5(n) = \frac{n(48n-35)^2}{2450}$ for all $n \ge 9$, but the comparison $U_5(n) < L_n$ only succeeds from $n = 190$ upward. V9 fills the entire remaining window $20 \le n \le 189$ with **170 explicit deterministic one-bit classical strategies**, so that the *classical* side is certified from below rather than bounded.

## Result

For every integer $n \ge 20$,
$$U_5(n) < W_n(t) \le L_n \quad\text{for the exhibited strategy } t, \qquad\text{hence}\qquad \mathcal{Q}_{n,5} < L_n .$$
Combining with the V7 rank-6 family ([`../scripts/verify_rank6.py`](../scripts/verify_rank6.py)) gives the complete rank dichotomy
$$\boxed{\;\mathcal{Q}_{n,5} < L_n < \mathcal{Q}_{n,6}\quad\text{for all } n \ge 20\;}$$
that is, the minimum real-vector rank beating one bit of communication for $D_n$ is exactly $6$ in this window as well.

- The comparisons are performed on the integer scale: each witness is a signed-permutation strategy whose score $W_n(t)$ is an integer, and the test $2450\,W_n(t) > n(48n-35)^2$ is carried out in exact integer arithmetic.
- The tightest point is $n = 20$, with certified excess $W_{20} - U_5(20) = 15/49 \approx 0.306$.
- **No input from $D_{28}, D_{29}, D_{30}$ is required.** Those one-bit values remain verified one-unit intervals; this argument never needs them resolved.

## Files

| Path | Content |
|---|---|
| `V9_sharp_vector_rank_window.tex` | 3-page manuscript: the 170-strategy window and its arithmetic |
| `certificates/classical_D20_D189.json` | The 170 signed-permutation strategies and their integer scores |
| `certificates/verify_v9.py` | **Stdlib.** Independent integer re-check of every witness and every comparison |
| `certificates/verify_v8.py` | **Stdlib.** Rational re-check of the V8 analytic threshold $n \ge 190$ |
| `certificates/verify_rank6.py` | **Stdlib.** V7 rank-6 existence family (finite $D_{20}$–$D_{27}$ + 28 residue classes) |
| `certificates/generate_v9.py` | NumPy. Reproduces the 170 witnesses from 13 base seeds by four block-inflation schemes (no random search) |
| `certificates/verify_protocol_explicit_numpy.py` | NumPy. Recomputes the integer scores from un-simplified Bell measurement responses at $n=20,28,33,52,100$ |
| `history/` | V4, V7, V8 proof sources ($A_{n-1}$/$B_n$/$D_n$ three-families draft, rank-6 construction, five-dimensional upper bound) |

## Reproducing

```bash
python3 certificates/verify_v9.py
python3 certificates/verify_v8.py
python3 certificates/verify_rank6.py
```

Only the Python 3 standard library is needed. The NumPy scripts are optional and only re-derive witnesses.

> **Scope boundary.** The five-dimensional Euclidean distance-energy lemma and the four-dimensional quantum matrix identity are analytic inputs taken from V7/V8 and audited by reading the LaTeX, not by these programs. "Rank 6" here means the dimension of the real correlation vectors, **not** a local Hilbert dimension $d=6$; no statement is made about general $d=4$ quantum strategies. The underlying tools (root-system zonotopes, conditional negative definiteness of the Euclidean distance kernel, Clifford realizations) are textbook material. The candidate contribution is the all-finite-dimension extension and the exact vector-rank threshold for this Bell family; no priority is claimed. Verifying the inequality is not a substitute for expert review of the general proof.
