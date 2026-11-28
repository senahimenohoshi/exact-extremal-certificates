# V96 — Sharp two-fermion purity inequality via the line graph of a complete graph

**Status:** complete finite-dimensional proof; exact extremizers for every n≥4; independent arithmetic and random complex-density-matrix checks. **Novelty relative to existing fermionic-purity literature is not yet established.**

## Theorem (arbitrary mixed states, any one-particle dimension)

Let `n≥4`, and let `ρ≥0`, `tr(ρ)=1` be any density operator on the antisymmetric two-particle space `Λ² C^n`. Let

`γ = 2 Tr₂ ρ`

be its unnormalized one-particle reduced density operator, so `tr γ=2`. Then

\[
\boxed{\operatorname{tr}(\gamma^2)-2\operatorname{tr}(\rho^2)
\le \frac{n-2}{n-1}.}
\]

The constant is **best possible** for every `n≥4`. It is attained by the mixed Slater state

\[
\rho_* =\frac1{n-1}\sum_{i=1}^{n-1}|i\wedge n\rangle\langle i\wedge n|,
\qquad
\gamma_* =|n\rangle\langle n|+\frac1{n-1}\sum_{i=1}^{n-1}|i\rangle\langle i|.
\]

Indeed `tr γ_*² = 1+1/(n-1)`, `tr ρ_*²=1/(n-1)`.

This applies to arbitrary **entangled** and separable two-fermion mixed states; the proof does not require a Slater decomposition of ρ.

## Complete proof (one-body diagonalization + Motzkin–Straus)

1. Diagonalize `γ` by a one-particle unitary change of basis. Let `E` be the edges `{i,j}` of `K_n`; each edge labels the normalized antisymmetric basis vector `|i∧j⟩`. Set `p_e=⟨e|ρ|e⟩≥0`, so `Σ_e p_e=1`.
2. Since `γ` is diagonal, its i-th diagonal entry is precisely the weighted degree `d_i=Σ_{e∋i} p_e`. Consequently
   `tr γ²=Σ_i d_i²`.
3. The complete quantum purity decomposes as
   `tr ρ²=Σ_e p_e²+Σ_{e≠f}|ρ_{ef}|²`.
4. Expanding weighted degrees gives the **exact identity**

   \[
   \boxed{\operatorname{tr}(\gamma^2)-2\operatorname{tr}(\rho^2)
   =\sum_{e\ne f:\,e\cap f\ne\varnothing}p_ep_f
    -2\sum_{e\ne f}|\rho_{ef}|^2.}
   \]

   The first term is the ordered adjacency quadratic form on the line graph `L(K_n)`.
5. Motzkin–Straus (1965) says that for any graph G and probability vector p, its ordered adjacency quadratic form is at most `1−1/ω(G)`. For `n≥4`, every clique of `L(K_n)` is a family of pairwise intersecting edges of `K_n`; it is a star (up to `n−1` edges) or a triangle (3 edges). Hence `ω(L(K_n))=n−1`. The nonnegative coherence term can only decrease the expression. This yields the claimed upper bound.
6. The displayed star Slater mixture has no off-diagonal density entries, and its edge weights are uniform over a star clique of size n−1, so equality follows.

The proof is finite and works over complex Hilbert spaces. No assumption about orbital structure, exchange symmetries beyond fermionic antisymmetry, or spectrum of ρ is imposed.

## Stronger exact stability decomposition

After choosing the eigenbasis of γ, the *entire* gap to the sharp constant decomposes as

\[
\boxed{
\frac{n-2}{n-1}-[\operatorname{tr}(\gamma^2)-2\operatorname{tr}(\rho^2)]
=\underbrace{\left[1-\frac1{n-1}-\sum_{e\sim f}^{\rm ordered}p_ep_f\right]}_{\ge0\text{ by Motzkin–Straus}}
 +\underbrace{2\sum_{e\ne f}|\rho_{ef}|^2}_{\ge0}.
}
\]

Consequences: Near-saturation necessarily makes `ρ` approximately diagonal in *some eigenbasis of its own one-body marginal* and forces its diagonal weights to be near-optimal for a line-graph clique quadratic form. This is a quantitative certificate, though a uniform metric distance to a single canonical extremizer would require a separate graph-stability theorem.

## Independence and priority assessment

Classical ingredient: Motzkin & Straus, *Maxima for Graphs and a New Proof of a Theorem of Turán*, Canadian Journal of Mathematics (1965), https://doi.org/10.4153/CJM-1965-053-6 . Reduced density matrix contraction and fermionic occupation theory are also long-established. The sharp *combined purity inequality with this coefficient* has not been located in the limited searches carried out here; this is **not proof of global originality**. A systematic comparison with fermionic representability and marginal purity inequalities is required before publication claims.

## Reproduction

`python verify_v96_v98.py` checks exact rational star and triangle cases, and 120 independently generated complex mixed fermionic density matrices in n=4,5,6,8. The rigorous proof is the five-step argument above, not a numerical test.
