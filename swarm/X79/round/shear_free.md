# Transverse magnetic shear cannot vanish through order four at the axis

**Proposition (written proof and exact rational-function identities, internally checked).**
Let R₀ > 0 and I(0) ≠ 0. Write B = (ψ_z, I(ψ), −ψ_R)/R in the orthonormal
cylindrical frame. At a critical point (R₀,z₀) of ψ assume ψ_zz ≠ 0.
The trace-free part of sym(DB) restricted to the plane perpendicular to B, using
its induced metric, has a nonzero Taylor coefficient of degree at most four.
For analytic data its nonzero locus is open dense in a connected neighborhood
of the magnetic axis. The proof uses only the flux representation.

**Derivation.** Set s = ψ_z/I, t = −ψ_R/I and W = (s,1,t).
Since s and −t are the z and R derivatives of the same scalar
∫₀^ψ dξ/I(ξ), one has s_R + t_z = 0. Multiplying B by R/I multiplies
its strain on the perpendicular plane by that nonzero scalar. On the
frame e_R − s e_φ, e_z − t e_φ of this plane, the metric and strain of
W have entries in the order 11,12,22

    g = (1+s², st, 1+t²),
    S = (s_R+s(1+s²)/R, (s_z+t_R+t/R)/2+s²t/R, t_z+st²/R).

For example the Rφ,φφ,φz entries of the orthonormal cylindrical strain are
−1/(2R), s/R, 0. Setting S = βg, eliminating β, and substituting t_z = −s_R
gives

    Rs_R = A,     Rt_z = −A,     R(s_z+t_R) = C,
    A = −s(1+s²)/(2+s²+t²),     C = −t[1+2s²/(2+s²+t²)].

All eliminations divide by positive quantities. Put X = R∂_R, Y = R∂_z
and h = Ys. Then [X,Y] = Y. The four derivatives of s,t are prescribed.
Applying the commutator to s and t determines Xh,Yh. On the coordinates
s,t,h, the two operators thus act as the vector fields

    𝓧 = (A,C−h,U),     𝓨 = (h,−A,V),
    U = (1+A_s)h−A_t A,
    V = A_s A+A_t(C−h)+C_s h−C_t A−A.

Their commutator on h requires Q = 𝓧V − 𝓨U − V = 0. Differentiation gives

    Q|_(s=0) = 0,
    (𝓨Q)|_(s=0) = 2h [h²t⁴+6h²t²+16h²+6ht³+28ht+9t²−2]/(t²+2)³.

The vector 𝓧 is tangent to s=0. In particular (𝓨Q)|_(s=0) is
4h³−h/2+7h²t+O(t²) and the components of 𝓧 at s=t=0 are 0,−h,h/2.
Consequently

    (𝓧𝓨Q)|_(s=t=0) = −h(4h²+1)/4.

The exact reproducer is `shear_free.py`; `shear_free.txt` contains the evaluated
identities. At the magnetic axis h = R₀ ψ_zz/I(0) ≠ 0. The last expression
cannot vanish for real data.

For the finite-order assertion suppose that the shear vanishes through
degree four. The equations for Xs, Xt and Yt then hold with errors of
order five, and Ys=h exactly. Applying [X,Y] to s,t shows Xh−U and Yh−V
are of order four. Applying the bracket to h then gives Q(s,t,h) = O(3).
Hence XYQ vanishes at the axis. The pullback of 𝓧𝓨Q agrees there with XYQ
because the first-derivative errors have order at least four. The displayed
nonzero value is the contradiction. This argument requires shear vanishing
only in a finite jet and makes no assumption of propagation from a zero
at one point.

On a round axis a generic meridional ray sees the first nonzero homogeneous
shear term at some positive order at most four. The additional hypothesis
that the shear vanishes through degree three already implies h² = 1/8
by evaluating 𝓨Q at the axis. All shear statements here concern B itself.
