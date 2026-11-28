from pathlib import Path
src=Path('/mnt/data/bell_advance/Root_Bell_Manuscript_Draft.tex').read_text()
src=src.replace('Exact One-Bit Classical Bounds for a Family of Root-System Bell Inequalities\\\\[2mm]\\large A rational lattice-defect approach and finite-dimensional certificates','Root-System Bell Inequalities beyond Finite Certificates\\\\[2mm]\\large Exact One-Bit Bounds, Spherical Rank Couplings and Quantum Rigidity')
a=src.index('\\begin{abstract}')
b=src.index('\\end{abstract}',a)+len('\\end{abstract}')
src=src[:a]+r'''\begin{abstract}
We study the one-bit-assisted classical correlation bounds of Gram-type Bell matrices associated with classical root systems. A rational lattice-defect method yields exact one-bit optima for the type-$D_n$ family in every dimension $4\le n\le18$, extending the previously heuristic $D_{10}$ value $805$. Beyond finite certificates, we give spherical-rank constructions for three infinite families: type $D_n$, type $A_{n-1}$, and a unit-normalized type-$B_n$ arrangement. Their one-bit optima approach the universal orbit Cauchy bound with explicit $O(n^2)$ error, proved through an exact spherical sign-correlation identity. All three families have the same limiting quantum-to-one-bit-classical ratio $3/(2\sqrt2)$. We also establish rigidity of their optimal real quantum correlation matrices and a quantitative spectral sum-of-squares identity. The finite certificates are reproducible in integer arithmetic; the new infinite-family theorems have self-contained analytic proofs. Priority and independent expert review are still needed before journal submission.
\end{abstract}'''+src[b:]
pos=src.index('\\section{Connection to the exceptional')
addition=r'''
\section{Three infinite root families: a spherical-rank transfer}
\label{sec:infinite}
This section converts finite-dimensional signed-permutation optimization into an asymptotic theorem using the rotational invariance of the uniform probability measure on $S^2$. Unlike a numerical extrapolation, the resulting estimates are valid for every admissible dimension.

\begin{lemma}[Single-orbit Cauchy estimate]\label{lem:universal-cs}
Let $r_1,\ldots,r_m$ have a centrally symmetric root zonotope $Z$ whose vertices all have squared norm $H$, and let $M_{ij}=r_i\cdot r_j/\gamma$ with $\gamma>0$. If $L$ denotes its one-bit classical optimum, then
\[
L=\frac{1}{2\gamma}\max_{P,Q,S,T\in\operatorname{vert}(Z)}
\left[P\cdot(S+T)+Q\cdot(S-T)\right]
\le\frac{\sqrt2 H}{\gamma}.
\]
\end{lemma}
\begin{proof}
The exact vertex reduction is the support-function argument of Lemma~\ref{lem:four}. For four vertices of squared norm $H$,
\[
P\cdot(S+T)+Q\cdot(S-T)
\le\sqrt H(\|S+T\|+\|S-T\|)\le2\sqrt2 H,
\]
where the last step is Cauchy--Schwarz followed by the parallelogram identity.
\end{proof}

Choose $n$ independent points $X_1,\ldots,X_n$ uniformly on $S^2\subset\mathbb R^3$. Let
\[
d_x=e_1,\quad d_y=e_2,\quad d_p=(e_1+e_2)/\sqrt2,
\quad d_q=(e_1-e_2)/\sqrt2.
\]
For any unit direction $d$, write $u_i=d\cdot X_i$. Marginally the $u_i$ are independent and uniformly distributed on $[-1,1]$, and ties have probability zero. Define two rank constructions:
\begin{align}
C_d(i)&=2\#\{j\ne i:u_j<u_i\}-(n-1),\label{eq:center-rank}\\
R_d(i)&=\operatorname{sgn}(u_i)\#\{j\ne i:|u_j|<|u_i|\}.\label{eq:signed-rank}
\end{align}
The vector $C_d$ is a permutation of $-(n-1),-(n-3),\ldots,n-1$; the vector $R_d$ is a signed permutation of $0,1,\ldots,n-1$.

\begin{lemma}[Exact rank cross-moments]\label{lem:rank-moments}
For two unit directions $d,e$ with angle $\theta\in[0,\pi]$, put $c(\theta)=1-2\theta/\pi$. For each coordinate $i$,
\begin{align}
\mathbb E[C_d(i)C_e(i)]&=\frac{(n-1)(n-2)}3\cos\theta+(n-1)c(\theta),\label{eq:cmoment}\\
\mathbb E[R_d(i)R_e(i)]&=\frac{(n-1)(n-2)}3\cos\theta+\frac{n-1}{2}c(\theta),\label{eq:rmoment}\\
\mathbb E[\operatorname{sgn}(u_i)R_e(i)]&=\frac{n-1}{2}\cos\theta.\label{eq:cross-moment}
\end{align}
\end{lemma}
\begin{proof}
For $j\ne i$ write $h_d(i,j)=\operatorname{sgn}(u_i)\mathbf 1_{\{|u_j|<|u_i|\}}$. Since $|u_j|$ is uniform on $[0,1]$, conditioning on $X_i$ gives $\mathbb E[h_d(i,j)\mid X_i]=u_i$. Similarly, the individual summands of $C_d(i)$ are $g_d(i,j)=\operatorname{sgn}(d\cdot(X_i-X_j))$, which have the same conditional expectation $u_i$.

For distinct $j,k\ne i$, independence conditional on $X_i$ yields
\[
\mathbb E[h_d(i,j)h_e(i,k)]=\mathbb E[g_d(i,j)g_e(i,k)]
=\mathbb E[(d\cdot X_i)(e\cdot X_i)]=\frac{\cos\theta}{3}.
\]
For the same $j$, rotational symmetry of $X_i-X_j$ gives
$\mathbb E[g_d(i,j)g_e(i,j)]=c(\theta)$: the signs disagree on an angular fraction $\theta/\pi$ of directions.
The identity
\[
h_d(i,j)=\frac{g_d^+(i,j)+g_d^-(i,j)}2,\qquad
 g_d^\pm(i,j)=\operatorname{sgn}(d\cdot(X_i\pm X_j))
\]
has mixed $+$ and $-$ sign correlations equal to zero, by interchanging $X_i,X_j$. Each unmixed correlation equals $c(\theta)$ by isotropy. Therefore $\mathbb E[h_d(i,j)h_e(i,j)]=c(\theta)/2$. Summing identical and distinct index pairs proves the first two identities. Finally, conditioning on $X_i$ gives
$\mathbb E[\operatorname{sgn}(u_i)R_e(i)]=(n-1)\mathbb E[\operatorname{sgn}(d\cdot X_i)(e\cdot X_i)]$;
rotational symmetry and $\mathbb E|d\cdot X_i|=1/2$ yield the last identity.
\end{proof}

\begin{theorem}[Asymptotically sharp one-bit bounds for $D$, $A$ and normalized $B$]\label{thm:three-families}
Consider the following three root-direction families, with their stated Gram normalizations.
\begin{enumerate}
\item Type $D_n$, $n\ge4$: $\mathcal R_D=\{e_i+e_j,e_j-e_i:i<j\}$,
$M_D=(r\cdot r')/2$, and $N_n=n(n-1)(2n-1)/6$. Its optimum obeys
\begin{equation}\label{eq:D-asymptotic}
2\sqrt2 N_n-(\sqrt2-1)n(n-1)\le L_D(n)\le2\sqrt2 N_n.
\end{equation}
\item Type $A_{n-1}$, $n\ge3$: $\mathcal R_A=\{e_j-e_i:i<j\}$,
$M_A=(r\cdot r')/2$. Its optimum obeys
\begin{equation}\label{eq:A-asymptotic}
\frac{n(n^2-1)}{3\sqrt2}-\left(\frac1{\sqrt2}-\frac12\right)n(n-1)
\le L_A(n)\le\frac{n(n^2-1)}{3\sqrt2}.
\end{equation}
\item Unit-normalized type $B_n$, $n\ge2$:
$\mathcal R_B=\{e_i,(e_i+e_j)/\sqrt2,(e_j-e_i)/\sqrt2:i<j\}$,
$M_B=(r\cdot r')$, and
\[
H_B(n)=n+\sqrt2 n(n-1)+\frac{n(n-1)(2n-1)}3.
\]
Its optimum obeys
\begin{equation}\label{eq:B-asymptotic}
\sqrt2 H_B(n)-(\sqrt2-1)n^2\le L_B(n)\le\sqrt2 H_B(n).
\end{equation}
\end{enumerate}
In each family, the upper bound is asymptotically attained with a relative error of order $1/n$.
\end{theorem}
\begin{proof}
The three root zonotopes have vertex sets, respectively,
\[
\operatorname{vert}(Z_D)=\{2s:s\text{ signed permutation of }(0,\ldots,n-1)\},
\]
\[
\operatorname{vert}(Z_A)=\{s:s\text{ permutation of }(-(n-1),-(n-3),\ldots,n-1)\},
\]
\[
\operatorname{vert}(Z_B)=\{s:s\text{ signed permutation of }(1,1+\sqrt2,\ldots,1+\sqrt2(n-1))\}.
\]
These follow by summing root directions in a fundamental Weyl chamber. Their common squared vertex norms are $4N_n$, $n(n^2-1)/3$, and $H_B(n)$, respectively. Lemma~\ref{lem:universal-cs} supplies all three upper bounds.

For the $D$ construction, use $S=2R_{d_x}$, $T=2R_{d_y}$, $P=2R_{d_p}$, $Q=2R_{d_q}$ in the vertex objective. The four directional pairs have cosine-angle sum $2\sqrt2$ and signed-angle correlation sum $2$, where the $d_q,d_y$ pair is subtracted. Lemma~\ref{lem:rank-moments} and $\gamma=2$ therefore give
\[
\mathbb E[L_{D,\mathrm{witness}}]=n(n-1)
\left(\frac{2\sqrt2}{3}(n-2)+1\right)
=2\sqrt2 N_n-(\sqrt2-1)n(n-1).
\]
For $A$, take the four vectors $C_d$ in place of $2R_d$; Lemma~\ref{lem:rank-moments} yields
\[
\mathbb E[L_{A,\mathrm{witness}}]=n(n-1)
\left(\frac{\sqrt2}{6}(n-2)+\frac12\right)
=\frac{n(n^2-1)}{3\sqrt2}-\left(\frac1{\sqrt2}-\frac12\right)n(n-1).
\]
Finally, for $B$ use $B_d(i)=\operatorname{sgn}(d\cdot X_i)+\sqrt2 R_d(i)$, a signed permutation of the required $B$-vertex coordinates. The three moment identities give
\[
\mathbb E[B_d(i)B_e(i)]=n\,c(\theta)
+(n-1)\left(\sqrt2+\frac23(n-2)\right)\cos\theta.
\]
Consequently,
\[
\mathbb E[L_{B,\mathrm{witness}}]=n^2+2n(n-1)+\frac{2\sqrt2}{3}n(n-1)(n-2)
=\sqrt2 H_B(n)-(\sqrt2-1)n^2.
\]
Since every sampled quadruple comprises feasible vertices, the maximum is at least its mean. Dividing by the cubic-order upper bounds proves relative sharpness.
\end{proof}

\begin{corollary}[Universal asymptotic quantum-to-one-bit ratio]\label{cor:ratio}
For the three families of Theorem~\ref{thm:three-families}, the exact quantum maxima are
\[
Q_D(n)=n(n-1)^2,\qquad
Q_A(n)=\frac{n^2(n-1)}4,\qquad
Q_B(n)=n^3.
\]
Consequently,
\[
\lim_{n\to\infty}\frac{Q_D(n)}{L_D(n)}
=\lim_{n\to\infty}\frac{Q_A(n)}{L_A(n)}
=\lim_{n\to\infty}\frac{Q_B(n)}{L_B(n)}
=\frac{3}{2\sqrt2}.
\]
In particular, the Cauchy estimates alone prove $Q_D(n)>L_D(n)$ for $n\ge10$, $Q_A(n)>L_A(n)$ for $n\ge17$, and $Q_B(n)>L_B(n)$ for $n\ge11$. These last two dimensions are \emph{sufficient thresholds}, not claims of minimality.
\end{corollary}
\begin{proof}
The normalized-root matrices $R_F$ obey
\[
R_D^TR_D=(n-1)I_n,\quad
R_A^TR_A=\frac n2\left(I_n-\frac1n\mathbf1\mathbf1^T\right),\quad
R_B^TR_B=nI_n.
\]
Their rows are unit vectors. The exact quantum values follow from the spectral upper bound and matching root-vector strategies, as in Proposition~\ref{prop:quantum}. The ratios follow by combining the cubic-order leading terms in Theorem~\ref{thm:three-families}. The sufficient separation thresholds result from direct comparison with the Cauchy bounds.
\end{proof}

\section{Rigidity of optimal quantum correlations}\label{sec:rigidity}
The spherical rank construction optimizes the classical side asymptotically; the quantum maximizing correlation has a complementary exact rigidity property. This statement concerns correlation vectors and does not by itself assert device-level self-testing.
\begin{proposition}[Spectral sum-of-squares and correlation rigidity]\label{prop:rigidity}
In any of the three families, write $M=RR^T=\lambda P$, where $P$ is an orthogonal projector on $\mathbb R^m$ and the rows of $R$ have norm one. For any quantum correlation-vector representatives $U,V\in\mathbb R^{m\times d}$ with unit rows,
\begin{equation}\label{eq:rigidity-sos}
Q-\operatorname{tr}(U^TMV)
=\frac\lambda2\bigl(\|(I-P)U\|_F^2+
\|(I-P)V\|_F^2+\|P(U-V)\|_F^2\bigr),\quad Q=\lambda m.
\end{equation}
For the $A_{n-1}$, $D_n$ and normalized $B_n$ root families, equality implies $UU^T=VV^T=UV^T=M$. Their optimal real-vector correlation representation has minimal dimension $n-1$, $n$, and $n$, respectively.
\end{proposition}
\begin{proof}
Since $\|U\|_F^2=\|V\|_F^2=m$ and $P=P^T=P^2$, expansion of the three squares on the right of~\eqref{eq:rigidity-sos} gives $2m-2\operatorname{tr}(U^TPV)$. At equality, each square vanishes, so $U=V=RC$ for some linear map $C$ from the root-span into a real Euclidean space.
Set $G=CC^T$. Every normalized root vector $r$ must satisfy $r^TGr=1$. In type $B$, the coordinate roots give $G_{ii}=1$, and the diagonal-root pairs give $G_{ij}=0$. In type $D$, the two signs of every pair $e_i\pm e_j$ force $G_{ij}=0$ and $G_{ii}+G_{jj}=2$, hence $G=I$ for $n\ge3$. In type $A$, the equations $\frac12(e_i-e_j)^TG(e_i-e_j)=1$ require the $n$ embedded points to form a regular simplex, determining $G$ as the identity on the zero-sum hyperplane. Therefore the Gram correlation is uniquely $M$, and $\operatorname{rank}(M)$ equals the minimal real vector dimension.
\end{proof}

\paragraph{Priority boundary.}
The uniform projection law of $S^2$, the formula $\mathbb E[\operatorname{sgn}(d\cdot X)\operatorname{sgn}(e\cdot X)]=1-2\theta/\pi$, standard root zonotopes, and spectral tight-frame optimality are not new mathematical ingredients. The proposed new contribution is their \emph{particular synthesis} into explicit one-bit-assisted Bell bounds, their exact finite-$n$ mean formulas and asymptotic statements for three families. Full literature comparison (including non-indexed preprints) remains necessary \cite{fishburn1994,marton2024}.

'''
src=src[:pos]+addition+src[pos:]
src=src.replace('\\begin{thebibliography}{9}','\\begin{thebibliography}{12}')
src=src.replace('\\bibitem{marton2024}', '\\bibitem{fishburn1994} P. C. Fishburn and J. A. Reeds, ``Bell Inequalities, Grothendieck\'s Constant, and Root Two,'' \\emph{SIAM Journal on Discrete Mathematics} \\textbf{7} (1994), 48--56, DOI: \\href{https://doi.org/10.1137/S0895480191219350}{10.1137/S0895480191219350}.\n\\bibitem{marton2024}')
Path('/mnt/data/bell_advance/Root_Bell_Three_Families_V2.tex').write_text(src)
print(len(src), 'chars')
