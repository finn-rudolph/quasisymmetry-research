# 40. One rotation on a saturated neighborhood of a circular core

**Exact source.** [Companion 40](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests),
[809fb40f](../../knowledge/graph/809fb40f.md),
[X162, geometry §5](../../swarm/X162/geometry.md#5-from-one-circle-to-the-whole-solid)
and [review, item 12](../../swarm/X162/REVIEW.md#verdicts).

> A circle gives equality of the generator with a unit rotation on an actual open tube, in every rank.

See [X154, review, items 1–2](../../swarm/X154/REVIEW.md#L515),
[X164, audit §4](../../swarm/X164/audit.md#4-equality-with-the-actual-rotation)
and [its review](../../swarm/X164/REVIEW.md#verdicts) for the two speed
cases and constant pressure.

## Theorem

Take any [smooth angular filling](AngularRigidity.md#angular-fillings)
$(U,\Gamma,B,p,s,I)$ with any [oriented core data of 05](CoreActionExtension.md#core-data)
$(\Phi,K,\Psi,A,a,F_0,A_0,\Psi_0)$. Fix a point $o$, a unit vector $e$
and $r>0$ such that
$$
 \Gamma=\{x\in\mathbb R^3:(x-o)\cdot e=0,\ |x-o|=r\}.
$$
Either normal of the circle may be supplied. Write $S_t$ for the entire
level of $s$ at $t\in I$ in $U\setminus\Gamma$.

There is a choice of normal $n\in\{e,-e\}$ and cutoff $t_0\in I$
for which $D=I\cap(-\infty,t_0)$ is a nonempty open interval,
the saturated tube
$$
 W=\Gamma\cup\bigcup_{t\in D} S_t
$$
is open, and
$$
 K(x)=n\times(x-o)\qquad(x\in W).
$$
The same $n$ works on the core and on every torus in the tube.
The right side generates right-handed rotation at unit angular speed.
The value of $K$ on $\Gamma$ fixes the orientation, since $K$ never vanishes there.

The only geometric input beyond the filling and action data is the circle.
No agreement of derivatives on $\Gamma$ is assumed. Pressure may be constant.
There is no restriction on the rank of the primitive Hessian or the phase
speed $a$. This includes open intervals of zero speed as well as the
[dense case of 36](FormalRotation.md#theorem), which allows zeros even
arbitrarily near the core.

## Witnesses

Use [both fillings of 41](AngularRigidity.md#witnesses) for each real $p_0$,
on the same solid with label $s=(R^2-1)^2+R^2 z^2$ in cylindrical coordinates
and interval $(0,1/4)$. Present the horizontal unit circle with $o=0$,
$e=-e_z$ and $r=1$, where $e_z=(0,0,1)$. In both cases the action rotates
through angle $v$ about $e_z$ at time $v$, with $K(x)=e_z\times x$,
$A=1$ and $(F_0,A_0,\Psi_0)=(1,1,0)$.

* The azimuthal field $e_\varphi/R$ has pressure $p_0$, primitive zero
  and $a(t)=0$ on the entire interval.
* The varying-pressure field has $p=p_0-10s$, $\Psi=-s$ and $a(t)=-1$
  on the entire interval.

These give the stated filling and core data in both speed regimes with
the supplied normal opposite to the orientation of the action.
