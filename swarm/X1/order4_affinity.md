# Affine fourth-order data in planar S5

Fix all axis, order2 and order3 data in the generic-point tower, with all
axis unit denominators nonzero. Then the full residual system through
Phi6 is affine jointly in g4(s), the two sine c4 constants, P3 and lam4.
The new c5,j5 are absent from Phi6 by `planar_odd_constants.md`.

Proof. The equation for T4 is linear in g4,c4. The normal equation for X4
uses X4 only against the order0 tangent; its nonlinear terms involve lower
radial orders. The mean force equation has P3 and lam4 linearly and no
product of either with X4: their radial weights are4, so such a product
would have weight8. The Jacobian equation likewise solves linearly for the
remaining X4 component, with a denominator depending only on axis data.
Thus X4 is affine in the listed data. The equations constructing X5 and
Phi6 cannot contain two X4 factors: their original radial weights would
sum to8, exceeding the available total weight6. They also cannot contain
a product of lam4 with X4. Hence X5, and then Phi6, are affine in these
data. Phi5 is affine for the same reason, and earlier Phi equations do not
depend on them. Differentiation in theta and Fourier projection are linear
and preserve the statement at every valid Taylor degree.

Consequently fixing lower data reduces extension by these entire fourth-
order functions/constants to a linear consistency test. Inconsistency is
only an exclusion for those lower data, not for all planar lower data.
Numerical tests must still check every residual after the affine update.

`check_order4_affinity.py` passed finite random perturbation identities exactly
at K14 andK30 for both primes65537 and786433. The recorded cases include
every residual row, not just Phi6 (`runs/check_order4_affinity.txt`).

## Two local reparametrizations and a universal rank bound

There are two exact kernel directions for the planar residual map:

    delta g4=sig,   all other order4 data unchanged;
    delta g4=s sig, delta lam4=-1, delta P3=delta c4=0.

Proof. Make the local coordinate change theta_old=theta+r^4 h(theta),
with h=1 or h=s. At order4 the map changes by delta X4=h X0', so
delta g4=h sig. To represent the same B, lambda changes at order4 by
delta lam4=-h'. The induced order5 changes in c5,j5 are constants for
these two affine h and do not affect Phi6. The transverse parity and
chosen odd-binormal gauge are preserved. Under this coordinate change,
a_z-c_r transforms by terms involving its order2 coefficient and c2,
in addition to its previous coefficients. The planar order2 Phi is
identically zero by reflection, and c2 is theta-independent by construction.
Consequently all nonconstant theta coefficients of Phi5,Phi6 are unchanged.
Earlier retained Phi equations cannot be affected by an order4 change.
This proves both kernel identities for arbitrary planar lower data, not
merely on the S4 solution set. The rescaling h=s is a LOCAL parameter
change; no periodic circle reparametrization is asserted.

Explicitly, put G=a_z-c_r, E=g_theta,theta and c=g_theta,z. To first
order in the reparametrization parameter its change is

    delta G = r^4(h' G+h G_theta)
              +4r^3 h(E_z-c_theta)-4r^3 h' c.

The constructed lower equations give E_z=c_theta=0 through the needed
orders; G has coefficients Phi1=Phi2=0 in the planar system. The remaining
changes at radial orders4/5 involve only h'c1 andh'c2, whose theta
derivatives vanish for h=1,s. This supplies the coefficient-level
justification of the two kernel statements. Affinity makes these
infinitesimal kernel directions exact finite shifts in the order4 data.

For precision about derivative orders, the g4 contribution to X4 has
tangential component g4, mean normal component

    (sig g4'-sig' g4)/(2 sig^2 kap),

and a binormal component of derivative order at most1, since the order4
Jacobian equation uses X4 but not its theta derivative. Hence X4 has order1
in g4, X5 has order3, Phi5 has order2, and Phi6 has order4. At Taylor
degree K the retained Phi5 andPhi6 degrees are K-10 andK-12. Therefore
g4 coefficients above K-8 are unused. There are at most K-7 active g4
coefficients and four active constants (two c4,P3,lam4), or K-3 columns.
The two displayed kernels are independent because sig0!=0 and only the
second changes lam4. Thus the order4 coefficient matrix has rank<=K-5.
At K14 this gives rank<=9 for the12 Phi5/Phi6 rows.

Equivalently, without changing any retained residual, one may set g4(0)=0
using the first direction and then lam4=0 using the second. At K14 the
remaining relevant unknowns are g4 coefficients1..6, the two c4 constants,
and P3: exactly nine. A nonzero10x10 augmented minor then rigorously
excludes every order4 extension for the specified lower data.

`check_order4_gauges.py` verifies both kernels and all eight unused high
g4 columns exactly at K14/K30, both primes. The generic exact ranks9 and25
attain the proved upper bounds (`runs/check_order4_affinity_ranks.txt`).

The same two local gauge directions preserve the regularized planar S4
inflection equations, including all numerator point rows. Their changes
in the even mean numerator cancel identically before division by s, so
regularization does not change the coordinate argument. Both directions
were checked exactly at inflection K18/K34, both primes. The generic-point
rank formula above is not being asserted for the inflection tower.
