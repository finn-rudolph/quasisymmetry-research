# The transverse kernel forces a circle

**CLAIM.** Under the hypotheses of [the brief](BRIEF.md), if the
kernel of the transverse Hessian of $\Psi$ is transverse to the
strength levels at the axis, the axis is a Euclidean circle.
This includes both signs and arbitrary smooth residual minimum.
The proof is written with internal exact polynomial checks. The
results of X151 and X153 used as dependencies have accepted
reviews. The changes of equations in this lane require new review.

1. Use [disk.md](disk.md) in the transverse chart with $b=1$.
   For definiteness choose $y=0$ on the curve $H_y=0$ after
   diagonalization, restoring the radial angular gauge as in
   [bounded.md](bounded.md#the-matched-powers-0c22ele1).
   The four reduced equations (2) and the two other quartic
   equations are necessary on smooth periodic data. There is no
   analytic continuation assumption about the physical torus.
2. On a moving subarc $DK\ne0$, if $G>0$, use
   [algebraic.md](algebraic.md) including [fast.md](fast.md)
   to obtain an algebraic orbit. Its complete normalization has
   at least one pole of $k$. By [poles.md](poles.md) the unbounded
   tilt or speed poles are fast or linear. The other poles obey
   (B) of [bounded.md](bounded.md). The fast calculation and
   [linear.md](linear.md) give their profile restrictions and
   rule out mixed linear tilt and spin. The compactness argument
   at the end of [bounded.md](bounded.md#global-use-of-b) now
   gives either (3) there or the all-linear case treated in
   [linear.md](linear.md). Hence on the subarc $(DK)^2$ is an
   affine polynomial in $K$, or a cubic with a repeated root.
3. On an open arc with $G=0$ we have $T=p=0$, $X=-Dk/k$.
   By Riccati $D^2k=k^{-3}$. Thus $(Dk)^2+1/k^2=C$ is constant
   and $(DK)^2=4CK-4$ is affine. These two kinds of open arcs
   together are dense on every interval.
4. For clarity we include the smooth finish, following the
   [periodic criterion of X151](../X151/periodic.md#a-shorter-finish-if-only-periodic-rigidity-is-needed).
   If $K$ varies take a component of $DK\ne0$ on the arclength
   line. It is finite by periodicity. On the open interval of
   $K$ values write $F(K)=(DK)^2$ using the smooth inverse.
   Then $F^{(4)}=0$ on a dense open set, hence everywhere. So
   $F$ equals one of the polynomials in steps 2 or 3 throughout.
   Its two distinct endpoint values must both be zero, and each
   root simple, since a root of multiplicity at least two makes
   the arclength integral of $dK/\sqrt{F(K)}$ infinite there.
   Neither type of polynomial has two simple roots.
5. Thus $k$ is constant. On $G>0$ use the constant-curvature
   part of [algebraic.md](algebraic.md). On $G=0$ the components
   vanish. By continuity of the derivatives from the dense open
   set, $X,T$ are constant globally. In particular torsion
   $\tau=I+T-1/K$ is constant. The Frenet equations make
   $\tau\mathbf T+k\mathbf L$ a fixed vector. The derivative of
   position dotted with this vector is $\tau$, which integrates
   to zero on a closed axis. Hence $\tau=0$ and constant positive
   curvature gives a Euclidean circle.

Only finitely many transverse jets are used. No argument requires
actual covector invariance away from the axis or finite order of
the residual potential. As in the brief, [X154](../X154/REVIEW.md)
and [X155](../X155/REVIEW.md) provide the separate consequences
for an equilibrium on a circle.
