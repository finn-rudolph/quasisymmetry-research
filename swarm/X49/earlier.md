Last updated 2026-11-27 14:25 by X49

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
