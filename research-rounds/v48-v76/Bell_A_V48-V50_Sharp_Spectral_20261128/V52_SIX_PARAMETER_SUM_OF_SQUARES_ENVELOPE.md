# V52 — Full 16-dimensional ququart problem reduced to an explicit 7-square spectral certificate

**Status:** exact Clifford algebra identities and a rigorous global **upper bound** for the potential. Does not assert that the upper bound is always below the target tangent plane (that is still an open question).

## Canonical form and chirality

Fix the explicit 4×4 Clifford representation

`Γ=(σ_x⊗I, σ_y⊗I, σ_z⊗σ_x, σ_z⊗σ_y, σ_z⊗σ_z)`,

so that `Γ_1 Γ_2 Γ_3 Γ_4 Γ_5 = −I`. V43 shows that Spin(5) conjugation reduces *every* Hermitian 4×4 `X` to

\[
X=bI+p\Gamma_1+h\Gamma_3+r\Gamma_5+a(i\Gamma_1\Gamma_2)+c(i\Gamma_3\Gamma_4),
\]

with `a≥c≥0`, `p,h≥0`, `b,r∈R`, without loss for `U(X)` and `q(X)`. Write

\[
q=b^2+p^2+h^2+r^2+a^2+c^2,\qquad t=\sqrt{p^2+h^2+r^2}.
\]

## Exact seven-square identity (new normal-form simplification)

A direct Clifford multiplication gives

\[
\boxed{\begin{aligned}
\frac14\operatorname{tr}(X^2-qI)^2=4\big[&
(br+ac)^2+(ba+cr)^2+(bc+ar)^2\\
&+b^2p^2+b^2h^2+a^2h^2+c^2p^2\big].
\end{aligned}}
\]

Define the displayed bracket as `R_7≥0`. The *entire* exact V44 integrated spectral variance therefore becomes

\[
\boxed{\ S(X)=4R_7+4b^2+\frac{12}{5}(a^2+c^2).\ }
\]

Consequently, spectral flatness `X²=qI` is equivalent in this standard form to **the simultaneous vanishing of seven explicit real polynomials**. The terms `br+ac`, `ba+cr`, and `bc+ar` expose the allowed noncommutative cancellation channels; the remaining four squares cannot cancel one another.

## Explicit radical formula for the angular mean

Write `A=1+q`, `B=2t` (`A≥B≥0`) and

\[
\mathscr V(A,B)=\frac34\int_{-1}^{1}(1-z^2)\sqrt{A-Bz}\,dz.
\]

For `B>0`, put `\Delta_\alpha=(A+B)^\alpha-(A-B)^\alpha`. Then

\[
\boxed{\mathscr V(A,B)=\frac{(B^2-A^2)\Delta_{3/2}}{2B^3}
+\frac{3A\Delta_{5/2}}{5B^3}
-\frac{3\Delta_{7/2}}{14B^3}.}
\]

At `B=0` use the continuous limit `\mathscr V(A,0)=\sqrt A`. This is an *exact elementary expression*, rather than a five-dimensional sphere integral.

## Full six-variable rigorous upper envelope

For **every** ququart Hermitian `X`, using V48's sharp spectral coefficient `C_4`, V44's exact moment identity, and `\sqrt{A-Bz}\le\sqrt{A+B}`, obtain

\[
\boxed{\ U(X)\le \mathscr V(1+q,2t)
-\frac{4R_7+4b^2+(12/5)(a^2+c^2)}{2C_4(1+q+2t)^{3/2}}.\ }
\]

**Proof:** Let `A(u)=Γ(u)−X`, `s(u)^2=1+q−2u·v`. Apply the V48 pointwise inequality

`tr|A(u)|/4≤s(u)−tr[(A(u)^2−s(u)^2I)^2]/[8 C_4 s(u)^3]`

(the displayed `1/8` comes from `Δ²=tr[...]²/4` and the factor `1/(2C_4)`; equivalently write directly `−[tr(...)²/4]/(2C_4 s(u)^3)`). Integrate and bound `s(u)^3≤(1+q+2t)^{3/2}`. The integrated trace-square numerator is exactly `S(X)`. Compute the first term using the exact spherical marginal on `S^4`. The boxed formula follows.

**Note on normalization:** the correct spectral correction is `−[tr(...)²/4]/(2C_4s(u)^3)`; this is the formula used in the boxed bound. The intermediate expression with a trace divided by `8C_4` is identical.

This reduces a global matrix-trace potential upper certificate to a **radical inequality in six explicit scalar variables**, suitable for rational interval branch-and-bound. The envelope is not tight enough by itself to establish full global `F(X)≤0`, particularly near flat-spectrum matrices (where the seven squares vanish); numerical positivity of the *upper bound* is not a counterexample to the desired inequality.

## Verification

`verify_v52_explicit.py` constructs the stated complex 4×4 Clifford matrices in SymPy, proves the seven-square polynomial identity exactly, verifies the chirality, and crosschecks the elementary angular integral against 100 independent numerical quadratures. These checks support the derivation; end-to-end Lean formalization is not claimed.
