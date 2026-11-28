# V97 — Global ququart noncommutativity capacity and universal Majorana bilinear extension

**Status:** analytic reduction plus the V96 sharp theorem. The d=4 statement is a **global theorem for arbitrary probability distributions of traceless Hermitian involutions**. It does not solve the full trace-norm energy or all-Schmidt Bell optimization.

## Four-dimensional theorem

Let A and B be independent, identically distributed traceless Hermitian 4×4 involutions (`A²=B²=I`, `tr A=tr B=0`), drawn from an **arbitrary** Borel probability measure (finite or continuous). Then

\[
\boxed{\mathbb E\,\operatorname{tr}(ABAB)/4\ge -3/5,}
\]

or equivalently

\[
\boxed{\mathbb E\lVert[A,B]\rVert_F^2\le 64/5.}
\]

**Sharpness:** draw uniformly from five mutually anticommuting Hermitian 4×4 Clifford generators `Γ_1,…,Γ_5`. For identical indices `tr(Γ_iΓ_jΓ_iΓ_j)/4=1`; for distinct indices it is −1. The average is `(5−20)/25=−3/5`; the squared commutator Frobenius norm averages to `(20/25)×16=64/5`.

## Proof via Spin(6) and two-fermion purity

Choose 5 Hermitian Clifford generators and define 15 trace-orthonormal traceless 4×4 Hermitian matrices

`T_{i6}=Γ_i`, `T_{ij}=i Γ_i Γ_j` for `1≤i<j≤5`.

This identifies the 15-dimensional real space `Herm_0(4)` with the real two-form space `Λ² R^6`, via `A=Σ_{i<j} a_{ij}T_{ij}`. Under this identification the 4×4 condition `A²=I` and `tr A=0` is **equivalent** to `a` being a unit *decomposable* two-form `u∧v`: the non-scalar coefficients in `A²` are exactly the Plücker quadrics of `a∧a` (up to a fixed sign convention). This is also the standard `SU(4)≅Spin(6)` orbit identification between the two Grassmannians.

For unit simple two-forms a,b and their corresponding 4×4 involutions A,B, direct Clifford multiplication, or a two-plane principal-angle canonical form, yields

\[
\boxed{\operatorname{tr}(ABAB)/4
=1-2\operatorname{tr}(P_aP_b)+4\langle a,b\rangle^2,}
\]

where `P_a` is the real rank-two orthogonal projection onto the plane represented by a.

Define the two-fermion density matrix `ρ=E |a⟩⟨a|` on `Λ² C^6` and its trace-two one-body marginal `γ=E P_a`. The formula above, averaged over independent a,b, becomes

\[
\boxed{\mathbb E\,\operatorname{tr}(ABAB)/4
=1-2\operatorname{tr}(\gamma^2)+4\operatorname{tr}(\rho^2).}
\]

V96 with n=6 gives `tr γ²−2tr ρ²≤4/5`, and immediately `E tr(ABAB)/4≥1−2(4/5)=−3/5`.

Because `[A,B]^†[A,B]=2I−ABAB−BABA` for Hermitian involutions, taking the trace gives `||[A,B]||_F²=8[1−tr(ABAB)/4]`, proving `64/5`.

This is a **full probability-distribution optimization** (not perturbative), for all traceless flat-spectrum ququart binary observables.

## General Majorana bilinear theorem

Let `n≥6` and let `γ_1,…,γ_n` denote Hermitian Clifford Majorana generators on a spinor Hilbert space of dimension D (choose a representation where normalized traces of all non-scalar grade-4 blades vanish; full Dirac representations suffice). For each oriented real orthonormal pair u,v define the Hermitian involution `A(u∧v)=i γ(u)γ(v)`.

For **any** probability distribution of such Majorana bilinear involutions, independently sample A,B. The same two-plane trace identity and V96 imply the sharp dimension-parametric law

\[
\boxed{\mathbb E\,\operatorname{tr}(ABAB)/D\ge -\frac{n-3}{n-1}.}
\]

Equality is achieved by uniformly sampling the `n−1` anticommuting bilinears `iγ(e_j)γ(e_n)` with j=1,…,n−1. This is a strong global bound on mean incompatibility of an arbitrary collection of *free-fermion/Majorana bilinear* reflections, not a bound for arbitrary reflections in the same D-dimensional spinor space.

## Relation to d=4 Bell-A open question

The result solves the **quadratic (out-of-time-ordered trace) layer** of a natural noncommutative energy hierarchy. It does **not** show that the original Schatten-1 pair energy is at most 48/35, and it does not account for arbitrary non-flat Hermitian matrices or non-maximally entangled Schmidt states. Those remain distinct open steps.

## Exact checks

`verify_v96_v98.py` reproduces the five-gamma exact extremizer and 700 independently generated Haar-conjugated ququart involution pairs, checking all Spin(6) inner-product/trace identities with numerical errors below 2×10^−15. The proof itself is analytic.
