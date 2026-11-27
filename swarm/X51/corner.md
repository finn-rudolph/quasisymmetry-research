Last updated 2026-11-27 15:28 by X51

# D2. The bounded h,g corner

Assume \(s\) is a unit, \(h,g\in\mathfrak m\), and levels 3–5 are integral in X45's section. Write \(\ell=4ds-3a\). The stage-5 residue equation gives
\[
\bar s\,\bar\kappa_6=-60\bar d(8\bar d-1),\qquad
\kappa_6=-120(3a-c+(h-s)(2d+h^2)).
\]

## A quotient that includes the extra h=0 direction

Use the exact polynomial columns \(k_0',k_1,q\) of X45. Here \(q_{7,5}=s\), the other two columns have zero \(e_{7,5}\) entry, and the eleven short columns omit \(e_{7,5}\). Decompose the high jet uniquely as \(b+w k_1+t_7 k_0'+\eta q\), with \(\eta=e_{7,5}/s\). The entries of \(b\) are indexed by the remaining eleven short columns. Write \(V=30gt_7+\kappa_6w\), \(U=gw\), \(Q_h=h\eta\). The original high entries can have poles.

In the 28 stage-9 rows the coefficients of \(V,U\) are \(E,D\) of X45, by the exact identities \(Ak_0'=30gE\), \(Ak_1=\kappa_6E+gD\). In \(F_1,F_2,F_3\) their coefficients are \(B_i,-J_i/30\), using \(P_3=gX\) from stage 5. The extra direction \(q\) carries only through \(Q_h\) in all these 31 equations. For stage 9 this follows from \(Aq|_{h=0}=0\) over Q for every \(g\). For the three functionals the stronger identity
\[
 (dF_i\cdot q)|_{h=0}=0 \quad (i=1,2,3)
\]
likewise holds for all \(g\). `c1_matrix.py` reconstructs \(q\) by the compensating rows of X45 and checks the vanishings over Q, so the column for \(Q_h\) is obtained by exact division by \(h\). This places the 31 equations in an integral affine matrix on the 14 unknowns \((b,V,U,Q_h)\), without any assumption on relative orders or on \(\kappa_6\) being a unit. \(F_4\) and the fifth row are available for a further test at rank drop.

## Rank and exclusions at 65521

Twelve unit pivots over the residue ring with \(s\) inverted leave the two columns recorded in `c1_rank_exact.txt`. The exact mod-65521 basis of their 2-minors together with the original level-5 and level-6 low equations is \((d,c,sI-1)\) after unit elimination of the other low variables involved. Thus wherever \((\bar d,\bar c)\ne(0,0)\) some 14-minor is a unit. Solving those rows over the valuation ring bounds the fourteen quotient coordinates, which can then be reduced. This argument also applies when \(\min(v(h),v(g),v(\kappa_6))\) is attained in several ways. At \(d=c=0\), the stage-5 row and \(s\) unit imply \(a=0\), hence \(\ell=0\).

The residue tests use selected necessary equations, with \(s\) inverted and unit monomial pivots only. All nontrivial bases come from exact linear algebra in msolve. Evidence is CLAIM at 65521, with a separate Singular engine on the \(s=7,d=1/24,\ell=0\) slice. No reliance on the unfinished all-residue solve or on \(c4630cbc\) is needed for these exclusions.

| Residue stratum | Status at 65521 |
|---|---|
| \(d=1/8,1/24,1/32\), for each value with \(\ell\) a unit or with \(\ell=0\) | Full rank and a residue unit in all six cases. The tests keep \(Q_h\) even in the cases where later rows could force it small. |
| \(d=0,\ \ell\ne0\) | Full rank since \(c=3a\) on the level-5 residue. The residue system is a unit. |
| \(\ell=0,\ d\ne0\), including \(d\) outside the four exceptional scalar values | Full rank and an exact residue unit, including the intersections above. |
| \(d=c=a=\ell=0\) | The divided 31-row matrix has rank 13 on its low residue. A unit reduction in the integral part of this chart leaves the zero ideal in the remaining coordinates. The approach therefore needs one more normalization or later rows. |

At the last locus there are 13 unit pivots even before imposing the remaining low residue equations. They allow an integral affine solve in the one remaining high amplitude. The residue row lifted from that column may have several comparable small factors. The next chart should keep \(F_4\) and the fifth row, with the full \(q\)-slope in \(F_4\) as an integral product when justified by a minor. At \(h=0\) that slope is \(7680s\ell-1440sg+O(g^2)\) near \(g=0\), so cancellation between \(\ell\) and \(g\) is possible. The other new scale in the fifth row is \(hT\), with \(g(hT)=hUP_5\). A rank-drop exclusion requires a test of those relative scales and the first nonzero residual slope of the remaining column. The experiment with \(d=c=a=0\) assumes the extra amplitude integral when reading its residue. The nonunit measures this necessary system at the residue. This is an hours-scale local chart derivation and slice test before a symbolic \(s\)-solve. C2a needs separate charts for simultaneous failures of the \(h\)-pivots at levels 4 and 5.

The unrestricted experimental residue run failed with SIGSEGV after 94.9 s and 1.80 GB (`c1_residue.txt`), so that run is unfinished. Its decision was unnecessary for the C1 case split.
