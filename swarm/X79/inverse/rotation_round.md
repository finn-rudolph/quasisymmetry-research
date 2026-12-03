# Round axis with a rotational angular Jordan source

Consider the λ=0 case with ∂φ v=α∂φ+β∂z and α≠0. Normalize α=1, the axis
radius to one, write W=d w where w has round unit Hessian, and put g=d²>0.
Let h be the normalized meridional shear Z_x at the axis. The shift in
inverse/axis.md gives β=0 at a round axis. Let j be the x² coefficient
in the shifted Z, v₀ the normalized V(0)=P'(0)/(I0 d), k the next x³
coefficient of Z and s the first derivative of the normalized sum profile.

**Low-order necessary equation.** The cubic flux coefficients solve a two-by-two
system with determinant proportional to h²+4. At fourth flux degree apply the
planar Laplacian to the twist closure: both newly free harmonic columns
disappear, as do the two columns from k and s at the round axis. The Cauchy
and strain expansion in round_low.py, output round_low.txt, gives exactly

    e² + C(1+2v₀)=0,      e=gh+2j,     C=g(h²+8)−2hj.

On this real locus C cannot be zero: then e=0 gives C=2g(h²+4)>0. Hence
the pressure slope v₀ itself is forced by (g,h,j), and if h=0 it is at most
−1/2. This concerns the entire actual profile class T on this mode stratum.

**All later degrees.** At every m≥5 the new Z coefficient and profile are
determined without any further parameter guard. In the Laplacian of closure
their columns are respectively a nonzero multiple of x^(m−5)y and
2(∂yy−∂xx+h∂xy) times −w₂^K or −2x w₂^K, K=floor((m−2)/2).
The latter has nonzero pure x^(m−4) coefficient: up to nonzero scale it is
2K−(m−2)(m−3), nonzero for m≥5. These two slots determine both additions.
The two harmonic flux data are then determined by the y-degrees zero and
one of closure. In the Re,Im basis of (x+i y)^m the determinant is a
nonzero constant times h²+4. All remaining slots are necessary obstructions.
Thus the entire branch reduces to at most five real numbers (g,h,j,k,s).
To preserve small polynomial degrees the generator retains v₀ as a sixth
variable and imposes the fourth-degree equation rather than eliminating it.
At flux degrees 4,6,7,8,9 there are respectively 1,1,2,3,4 residuals.
rotation_round.py computes their coefficients over Q or a finite field
localized only at h²+4 and verifies the fourth-degree formula.

    swarm/sw run X79 swarm/X79/inverse/round_low.py
    swarm/sw run X79 swarm/X79/inverse/rotation_round.py --n 9 --prime 40009

The alternative generator jordan.py uses a fresh rational row reduction at
each degree on a specified (ell,b,h) slice; it also handles non-round Hessians.
Its Q elimination on the slice (1,0,0) was stopped after 42 seconds and gives
no mathematical conclusion (jordan_q9.txt).
