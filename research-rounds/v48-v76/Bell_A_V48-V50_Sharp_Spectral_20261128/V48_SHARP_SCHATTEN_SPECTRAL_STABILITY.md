# V48 — Sharp finite-dimensional spectral stability of the Schatten-1/Frobenius inequality

**Status:** analytic proof with exact symbolic cross-check; global result for *arbitrary matrices*, not limited to Hermitian or Clifford systems. The constant is mathematically sharp in every matrix size. Publication novelty has **not** been established.

## Theorem (all matrix dimensions)

Let `A` be any complex matrix with exactly `m=min(rows,columns)` singular values, `m>=2`; write

\[
s^2=\frac1m\operatorname{tr}(A^*A)>0,\qquad
\Delta^2=\frac1m\operatorname{tr}\big[(A^*A-s^2I_m)^2\big]
\]

(for a rectangular `A`, take the smaller Gram matrix to obtain exactly `m` singular values). Define

\[
C_m=\sup_{\substack{x_i\ge0\\\sum_i x_i^2=m\\x\ne(1,\ldots,1)}}
\frac{\sum_i(x_i^2-1)^2}{\sum_i(x_i-1)^2}.
\]

Then

\[
\boxed{\ s-\frac{\|A\|_1}{m}\ge \frac{\Delta^2}{2C_m s^3}.\ }
\]

This coefficient is **optimal**. For `m=2`, `C_2=4` (approached near the flat spectrum). For each `m>=3`, let `t_m>1` be the unique root of

\[
\boxed{\ P_m(t)=(m-1)t^3+(9m-1)t^2+(-8m^2+7m+1)t-(m-1)=0.\ }
\]

Then the exact best constant is

\[
\boxed{\ C_m=\frac{2m^{3/2}\,t_m(t_m+1)}{(t_m^2+m-1)^{3/2}}.\ }
\]

The non-flat equality spectra (up to permutations) are

\[
|\sigma(A)|/s=(a,b,\ldots,b),\quad
b=\sqrt{\frac{m}{t_m^2+m-1}},\quad a=t_m b.
\]

Any completely flat singular spectrum is, of course, a trivial equality with both sides zero.

## Proof of optimal spectral shape

Scale `s=1` and write `x_i=\sigma_i/s`. Since `\sum x_i^2=m`, the identities

\[
\Delta^2/s^4=\frac1m\sum (x_i^2-1)^2,\quad
2(s-\|A\|_1/m)/s=\frac1m\sum(x_i-1)^2
\]

reduce the theorem to the ratio defining `C_m`.

For fixed `c>=4`, maximize on the compact positive orthant of the sphere `\sum x_i^2=m` the function

\[
F_c(x)=\sum_i x_i^4+2c\sum_i x_i-(m+2cm).
\]

At the flat point `F_c(1,\ldots,1)=0`. A maximizer cannot have a zero coordinate: increasing a zero entry by `\epsilon` while compensating another positive entry by `O(\epsilon^2)` strictly increases `F_c` by `2c\epsilon+O(\epsilon^2)`.

At every interior maximizer the Lagrange equations are

\[
2x_i^3-\lambda x_i+c=0.
\]

This cubic has at most two positive roots `a>b>0` (or just one). Subtraction of the two root equations gives

\[
\lambda=2(a^2+ab+b^2),\qquad c=2ab(a+b).
\]

At a coordinate of the larger root, the constrained Lagrangian has diagonal Hessian entry

\[
12a^2-2\lambda=4(a-b)(2a+b)>0.
\]

If the larger root occurred at least twice, the tangent variation `(1,-1)` between those coordinates would have strictly **positive** second variation, impossible at a constrained maximum. Hence any nonflat maximizer consists of **one larger entry and `m-1` equal smaller entries**.

Set `a=tb`, `b=\sqrt{m/(t^2+m-1)}`. The ratio on this family is

\[
R_m(t)=\frac{m(m-1)(t^2-1)^2/(t^2+m-1)^2}
{2[m-\sqrt m\,(t+m-1)/\sqrt{t^2+m-1}]},\quad t>1,
\]

with `R_m(1+)=4`. Therefore `C_m=\sup_{t\ge1}R_m(t)`: if there were a vector with ratio greater than this candidate `c`, `F_c` would have a strictly positive global maximum, which must be one-spike by the preceding argument — contradiction.

For `m>=3`, `R_m(t)=4+[4(m-2)/m](t-1)+O((t-1)^2)` at `t=1`, while at infinity it approaches a finite limit **from above**. Thus a maximum occurs at a finite `t>1`. The Lagrange equations at its one-spike point imply

\[
C_m=2ab(a+b)=\frac{2m^{3/2}t(t+1)}{(t^2+m-1)^{3/2}}.
\]

Substitution into `R_m(t)=C_m`, clearing positive denominators and squaring a nonnegative equality, yields

\[
(m-1)(t-1)^3P_m(t)=0.
\]

`P_m(1)=-8m(m-2)<0`, `P_m(t)\to\infty`, and `P_m''(t)=6(m-1)t+18m-2>0` for `t>=1`. Hence `P_m` has exactly one root `>1`, which must be the maximizer. When `m=2`, the cubic becomes `(t-1)(t^2+18t+1)`, so `R_2` has no interior stationary point; its maximum is its `t\downarrow1` limit, `4`.

This proves existence, sharpness, uniqueness of the nontrivial extremal spectral type, and the exact constant.

## Comments and limits

1. It is an eigenvalue/singular-value theorem: it does **not** by itself settle the global ququart Bell optimization problem.
2. The best constant is algebraic (`C_4` is determined by an explicit cubic); no fitting is involved.
3. No claim of literature priority or published novelty is made. For proof verification run `verify_v48_v50.py`.
