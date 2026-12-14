# 36. Formal rotation at a circular magnetic axis

**Exact source.** [Companion 36](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests),
[809fb40f](../../knowledge/graph/809fb40f.md),
[X154, circle (80)–(83)](../../swarm/X154/circle.md),
[review §1](../../swarm/X154/REVIEW.md#1-angular-input-and-the-first-possible-departure)
and [its statement of formal symmetry](../../swarm/X154/REVIEW.md#L515).
See [X162, geometry §5](../../swarm/X162/geometry.md#5-from-one-circle-to-the-whole-solid)
and [X164, audit §4](../../swarm/X164/audit.md#4-equality-with-the-actual-rotation)
for the branch and the pressure scope.

> In any such angular filling with a Euclidean circular magnetic
> axis, the free primitive $K$ agrees to every order with the
> unit angular speed rotation about the normal through its center,
> oriented by $K$. On the dense nonzero-speed branch the smooth
> scalar defect $\langle(\operatorname{curl}B)\cdot B/F\rangle_K-
> (\operatorname{curl}B)\cdot B/F$ is flat there.

## Circular core data

Take any [smooth angular filling](AngularRigidity.md#angular-fillings)
$(U,\Gamma,B,p,s,I)$ with any [oriented core data](CoreActionExtension.md#core-data)
$(\Phi,K,\Psi,A,a,F_0,A_0,\Psi_0)$. Pressure can be constant throughout.
The free action $\Phi$ has generator $K$ and least positive period
$2\pi$. Write $F=|B|^2$. On the core $F=F_0>0$, $B\cdot K=A_0>0$,
$K=(A_0/F_0)B$ and $d\Psi=0$. On $U$ one has $\nabla\Psi=B\times K$.
On the full regular torus $S_t$ of label $t\in I$,
$$
 B\cdot K=A(t),\qquad \nabla\Psi=a(t)\nabla s .
$$
Nonzero phase speed means $a(t)\ne0$, equivalently $d\Psi\ne0$ on $S_t$.

Suppose that for a given center $o$, unit vector $e$ and radius $r>0$,
$$
 \Gamma=\{x:(x-o)\cdot e=0,\quad |x-o|=r\}.
$$
For a unit normal $n$ write $R_{o,n}(x)=n\times(x-o)$, the generator of
right-handed rotation at unit angular speed. Its speed on $\Gamma$ is $r$.
Use the [defect of 03](AngularDefect.md#given-data-and-averages)
$$
 \lambda=\frac{(\operatorname{curl}B)\cdot B}{F},\qquad
 h(x)=\frac{1}{2\pi}\int_0^{2\pi}\lambda(\Phi_v x)\,dv-\lambda(x).
$$

## Theorem

Assume nonzero-speed tori are **dense near the core**. Precisely,
there is $t_0\in I$ such that every nonempty open subinterval of
$I\cap(-\infty,t_0)$ contains a $t$ with $a(t)\ne0$.
Closed field lines are allowed, including intervals of them at nonzero
phase speed. There is no hypothesis on the rank of $D^2\Psi$.

Then there is one $n\in\{e,-e\}$ such that
$$
 D^m(K-R_{o,n})(x)=0 \qquad (x\in\Gamma,\ m=0,1,2,\ldots).
$$
Also
$$
 D^m h(x)=0 \qquad (x\in\Gamma,\ m=0,1,2,\ldots).
$$
These are full spatial derivatives, with order zero denoting the value.
Thus the action itself selects the sign on the core, as in the
[constant-speed orbit of 08](ClosedFrenetCircle.md#corollary-for-a-circular-orbit).
The conclusion concerns Taylor coefficients along $\Gamma$.

## Witness

Use the [relabeled example of 05](CoreActionExtension.md#witness) after
orientation, for every pressure offset $p_0$ and primitive shift $C$.
With $s$ as in the [varying-pressure example of 41](AngularRigidity.md#witnesses),
the label is $s^2$, its interval is $(0,1/16)$ and $\Psi=-s-C$.
Here $F_0=A_0=A=1$, $\Psi_0=-C$ and
$a(t)=-1/(2\sqrt t)$. This speed is nonzero on the entire interval
and unbounded below. Present the unit circle with $o=0$ and
$e=-e_z$ while the action rotates about $e_z=(0,0,1)$.
