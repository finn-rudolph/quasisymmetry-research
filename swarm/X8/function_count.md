# Vacuum function count: the third-order balance needs correction

This is a formal equation/unknown count under regular first-order geometry,
not a proof that the equations are independent on every solution stratum.
It cannot exclude exceptional axes or imply a nonzero minimum by itself.

Write H_n for homogeneous polynomials of degree n in the two transverse
coordinates, restricted to the unit circle; dim H_n=n+1. The exact expression
for C_N in terminal_reduction.md has no theta harmonic N: for a+b=N the
coefficient at exp(iN theta) in
a D_a.x_b,theta-b D_a,theta.x_b is proportional to a(ib)-b(ia)=0.
The negative highest harmonic vanishes similarly. Hence C_N belongs to
H_(N-2), with N-1 scalar functions of phi, rather than N+1.

At physical radial order n (tower index N=n+1), x_n supplies 3(n+1)
functions. The equations containing its new geometry are:

| Equation | Scalar functions |
|---|---:|
| E1_(n-1), tangential component | n+1 |
| E3_n, field strength | n+1 |
| E4_n, coordinate Jacobian | n |
| C_(n+1), terminal compatibility | n |

The first three blocks leave one function: E1 fixes the tangent, E3 fixes
the curvature-normal component, and E4 is a surjective transverse divergence
map on the remaining n+1 polynomial coefficients, of rank n. To see the
last claim, use transverse coordinates in which the first-order curvature
projection is proportional to u (B1 is nonzero): after fixing the normal
component, the free binormal displacement is a homogeneous polynomial
H_n(u,v); its contribution to E4 is a nonzero multiple of partial_v H_n,
which maps H_n onto H_(n-1), with kernel spanned by u^n. This assumes
nonzero curvature and a nonsingular section, as in the control.

The n compatibility functions then give a **nominal excess of n-1 functions**
at order n. The axis starts with two shape functions (three components minus
constant-speed parametrization). Thus the cumulative count is:

| Physical QS order | New excess functions | Remaining axis-function balance |
|---|---:|---:|
| 1 | 0 | 2 |
| 2 | 1 | 1 |
| 3 | 2 | -1 |
| 4 | 3 | -4 |

The vacuum profile coefficients (including iota2), B_n coefficients, and
integration constants are numbers, not arbitrary functions of phi; they do
not change this function count. In particular, C4 has a theta-constant
component as well as its cos(2theta),sin(2theta) components. The new transform
iota2 is one constant, not a free function that could remove one whole
phi-dependent condition.

Therefore the statement in M10 Section5 / the X8 brief that the vacuum
third-order problem is balanced after freeing the axis is not supported by
this direct bookkeeping. It would require an additional vacuum identity
among the C4 conditions. No such identity was supplied there or established
here. The nominal count agrees with the standard cumulative balances -1,-4
at third/fourth order already recorded by P2. **Independence or a universal
nonexistence theorem is not claimed.** The numerical stationary third-order
residual must still be tested in resolution, amplitude, and other basins.
