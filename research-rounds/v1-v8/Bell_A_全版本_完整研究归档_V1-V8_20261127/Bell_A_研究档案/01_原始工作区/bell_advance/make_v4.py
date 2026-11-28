from pathlib import Path
from importlib.machinery import SourceFileLoader
R=Path('/mnt/data/bell_advance')
v=SourceFileLoader('dnv4',str(R/'verify_dn_v4.py')).load_module()
s=(R/'Root_Bell_Three_Families_V3.tex').read_text()
s=s.replace('Root-System Bell Inequalities beyond Finite Certificates', 'Root-System Bell Inequalities beyond Finite Certificates')
s=s.replace('Exact One-Bit Bounds, Spherical Rank Couplings and Quantum Rigidity', 'Exact One-Bit Bounds, Signed-Permutation Hypermatchings and Spherical Rank Couplings')
s=s.replace('27 November 2026 --- working manuscript, not submitted', '27 November 2026 --- version 4, research draft, not submitted')
s=s.replace('A rational lattice-defect method yields exact one-bit optima for the type-$D_n$ family in every dimension $4\\le n\\le18$, extending the previously heuristic $D_{10}$ value $805$.','A rational lattice-defect method yields exact one-bit optima for 26 type-$D_n$ dimensions: every $4\\le n\\le27$, together with $n=31$ and $n=32$. A signed-permutation hypermatching equivalence turns the search for matching finite certificates into a structured four-index assignment problem. This extends the previously heuristic $D_{10}$ value $805$.')
s=s.replace('All values are verified in integer arithmetic by \\texttt{verify\\_dn.py}', 'All values in this original table are verified in integer arithmetic by \\texttt{verify\\_dn.py}')
s=s.replace('an exhaustive priority check for the $D_4$--$D_{18}$ sequence', 'an exhaustive priority check for the enlarged finite-dimensional sequence')
s=s.replace('The integer-bound theorem, explicit strategy vectors, and $D_n$ threshold have closed human-readable proofs.', 'The integer-bound theorem, exact hypermatching reduction, explicit strategy vectors, and $D_n$ threshold have closed human-readable proofs.')

newsection=r'''
\section{A signed-permutation hypermatching equivalence}\label{sec:hypermatching}
The orbit reduction admits a further, exact combinatorial transformation, useful for constructing arithmetic witnesses rather than merely searching over signed permutations.

\begin{theorem}[Four-partite assignment reduction]\label{thm:hypermatching}
Let $w_0,\ldots,w_{n-1}$ be nonnegative real numbers and let $\Pcal(w)$ be the set of all signed permutations of $(w_0,\ldots,w_{n-1})$. Suppose a root-direction zonotope has precisely the vertices $c\Pcal(w)$, and define its Gram-type Bell matrix by $M_{ij}=r_i\cdot r_j/\gamma$ with $c,\gamma>0$. Let $\mathfrak M_n$ be the set of perfect four-partite matchings between four labelled copies of $\{0,\ldots,n-1\}$. Then
\begin{equation}\label{eq:hypermatch}
L_{1\mathrm{bit}}(M)=\frac{c^2}{2\gamma}\max_{\mathcal M\in\mathfrak M_n}\sum_{(j,k,u,v)\in\mathcal M}
\left[\max(w_j,w_k)(w_u+w_v)+\min(w_j,w_k)|w_u-w_v|\right].
\end{equation}
In particular, for the $D_n$ root family of Sec.~2, $c=2$, $\gamma=2$ and $w_j=j$, so
\begin{equation}\label{eq:hypermatchD}
L_D(n)=\max_{\mathcal M\in\mathfrak M_n}\sum_{(j,k,u,v)\in\mathcal M}
 f(j,k,u,v),\quad
f(j,k,u,v)=\max(j,k)(u+v)+\min(j,k)|u-v|.
\end{equation}
The same construction applies to the unit-normalized $B_n$ arrangement with $c=\gamma=1$ and $w_j=1+\sqrt2j$, including the factor $1/2$ in Eq.~\eqref{eq:hypermatch}.
\end{theorem}
\begin{proof}
As in Lemma~\ref{lem:four}, convex maximization and the zonotope support function yield
$2\gamma L_{1\mathrm{bit}}=\max_{P,Q,S,T\in c\Pcal(w)}[P\cdot(S+T)+Q\cdot(S-T)]$.
At any fixed coordinate the four absolute values, divided by $c$, are $w_j,w_k,w_u,w_v$. Once the signs of $S,T$ are chosen, the signs of $P,Q$ may independently maximize their two summands, giving $w_j|S+T|/c+w_k|S-T|/c$. With $|S|/c=w_u$ and $|T|/c=w_v$, the two absolute values $|S+T|/c$ and $|S-T|/c$ are $w_u+w_v$ and $|w_u-w_v|$, in one order or the other. Choosing the relative sign of $S,T$ places the larger coefficient $\max(w_j,w_k)$ against $w_u+w_v$. Hence the local maximum is the bracket in~\eqref{eq:hypermatch}, multiplied by $c^2$. The absolute ranks of each of the four full vectors form an independent permutation of $0,\ldots,n-1$; their simultaneous coordinate alignment is exactly a four-partite perfect matching. Conversely, any such matching permits the indicated signs independently at every coordinate and thus produces four feasible signed permutations. This proves equality.
\end{proof}

\begin{proposition}[Lossless near-bound edge pruning]\label{prop:edge-pruning}
For the $D_n$ family, fix positive integers $a,b$, and let
$d_j=\operatorname{dist}(bj,a\mathbb Z)^2$, $\delta=\sum_{j=0}^{n-1}d_j$, and
\[
U=\left\lfloor\frac{(2a^2+b^2)N_n-\delta}{ab}\right\rfloor.
\]
For each four-partite edge $e=(j,k,u,v)$ define its nonnegative integer excess
\begin{equation}\label{eq:edge-excess}
\varepsilon(e)=2a^2(u^2+v^2)+b^2(j^2+k^2)-2ab f(j,k,u,v)-d_j-d_k\ge0.
\end{equation}
Define the global allowance
\begin{equation}\label{eq:edge-allowance}
E_*=2[(2a^2+b^2)N_n-abU-\delta].
\end{equation}
Then $L_D(n)=U$ if and only if there is a four-partite perfect matching $\mathcal M$ with $\sum_{e\in\mathcal M}\varepsilon(e)\le E_*$. Any edge with $\varepsilon(e)>E_*$ can therefore be omitted without changing the answer to this equality test.
\end{proposition}
\begin{proof}
For a coordinate with absolute ranks $(j,k,u,v)$, choose its signs to attain $f(j,k,u,v)$ in Theorem~\ref{thm:hypermatching}. Its contribution to the sum of two squared residual norms in Eq.~\eqref{eq:energy} is then $2a^2(u^2+v^2)+b^2(j^2+k^2)-2abf$. Each of the two squares is at least the individual modular minimum $d_j$ or $d_k$, establishing $\varepsilon\ge0$. Summing the exact residual identity over a complete matching yields
\[
\sum_{e\in\mathcal M}\varepsilon(e)=
2[(2a^2+b^2)N_n-abF-\delta],
\quad F=\sum_{e\in\mathcal M}f(e).
\]
Thus $F\ge U$ if and only if the excess sum is at most $E_*$. The existing lattice-defect theorem already proves $F\le U$ for every matching, completing the equivalence. Nonnegative edge excess makes the pruning valid.
\end{proof}

The reduction is exact but does not assert a polynomial-time algorithm for four-dimensional matching; the underlying assignment problem can still be difficult. Integer-programming solvers were used only to discover matchings. For every completed dimension, the published end certificate is the signed permutation and the integer upper-bound calculation, verified without the solver. The four-partite assignment formulation is a transfer from standard combinatorial optimization, not a claim that multidimensional assignment is newly invented here.

\subsection{Nine additional exact $D_n$ dimensions}
Using the upper bound with $(a,b)=(12,17)$ and feasible signed-permutation witnesses, we obtain the following extension beyond Table~\ref{tab:bounds}.
\begin{theorem}[Additional finite exact optima]\label{thm:v4-exacts}
The values in Table~\ref{tab:v4} are exact one-bit classical optima for the standard type-$D_n$ Gram Bell family. Consequently all $4\le n\le25$ have certified exact optima, as do $n=27$ and $n=32$.
\end{theorem}
\begin{table}[h!]
\centering\small
\begin{tabular}{rrrrr}
\toprule
$n$ & $\delta_{12,17}(n)$ & $L_D(n)$ & $Q_D(n)$ & $Q_D-L_D$\\
\midrule
19 & 237 & 5964 & 6156 & 192\\
20 & 238 & 6985 & 7220 & 235\\
21 & 254 & 8116 & 8400 & 284\\
22 & 263 & 9363 & 9702 & 339\\
23 & 267 & 10732 & 11132 & 400\\
24 & 292 & 12228 & 12696 & 468\\
25 & 292 & 13857 & 14400 & 543\\
27 & 321 & 17537 & 18252 & 715\\
32 & 384 & 29459 & 30752 & 1293\\
\bottomrule
\end{tabular}
\caption{Eleven additional certified classical optima. The numerical search method is not used in the certificates.}
\label{tab:v4}
\end{table}
\begin{proof}
Apply Theorem~\ref{thm:bound} with $(a,b)=(12,17)$ to each dimension. The integer floor is the asserted $L_D(n)$. Appendix~\ref{app:v4-certs} lists a corresponding signed permutation $t$ for each dimension. Direct evaluation of Eq.~\eqref{eq:witnessscore} is equal to that upper bound in every row. The equality of two independently computable integers proves the exact claim; \texttt{verify\_dn\_v4.py} rechecks all nine examples using only the Python standard library.
\end{proof}

For instance, at $n=19$ the allowance $E_*$ from Eq.~\eqref{eq:edge-allowance} is zero; the witness saturates the coordinatewise defect exactly. At $n=20$, the allowance is $24$; the constructed matching uses precisely this excess. For $n=26$, the same rational bound gives $L_D(26)\le15625$, while the best currently verified strategy has value $15624$. Thus neither exact equality nor strict inequality at $n=26$ is claimed. Similar gaps may arise in other dimensions and are not hidden by the table.
'''
marker='\\section{Exact quantum value and transition dimension}'
assert marker in s
s=s.replace(marker,newsection+'\n'+marker)
append='''\\section{Additional exact signed-permutation witnesses}\\label{app:v4-certs}\nFor the additional dimensions in Theorem~\\ref{thm:v4-exacts}, take $s=(0,1,\\ldots,n-1)$ and the following $t$. Each vector has exactly one coordinate of each absolute value $0,\\ldots,n-1$.\n\\begin{align*}\n'''
for n,t in v.WITNESSES.items():
 vals=', '.join(str(x) for x in t)
 append+=f'{n}:&\\ ({vals}),\\\\\n'
append=append.rstrip(',\\\n') if False else append
append+='\\end{align*}\nRun \\texttt{python3 verify\\_dn\\_v4.py} for the complete integer verification.\n'
s=s.replace('\\begin{thebibliography}',append+'\n\\begin{thebibliography}')
# fix overly wide align lines by use small font
s=s.replace('\\begin{align*}\n19:', '\\begingroup\\scriptsize\n\\begin{align*}\n19:')
s=s.replace('\\end{align*}\nRun \\texttt{python3 verify\\_dn\\_v4.py}', '\\end{align*}\n\\endgroup\nRun \\texttt{python3 verify\\_dn\\_v4.py}')
(R/'Root_Bell_Three_Families_V4.tex').write_text(s)
print('wrote V4 LaTex, chars',len(s))
