# Eliminating the terminal order in the vacuum tower

This is a statement about smooth **formal near-axis coefficients**, with no
finite Fourier restriction on the reconstructed terminal coefficient. It is
not a convergence theorem and does not make B_N quasisymmetric.

## Lemma

Let N>=2. Set I=beta=p'=0, G=G0>0, B0=1, and suppose lower coefficients
x_0,...,x_(N-1), B_1,...,B_(N-1), iota satisfy all lower equations
E1 through order N-2, E2/E3/E4 through order N-1, in P2's notation.
Suppose the axis tangent t=x_0,phi is nonzero and the first-order transverse
map x_1=A(phi)(cos(theta),sin(theta)) is nonsingular. The latter follows
from E1_0=0 and E4_1=G0. All coefficient functions are smooth and periodic
in phi, with their stated homogeneous-polynomial theta dependence.

Then a smooth periodic x_N and a generally phi-dependent B_N completing
E1 through N-1 and E2/E3/E4 through N exist if and only if

    C_N = E2_N|_(x_N=0) - (1/N) d_theta E1_(N-1)|_(x_N=0) = 0.

Thus quasisymmetry through order N-1 has a necessary and sufficient terminal
completion test without the still-free functions x_N,B_N. This test is weaker
than requiring B_N itself to be QS; no finite-Fourier equivalence to the
original P2 implementation is asserted.

## Proof

Write L1,L2 for E1_(N-1),E2_N evaluated with x_N=0. Terms involving x_N in
these equations are respectively N t.x_N and t.x_N,theta; x_0 has no theta
dependence. (In E2, Dx_N multiplies x_0,theta=0.) Consequently E1 uniquely
fixes the tangential projection t.x_N=-L1/N, and E2 then reduces exactly
to L2-(1/N)d_theta L1=0. This proves necessity and solves both equations
when C_N=0. The tangential part is a homogeneous polynomial of degree N in
the transverse variables, with smooth periodic coefficients.

It remains to solve E4_N for the normal part h of x_N. Fix phi and use
Cartesian transverse variables v=(r cos(theta),r sin(theta)); the first-order
normal displacement is A v. Since the axis speed and det(A) are nonzero,
the terms linear in a degree-N normal displacement H(v) in the coordinate
Jacobian are a nonzero smooth scalar multiple of

    div_v(A^{-1} H).

All other terms are known homogeneous polynomials of degree N-1 in v.
This divergence map is onto: for any such polynomial f,
H=A v f/(N+1) satisfies div(A^{-1}H)=f, by Euler's identity
v.grad(f)=(N-1)f. Choose f to cancel the known E4_N residual, including
the already chosen tangential part. This constructs smooth periodic H;
A can be regarded directly as a map from R^2 to the normal plane, so no
choice of a possibly nonperiodic normal frame is required.

Finally B_N enters E3_N with the nonzero coefficient 2G0^2, since
(B^{-2})_N=-2B_N plus known terms. It does not enter any retained E1/E2/E4
equation (I=beta=0, and E4_N uses (B^{-2})_(N-1)). E3_N therefore uniquely
defines B_N. This B_N has the correct theta degree and parity, but need
not be independent of phi. All lower equations are unchanged. QED.

## Numerical use

`TerminalTower` in `vacuum_tower.py` imposes the lower equations and C_N,
with x_N=B_N=0 placeholders. Its residual norm is **not** the original P2
norm. The exact terminal reconstruction must be checked separately, and
Fourier truncation still affects the lower coefficients. It tests QS only
through order N-1. A small terminal residual is not an all-orders field.

## Explicit compatibility expression

Define D_a=x_(a,phi)+sum_(2j<=a) iota_(2j) x_(a-2j,theta), including the
rotating-frame connection in the phi derivative. Directly expanding the
two equations gives the exact lower-order formula

    N C_N = sum_(a+b=N; a,b>=1)
              [a D_a . x_(b,theta) - b D_(a,theta) . x_b].

This is also the coefficient of r^(N-1) in
partial_r(Dx.x_theta)-partial_theta(Dx.x_r). The mixed coordinate derivatives
cancel, leaving a compatibility condition on x_1,...,x_(N-1) and their first
phi derivatives. For the third-order test (N=4), the pairs are (1,3),(2,2),
(3,1); for the fourth-order test (N=5), they are (1,4),(2,3),(3,2),(4,1).
At N=5 only iota0 and iota2 enter. This identifies the exact terminal
conditions, but does **not** eliminate x_2,x_3,x_4 to express the remaining
fourth-order obstructions solely in terms of the axis functions. In particular,
it is not a factorisation or sign theorem for the three extra conditions in
the mission's functional count.
