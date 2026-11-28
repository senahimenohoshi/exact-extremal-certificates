# V50 — Dimension-wide sharp spectral-variance law and asymptotic coefficient

**Status:** analytic corollary of the fully sharp V48 finite-dimensional theorem. This is a family statement about singular values, not a quantum Hilbert-dimension Bell witness.

For every integer `m>=3`, let `t_m>1` be the unique solution of

\[
(m-1)t^3+(9m-1)t^2+(-8m^2+7m+1)t-(m-1)=0.
\]

Then V48 proves the optimal coefficient `C_m` in the normalized spectral stability bound

\[
\sqrt{\operatorname{tr}(A^*A)/m}-\|A\|_1/m
\ge\frac{\operatorname{tr}[(A^*A-s^2I)^2]/m}{2C_m s^3}
\]

is

\[
C_m=\frac{2m^{3/2}t_m(t_m+1)}{(t_m^2+m-1)^{3/2}}.
\]

## Exact large-dimension scaling

\[
\boxed{\lim_{m\to\infty}\frac{t_m}{\sqrt m}=\sqrt8,\qquad
\lim_{m\to\infty}\frac{C_m}{m}=\frac{16}{27}.}
\]

Consequently the **sharp** stability prefactor scales as

\[
\boxed{\frac1{2C_m}\sim\frac{27}{32m}.}
\]

The extremal singular-spectrum shape obeys

\[
\frac{a_m}{\sqrt m}\to\sqrt{8/9},\qquad b_m\to\frac13,
\]

where `(a_m,b_m,...,b_m)` is the normalized nontrivial equality spectrum.

## Proof

Set `y=t/√m`. Dividing the exact cubic by `m^{5/2}`, its leading terms tend (uniformly for `y` in any positive bounded interval) to

\[
y^3-8y.
\]

For every `0<c<√8<C`, this polynomial is negative at `c` and positive at `C`. Since `P_m(t)` has a unique zero `t>1` and, for fixed `c>0`, `c√m>1` for all large `m`, this gives `c√m<t_m<C√m` eventually. Letting `c\uparrow√8`, `C\downarrow√8` proves `t_m/√m→√8`.

Substitution into the exact constant gives

\[
\frac{C_m}{m}
=\frac{2(t_m/\sqrt m)((t_m+1)/\sqrt m)}{\left[(t_m^2/m)+1-1/m\right]^{3/2}}
\to \frac{2(√8)^2}{(8+1)^{3/2}}=\frac{16}{27}.
\]

The equality spectrum has `b_m=\sqrt{m/(t_m^2+m-1)}→1/3` and `a_m=t_m b_m~√(8m)/3`. Sharpness at each finite m follows from V48.

## Potential uses and limits

This gives an explicit dimension-dependent, sharp conversion from fourth spectral-moment variance to trace-norm-vs-Frobenius deficit for Hermitian, normal, non-normal, square or rectangular matrices. It may help quantum information and matrix analysis wherever a fourth-order spectral penalty is integrated. The theorem is purely spectral; novelty relative to the literature and relevance outside the present Bell project need separate review.
