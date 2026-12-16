# The two polynomial tests for statement 25

The remaining obligations in [Projection](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean)
are `QS.ClockCurve.Curve.Mixed.Jet.exclude_fast` and `exclude_linear`.
The four former admissions still have their original signatures.
Each takes its equations from `fast_eight` or `linear_eight` and applies
the corresponding exclusion. Neither the extraction nor the exclusion
assumes anything about the first amplitude.

## Input and output of the recurrence

Work in \(K[D,W,E,F,R,c]\), with \(K=\mathbb Q[g]/(p)\).
Take either complex embedding. Here \(p\) is the corresponding profile
polynomial. The six free inputs may take **arbitrary complex values**.
The source dictionary gives \(D=L, W=n I_2, F=n^4, R=X_2, c=c_{12}\),
with \(E\) the product of the phase scale with its conjugate. No
inequality, nonvanishing assumption or conjugation on the six inputs
appears in either exclusion. In particular keep c free in the fast case.

| Profile | p | \(d_0\) | \(a,b\) |
|---|---|---|---|
| fast | \(1228g^2-172g-3\) | \(12(-1/2-3g)+7\) | \(-1/2,1\) |
| linear | \(8497225g^2+14984849g+5666416\) | \(8+400/583\) | \(20/583,0\) |

In [Eight](../../lean-pressure/QS/Lib/ClockMixedJetEight.lean)
use `Eight (fast g D W E F c) R` and the corresponding `linear` input.
In the following equations brackets take the coefficient of the
series variable s. Define the four dimensionless polynomials by
\(x=j.x/(-in), P=j.P/(in), y=j.y/t, z=t j.Z/n\).
The source U,V,X of [the referee](../X242/review/direct.py) are
\(U=1/z, V=y/z, X=x\) modulo \(s^7\). The recurrence uses z through
the solve. Its initial terms are
\[
 x=1+2s,\quad P=1+Ds,\quad y=1+(2-D)s,\quad z=1+Ds.
\]
Use [Rows](../../lean-pressure/QS/Lib/ClockMixedJetRows.lean) for
the slots, flow \(-s\partial_s\), phase link, Riccati and H. Use
[Code](../../lean-pressure/QS/Lib/ClockMixedJetCode.lean) for the term lists.
Evaluate every encoded term by multiplying its signed integer by
the slots indexed by its list. In particular slot 39 is \(s z\).
The packed Q,C,M are respectively \(n^2/t^d\) times the normalized
quad, cub, mix with \(d=2,3,2\). The conversion to the referee's
Q,C,M multiplies these normalized rows by \(U^d/(3,24,12)\)
respectively. Both signs of t work. The reciprocal is just the sum
of powers zero through six of \(1-z\).

[Step](../../lean-pressure/QS/Lib/ClockMixedJetStep.lean) takes the
background through order \(m-1\). At order two set \(x_2=R\).
At orders three to six add \(-[s^m]\mathrm{ric}/(m-2)\) to \(x_m\).
After this change subtract \([s^m]\mathrm{link}\) from \(P_m\).
Re-evaluate and use the residues \(u=[s^m](U^2\mathrm{quad})\),
\(v=[s^m]\mathrm{cub}\), replacing u at three by
\([s^3]H-E\,\mathrm{next}(a,b)\).
Use [Pivot](../../lean-pressure/QS/Lib/ClockMixedJetPivot.lean)'s matrix
on \((\delta z,\delta y)\) with right side \((-u,-v)\), adding
\(m\delta z\) to \(P_m\). Its determinant outside three is
\[
 12g^3 m(m-3)\left(12g^2+(16m^2-40m+30)g+m^2-m\right).
\]
At three it is \(72g^3(7ag+a+6g^2)\).
The second step uses \(I=0\). Set \(I=[s^2]\mathrm{mix}(I=0)/48\)
on that result before step three. This works since only mix sees
I through order two, with coefficient \(-48\). Include I in **all**
subsequent evaluations, including cub at three.

From the resulting state use the following eight scalar equations.
All eight left sides vanish.
\[
 [s^3]Q,\ [s^3]M,\ [s^4]M,\ [s^4]H-E^2(g^2-ag),\quad
 [s^5]M,\ [s^5]H,\ [s^6]M,\ [s^6]H.
\]
Here \(Q=U^2\mathrm{quad}/3, M=U^2\mathrm{mix}/12\).
H is `State.H`, already multiplied by \(U^2\), using the
shape term with coefficient \(b/2\). Only the coefficients shown
are required. The Laurent coefficient at two is free.

## Polynomial matrices and specialization handoff

The reference is [one projection per profile](../X242/REVIEW.md#one-projection-per-profile),
[unified.py](../X242/review/unified.py) and [projection.py](../X242/review/projection.py).
Start by certifying the expansion of Q₃, M₃ from the recurrence.
The shifted pivot for \(R\) in Q₃ under \(E=\tau+R/2\)
and the \(Rc\) coefficient of M₃ are both nonzero constants in K.
Do the degree reduction by M₃ **before** substituting for \(R,E\).
For each other residual except Q₃ put \(d=[Rc]M_3\), divide its monomials
containing \(Rc\) by that monomial to obtain q, and replace the residual p
by \(dp-M_3 q\). Repeat on M₆,H₆. After substitution the degrees
in \((\tau,c,F)\) of M₃,M₄,H₄,M₅,H₅,M₆,H₆ are bounded by
\(2,2,2,2,2,3,3\). Multiply each of the first five in turn by
\(1,F,c,\tau\), then append the two cubics. Use the 20 monomials
through degree three, beginning with 1.

The two special D values must remain covered. With \(D_0=-12g-d_0\),
\(\alpha=(2D_0+9g+1)/(2g+1)\) is the root of A. The other value
and the characteristic-p maps are

| Profile | \(\beta\) | prime | image of g | images of \(\alpha,\beta\) |
|---|---|---:|---:|---|
| fast | \((98-70610g)/3597\) | 65519 | 30538 | 50038, 42115 |
| linear | \((668749130-2433226290g)/2188184501\) | 65449 | 28575 | 40492, 17286 |

Factor \(D-\beta\) from the \(F^3\) column in the polynomial ring
and put it on the corresponding entry of the annihilated vector.
There is no division at the point. First test the fast minor omitting
rows (20,21) with zero-based numbering. Verify the following three minors
after the column operation.

| Minor | Rows omitted | Total degree | W degree |
|---|---|---:|---:|
| f | 20,21 | 37 | 25 |
| h | 2,6 | 38 | 25 |
| k | 18,21 | 36 | 24 |

The top W coefficients all have factor
\(b_*=(D-\alpha)(D-\beta)\). Move that factor from the highest power
column of each W Sylvester matrix for \((f,h),(f,k)\) to its vector.
Again the first coordinate stays 1. Check the first determinant's degree
bound 1248 and preservation of that degree after specialization.
The second degree 1184 is only the measured modular degree.
Verify coprimality after reduction and use the degree-preserving lift
in the review. The computations must use a coefficient ring admitting
the prime maps, for example the order generated by the leading coefficient
of p times g with the required prime-to-characteristic denominators inverted.
The rational polynomials are evaluated at arbitrary complex inputs.
No inference from vanishing of individual rational components at these
inputs is valid.
