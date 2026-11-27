Last updated 2026-11-27 09:22 by X48

# The integral graph and its first-order lift at the g-edge

Let (p=65521), let (O) be the completed valuation ring at a place above (p), and let (k) be its residue field. Write (g) for the nonzero parameter (g_0) in the maximal ideal and assume (h,sin O^	imes). In the bounded-low stratum from X45, work in X45's two-link coordinates over (O). The system (S) is the 28 stage-9 rows, the next four rows (F_i(b)+VB_i-UJ_i/30), the fifth row (H(b)+VB_5-UJ_5/30-eta T/30), and (gT-UP_5). The row numbering below starts at zero and uses the ordering of the prior-art `i105_first_order.py` export. All 34 polynomials are (p)-integral. X45's stage transfer and divided minor give a point of (S) in (O) from a nominal stage-11 witness under these hypotheses. The identities here are exact for this rational row model. For its comparison with the native stages see X45's review, verdicts 1, 2 and 4.

## The graph (F)

Put (A=mathbb Z_{(p)}[h^{pm1},s^{pm1},e_{3,1},e_{5,1},e_{6,4}]), using the three jet names for the chart coordinates. Over this ring the system
[
 S_0=0,quad e_{3,3}=0,quad e_{4,4}=h^3s,quad
 kappa_6=W_2=U=0
]
is exactly an affine graph (F). Its coordinates are given in `i105_exact.txt`; for instance (e_{3,0}=-h^3/3), (e_{3,2}=-h^2s), (e_{4,0}=-h^5-h^3), (e_{4,1}=-h^4s), (e_{5,0}=(h^7+h^5)/5). The three graph coordinates are held fixed throughout the deformation. The recording script applies 26 substitutions (x=-b/a) in the current equations (a x+b=0) with (a) a (p)-unit times a monomial in (h,s). It reconstructs the graph by reversing those substitutions and checks all 34 rows and the cuts by coefficient comparison. In particular (U=V=T=P_5=0) on (F). The unit-pivot implications and the substitution check give both ideal inclusions for the displayed graph presentation.

The earlier coordinates ((e_{8,3},e_{6,4},e_{7,0})) yield a chart wherever ((2h+s)(3h^4+9h^2+4)) is a unit. This follows from the coefficients of (e_{3,1}) in (e_{7,0}) and of (e_{5,1}) in (e_{8,3}) on the graph. The chart over (A) needs neither of those coordinate pivots.

## The first-order identity

Let (J) denote the 34 by 26 Jacobian of (S_0) with respect to the coordinates complementary to the chosen free coordinates, evaluated on (F). Let (b=-S_1(F)). Apply the 23 unit normal eliminations in `i105_exact.txt` to ((J,b)): divide each pivot row by its pivot and clear the pivot column from the active rows. Call the resulting matrix and right-hand side (J',b'). The active normal columns are ((e_{3,2},e_{3,3},e_{4,4})). Form the matrix (M) of these three columns in rows 8, 24 and 27 of (J'), and put (Delta=det M). Explicitly let (n_j) for each of those columns be the determinant of (M) with its (j)th column replaced by the three corresponding entries of (b'). Back-substitute the unit pivot rows in reverse order, using
[
  n_j=Delta b'_i-sum_{k	ext{ already solved}} J'_{ik}n_k
]
for pivot ((i,j)). Extend (n) by zero in the three free coordinates. This specifies the full vector (y_1=n/Delta) on the named open, using three-column determinants and Laurent polynomial operations.

The exact check in `i105_exact.py` verifies (Jn=Delta b) coefficientwise in all 34 original rows, with (n,Delta) lying in (A). Also (arDelta
e0) as a polynomial. Thus this is an exact first-order identity, including (p)-integrality at every point with (arDelta
e0). The 23 pivots and the three rows giving (Delta) exhibit rank 26 there. The three tangent columns omitted in (J) are linear combinations of its columns after restriction to (F), by differentiating (S_0(F)=0). This justifies using the rank of (J) for the rank-drop question. The 26 pivot equations and the graph identity also show that (F_{mathbb Q}) is a component of (V(S_0)_{mathbb Q}), and that the residue-zero system is smooth along this graph on the same open.

## The obstruction and the mixed-characteristic argument

Evaluate (S) on (g=Delta t) and (x=F+t n), with (h,s) and the chart coordinates held fixed. Write (q) for the coefficient of (t^2). Use the 23 normal row operations to obtain (q'), and let (m_j) be the Cramer numerator for (M^{-1}q'_I), (I=(8,24,27)). For each nonpivot row (i) set
[
 N_i=Delta q'_i-sum_{jin(e_{3,2},e_{3,3},e_{4,4})} J'_{ij}m_j .
]
On (Delta
e0) the compatibility vector of order two is (N/Delta^3). This formula uses the polynomial (S), the graph and the exact first-order vector only. In residue characteristic (p), its zero scheme on the open is given by the (ar N_i). The signs use subtraction of the pivot correction; the second-order change of the unknowns itself has the opposite sign.

Suppose an integral point of (S) has residue on (F) where (arDelta
e0) and some (ar N_i
e0). Fix its own five chart coordinates in (O). The 26 pivot rows have an invertible normal Jacobian, so they give a unique formal solution (x(g)) over (O[[g]]) with constant term (F). Its series converges at the given (ginmathfrak m), and the actual point agrees with its evaluation by Hensel uniqueness. The exact graph and first-order identities annihilate the coefficients of orders zero and one of every equation on this formal solution. In row (i) the remaining equation has value (g^2) times a unit, by (ar N_i
e0). This contradicts (g
e0). The argument works with ramification and does not require a lower bound on (v(g)/v(p)). The graph and first-order identities supply (T2f) of M85's Proposition F for this local order-two slice.

The result here is an exact implication for the stated rational row model, prior to referee review. It excludes each residue on the displayed graph open without a whole-plane residue-cover assumption. Applying it to all bounded lows uses the X45 residue CLAIMs and the coverage of the locus (arkappa_6=ar W_2=0) by (F).

## Rank divisor and the adapted parameter

The selected minor is a Laurent unit times (A_1 A_2 R), where
[
 A_1=17h^3s+24h^2s^2+5hs+3s^2-3h e_{3,1},qquad
 A_2=32h^4-16h^2-3 .
]
The 25-term (R) is printed over (mathbb Q) in `i105_den.txt). Each numerator (n_j) contains the factors (A_1,A_2), with exact Laurent quotients. Cancel the two factors and the Laurent unit from ((n,Delta)), giving ((n^*,R)). In particular (Jn^*+R S_1(F)=0) globally over (A). The two extraneous factors of the selected minor present no denominator in this exact vector.

Modulo 65521, the 120 nonzero maximal minors of the three-column matrix left by the 23 unit steps have gcd (ar R) after stripping powers of (h,s). After division by their gcd their common zero set on (hs
e0,ar R
e0) is empty, by the residue unit in `i105_rankextra.txt`. This identifies the rank-drop set of (J) on (F) as (ar R=0), conditional on the one-prime unit. It leaves a genuine divisor, even though the coordinate pivots of the selected minor cancel from the first-order direction. Also (W_3=[x^3]W) on the graph vanishes identically over (mathbb Q), by direct formation of the Cartesian field through level 6, including independence of the omitted (e_{6,2}) direction. Thus the graph has (W) vanishing to order at least four, and (W_3) itself gives no cut inside (F).

On the rank divisor, one can retain (g) as a normal variable and instead use a normal jet coordinate for the local parameter. Let (C=[Jmid S_1(F)]). At a residue of (F), suppose (C) has rank 26 and the vector ((n^*,R)) has a unit component at some column (j). The complementary 26 columns of (C) are independent. Indeed ((n^*,R)) spans the one-dimensional kernel there and its component (j) is nonzero. In the slice with the same five chart coordinates as the actual point, let (	au) be the displacement of column (j) from its value on (F) divided by that component of ((n^*,R)) at those chart coordinates. The 26 pivot rows solve for all other normal coordinates in (O[[	au]]). The graph and the exact tangent vector give the constant and first-order coefficients. Write (q^*) for ([t^2] S(g=tR,x=F+t n^*)). If (ar q^*
otinoperatorname{im}ar C), one of the formal residual equations is (	au^2) times a unit. The same Hensel argument then forces (	au=0), which gives (g=0). This gives a criterion for closure on the rank divisor using the same exact first-order identity. Where (ar R
e0), it gives the order-two criterion on the full rank open immediately, including the two vanishing factors of the selected minor.
