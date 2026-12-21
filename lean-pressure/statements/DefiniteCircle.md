# 30. The axis of a filling with definite action primitive

**Exact source.** [Companion 30](../../rounds/R24/formalization/companions.md#the-definite-disk),
[75fd8d98](../../knowledge/graph/75fd8d98.md),
[9bf982ee](../../knowledge/graph/9bf982ee.md),
[X162, proof steps 3–4](../../swarm/X162/proof.md#L28),
[geometry §§3–4](../../swarm/X162/geometry.md#3-all-ranks-and-their-exact-inputs),
[review, links 4–11](../../swarm/X162/REVIEW.md#verdicts),
[force-free supplement, item 3](../../swarm/X162/force_free.md),
[X164, audit §3](../../swarm/X164/audit.md#3-the-definite-case-and-all-rational-plateaus)
and [review](../../swarm/X164/REVIEW.md#verdicts).

> The fixed vector $\tau\mathbf t+k\mathbf b_{\rm Frenet}$ has zero pairing with total displacement, so $\tau=0$ and the closed axis is a circle.

## Theorem

Take any [smooth angular filling](AngularRigidity.md#angular-fillings)
$(U,\Gamma,B,p,s,I)$ and any [oriented core data](CoreActionExtension.md#core-data)
$(\Phi,K,\Psi,A,a,F_0,A_0,\Psi_0)$ for it. In particular
$\nabla\Psi=B\times K$ throughout $U$ and $B\cdot K=A_0>0$ on the axis.
Suppose the [common signature](PrimitiveRanks.md#theorem) of the
Hessian of $\Psi$ on $\Gamma$ has rank two and sign $\epsilon$.
Thus for one $\epsilon\in\{1,-1\}$, $\epsilon D^2\Psi$ is positive
definite on the plane perpendicular to $K$ at every point of $\Gamma$.
The regular label $s$ need only be given off the axis. Pressure may
be constant on the entire solid.

In the original Euclidean coordinates there are a center $o$, a unit
vector $e$, a curvature $\kappa>0$, a period $P>0$ and a $C^3$ curve
$\eta:\mathbb R\to\mathbb R^3$ of period $P$ such that
$$
 \eta(\mathbb R)=\Gamma
   =\{x:(x-o)\cdot e=0,\quad |x-o|=1/\kappa\},\qquad
 \eta'(l)=B(\eta(l))/|B(\eta(l))|.
$$
The curve is injective on $[0,P)$. It has constant curvature $\kappa$
and zero torsion in the [arclength convention of 08](ClosedFrenetCircle.md#theorem).

For the change of units, let $\gamma$ be the axis in the normalized
[disk of 17](DefiniteBoozerDisk.md#theorem), with spatial dilation
$x\mapsto d x$ and field scale $b_0$. The [translations of 18](RadialTransport.md#force-and-gauges)
fix that axis. The curvature and torsion of [19](PressureRows.md)
are those of $\gamma$. Use the same six pairs supplied by 19 for the
selection rule and all rows on $\mathbb R$. P6 includes P5. On each
test subinterval, $Q_5=C_{52}=C_{53}=0$ forces the polynomials of
every [representation](ConicFifthSlots.md#representation-and-tests-d3)
to vanish by uniqueness. Thus Π holds, even across a turn.
[29′](PressureP5Rigidity.md) gives constant curvature, torsion and
tilt. Now [08](ClosedFrenetCircle.md) applies to the closed spatial
curve. The physical parametrization is $\eta(l)=\gamma(dl)/d$ with
$P=2\pi g/d$ and $\kappa=d\,k$ for normalized curvature $k$.

## Witnesses

Use the unperturbed force-free [control of X165](../../swarm/X165/rough.md#construction)
with $C=1$, doubled lengths and quadrupled field strength, allowing
reflection in the equatorial plane. In cylindrical coordinates put
$t=R^2$ and
$$
 s=(t-4)^2+(24-4t)z^2,\qquad U=\{t<5,\ s<1/4\},\qquad
 \Gamma=\{t=4,\ z=0\}.
$$
For every constant pressure $p_0$ and either sign $\epsilon$, take the
positive azimuthal rotation with generator $K=e_z\times x$, and set
$$
 A(h)=\sqrt{64-96h},\qquad \Psi=\epsilon s,\qquad
 B=\frac{K\times\nabla\Psi+A(s)K}{t}.
$$
These give an angular filling with $I=(0,1/4)$ and oriented core data
with $a=\epsilon$, $F_0=16$, $A_0=8$, $\Psi_0=0$ and rank two of sign
$\epsilon$. The normal Hessian of $s$ has entries $32,16$ in the radial
and vertical directions. At the two equatorial points of a meridian on
the level $h$, the squared strengths are $(64-96h)/(4\pm\sqrt h)+16h$.
