from pathlib import Path
s=Path('/mnt/data/bell_advance/Root_Bell_Three_Families_V2.tex').read_text()
s=s.replace('We also establish rigidity of their optimal real quantum correlation matrices and a quantitative spectral sum-of-squares identity.', 'We determine the sharp quantum-versus-one-bit crossover dimensions: $n=10$ for $D_n$, $n=17$ for $A_{n-1}$, and $n=10$ for the unit-normalized $B_n$ arrangement; the last case admits a short exact certificate in $\\mathbb Z[\\sqrt2]$. We also establish rigidity of their optimal real quantum correlation matrices and a spectral sum-of-squares identity.')
s=s.replace('In particular, the Cauchy estimates alone prove $Q_D(n)>L_D(n)$ for $n\\ge10$, $Q_A(n)>L_A(n)$ for $n\\ge17$, and $Q_B(n)>L_B(n)$ for $n\\ge11$. These last two dimensions are \\emph{sufficient thresholds}, not claims of minimality.', 'In particular, the Cauchy estimates alone prove $Q_D(n)>L_D(n)$ for $n\\ge10$, $Q_A(n)>L_A(n)$ for $n\\ge17$, and $Q_B(n)>L_B(n)$ for $n\\ge11$. The exact minimality of the two latter thresholds is established below.')
pos=s.index('\\section{Rigidity of optimal quantum correlations}')
add=r'''
\section{Two additional exact threshold theorems}
\label{sec:sharp-thresholds}
The probabilistic bounds above prove asymptotic separation. A complementary arithmetic analysis resolves the two finite transition dimensions left open by the Cauchy estimates.

\begin{lemma}[Type-$A$ permutation reduction and lattice defect]\label{lem:a-cert}
For $n\ge3$,
\begin{equation}\label{eq:atype-permutation}
L_A(n)=\max_{\pi\in\mathfrak S_n}\sum_{i<j}\max\{j-i,\,|\pi(i)-\pi(j)|\}.
\end{equation}
Writing $H_A=n(n^2-1)/3$ and
\[
\delta_A(n;a,b)=\sum_{j=0}^{n-1}\operatorname{dist}
\bigl(b(2j-n+1),\,2a\mathbb Z\bigr)^2,
\]
we also have for every positive integer pair $a,b$,
\begin{equation}\label{eq:atype-defect}
L_A(n)\le\left\lfloor\frac{(2a^2+b^2)H_A-\delta_A(n;a,b)}{4ab}\right\rfloor.
\end{equation}
\end{lemma}
\begin{proof}
By symmetry, fix one zonotope vertex to the sorted centered-rank vector $s_i=2i-(n-1)$, with the other vertex $t_i=2\pi(i)-(n-1)$. Optimizing Alice's choice between the two Bob response vectors gives
$L_A=\frac12\sum_{i<j}\max\{|s_i-s_j|,|t_i-t_j|\}$,
which is exactly~\eqref{eq:atype-permutation}. For the defect estimate, expand the two squares $\|a(S\pm T)-bP\|^2$ as in Theorem~\ref{thm:bound}, but now $S,T,P,Q$ have integer coordinates of parity $n-1$. Every coordinate of $S\pm T$ belongs to $2\mathbb Z$, while $P$ and $Q$ are permutations of $2j-n+1$. Each norm is therefore at least $\delta_A(n;a,b)$. The vertex identity gives~\eqref{eq:atype-defect}; $L_A$ is integral by~\eqref{eq:atype-permutation}.
\end{proof}

\begin{theorem}[Exact type-$A$ threshold]\label{thm:A-sharp}
The type-$A_{n-1}$ Gram family has exact one-bit classical values
\[
\begin{array}{c|rrrrrrrr}
n&3&4&5&6&7&8&9&10\\\hline
L_A(n)&5&14&28&49&78&118&168&232
\end{array}
\]
\[
\begin{array}{c|rrrrrrrr}
n&11&12&13&14&15&16&17&18\\\hline
L_A(n)&310&403&513&642&791&960&1152&1369.
\end{array}
\]
In particular, $Q_A(16)=L_A(16)=960$ and $Q_A(n)>L_A(n)$ for every $n\ge17$, while $Q_A(n)\le L_A(n)$ for $3\le n\le16$. Thus $n=17$ is the sharp crossover within this family.
\end{theorem}
\begin{proof}
For all table dimensions except $n=9$, the signed integer permutation witnesses and the rational pairs $(a,b)$ are checked by the self-contained file \texttt{verify\_typeA.py}. The pairs in ascending dimension, omitting $n=9$, are
\[
(2,3),(1,1),(2,3),(2,3),(2,3),(2,3),
(5,7),(2,3),(5,7),(12,17),(5,7),(5,7),(5,7),(12,17),(5,7).
\]
For each such row the feasible permutation score equals the integer upper bound in~\eqref{eq:atype-defect}. At $n=9$, exhaustive enumeration of the $9!=362880$ permutations in~\eqref{eq:atype-permutation} gives $168$; a representative maximizer is $(2,3,6,8,0,4,1,7,5)$. The verifier performs that enumeration exactly rather than relying on a stochastic search. Compare the table with $Q_A(n)=n^2(n-1)/4$ for $n\le16$. For all $n\ge17$, Corollary~\ref{cor:ratio}'s Cauchy bound gives strict quantum excess.
\end{proof}

\begin{lemma}[Exact $\mathbb Z[\sqrt2]$ defect for normalized type $B_{10}$]\label{lem:b10-defect}
Let $a_j=1+\sqrt2j$ for $j=0,\ldots,9$, and define
\[
\delta_{B,10}=\sum_{j=0}^{9}\min_{0\le k,\ell\le9\atop\epsilon,\eta\in\{-1,1\}}
\left(\epsilon a_k+\eta a_\ell-\sqrt2 a_j\right)^2.
\]
Then $\delta_{B,10}=1698-1200\sqrt2$ and
\begin{equation}\label{eq:b10-final-bound}
L_B(10)\le 780+\frac{311}{2}\sqrt2<1000=Q_B(10).
\end{equation}
\end{lemma}
\begin{proof}
The ten coordinate minima for $j=0,\ldots,9$ are, in order,
\[
0,\ 0,\ 34-24\sqrt2,\ 34-24\sqrt2,\ 68-48\sqrt2,\
198-140\sqrt2,\ 198-140\sqrt2,\ 272-192\sqrt2,\
396-280\sqrt2,\ 498-352\sqrt2.
\]
Each is the minimum of at most $4\cdot10^2$ algebraic squares. The independent verifier \texttt{verify\_typeB10.py} compares every candidate using exact arithmetic in $\mathbb Z[\sqrt2]$; summing gives the stated defect. Every B-zonotope vertex has coordinates $\pm a_j$, each magnitude used once. Therefore for arbitrary B-vertices $P,Q,S,T$, both
$\|S+T-\sqrt2 P\|^2$ and $\|S-T-\sqrt2 Q\|^2$ are at least $\delta_{B,10}$. With $H_B(10)=580+90\sqrt2$, the square identity gives
\[
L_B(10)\le\sqrt2 H_B(10)-\frac{\delta_{B,10}}{2\sqrt2}
=780+\frac{311}{2}\sqrt2.
\]
The strict inequality in~\eqref{eq:b10-final-bound} is equivalent to
$311\sqrt2<440$, verified by $2\cdot311^2=193442<440^2=193600$.
\end{proof}

\begin{theorem}[Sharp normalized type-$B$ threshold]\label{thm:B-sharp}
The normalized type-$B_n$ Gram family obeys $Q_B(n)\le L_B(n)$ for $1\le n\le9$, with equality at $n=1$, and $Q_B(n)>L_B(n)$ for every $n\ge10$. Thus $n=10$ is its first strict quantum-over-one-bit dimension.
\end{theorem}
\begin{proof}
At $n=1$ both values are one. For $2\le n\le9$, the accompanying exact verifier lists signed-permutation witnesses, evaluates their scores as algebraic numbers $\frac12(A+B\sqrt2)$, and confirms strict inequality against $Q_B(n)=n^3$ using integer comparisons only. The largest dimension requires no exhaustive optimization: Lemma~\ref{lem:b10-defect} proves $L_B(10)<Q_B(10)$. For all $n\ge11$, the same strict inequality follows from $Q_B(n)>\sqrt2 H_B(n)\ge L_B(n)$.
\end{proof}

'''
s=s[:pos]+add+s[pos:]
Path('/mnt/data/bell_advance/Root_Bell_Three_Families_V3.tex').write_text(s)
print(len(s))
