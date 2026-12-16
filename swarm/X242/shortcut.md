# A one-end test for the mixed profiles

This is a replacement for the ordinary lifts in [X152 L](../X152/mixed.md)
and [N](../X152/ordinaryfirst.md). The four consumers are in
[ClockCurveExclusionMixed](../../lean-pressure/QS/Proofs/ClockCurveExclusionMixed.lean).
Only the leading ordinary comparison and the resulting Laurent relation
are used. In particular there is no assumption of rationality of the
ordinary place, count of the poles above it, shared local sign or
unramifiedness. Neither quartic input is needed here.

## The lift in Lean

Fix one logarithmic end. Use \(q=1/z\), with \(Dq=-in q\) and
\(\operatorname{ord}(q)=e=-\operatorname{ord}(k)>0\).
The four regular inputs are \(x,P,Y/k,Z=z/k\). There is no need to identify
the completed field with a particular power series field. To lift the
four expansions one integral order, keep the full polynomial in q as
background. If the least order of a remainder is \(se\) with \(m<s<m+1\),
the variation at that order is linear, all products with a positive
power of q vanish there, and the background part of each identity has
zero variation there. The latter follows since every polynomial in q
has order a multiple of e unless zero. This argument also applies if
the ordinary pole and the logarithmic pole have different ramification.
The resulting equations are X211's fractional rows. Their determinant is
\[
12g^2+(16s^2-40s+30)g+s^2-s .
\]
Neither profile quadratic has a common root with it for any rational s
(see Mixed.Root.det_ne). Hence all four variations vanish. At the next
integer order subtract the residue coefficient. Iterating gives the
jets through any prescribed order. See the ClockMixedPole modules Gap,
Variation, Rows, Root, Lift and LiftEnd. No infinite limiting operation
is needed.

Mixed.Root.test uses the same three reduced rows as X211, with the
checked weights and all 39 slots. The common applications additionally
use the earlier named ordinary and end classification results, whether
or not those proofs have been filled in. The new lift itself takes an
Expansion, Coeff and the displayed Laurent identity as hypotheses.

## Input dictionary for the finite check

The exact interface is [ClockMixedPoleChart](../../lean-pressure/QS/Lib/ClockMixedPoleChart.lean).
Use \(g=t^2\), \(r\) and \(L\) as in Lean, and denote X152's
series variable by \(s=-q/r\). All of \(n,r,t\) are nonzero.
Modulo \(s^7\), define units U,V and the tilt X by
\[
 k=tU/(ns),\qquad Y=gV/(ns),\qquad x=-inX .
\]
Equivalently \(U=-n/(rt Z),\ V=(Y/k)U/t\).
The phase row yields \(P=in(1-sU'/U)\) and \(p=P+x\).
The initial pairs in JetData.Test therefore give
\(U=1-Ls+\cdots,\ V=1+(2-2L)s+\cdots,\ X=1+2s+\cdots\).
Euler differentiation preserves the modulus. For any row of weight d
one can equivalently test the coefficients after multiplying the raw
row by \(s^d\), since \(sk=tU/n\) is a unit.

[coefficients.py](coefficients.py) decodes the Lean rows and compares
them term for term with X152's reduced Q,C,M times 3,24,12. It uses
[logharm.py](../X152/logharm.py) with the fast specialization of
\(C=c_{12}\) disabled. Discard its auxiliary Z equation throughout.
The script variable D means L, W means \(nI_2\), I means \(nI_4\),
F means \(n^4\), E means \(r\bar r\), R means \(X_2\) and J means i.
From the profile and correction equations set
\[
 \Delta=-1/2-3g,\qquad D_0=2+4\Delta-d_0,\qquad
 p'=-[6(2g-1)(g+1)L+(45g+9)D_0+106g^2-34g+4-36(g+1)W]/18 .
\]
Use \(b_{02}=(D_0-p')/2,\ b_{20}=b_{02}-\Delta\),
\(c_{30}=C+(58g^2+8g+1)/6\), \(b_{11}=c_{21}=0\).
The chart data are

| case | quadratic | \(d_0\) | \(a,b\) of H |
|---|---|---|---|
| 3 fast | \(1228g^2-172g-3\) | \(12\Delta+7\) | \(-1/2,1\) |
| 1 linear | \(8497225g^2+14984849g+5666416\) | \(8+400/583\) | \(20/583,0\) |

Set \(A=2g((2g+1)L-2D_0-9g-1)\) and
\(B=-g((2g-1)D_0+6g^2-4g)/2\). These are real by Valid.
For modes \(m=1,2,3\) the growing cosine terms multiplied by \(ns^m\)
are \(iA,iB,2igB/3\), respectively. The returning terms are the
conjugates of these constants times \(E^ms^{2m}\). Sines have multipliers
\(-i,+i\) on the two components. This explains both signs directly
without taking square roots of an amplitude. The separate \((3,1)\)
oscillator is unrestricted. It does not enter the three reduced inputs.


All of this through the division by \(Z\) can be kept polynomial. The
new Lean [Scaled.Check](../../lean-pressure/QS/Lib/ClockMixedPoleOrder.lean)
is in the s coordinate, with the last input now \(\zeta=-rZ=n/(tU)\),
so \(1/k=s\zeta\). The other three inputs in Lean are still x, P and
\(y=Y/k=tV/U\). Transform.check proves this reduction. In particular
the no-longer-used slots are checked on the actual packed rows in
ClockMixedPoleClean. The certificate writer can work directly with
x,P,y,\(\zeta\) or make the further change to U,V,X above. For that
change, inversion of a series through degree six needs only the
nonzero constant coefficient, since a geometric sum of length seven
inverts \(1+O(s)\) modulo \(s^7\). No analytic inverse is used.

Writing \(P_*=p/(in)=1-sU'/U-X\), the Riccati constraint reads
\[
 sX'-X^2+1+2sV/U^2-Fs^4/(g^2 U^4)=0.
\]
Let
\[
 T=g^2 V^2-agU^2-\tfrac b2(gU^2(1-X^2)+Fs^4/(gU^2))-Fs^2 P_*^2.
\]
The H constraint says that \(T_3=E T_1,\ T_4=E^2 T_0,\ T_5=T_6=0\).
Indeed the normalized relation is multiplied by \(1/\zeta^2\) and its
right side is Scaled.H, with unrestricted middle coefficient.

The order-two Riccati equation is automatic, leaving R free. Solve Q,C
at two for \(U_2,V_2\). At three solve Riccati, C, H for \(X_3,U_3,V_3\).
For orders four through six solve Riccati, Q, C for \(X_i,U_i,V_i\).
The solves in Harm.step are sequential substitutions, with every pivot
checked invertible in \(K=\mathbb Q[g]\) modulo the indicated quadratic.
Both roots are covered because each discriminant is nonsquare. Solve
M at two for I in the same way. The eight remaining rows in D,W,E,F,R,C
are \(Q_3,M_3,M_4,T_4-E^2T_0,M_5,T_5,M_6,T_6\), where subscripts
denote coefficient orders. The code names the last three H equations
H4,H5,H6. No positivity or extra real inequalities are required.

## A zero first oscillator

Set \(A=0\), solve for D, then solve \(Q_3\) for R and \(M_3\) for F,
with the same constant pivot checks. The six remaining rows have
degree at most two in E. Their coefficient matrix kills
\((1,E,E^2)^\mathsf{t}\), so all twenty maximal minors vanish.
Multiply each by all powers of C keeping degree below eleven, then
split coefficients in \(1,g\), including the multiples by g. This yields
pairs of rows over \(\mathbb Z[W]\) after denominator clearing.
The common vector \((1,C,\ldots,C^{10},g,gC,\ldots,gC^{10})\)
has first entry one. Therefore the determinants of any two selections of
22 rows both vanish at W. [matfast.py](../X152/matfast.py) selects the
rows using two fixed seeds and interpolates each determinant exactly
at one more than the sum of the row-degree bounds. The choice of rows
does not require any genericity hypothesis. For each profile the two
determinants have degrees 74 and 126 with constant gcd.

