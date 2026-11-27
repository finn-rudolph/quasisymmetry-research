Last updated 2026-11-27 14:41 by X49

# Continuation: earlier poles at the (h,s) corner

Fix p=65521 and a valuation above p, with h,s nonzero of positive
valuation and g1 a unit. The exact raw exporter and the accepted
closures are specified in theorem.md and REVIEW.md. The continuation
does not require any additional hypotheses on the valuations of h and s.

## Guarded high projection

Let P_L be the necessary system obtained by eliminating raw variables
of levels at least L, leaving the three parameters and the lower raw
variables. The exact script partial49.py uses affine pivots whose
coefficients are nonzero scalar monomials in h,s,g1. In each
substitution the other equations are multiplied by the corresponding
power of the pivot before substituting its numerator, then any pure
parameter factors are removed. The only discarded level-8 variable is
k8v1, from the accepted free direction (2h+s,s,0). All coefficients
tested are integral at p. Consequently every raw zero over the torus
gives a zero of P_L regardless of the eliminated coordinates' valuations.

For P_7 and P_6 the original s=0 graph in the *lower* variables survives
the monomial divisions. Substitute s=0, k3v0=−g1/12−h³/3, all other
lower normals zero and k4v0 through k_(L−1)v0 free. Every projected
row is identically zero over Q.

P_7 has guarded residue ideal the linear sheet in the lower variables
and the inverse equation for g1. Its normal Jacobian includes s,
k3v0+g1/12, and the lower coordinates other than k4v0,k5v0,k6v0.
Eleven unit pivots leave s and k4v4, and their two-column minor ideal,
with g1 inverted, is a unit at p. Comparing two zeros at the actual
horizontal coordinates yields an invertible normal divided difference,
so the actual zero coincides with the s=0 graph. Thus no zero has
levels 3–6 integral, even with level-7 and level-8 poles. CLAIM,
based on the exact graph and modular rank.

## P_6 and the z=0 sheet

The h=s=0 face of P_6 has two parts, using z(z−1/8)=0 from the level-3
row. On z=0 it is the lower linear sheet, with g1,k4v0,k5v0 free.
The Jacobian in the nine lower normal columns, excluding s, has full
rank on that sheet. Including s leaves a finite rank-drop locus.

There is a uniform next step on the full z=0 sheet. Let N denote the
nine normal coordinates measured from the exact s=0 graph at actual
h and actual g1, k4v0, k5v0. By divided differences, the unit
nine-column minor forces N∈s O. Indeed the graph and actual point
differ in s and N only, and their row difference is J N + s b with
a selected square block of J invertible over O. This makes U=N/s
integral, even when h has smaller valuation than s. Substitute N=sU
and divide every projected row by s using the exact graph identity.
At h=s=0 the new face is finite. Its exact lexicographic basis over
Q has a shape parametrization over
483840 g1^10 −1291200 g1^8 +14531616 g1^6 +15554503 g1^4
+9477620 g1^2 −10130432. The projection polynomial is squarefree
modulo p. The lex graph has p-integral coefficients after leading
constants are divided out. It parametrizes exact zeros of the new
face by substitution. Modulo p the face itself has length 10, hence
contains precisely the reductions of this graph.

At all three residue factors (degrees 1,1,8), the normalized equations
have Jacobian rank 14 in all variables, including both h and s.
A root in the residue field of the valuation ring lifts to the
completion by the simple-root criterion, and the shape coordinates
lift with it to an exact zero at h=s=0. Subtraction of the two roots
and the unit 14-minor give h=s=0 at any actual zero. This closes the
entire z=0 part of P_6 when levels 3–5 are integral, with no assumption
on levels 6–8. CLAIM, exact algebra and modular rank. The z=1/8
alternative is separate.

## P_6 and the z=1/8 face

The z=1/8 guarded face is finite of length 30 both over Q and over
F_p, with a squarefree g1 projection modulo p. In the finite algebra
the Jacobian has rank 13 of 14 and has no tangent with dh≠0.
The modular quadratic coefficient along the s tangent also vanishes
in the cokernel after the affine corrections. These measurements
locate the obstruction to the simple Jacobian comparison.

For a check of the exact h=0 boundary, the level-3 row solves
s=(2z−16z²)/g1. With z near 1/8 and s≠0 all affine pivots in
z8elim49.py are legal: their factors belong to g1, z, 8z−1, 24z−1,
32z−1 and g1²+4z(8z−1)². Removing their powers reduces the generic
h=0 problem to three rows in g1,z,k3v0,k4v1. This calculation is
about the generic boundary, where 8z−1 is inverted. It does not show
that a graph lifts every one of the 30 centres. Modular DRL leaves a
positive-dimensional boundary in these coordinates. The exact formal
graph or a higher-order obstruction on these finite centres remains open.

## A first pole only in k4v0 through level 5

Assume all raw coordinates through level 5 other than k4v0 are
integral, including the three level-3 coordinates and w. The level-3
row forces z=0 or 1/8 in the residue. Raw row 2 forces s*k4v0 integral.
At z=1/8 the coefficient of k4v0 in raw row 8 is a unit, and all its
other terms are integral. Hence an actual pole has residue z=0.
The level-3 identity at z=0 gives z∈(h,s)O.

Let t0=1/k4v0. It is nonzero and small, and t0 divides s. The two
exact charts used in k4pole49.py are
```
A: h=t0*eta, s=t0*U, z=t0*Z, k4v0=1/t0
B: t0=h*tau, s=h*tau*U, z=h*Z, k4v0=1/(h*tau).
```
Chart A has integral eta when v(h)≥v(t0). Chart B has small tau
when v(h)<v(t0). The other displayed variables are all integral.
Polynomials are obtained from P_6 by exact substitutions and
multiplication or division by nonzero powers of the chart boundaries.

In both charts the first face forces the seven normals
(U,Z,k3v1,k4v1,k4v2,k4v4,k3v0+g1/12) to vanish at the centre.
The Jacobian in those columns has unit pivots even with all three
level-5 normals free. Compare with the first candidate graph given
by the seven normals zero at their exact s=0 values (k3v0 shifted
by h³/3), keeping the free variables actual. The residual belongs to
(t0) in chart A and (h) in chart B. This follows from the exact
polynomial divisions checked by the script. The divided difference
matrix bounds the seven differences by the corresponding principal
ideal. Divide these differences and all equations by the stated
factor to obtain the second face.

In chart A the new face has one free level-5 normal k5v1. The only
nonzero proposed normal at that face is the divided k4v2, equal to
5*g1*k5v1/24. Nine vertical pivots are units uniformly along it.
Compare with that candidate at the actual horizontal coordinates.
Its exact row residual is divisible by t0, so division by t0 is
legal once again. At the resulting face, all ten normals vanish and
their Jacobian is full rank. Setting every normal to zero is the
exact strict s=0 graph, with h,t0,g1,k5v0 as inherited horizontal
coordinates (h=t0*eta). Comparison forces U=0, hence s=0.

In chart B the second face leaves k5v1,k5v2 free, with eight unit
vertical pivots. The exact placeholder with the other eight normal
coordinates zero has residual divisible by tau. After dividing those
normal differences and equations by tau, the face is the graph of
k4v2=5*g1*k5v1/24 with k5v1 free, and nine vertical pivots are units
uniformly on it. Here the exact placeholder residual is divisible
by h*tau. Dividing the nine differences and equations by h*tau gives
a linear face with ten zero normals and full normal Jacobian. The
exact strict s=0 graph sets every normal to zero. Comparison again
forces U=0 and hence s=0.

The repeated comparison is valid even when both h and tau are small
with arbitrary relative sizes. If R is an integral chart row vector
and R(y)=0 at an actual zero, while R(y0) is divisible by d at a
candidate y0 agreeing in the residue, a unit square minor gives
y−y0∈d O in the varied columns. The horizontal coordinates are fixed
in each comparison. This proves the single-pole exclusion on both
charts with no restriction on pole order, and arbitrary levels 6–8.
It extends the previously accepted C2, which used one maximal pole
chart. The new exact identities and modular calculations are CLAIM
pending review.

## Earlier poles that survive the tests

The following are necessary residue tests. A non-unit here gives
no lift or counterexample by the valuative criterion 029cccaf.

- **Simultaneous level-4 poles.** With level 3 and w integral, raw
  rows 2 and 9 give integral U=s(k4v0−k4v1) and V=h*k4v1. The
  coefficient minor is 64. Substitute these exact solutions into
  P_5 by the common denominator hs. An affine pivot solves
  D=hs*g1*k4v2 with a p-integral numerator in the remaining integral
  coordinates, and its support lies in (h,s) exactly. Thus
  v(k4v2)≥−max(v(h),v(s)). The unit-amplitude D chart is empty, while
  each of the U- and V-unit tests has dimension four. These tests
  allow simultaneous k4v0 and k4v1 poles and leave their mild walls.
- **Raw level-4 and level-5 first poles.** Use P_5 and P_6 respectively.
  Homogenize the four coordinates of the first unbounded level with
  equal weights. Choose a pole of maximal order as pivot, set the
  corresponding normalized coordinate to 1, and take the common
  normal fan in the positive valuations of (h,s,t), where t is the
  inverse pivot. The lower raw coordinates are all integral and the
  higher levels have already been eliminated. All 35 candidate cones
  at the k4v4 pivot and all 21 at the k5v4 pivot are empty. Thus a
  first pole at level 4 or 5 cannot have the companion v4 among its
  greatest pole orders. The three other pivots at each level retain
  positive-dimensional initial schemes even after eliminating the
  next and all later levels. At level 4 their dimensions are 6 (8
  cones per chart) and 7 (27 per chart), and at level 5 they are
  6 (6 per chart) and 7 (15 per chart).
- **Level-3 pole k3v0 with bounded x,z,w.** The level-3 equation bounds
  r=h*k3v0. Set t0=1/k3v0. In the chart v(s)<v(t0), use t0=s*T and
  h=s*T*r. The projected P_4 initial system is a unit. When
  v(t0)≤v(s), the chart h=t0*r, s=t0*S forces r=S=0 at the residue
  but leaves positive-dimensional centres. Tighter tests use the
  rerun X47 hscorner, hszfan and hsover fans. With h,s in m and
  x,z,w integral, the residue of z is c=0 or 1/8. For v(h)>v(s),
  the strict X47 bound b/h integral with b=sg1+16z²−2z gives k3v0
  integral from the raw row 0. For v(h)≤v(s), a pole in k3v0 would
  force v(z−c)<v(h), since the h*k3v0 term has smaller valuation
  than h or s. The rerun fans leave one two-dimensional normal cone,
  entirely over c=1/8, v(h)=v(s), and
  v(h)/2 < v(Z) < v(h), where Z=z−1/8. On this cone 3s/h reduces to 1.
  Set S=3s/h−1. The first strict fan leaves one open cone with
  v(h)=v(Z)+v(S), v(Z)>v(S), and leading equation 48ZS+25hg1=0.
  In the second strict fan put h=ZS(B−48/25)/g1, with B small.
  Two occupied cones with B nonzero remain (dimension 5), and one
  with B=0 (dimension 4). The bounded-core k3v0 pole is therefore
  still open there.
- **Mixed core poles.** If only z is unbounded among x,z,w, all 37
  three-weight initial systems are units. Those with a direct unit
  monomial need no solver. The other units also pass the msolve
  controls. For x alone 54 of 97 cones are empty, and for w alone
  14 of 31. For all simultaneous poles, use the (5,1,4)-weighted
  projective charts, choosing the coordinate of greatest normalized
  pole order and allowing ties. The normalized coordinates are
  integral after adjoining a root of the pole coordinate. With
  h,s,t small the common fan has 77 cones in each chart. Empty cone
  counts are 10 for x, 60 for z, and 5 for w. The other 156 initial
  systems have positive dimension. Exact cancellation of leading
  row pairs uniformly on each of z's 17 occupied cones excludes
  one additional cone and leaves the other 16 positive-dimensional.
  The fan uses X47's exact rational cone clipping with certified
  area and minimum checks. The surviving ideals are generator-level
  necessary systems. All exclusions are CLAIM pending review.

The P_6 z=1/8 finite case also resists a direct h=0 graph proof.
After the eight affine substitutions described above, all three
reduced exact h=0 equations vanish when specialized at the 30
algebraic centres. Their 3 by 3 determinant in (g1,k3v0,k4v1) vanishes
modulo the whole degree-30 residue polynomial. Thus the first
elimination alone gives no unit-graph certificate on this branch.
