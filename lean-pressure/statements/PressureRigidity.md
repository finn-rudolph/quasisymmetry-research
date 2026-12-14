# 44. Rigidity of smooth quasisymmetric equilibria

**Exact source.** [9bf982ee, statement](../../knowledge/graph/9bf982ee.md)
and [public result 44](../../rounds/R24/formalization/companions.md#public-results).

> Even if the phases are supplied separately, the axis is a circle and a single rotation group about a fixed line preserves B and every given torus. In the positive meridian and zero-linking longitude the helicity is ±(1,0). Pressure may be nonmonotone or constant on any bands or everywhere. For J=lambda B, lambda is a smooth flux profile on the regular interval.

See [X162, proof](../../swarm/X162/proof.md),
[geometry §§1 and 5](../../swarm/X162/geometry.md),
[review, links 1–13](../../swarm/X162/REVIEW.md#verdicts),
[force-free supplement](../../swarm/X162/force_free.md) and
[X164, audit](../../swarm/X164/audit.md) and [review](../../swarm/X164/REVIEW.md#verdicts).

**Theorem.** Let $U,\Gamma,B,p,s,I$ be any [angular filling](AngularRigidity.md).
There exist a point $o$, a unit vector $e$ and a positive radius $r$ for
which all the following conclusions hold.

* The axis $\Gamma$ is exactly the circle of radius $r$ about $o$ in the
  plane through $o$ normal to $e$. At every angle $v$, the
  [rotation](AngularRigidity.md#the-rotation-conclusion) $T_v$ about $o+\mathbb R e$
  maps $U$ onto itself, satisfies $B(T_v x)=Q_v B(x)$ for every $x\in U$,
  and maps each prescribed $S_t$ onto itself.
* With this same circle and line, every $S_t$ admits a primitive representation
  in the [preferred marking](PreferredHelicity.md#windings-and-the-preferred-marking).
  In any primitive representation the two windings of $W_e$ are $\pm(M,-N)$
  with one overall sign. In every preferred representation $(M,N)=\pm(1,0)$.
* For every real multiplier $\lambda$ with $\operatorname{curl}B=\lambda B$
  on $U$ there is a [smooth profile](ForceFreeProfile.md) $L$ on $I$ such
  that $\lambda=L\circ s$ on $U\setminus\Gamma$.

## Witnesses

Both [examples in 41](AngularRigidity.md#witnesses) satisfy the common
hypotheses, one at constant pressure with closed lines and one with pressure
gradient nonzero on the punctured solid. [The example in 43](ForceFreeProfile.md#witnesses)
also realizes the force-free premise with a nonconstant, nowhere-zero multiplier.
