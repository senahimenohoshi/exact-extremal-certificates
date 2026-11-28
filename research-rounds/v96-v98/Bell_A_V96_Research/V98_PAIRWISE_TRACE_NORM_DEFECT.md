# V98 — Quantitative principal-angle trace-norm deficit, and the remaining global step

**Status:** analytic inequality valid for every pair of traceless ququart Hermitian involutions. New cross-link from V96–V97 to the actual Bell-A Schatten-1 energy. Does not prove the global optimum.

Let A,B be traceless Hermitian 4×4 involutions. Define

\[
 c=\operatorname{tr}(AB)/4,\quad S=(AB+BA)/2,\quad
 v=\operatorname{tr}[(S-cI)^2]/4\ge0.
\]

By the cosine-sine (CS) decomposition for two rank-two projections `(I+A)/2` and `(I+B)/2`, S has exactly two eigenvalues `z_1,z_2` each with multiplicity 2, with `c=(z_1+z_2)/2`, `v=(z_1−z_2)²/4`.

Let

\[
 g(z)=\sqrt{\frac{1+z}{2}}+\sqrt{\frac{1-z}{2}}
 =\sqrt{1+\sqrt{1-z^2}},\quad -1\le z\le1.
\]

Then the **exact** normalized pair trace-norm energy is

\[
 \boxed{K(A,B):=\frac{\|A+B\|_1+\|A-B\|_1}{8}
 =\tfrac12[g(z_1)+g(z_2)].}
\]

Since

\[
 g''(z)=-\frac{1}{4\sqrt2}\big((1+z)^{-3/2}+(1-z)^{-3/2}\big)
 \le -\frac{1}{2\sqrt2},
\]

strong Jensen concavity gives a **uniform, quantitative** defect:

\[
 \boxed{K(A,B)\le g(c)-\frac{v}{4\sqrt2}.}
\]

The coefficient `1/(4√2)` is sharp in the small-defect limit c=0, v→0; strict inequality when v>0 (away from the endpoint derivative singularity). Geometrically, v=0 iff the two two-dimensional eigenspaces are *isoclinic*, equivalently `{A,B}=2cI`.

For any probability distribution μ over such involutions, let A,B be iid and put

`M2=E c²`, `V=E v`, `M4=E c⁴`.

The involution algebra gives **exactly**

\[
 v=\frac12\left(1+\operatorname{tr}(ABAB)/4\right)-c^2.
\]

V97 therefore implies the **sharp global anticommutator budget**

\[
 \boxed{M_2+V\ge1/5.}
\]

Equality: any isotropic distribution on the 5-dimensional Clifford-sphere subspace (in particular, five equal Clifford generators).

Combining with the expansion `g(c)≤√2−(√2/8)c²−(5√2/128)c⁴` shows

\[
\boxed{\mathbb E K(A,B)
 \le \sqrt2-\frac{\sqrt2}{8}(M_2+V)-\frac{5\sqrt2}{128}M_4.}
\]

This is a globally valid inequality over **every probability distribution** of traceless ququart involutions. It is stronger structurally than the old local tangent analysis: it encodes a global second-moment Clifford5 capacity, plus an explicit noncommutative penalty. However, the coarse numerical consequence obtained using only `M2≥1/15`, `M4≥M2²` is ~`1.37861270013`, which remains **above** both the Clifford 5-sphere value `48/35≈1.37142857` and the Bell-A communication threshold `sqrt(4√2/3)≈1.37317810`. Thus **the physical d=4 problem is not yet solved**.

## Precise next breakthrough target

Prove a *joint fourth-moment/anticommutator stability inequality* that controls M4 whenever `M2+V` is near 1/5. A sufficient (but not claimed proven) objective is an inequality of the form

\[
 \frac{\sqrt2}{8}(M_2+V-1/5)
 +\frac{5\sqrt2}{128}(M_4-3/35)
 +\text{nonnegative higher-moment terms}\ge0
\]

for all distributions. This would recover the Clifford energy bound for the flat-spectrum maximally entangled subproblem; the all-Schmidt and nonflat steps would remain.

## Independent validation

`verify_v96_v98.py` tests the exact pair formula and Jensen deficit for 700 random pairs, and verifies the five-gamma sharp second-moment/anticommutator budget. See `VERIFY.log`.
