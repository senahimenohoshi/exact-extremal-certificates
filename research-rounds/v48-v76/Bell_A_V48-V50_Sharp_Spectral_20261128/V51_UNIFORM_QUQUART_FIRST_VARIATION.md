# V51 — A sharp, uniform quantum matrix-energy descent certificate

**Status:** exact corollary of V49 and the V31 maximally-entangled matrix-energy variational formula. It applies to a restricted class of perturbations of the Clifford-sphere distribution; it does not prove all-state/all-distribution ququart optimality.

Let `Γ(u)`, `u∼σ` uniform on `S⁴`, be the 4×4 Clifford sphere, and put

\[
q(X)=\operatorname{tr}X^2/4,\quad
k(X,Y)=\frac{\|X-Y\|_1+\|X+Y\|_1}{8},\quad
\mathcal E(\mu)=\frac{\mathbb E_{\mu\times\mu} k(X,Y)}{\sqrt{\mathbb E_\mu q(X)}}.
\]

Since `σ` is invariant under `X↦−X`, `\mathbb E_{\sigma\times\sigma}k=48/35`, `\mathbb E_\sigma q=1`, and `\mathbb E_{X∼ν,Y∼σ}k(X,Y)=\mathbb E_ν U(X)`.

For *any* probability law `ν` with finite second moment supported on

\[
\mathbb R I_4+\operatorname{span}_{\mathbb R}\{i\Gamma_i\Gamma_j:1\le i<j\le5\},
\]

consider `\mu_\epsilon=(1-\epsilon)\sigma+\epsilon\nu`. Then

\[
\boxed{\quad \left.\frac{d}{d\epsilon}\mathcal E(\mu_\epsilon)\right|_{0+}\le-\frac{2}{35}.\quad}
\]

The number `2/35` is sharp in this perturbation class, attained by `ν=δ_0`. Indeed, with `e=48/35`, `Q=\mathbb E_νq(X)` and `C=\mathbb E_ν U(X)`, differentiation of the numerator and denominator gives

\[
\mathcal E'(0+)=2(C-e)-\frac e2(Q-1).
\]

The sharp V49 tangent inequality says `C≤(35+12Q)/35`. Substitution gives

\[
\mathcal E'(0+)\le2\left(\frac{35+12Q-48}{35}\right)
-\frac{24}{35}(Q-1)=-\frac2{35}.
\]

At `ν=δ_0`, `C=U(0)=1, Q=0`, and equality holds. For nonzero-support `ν`, V49's strict inequality gives strict derivative `<-2/35`.

**Interpretation:** A perturbation supported anywhere in the *entire* 11D scalar+bivector sector cannot improve the Clifford-sphere energy even infinitesimally; there is a uniform quantitative decrease independent of the perturbation's second moment. This is stronger than V47's merely qualitative local certificate. It says nothing about perturbations simultaneously using large Clifford-vector and bivector components, nor about nonmaximally-entangled Schmidt spectra.
