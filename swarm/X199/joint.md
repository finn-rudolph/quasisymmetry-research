# Simultaneous pole after Proposition G's forced norm

An alternative to the linearized eigenvector test. Use G=H−k²/4 and
the endpoint data (5) of X153 G. Consider a pole of X over generic k.
The bounded-component case follows using H2 by ParticularAlgMatching
and its imports. Here p is unbounded, with X/p small, T/p ≈ −j and
β/p ≈ j(2+θ k²/(4G)). Use j²=−1, θ=−1,0,1. All valuation estimates
below use |·| multiplicatively, with |k|=1 and |X|>1.

Divide (2) by pX. This forces I²=H and b11=0 by reality. Then
G β = A X² + C T + F(k) with A=(d−3) k⁴/(4n), C=H−3G−dk².
Thus (d−3) k² X²/p ≈ j n (θ+1−4d). This excludes d=3 and gives
|X|² ≤ |p|. Set t=X²/p.

Work modulo relative error bounded by |X/p|, strictly finer than |t|.
Write r=p Dp+T DT and J=p DT−T Dp=Gβ. At weight m, retain A* if
|a−p^m A*| ≤ |X| |p|^(m−1). These approximations multiply, add and
subtract. For the row 24C the terms needed after grouping are

    −192 p T r +144 T Dr −48 r DT −48 G D²T −24 D²J
    +k² (48 p² T +48 Dp T +12 p DT −6 D²T).

All remaining terms have bound |p|² |X|. Check this on the actual
row via ParticularAlgDecompose, assigning weights 2,1 to p,X and
adding 2 per derivative. Both components have weight two. The
grouped G and J have weights zero and two respectively.

The leading entries at this precision can be computed without
differentiating a residue or comparing nonintegral orders. Differentiate
the exact expressions for r and J first, using
D log k = p−X, DX=X²+W = O(p). With Y=k² the entries for T, r,
J, Dp, DT, Dr, DJ, D²T, D²J are respectively

    −j, R=−Y/4, L=A t−j C,
    Z=(R+j L)/G, P=−j Z, S=R (2+Z),
    B=4A t−2j (3/4−d)Y + C P,
    U=(−j S−R P+B+L Z)/G,
    N=(16+4Z)A t + (3/4−d)Y(−j(4+2Z)+4P) + C U.

Insert into the grouped row, multiply by G², and use G=H−Y/4.
The quadratic in t obtained this way has coefficients

    c0 = −6d j Y³(2d−1)(4d−1)
    c1 = −3 Y²(d−3)(32H²−32HdY−8HY+12d²Y²+Y²)/(2n)
    c2 = 3 j Y⁴(d−3)²(−8H+2dY+Y)/(4n²).

It is zero modulo |X/p|. Substitute the residue t₀=j n (θ+1−4d)
divided by (d−3)Y. This gives an exact identity over generic k.
Dividing by Y, its constant term forces θ+1=4d, hence t₀=0 and
c0=0. Then |t|<1, while c1 is nonzero by H≠0, so c1 t dominates
at the finer precision, a contradiction.

Lean tracking. Proved through Joint.Contact.contradiction. In
ParticularAlgQuadratic and ParticularAlgDominant we use z=A t,
so the middle and last coefficients above are divided by A and A².
The source's three slopes e=θ/4 are relaxed to just e+1/4≠3.
For independent X and p there is no need to compare the X⁶ part
of the Q₃ residual. Take a valuation over generic k where |p|=|X|³,
by keeping p/X³ a unit. See ParticularAlgFiber. Once X153 G's
bounded-free-X argument has given I²=H, b11=0 and d=0,1/4,1/2,
equation (2) at this valuation gives the signed contact with
e=d−1/4. A conic sign exists since (T/p)² has residue −1.

What remains in this argument is signed_endpoint in
ParticularAlgRadial. It must still supply the forced norm, and
for p unbounded the smallness of X/p, the conic sign and the leading
rotation, as stated there. In the bounded p case the separate
finite_endpoint asks for the H2 value and its constant polar
coordinate on the corresponding boundary branch.
