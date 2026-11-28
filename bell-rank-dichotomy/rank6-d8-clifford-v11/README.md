# A Rank-6 / $d=8$ Clifford Construction with a Uniform Noise Certificate (V11)

V7/V9/V10 prove abstractly that rank-6 real-vector strategies beat one bit of classical communication for every $n \ge 20$. V11 turns that existence statement into an **explicit Pauli measurement family on three qubits per side**, and attaches one uniform visibility factor.

## Result

Work with the six Pauli tensor products
$$\Gamma = (XII,\; YII,\; ZXI,\; ZYI,\; ZZX,\; ZZY),$$
set $A_{ij}^{\pm} = \Gamma \cdot \frac{z_i \pm z_j}{\|z_i \pm z_j\|}$ (Bob uses the transposes), and share $|\Phi_8\rangle$. Zero-length differences take any fixed dichotomic Pauli measurement. This realises the rank-6 vector correlations inside $d = 8$. Then for **every $n \ge 20$**, by pure integer certificates,
$$\frac{99933}{100000}\,\mathcal{B}^{\mathrm{constructed}}_{n,k=6} \;>\; L_n,$$
i.e. a uniform isotropic correlation attenuation of $0.067\%$ is still tolerated. At $n = 20$ the certified score floor is $6989.73883951613\ldots$, and after the $\eta = 99933/100000$ factor it is $6985.05571449\ldots > 6985 = L_{20}$.

- $20 \le n \le 55$: checked one by one from explicit JSON integer vectors against exact classical upper bounds; $n = 38,39,40$ needed **new** constructions because the repeated seed weakens the coarse certification.
- $n \ge 56$: one $28\times 6$ integer matrix is replicated as $n = 28t+s$, and all **five** integer coefficients of each of the 28 quartics $P_s(2+u)$ are positive.

$\mathcal{B}$ is the score of *this* scheme, **not** the global optimum $Q_n(8)$.

## Honest cross-comparison (important)

V6's **seven**-generator Clifford family fits in the *same* $d = 8$ and already survives $\eta = 399/400 = 99.75\%$ for all $n \ge 20$. So V11 **does not improve the best proven noise tolerance at fixed local dimension** — it is strictly weaker there. Its increment is that the minimum real-vector rank six is now exhibited as an actual Pauli measurement family, with a self-contained integer certificate and a uniform quantitative noise margin.

## Files

| Path | Content |
|---|---|
| `V11_fixed_dimension_noise_certificate.tex` | Main theorem, physical protocol, proof |
| `certificates/verify_v11.py` | **Stdlib.** 36 finite integer checks + $28 \times 5$ polynomial positivity checks |
| `certificates/optimized_D{20,38,39,40}_k6.json` | The four new explicit integer strategies |
| `certificates/verify_dn_v4.py` | **Stdlib.** Re-derives the 11 exact V4 one-bit classical values used as thresholds |
| `certificates/check_physical_clifford.py` | NumPy. Cross-checks the $8\times 8$ Hermitian Bell scores at $n=20,38,39,40$ |
| `search/` | Non-convex $d=4$ seesaw optimiser, raw float candidates at $n=13,20,28$ |
| `precedents/` | V6 (stronger $d=8$ construction), V7 note, V10 certificate — kept so old and new results cannot be confused |

```bash
cd certificates
python3 verify_v11.py
python3 verify_dn_v4.py
python3 check_physical_clifford.py   # optional, needs numpy
```

## The $d = 4$ question

`search/v11_ququart_seesaw.py` performs alternating exact local updates over arbitrary binary Hermitian measurements in $d = 4$ with the state taken as the top eigenvector of the $16 \times 16$ Bell operator. All three non-convex runs ($n = 13,20,28$) land **below** the corresponding classical threshold, with the best points close to maximally entangled. **A failed search is not an impossibility proof**; $Q_n(d=4)$ remains open.

> **Scope boundary.** Finite integer certificates and the infinite quartic certificate pass in this environment, and the reduction to physical Pauli measurements was cross-checked numerically. Not done: a general $d=4$ upper bound, Lean end-to-end formalisation, or external refereeing. 2024 *npj Quantum Information* (original root-system construction) and 2024 *Physical Review A* (fewer-setting separations) must be treated as prior work.
