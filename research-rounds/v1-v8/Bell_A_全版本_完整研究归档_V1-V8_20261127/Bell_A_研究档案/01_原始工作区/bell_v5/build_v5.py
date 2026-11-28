from pathlib import Path
old=Path('/mnt/data/bell_advance/Root_Bell_Three_Families_V4.tex').read_text()
ins=r'''
\section{Physical-resource consequences and finite-noise certification}\label{sec:science-v5}
The preceding exact integer certificates and rigid quantum optimizers allow a quantitative assessment of the experimental resources required to see the separation. None of the results in this section changes the communication model or asserts a device-independent security protocol.

\begin{theorem}[Exponential local Hilbert dimension at exact Tsirelson saturation]\label{thm:clifford-dim}
For the $A_{n-1}$, $D_n$, and normalized $B_n$ correlation matrices defined above, any finite-dimensional tensor-product quantum realization attaining their exact maximum quantum Bell value has local Hilbert dimension at least, respectively,
\[
2^{\lfloor(n-1)/2\rfloor},\qquad 2^{\lfloor n/2\rfloor},\qquad 2^{\lfloor n/2\rfloor}.
\]
For the $D_n$ and normalized $B_n$ families the corresponding standard Clifford constructions realize the optimal correlations in local dimension $2^{\lfloor n/2\rfloor}$. These claims concern \emph{exact saturation}; they are not lower bounds on the local dimension required for a strictly positive but suboptimal quantum-over-one-bit violation.
\end{theorem}
\begin{proof}
By Proposition~\ref{prop:rigidity}, each Bell functional has a unique maximizing quantum correlation matrix $M$ of rank $n-1$ for $A$, and rank $n$ for $D$ and $B$. A uniquely exposed point of a convex set is extreme. Tsirelson's lower bound for extreme bipartite quantum correlation matrices, equivalently its formulation via Clifford-algebra factorizations \cite{prakash2017}, gives local complex Hilbert dimension at least $2^{\lfloor\operatorname{rank}(M)/2\rfloor}$. The usual Clifford generators with a maximally entangled state achieve the Gram correlation, giving equality for the stated $D$ and $B$ families. We apply the existing general theorem; the new consequence is the dimension-resource interpretation for this particular Bell construction.
\end{proof}

\begin{proposition}[Exact isotropic-visibility bounds for type $D$]\label{prop:visibility-v5}
Suppose the root-direction quantum correlators are all attenuated by one common visibility $\eta$, so that the Bell score is $\eta Q_D(n)$. Writing $\eta_n^*=L_D(n)/Q_D(n)$ and $\eta_\infty=2\sqrt2/3$, the following non-asymptotic bounds hold for every $n\ge4$:
\begin{equation}\label{eq:visibility-envelope}
\boxed{\eta_\infty+\frac{1-\eta_\infty}{n-1}\le\eta_n^*\le\eta_\infty+\frac{\eta_\infty}{2(n-1)}.}
\end{equation}
At common visibility $\eta=24/25=96\%$, the least integer $n\ge4$ for which the specified root-direction quantum strategy strictly exceeds all one-bit classical models is $n=29$. The statement is restricted to the standard $D_n$ Gram family and this isotropic attenuation model.
\end{proposition}
\begin{proof}
Divide the two sides of Eq.~\eqref{eq:D-asymptotic} by $Q_D=n(n-1)^2$ and rearrange to obtain \eqref{eq:visibility-envelope}. For the finite crossover, the integer witnesses prove $25L_D(n)\ge24Q_D(n)$ for all $4\le n\le27$. In the two open dimensions use the rigorous intervals: $L_D(28)\ge19598$ and $L_D(29)\le21816$. The exact integer inequalities are
\[
25(19598)-24(20412)=62>0,\qquad 25(21816)-24(22736)=-264<0.
\]
Thus the first violation occurs at $n=29$ even without determining either classical value exactly. All finite comparisons are independently checked in \texttt{verify\_science\_v5.py}. For example Eq.~\eqref{eq:visibility-envelope} gives $\eta_n^*<0.95$ for every $n\ge67$; this is a sufficient dimension guarantee, not the exact first dimension at $95\%$ visibility.
\end{proof}

\begin{theorem}[Quantitative rigidity of near-optimal type-$D$ correlators]\label{thm:robust-D}
Let $n\ge4$, $m=n(n-1)$ and $\lambda=n-1$. Let $R\in\mathbb R^{m\times n}$ have the normalized type-$D$ root vectors as rows, $M=RR^T=\lambda P$ for an orthogonal projector $P$. Let $U,V\in\mathbb R^{m\times d}$ be any unit-row Tsirelson vector representatives of a quantum correlation matrix $C=UV^T$. Put
\[
\varepsilon=\lambda m-\operatorname{tr}(U^TMV)\ge0,\qquad r=\sqrt{2\varepsilon/\lambda}.
\]
Then the Frobenius distance to the unique optimal correlation satisfies
\begin{equation}\label{eq:robust-D}
\boxed{\|C-M\|_F\le(2\lambda+\sqrt\lambda+2\sqrt m)r+(\lambda+\sqrt\lambda+1)r^2.}
\end{equation}
Thus a sufficiently small Bell-score deficit forces the full bipartite correlation matrix to be close to the ideal Gram correlation, with an explicit dimension-dependent constant. This does not by itself provide robust device-level self-testing or a noise-stable Clifford dimension lower bound.
\end{theorem}
\begin{proof}
By Eq.~\eqref{eq:rigidity-sos}, the three Frobenius norms $\|(I-P)U\|_F$, $\|(I-P)V\|_F$, and $\|P(U-V)\|_F$ are each at most $r$. Write $E=(I-P)U$, $F=(I-P)V$, $PU=RA$, and $PV=RB$. Since $R^TR=\lambda I$, we have $\|A-B\|_F\le r/\sqrt\lambda$, and $\|RA\|_F,\|RB\|_F\le\sqrt m$.

Let $H=AA^T-I_n$. Every normalized type-$D$ root direction $x_{ij}^{\pm}=(e_i\pm e_j)/\sqrt2$ satisfies
\[
\sum_{i<j,\pm}\bigl((x_{ij}^{\pm})^THx_{ij}^{\pm}\bigr)^2
=\frac12\sum_{i<j}(H_{ii}+H_{jj})^2+2\sum_{i<j}H_{ij}^2
\ge\|H\|_F^2\quad(n\ge4).
\]
On the other hand, since the rows of $U$ have norm one, the diagonal deviations $\operatorname{diag}(RAA^TR^T-M)$ have Euclidean norm at most $2\|E\|_F+\|E\|_F^2\le2r+r^2$. Thus $\|AA^T-I\|_F\le2r+r^2$ and $\|A\|_{\mathrm{op}}\le1+r$. It follows that
\[
\|AB^T-I\|_F\le(2r+r^2)+(1+r)r/\sqrt\lambda.
\]
Finally expand
$UV^T-M=R(AB^T-I)R^T+RA F^T+E(RB)^T+EF^T$,
use $\|R\|_{\mathrm{op}}^2=\lambda$, and bound the three remaining terms by $2\sqrt m\,r+r^2$. This is precisely \eqref{eq:robust-D}.
\end{proof}

\begin{proposition}[A finite-shot certification bound]\label{prop:shot-v5}
For the $D_n$ Gram matrix let $S_n=\sum_{r,r'}|M_{rr'}|$. Then
\[
\boxed{S_n=n(n-1)(2n-3).}
\]
Choose each measurement-settings pair independently with probability $p_{rr'}=|M_{rr'}|/S_n$ over nonzero coefficients, and record the binary product $ab\in\{\pm1\}$. Then the importance-weighted single-trial estimator $X=S_n\operatorname{sgn}(M_{rr'})ab$ is unbiased for the Bell score and obeys $|X|=S_n$. If the alternative has expected score $\beta>L_n$, the midpoint test between the null upper bound $L_n$ and alternative $\beta$ has both one-sided error probabilities at most $\delta/2$ after
\[
\boxed{K\ge\frac{8S_n^2}{(\beta-L_n)^2}\log\frac2\delta}
\]
independent trials. This is a conservative \emph{sufficient} sample size under the stated iid model, not a minimax lower bound or an estimate of experimental feasibility.
\end{proposition}
\begin{proof}
Among the $m=n(n-1)$ root rows, $m$ diagonal entries have magnitude one, pairs on the same support but opposite root type are orthogonal, and each row has $4(n-2)$ other root rows whose overlap gives an entry of magnitude $1/2$. Hence $S_n=m+\frac12(4m(n-2))=m(2n-3)$. With independent settings sampled from $p_{rr'}$, the expectation of $X$ is $\sum M_{rr'}\langle a_rb_{r'}\rangle$. Hoeffding's bounded-variable inequality at half the separation $\beta-L_n$ gives probability at most $\exp[-K(\beta-L_n)^2/(8S_n^2)]$ for either adverse tail. Applying the displayed sufficient condition completes the proof.
\end{proof}

\paragraph{Practical audit at $96\%$ visibility.}
At $n=29$ we have $Q=22736$, $L\le21816$, $m=812$, $S=44660$, and the guaranteed expected gap is at least $0.96Q-21816=10.56$. The preceding iid Hoeffding formula at $\delta=0.05$ returns $K\ge527{,}829{,}978$ trials, rounding upward. At perfect visibility $n=10$ the exact gap is $Q-L=5$, with 90 settings per party and a similarly conservative sufficient budget of about 2.76 million independent settings trials. These bounds are not optimized concentration bounds, and they ignore losses, measurement-setting switching costs, loopholes, and hardware-specific noise. The combination of high visibility, many settings and exponential exact-saturation local dimension illustrates why the present mathematical results do not, by themselves, constitute a new near-term Bell experiment. Smaller-setting quantum-over-one-bit constructions have already been studied \cite{sidajaya2024}.

'''
old=old.replace('\\section{Connection to the exceptional $E_7$ bound}',ins+'\\section{Connection to the exceptional $E_7$ bound}')
old=old.replace('\\begin{thebibliography}{12}', '\\begin{thebibliography}{16}\n\\bibitem{prakash2017} A. Prakash and A. Varvitsiotis, ``Correlation matrices, Clifford algebras, and completely positive semidefinite rank,'' arXiv:1702.06305 (2017).\n\\bibitem{sidajaya2024} P. Sidajaya and V. Scarani, ``Beating one bit of communication with quantum correlations in smaller dimensions,'' \\emph{Physical Review A} \\textbf{109}, 062408 (2024), DOI: 10.1103/PhysRevA.109.062408.')
old=old.replace('--- version 4, research draft, not submitted','--- version 5, research draft, not submitted')
old=old.replace('The finite certificates are reproducible in integer arithmetic; the new infinite-family theorems have self-contained analytic proofs.', 'A further resource audit derives an exact-saturation Clifford dimension requirement, an explicit robust correlation inequality, a 96-percent visibility crossover, and finite-shot concentration bounds. The finite certificates are reproducible in integer arithmetic; the new infinite-family theorems have self-contained analytic proofs.')
out=Path('/mnt/data/bell_v5/Root_Bell_Three_Families_V5.tex')
out.write_text(old)
print('created',out,len(old),'chars')
