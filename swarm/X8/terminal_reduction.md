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
completion test without the still-free functions x_N,B_N. This statement alone
does not require B_N to be QS. Under the additional nonzero-curvature hypothesis
below, even an arbitrarily prescribed B_N can be completed. No finite-Fourier
equivalence to the original P2 implementation is asserted.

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

## Strengthening when the axis curvature never vanishes

Under the preceding hypotheses, suppose also that the axis curvature is
nonzero everywhere. Then B_N may be prescribed arbitrarily as a smooth
periodic homogeneous coefficient, in particular with constant QS Fourier
coefficients. The same C_N=0 is necessary and sufficient for completion.

Proof: put q=t.x_N=-L1/N, and w=t_phi-(t_phi.t)t/|t|^2. The hypothesis says
w never vanishes. The x_N-dependent part of E3_N is

    2 t.x_(N,phi) + iota0 t.x_(N,theta)
      = 2 q_phi + iota0 q_theta - 2 t_phi.x_N.

Here physical derivatives include the rotating-frame connection. Once B_N
is prescribed, this equation algebraically fixes the projection of the normal
x_N onto w. After imposing it and q, the remaining displacement is b H(v),
where b=(t cross w)/|t cross w| is a smooth periodic unit binormal and H is
a degree-N homogeneous polynomial in v. It changes neither E1, E2 nor E3.
Its E4 contribution, up to the same nonzero scalar as before, is

    c.grad_v H,    c=A^{-1}b != 0.

This map onto degree-(N-1) polynomials has a smooth periodic right inverse:
use eta=(c.v)/|c|^2 and zeta=(Jc).v, where J is the fixed quarter-turn in the
v plane. Then c.grad eta=1 and c.grad zeta=0; integrate each monomial of the
known polynomial forcing with respect to eta. The resulting H is homogeneous
of degree N and its coefficients depend smoothly and periodically on phi.
Thus E4 can be satisfied after E3, with one kernel coefficient (zeta^N)
left over. Necessity of C_N is unchanged. QED.

This strengthening supplies a smooth completion into the original QS P_N
equations at regular nonzero-curvature axes, including our numerical basin.
It supplies neither a finite-nf lift nor an extra higher-order compatibility
condition C_(N+1), and it does not assert analytic convergence.

If the lower data and prescribed B_N have stellarator symmetry, the terminal
completion can also be chosen with that symmetry. The remaining terminal
equations are affine linear in x_N and equivariant under the symmetry
involution. Average any completion with its transformed completion. This
preserves all terminal equations and leaves the lower data unchanged.

For QS first-order B1(theta) not identically zero, nonvanishing curvature
already follows from the lower equations. E1_0 gives t.x1=0, hence E3_1
reduces to t_phi.x1=G0^2 B1(theta). If w vanished at any phi, the left side
would vanish there for every theta, contradicting the nonzero, phi-independent
B1. This corollary applies to the non-isodynamic controls used here.

## Numerical use

`TerminalTower` in `vacuum_tower.py` imposes the lower equations and C_N,
with x_N=B_N=0 placeholders. Its residual norm is **not** the original P2
norm. The exact terminal reconstruction must be checked separately, and
Fourier truncation still affects the lower coefficients. It tests QS only
through order N-1. A small terminal residual is not an all-orders field.

There is nevertheless a direct residual inequality. For the same lower data
and **any** terminal x_N,B_N, in the unit-L2 norm used by `VacuumTower`,

    ||R_terminal|| <= sqrt(2) ||R_full P_N||.

The retained lower rows are a subset of the full rows. The sole replacement
is C_N=E2_N-(1/N)d_theta E1_(N-1), independent of x_N. Each theta harmonic
has |m|<=N, so the map (E2,E1)->E2-(im/N)E1 has operator norm at most sqrt(2).
Orthogonality of the harmonics proves the inequality, including the other
retained rows. This holds off the constraint set as well. It is not equality
of minima; a numerical positive local minimum remains only numerical and local.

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

## The four real fourth-order terminal conditions

An explicit coefficient form is useful without performing the still-open
axis-only elimination. Write

    x_a(theta,phi) = sum_m X_(a,m)(phi) exp(i m theta),
    D_(a,m) = (partial_phi + e_z cross) X_(a,m)
              + i m [iota0 X_(a,m) + iota2 X_(a-2,m)],

where X_(a,m)=0 unless |m|<=a and m has parity a, and absent negative radial
indices are zero. The cross-product term applies in P2's rotating frame;
it is absent in a fixed Cartesian frame. Dot products below are complex
bilinear, not Hermitian, and X_(a,-m)=conjugate(X_(a,m)). Substitution into
the proved expression gives

    N (C_N)_ell = i sum_(a+b=N; m+n=ell)
                         (a n-b m) D_(a,m).X_(b,n).

Thus C5=0 consists exactly of the two complex equations below and their
conjugates (four real functions). Here D_am and X_bn abbreviate those indices:

    (5/i) (C5)_1 =
       -4 D_1,1.X_4,0 + 6 D_1,-1.X_4,2
       +12 D_2,-2.X_3,3 + 2 D_2,0.X_3,1 - 8 D_2,2.X_3,-1
       +8 D_3,-1.X_2,2 - 2 D_3,1.X_2,0 -12 D_3,3.X_2,-2
       +4 D_4,0.X_1,1 - 6 D_4,2.X_1,-1,

    (5/i) (C5)_3 =
       -2 D_1,1.X_4,2 + 8 D_1,-1.X_4,4
       +6 D_2,0.X_3,3 - 4 D_2,2.X_3,1
       +4 D_3,1.X_2,2 - 6 D_3,3.X_2,0
       +2 D_4,2.X_1,1 - 8 D_4,4.X_1,-1.

Proof: for each radial pair (1,4),(2,3),(3,2),(4,1), enumerate m+n=1 or3
and insert its integer coefficient a*n-b*m. The displayed lists exhaust the
allowed modes. The +/-5 terms vanish since a*n-b*m=0 at the highest modes.
Negative modes are conjugates because C5 is real. QED. Solving the lower
algebraic and differential conditions and eliminating their remaining
functions could introduce identities among these four coefficients; no
independence or sign assertion is included in this coefficient formula.
