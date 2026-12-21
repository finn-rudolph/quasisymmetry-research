# B5. The preferred marking under a given rotation

**Exact source.** [P1, B5](../../rounds/R25/rigidity_formalization/plan.md),
[conclusions 4 and 5 of `QS.Rigidity`](Rigidity.md), [M274 review, items 5 and 8](../../swarm/M274/REVIEW.md#comparison-with-the-proved-results),
[fc0f10e6](../../knowledge/graph/fc0f10e6.md) and
[42](PreferredHelicity.md). See also [X162, geometry §§1 and 5](../../swarm/X162/geometry.md)
and [X186 review](../../swarm/X186/REVIEW.md#verdicts).

**Theorem.** Let $U,\Gamma,B,p,s$ be a
[quasisymmetric filling](Rigidity.md#quasisymmetric-fillings), with
$V=U\setminus\Gamma$, $J=s(V)$ and $S_t=\{x\in V:s(x)=t\}$. Take **any**
$o,e,r$ satisfying the circle and [rotation conditions of `QS.Rigidity`](Rigidity.md#the-rotation).
Thus $e$ is a unit vector, $r>0$, $\Gamma$ is the circle of radius $r$
about $o$ normal to $e$, and every rotation about $o+\mathbb R e$ preserves
$U$, the field and every given surface.

Use the [primitive representations](Rigidity.md#primitive-representations)
and [winding and marking conventions](Rigidity.md#windings-and-the-preferred-marking)
of `QS.Rigidity` for this same circle. In particular the preferred marking uses the
field-oriented normal $f=\pm e$ and has winding pairs $(-1,0)$ for $W_f$
and $(0,1)$ for $Z_{f,d}$. For every $t\in J$ the following hold.

1. If $|B|$ varies on $S_t$, there is a primitive representation in the
   preferred marking. For **every** primitive representation $(X,M,N,b)$
   on $S_t$ the windings of $W_e$ on the ordered coordinate cycles of $X$
   are $\pm(M,-N)$ with one overall sign. In every preferred primitive
   representation $(M,N)=\pm(1,0)$.
2. If $|B|$ is constant on $S_t$, there exist Boozer angles $X$ in the
   preferred marking and a $2\pi$-periodic function $b$ with
   $|B(X(\theta,\phi))|=b(\theta)$ everywhere. Here $b$ is constant.
   No uniqueness of a phase is asserted on this surface.

## Witnesses

The [resonant filling of `QS.Rigidity`](Rigidity.md#witness), for every constant
pressure, satisfies the hypotheses with $(o,e,r)=(0,e_z,1)$. On each
surface strength varies, part 1 holds, and there is also a preferred chart
with strength a periodic function of the first angle alone.

There is also a quasisymmetric filling with zero pressure, a circle and
rotation as above, and a nowhere-zero multiplier $\mu$ with
$\operatorname{curl} B=\mu B$ throughout $U$ taking distinct values at two
points of $V$. In cylindrical coordinates $(R,\varphi,z)$ put $q=R^2$ and take
$$
 s=(q-1)^2+4(2-q)z^2,\quad U=\{q<2,\ s<1/4\},\quad
 J=(0,1/4),\quad\Gamma=\{q=1,\ z=0\}.
$$
With $H(t)=4\sqrt{1-2t}$ take the field normalized to unit strength
on the core and its multiplier
$$
 B=-\frac{2(2-q)z}{R}e_R+\frac{H(s)}{4R}e_\varphi+
       (q-1-2z^2)e_z,\qquad \mu=-\frac{16}{H(s)}.
$$
This tests that a single rotation is compatible with a varying multiplier.
Neither example asserts the existence of an isodynamic surface in a filling.
