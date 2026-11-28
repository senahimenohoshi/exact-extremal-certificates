# V49 — The **optimal** uniform gap on the complete 11-dimensional scalar+bivector sector

**Status:** strict analytic theorem, elementary rational positivity certificate; strengthens V45–V47. Depends on V44's verified Clifford spectral-variance identity and V48's sharp dimension-4 spectral theorem. Does not assert global 16-dimensional or full Schmidt-state optimality.

## Setting

Use the original Clifford `Γ_i` (`i=1,...,5`) in `Herm(4)`, `Γ(u)=Σ_i u_i Γ_i` for `u` uniform on `S^4`, and

\[
U(X)=\mathbb E_{S^4}\frac{\|\Gamma(u)-X\|_1}{4},\qquad
q(X)=\frac{\operatorname{tr}(X^2)}4.
\]

Let `X=b I+B`, with `B=\sum_{i<j}\omega_{ij}\,i\Gamma_i\Gamma_j`. This is an **11-dimensional linear space**, with no amplitude restrictions.

## Sharp theorem

\[
\boxed{\quad U(X)\ \le\ \frac{36+12q(X)}{35}\ -\ \frac1{35}.\quad}
\]

**The coefficient `1/35` is the best possible uniform gap** because `X=0` yields `U(0)=1`, `(36+12q(0))/35=36/35` and equality. For every nonzero `X` in this 11D sector, the inequality is strict.

Furthermore, for arbitrary `X=bI+B+Γ(v)` with `\|v\|_2\le 1/35`, the original full-space tangent inequality holds:

\[
U(X)\le\frac{36+12q(X)}{35}.
\]

This upgrades the guaranteed 16-dimensional neighborhood radius from V47's `1/60` to `1/35`.

## Proof (with a standalone rational certificate)

V44's exact 2-design moment identity gives, for `v=0`,

\[
\mathbb E\frac{\operatorname{tr}[(A(u)^2-(1+q)I)^2]}4
=\frac{\operatorname{tr}[(X^2-qI)^2]}4+4b^2+\frac{12}5\|B\|_{HS,n}^2\ge\frac{12}5 q,
\]

where `A(u)=Γ(u)-X` and `\|B\|_{HS,n}^2=\operatorname{tr}(B^2)/4`.

V48 gives the sharp pointwise matrix bound with constant `C_4`. The cubic

\[
P_4(t)=3t^3+35t^2-99t-3
\]

has its unique root `t_4>23/10`, because `P_4(23/10)=-9049/1000<0` and `P_4` is increasing on `[2,\infty)`. The stationary-constant expression `16t(t+1)/(t^2+3)^{3/2}` is decreasing on `[2,\infty)`. The explicit rational square check

\[
\left(\frac{51}{10}\right)^2-
\frac{256(23/10)^2(33/10)^2}{((23/10)^2+3)^3}
=\frac{7081614189}{56972278900}>0
\]

therefore proves `C_4<51/10`, and hence its spectral penalty coefficient `1/(2C_4)>5/51`.

The Cauchy–Jensen inequality combined with the sharpened spectral term gives

\[
U(X)\le \sqrt{1+q}-\frac4{17}\frac{q}{(1+q)^{3/2}}.
\]

Put `z=\sqrt{1+q}\ge1`. The desired **best** uniform gap follows by checking

\[
\frac{36+12q}{35}-\sqrt{1+q}+\frac4{17}\frac{q}{(1+q)^{3/2}}-\frac1{35}
=\frac{(z-1)P(z)}{595z^3}\ge0,
\]

where

\[
P(z)=204z^4-391z^3+140z+140.
\]

The polynomial is **strictly positive** on `[1,∞)`, by the following exact rational positivity cover:

- On `z=1+(2/5)t`, `0≤t≤1`, its degree-4 Bernstein coefficients are
  `[93,713/10,1274/25,1939/50,29239/625]`, all positive.
- On `z=7/5+t`, `t≥0`, its ordinary descending power coefficients are
  `[204,3757/5,18921/25,10003/125,29239/625]`, all positive.

Thus the gap is globally at least `1/35`, with equality only at `q=0`, hence `X=0`. This value is exactly sharp.

For `X=X_0+Γ(v)` and `X_0=bI+B`, the trace-norm triangle inequality and `q(X)=q(X_0)+\|v\|^2` give

\[
\frac{36+12q(X)}{35}-U(X) \ge
\frac1{35}+\frac{12}{35}\|v\|^2-\|v\|\ge0
\]

whenever `\|v\|\le1/35`. This completes the full 16D tube corollary.

## Quantum-information consequence

For maximum entanglement and the symmetric Clifford sphere measure `σ`, with normalized energy
`E(σ)=48/35`, every perturbing probability distribution `ν` supported on `scalar+bivector` obeys the **uniform first-variation bound**

\[
\left.\frac{d}{d\varepsilon}E((1-\varepsilon)\sigma+\varepsilon\nu)\right|_{0+}\le-\frac2{35}.
\]

Equality is attained for `ν=δ_0`; this is sharp for the specified class of perturbations. The derivative identity follows from `2(E_\nu U-48/35)-(24/35)(E_\nu q-1)`; it does not establish a global maximum over distributions or Schmidt spectra.
