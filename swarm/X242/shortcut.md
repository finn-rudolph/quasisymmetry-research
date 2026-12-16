# A one-end test for the mixed profiles

This is a replacement for the ordinary lifts in [X152 L](../X152/mixed.md)
and [N](../X152/ordinaryfirst.md). The four consumers are in
[ClockCurveExclusionMixed](../../lean-pressure/QS/Proofs/ClockCurveExclusionMixed.lean).
Only the leading ordinary comparison and the resulting Laurent relation
are used. In particular there is no assumption of rationality of the
ordinary place, count of the poles above it, shared local sign or
unramifiedness. Neither quartic input is needed here.

## Recovering the expansion

X243’s [Branch.expand](../../lean-pressure/QS/Lib/ClockCurveBranchExpand.lean)
uses the Laurent data in FullAt to recover the expansion
without reclassifying the logarithmic pole. Put
\(f=n^2F,v=n^2V,w=\bar v,K_*=(nk)^2\). The relation
\(vw=f^2-n^4\) and the given leading terms make w regular
(FullAt.partner). Then \(2K_*=v+w+2f\) yields
\[
 K_*=gr^2 z^2+2gLr z+o(z).
\]
Choose the sign of \(t^2=g\) so that \(nk/z+tr=o(1)\). This is
possible by factoring the difference of two squares in the residue
calculation. Now \(nk/z-tr\) is a unit. Multiplying
\(nk+trz+tL\) by this unit gives
\[
 K_*/z-gr^2z-2gLr+tL(nk/z+tr)=o(1).
\]
Finally \(in k\,\mathrm{tilt}=-(w+f)\) and the leading term of f
give regularity of \(k(\mathrm{tilt}+2it)\). These are the required
Expansion entries, with the sign determined locally.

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
checked weights and all 39 slots. The common application uses
the earlier ordinary_partner lemma for the leading ordinary comparison. The new lift itself takes an
Expansion, Coeff and the displayed Laurent identity as hypotheses.

## Input dictionary for the finite check

The initial interface is [ClockMixedPoleChart](../../lean-pressure/QS/Lib/ClockMixedPoleChart.lean).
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

The Lean reduction stops before inversion of the Z series. The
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

[checkrows.py](checkrows.py) is a first test of the translation.
It uses exact polynomial arithmetic with independent coefficients
of U,V,X in orders two through six. It builds the 39 inputs as
needed by the monomials, including the repeated operators D on p
and \(D+P\) on y. The code checks the phase equation and compares
the Riccati row, the first part of the H equation before subtracting
the Laurent polynomial, and Q,C,M with Harm.evaluate. In that order
the factors from Harm.evaluate to Scaled.Check are
\(-n^2,\zeta^2,\zeta^2,\zeta^3/n,\zeta^2\), using the unmultiplied
Q,C,M from X152. For the packed inputs include the additional
3,24,12 respectively. The factors are units since \(n\ne0\)
and \(\zeta(0)=n/t\ne0\). This checks all coefficients in one
calculation before any triangular solve.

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


## A nonzero first oscillator

The following is the test in [determinants.py](determinants.py).
The pivot for E in \(Q_3\) is \(2A/3\), nonzero. After solving,
multiply each remaining row by this pivot to its degree in E.
The coefficient d of RC in \(M_3\) is a nonzero constant multiple of
that pivot. Keep \(M_3\). For any other row p write
\(p=RCq+v\), where v keeps exactly the terms not divisible by RC.
Replace p by \(dp-M_3 q\), twice for \(M_6,H_6\), once otherwise.
This preserves vanishing, and the total degrees in R,C,F become
\(2,2,2,2,2,3,3\) in the order \(M_3,M_4,H_4,M_5,H_5,M_6,H_6\).

For each of the five quadratics take the multiples by \(1,F,C,R\),
in that order. Append the two cubics. Their 22 coefficient vectors
on all monomials of degree at most three in R,C,F kill a vector
with first coordinate 1. Consequently every maximal minor vanishes.
The entries are in \(K[D,W]\). The code uses \(G=cg\), where
\(a+bg+cg^2\) is the relevant quadratic. Thus \(G^2=-ac-bG\) and
after clearing denominators in each row the entries lie in
\(\mathbb Z[G,D,W]\). The code computes determinants by
Bareiss elimination, tracking signs of row and column interchanges.
Each division is checked by multiplying by the conjugate and verifying
both remainders modulo the norm are zero. For the bivariate minors,
specialize D to all integers from zero through the sum of the maximal
D degrees in each row. This sum bounds the D degree of the determinant
by multilinearity. Recover each coefficient in W by exact interpolation
and cross-check at D equal to minus one. The pivots are only used in
the determinant calculation and give no restrictions on D,W.

The first exceptional value \(\alpha\) of D is the root of \(A=0\),
already excluded. The second value \(\beta\) is chosen to remove the
\(F^3\) column, checked directly after substitution. Use the following
values.

| case | \(\beta\) | prime | image of g |
|---|---|---|---|
| 3 | \((98-70610g)/3597\) | 65519 | 30538 |
| 1 | \((668749130-2433226290g)/2188184501\) | 65449 | 28575 |

All reductions use the homomorphism specified by this table, with
denominators prime to the indicated prime. A useful criterion is the
following. Suppose P and Q over this coefficient ring reduce to
coprime polynomials and **P keeps its degree**. Then they have no
common complex zero, for either embedding of K. Indeed, writing m,n
for the original degrees, the square Sylvester map
\((u,v)\mapsto uP+vQ\) on degrees \(<n,<m\) stays injective after
reduction. Its kernel would require the reduction of P to divide
v, forcing \(v=0\) and then \(u=0\). Thus the original determinant
is nonzero, which any common zero would contradict. This argument
does not infer characteristic zero from a unit ideal over finite fields.

### The value \(\beta\)

Specialize the rows at \(D=\beta\) before forming the matrix. The
\(F^3\) column vanishes, leaving 19 columns. Compute the two 19-row
minors omitting rows \((19,20,21)\) and \((0,1,2)\) in zero-based
numbering. The test checks W degrees 26 and 29 in characteristic
zero and after reduction, and constant gcd after reduction.

### All other values

Use 20-row minors omitting, respectively,
\((20,21),(0,1),(18,21)\). The script checks by synthetic division
that each is divisible by
\((D-\alpha)^{42}(D-\beta)\). Divide, and call the results f,h,k.
At a putative solution all three vanish. Reduction commutes with
this division because the divisor is monic in D. These quotient
polynomials have total and W degrees

| polynomial | total | W |
|---|---:|---:|
| f | 37 | 25 |
| h | 45 | 27 |
| k | 37 | 24 |

For each \(v=h,k\), consider the Sylvester determinant in W of f,v.
It vanishes at the given D. For total degrees \(t,u\) and W degrees
\(w,z\), its degree in D is at most \(tz+uw-wz\). Each determinant
product selects z coefficients of f and w of v whose W indices sum
to \(wz\), by the shifts in the Sylvester matrix.

Each of the two determinants is divisible by
\((D-\alpha)^2(D-\beta)\). Here the exact checks on the W coefficients
matter. The leading coefficients of both f and v vanish at \(\beta\),
so the highest Sylvester column vanishes there. At \(\alpha\) the
leading coefficient of f vanishes, the leading coefficient of v
has a double zero, and the next coefficient of v vanishes. In a
determinant product using the leading coefficient of f in the
highest column, the second highest column can then only contribute
another leading coefficient or the next coefficient of v. All such
products therefore vanish to order at least two.

The final test asks that the first reduced resultant attain its
bound 1449, and that the gcd of the two reduced resultants be exactly
the reduction of the displayed monic cubic. Dividing by that cubic,
the first quotient retains its degree and the two reductions are
coprime. The criterion above excludes the putative D.

The degree check is essential. The pair f,k alone gives degree 1211,
two below its bound, so it is used only as the second determinant.

