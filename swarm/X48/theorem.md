Last updated 2026-11-27 09:46 by X48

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

## The full residue system for the single (e_{5,1}) pole

Take the unit-(hskappa_6) EC9 chart of X45, with its five bounded core coordinates and (z=e_{5,1}) the only low pole. The Laurent low graph for the thirteen remaining low coordinates has no (z)-dependence. The remaining triangular row gives
[
 -768 h^2s^2 g z=N.
]
Put (Z=operatorname{res}(gz)). Thus (Z=operatorname{res}(N)/(-768ar h^2ar s^2)) even when it is zero.

The augmented high matrix (M), with the (z)-independent (14	imes 14) unit minor (M_I) from X45, gives
[
 (b,V,U)=B_0+zB_1,qquad
 B_j=-M_I^{-1}(f_j)_I,qquad f=f_0+z f_1 .
]
All coefficients are integral before multiplication by (z). Differentiating the 14 pivot equations in (g) gives the first-order coefficient
[
 B_{1,1}=-(M_I)_0^{-1}ig((f_1)_{I,1}+(M_I)_1 B_{1,0}ig).
]
Here all expansions include the (g)-dependence of the bounded triangular low graph. The coefficient of (U) in (B_{1,0}) is (-kappa_6/30). In particular (U/z) is a unit. Dividing the fifth row by (z) shows (T/z) integral, so (Pi=P_5/g=(T/z)/(U/z)) is integral. This uses the equation (gT=UP_5).

For each complementary stage-9 row and (F_1,ldots,F_4) after the high substitution, write the equation as (c_0(g)+z c_1(g)=0). The computation `i104_sigma.py` verifies over (mathbb Q) on the full Laurent EC9 low chart that (c_1(0)=u P_5(0)), with zero (u) except in row ((9,041)) and (F_4). In particular the (F_3) slope vanishes over (mathbb Q) already. The equality follows by exact polynomial division and comparison after clearing Laurent powers of (h,s), with only (p)-unit denominators. Thus (c_1-uP_5) is divisible by (g) over (O), regardless of the relative valuations of (g) and (p). Let (c'_1=[g^1]c_1) and (P'_{5,0}=[g^1]P_5) on that low chart. The precise residue equations are
[
 overline{c_0(0)}
 + Zleft(overline{c'_1-uP'_{5,0}}+ar u,arPiight)=0 .
]
For the fifth row let (H_{1,0}) be the (g^0) coefficient of its slope in (z) after setting (T=0) and solving the 14 pivots, and put (eta=2240cdot3600hs). Reduction of the fifth row divided by (z) gives
[
 overline{H_{1,0}}+rac{areta,arkappa_6}{900}arPi=0 .
]
This is an additional necessary equation fixing (arPi), and is used in our version of (Sigma).

**Zero-amplitude lemma.** If (Z=0), every complementary stage-9 row and each of the first four functionals has residue (c_0(0)=0). Together with the 14 pivot rows this is a residue point of X45's WALLPK system at (e_{5,1}=0), (g=0), (P_5=0) with (hskappa_6
e0). Indeed (c_0(0)) uses the same unit pivots and means the value at (z=0). The identity for the coefficient of (z) ensures no polar residue term survives. The WALLPK unit at 65521 (1adf35ab, CLAIM) therefore excludes this class, including every pole with (-v(g)<v(z)<0).

**Nonzero amplitude.** Use the same residue equations, the triangular amplitude (Z), the (P_5=0) equation, the residue EC9 equations and the guard (hskappa_6 Z
e0). The fourth and fifth equations allow elimination of (arPi) by the unit (aretaarkappa_6). The coefficient of the linear (e_{3,1}) term in (P_5) is a Laurent unit times (kappa_6). Thus it can be eliminated whenever (hskappa_6
e0). In the resulting coordinates the four corrected stage-10 equations are independent of (e_{4,2}); all four surviving EC9 equations are too. These give a subsystem in ((h,s,e_{3,2},e_{3,3},e_{4,4})). Their vanishing is necessary even if the high graph is only defined in the valued field before taking residues. The stronger system with just (hskappa_6) inverted is also a valid test for exclusion.

## Coverage of the residue graph and the two vertical graphs

In residue characteristic 65521 every point with (arkappa_6=ar W_2=0) belongs to the (U=0) or (P_5=0) branch since (gT=UP_5). Write (d=e_{3,3}).
With (d
e0) inverted, the reduced modular bases of both branches contain
[
  h^2+4d^2-2d+7/16,qquad (d-1/8)(d-3/8)^2 .
]
These force (4h^2+1=0). The two bases have 20 and 6 rows, respectively, and are non-units. This disproves coverage by (F) alone on the whole (hs)-torus at 65521. With (d=0), the test inverting (e_{4,4}-h^3s) in the (U)-branch is a unit. In the (P_5)-branch this difference already vanishes after the monomial pivots. After imposing (d=e_{4,4}-h^3s=0), each of the remaining targets (U,V,T,P_5) vanishes by the same substitutions. Thus (F) covers exactly the (d=0) part, and covers the entire stratum off (4h^2+1=0). Evidence and inputs are in `i105_cover_bases.txt`, `i105_cover_d_exact.txt`, `i105_cover_ur_run.txt` and `i105_cover_cuts.txt`.

At either root of (4h^2+1) modulo 65521, the (d=1/8) and (d=3/8) extra pieces with (s
e0) are each of dimension four (three jet coordinates and (s)). The (U=0) and (P_5=0) branch tests coincide there as sets. On the (d=1/8) (U)-branch the two nonzero small Singular bases reduce to (e_{4,4}=hs/2+1/16) and the inverse equation, and inverting (P_5) gives a unit at both roots. The (d=3/8) (U)-branch forces (P_5=0) by the unit substitutions alone. The (P_5)-branch forces (U=0) on all four vertical pieces by unit substitution. These are modular exact computations, CLAIMs at the lift prime. See `i105_cover_vertical.txt` and `i105_vertical_overlap.txt`.

Each of the two (P_5)-branch graphs lifts exactly over
[
  mathbb Z_{(p)}[H,1/s]/(4H^2+1)
]
at (g=0), (h=H), (d=1/8) or (3/8). The Laurent unit eliminations in `i105_vertical_exact.py` act on (S_0) with those cuts and (kappa_6=W_2=P_5=0). The pivots are powers of (s) times algebraic constants whose norms are (p)-units. The graph coordinates in the two cases are respectively ((e_{8,4},e_{8,3},e_{6,4})) and ((e_{5,3},e_{8,3},e_{6,4})). Substitution verifies every row exactly, including (U=V=T=P_5=0). On the first graph take (h) as one of the 27 normal coordinates. At every point where the matrix of these columns of (J) augmented by (S_1) has rank 28 modulo (p), this graph is excluded by Hensel at order one. In fact one lifts (H) by the corresponding simple root, holds (s) and the three graph coordinates fixed, solves the 27 normal coordinates, and some remaining equation has an exact zero constant and a unit first coefficient. On the (d=3/8) graph, the measured absolute rank is 26 with augmented rank 27. The exact graph lift alone does not supply a unit normal pivot for (h) there. That is a separate relative thick-boundary calculation.

Both maximal-minor tests for the (d=1/8) vertical graph are units at 65521. The computation uses 23 Laurent-unit steps followed by all 252 nonzero (5	imes5) minors in the remaining 11 rows, and inverts (s). Singular independently confirms the units after fixing (s=7) at both values of (H). With the exact lifted graph this excludes the whole (d=1/8) vertical piece at the lift prime, with CLAIM grade. The (d=3/8) graph and the thin singular part (K_0) of (F) still need their adapted higher-order tests.

For I104, the eight reduced EC9 and corrected functional rows give ([1]) on all (hskappa_6
e0) at 65521. The exact msolve run uses jet weights 2 and guard weights 4, omitting the amplitude guard to give a stronger system. The hash, result and timing (15.5 s, 0.57 GB) are in `i104_f1234_plane_run.txt`. Singular gives the same unit on the line ((3+5t,7+11t)). On the same line the EC9 positive control has 710 distinct closed-field points counted with degree; all parametrized orbits satisfy the input, and the first corrected functional (F_1) already excludes every orbit. This gives a separate check using the finite EC9 algebra. See `i104_f1234_line_singular.txt` and `i104_line_quotient.txt`. I104 is excluded at the lift prime with CLAIM grade, using the WALLPK CLAIM for zero amplitude and the new residue unit for nonzero amplitude.
