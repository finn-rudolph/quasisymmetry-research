# 35. One rotation on a connected angular interval

**Exact source.** [22ddbfcd](../../knowledge/graph/22ddbfcd.md),
[companion 35](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests),
[X155, continuation §5](../../swarm/X155/continuation.md#5-consequence-for-question-1)
and [review §6](../../swarm/X155/REVIEW.md#6-the-interval-and-the-axis),
[X162, geometry §5](../../swarm/X162/geometry.md#5-from-one-circle-to-the-whole-solid)
and [review item 13](../../swarm/X162/REVIEW.md#verdicts).
See also [X164, audit §4](../../swarm/X164/audit.md#4-equality-with-the-actual-rotation)
and [review](../../swarm/X164/REVIEW.md#verdicts) for constant pressure.

> On the regular angular interval of [[5a3f3149|Angular action, axial regularity and phase periods]], if K agrees with
> one rotation on any open shell then K equals that rotation throughout the connected interval. B and each given leaf
> are preserved. This includes arbitrary zeros of A and of the phase speed. A resonant open band itself supplies a
> shell.

## Theorem

Take an [angular regular band](JointBoozerAtlas.md#setting) on $V$ with
field $B$, pressure $p$, label $s$, connected open interval $I=s(V)$
and full tori $S_t=\{x\in V:s(x)=t\}$. Fix any
[action of 02](RegularAngularAction.md#theorem) with data
$(\Phi,K,\Psi,A,a)$. The pairing $A(s)=B\cdot K$ and the phase
speed $a(s)$ in $B\times K=a(s)\nabla s$ may have arbitrary zero sets
subject to the band and action hypotheses. They never vanish together.
Pressure may be constant.

Fix a point $o\in\mathbb R^3$ and a unit vector $e$. Write
$R_{o,e}(x)=e\times(x-o)$ and use the [rotations of 41](AngularRigidity.md#the-rotation-conclusion),
with $Q_v$ the right-handed linear rotation through angle $v$ about $e$
and $T_v(x)=o+Q_v(x-o)$.

Suppose that for some nonempty open interval $D\subseteq I$,
$$
 K(x)=R_{o,e}(x)\qquad(t\in D,\ x\in S_t).
$$
Then this equality holds for **every** $t\in I$ and $x\in S_t$, with
the same $o$ and the same oriented $e$. Moreover, for every real $v$,
$$
 T_v(V)=V,\qquad B(T_v x)=Q_v B(x)\quad(x\in V),\qquad
 T_v(S_t)=S_t\quad(t\in I).
$$

An open interval of zero phase speed supplies such a rotation by
[32](ResonantAzimuthal.md#theorem). No core or continuation beyond
the given angular interval is required.

## Witnesses

Use $V=U\setminus\Gamma$, $I=(0,1/4)$ from the
[examples of 41](AngularRigidity.md#witnesses). In both cases take the
interior shell $D=(1/16,3/16)$, leaving tori on both sides.
The examples work for every real $p_0$.

* On the [poloidal band of 34](ZeroPairingJoin.md#witness) use
  $(o,e)=(0,e_z)$, $p=p_0-10s$, $\Psi=-s$, $A=0$ and $a=-1$.
* On the [reversed resonant band of 32](ResonantAzimuthal.md#witness)
  use $(o,e)=(0,-e_z)$, $p=p_0$, $\Psi=0$, $A=-1$ and $a=0$.
