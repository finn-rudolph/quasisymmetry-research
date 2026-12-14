# 04. Strength on the magnetic axis

**Exact source.** [Companion 04](../../rounds/R24/formalization/companions.md#from-the-leaves-to-the-core),
[5a3f3149](../../knowledge/graph/5a3f3149.md),
[X162, geometry §2](../../swarm/X162/geometry.md#2-crossing-the-core),
[Q5 §2a](../../rounds/R22/strategy/REVIEW.md#L30) and
[S6, Appendix C](../../rounds/R22/strategy/strategy.tex#L732).

> Prove $dp=0$ and F constant on Γ, $\nabla F=2F\kappa N_f$ at curved points, and A nonzero on sufficiently small leaves.

See also [X162, review, item 2](../../swarm/X162/REVIEW.md#verdicts)
and [X164, audit §2](../../swarm/X164/audit.md#2-the-core-and-the-two-singular-ranks)
for the constant-pressure case.

## Theorem

Take any [angular filling](AngularRigidity.md#angular-fillings)
$(U,\Gamma,B,p,s,I)$. On $V=U\setminus\Gamma$ let
$\Phi,K,\Psi,A,a$ be any [regular angular action data](RegularAngularAction.md#theorem).
In particular $B\cdot K=A(s)$ on $V$. No limit of the action or of the
label on $\Gamma$ is assumed.

Write $F=|B|^2$, $T=B/|B|$ and $c=DT\,T$ for the curvature vector
of a field line in arclength. At a curved point $\kappa=|c|>0$ and the
principal normal is $N_f=c/\kappa$.

There are constants $F_0>0$ and $p_0$ such that everywhere on $\Gamma$
$$
 F=F_0,\qquad p=p_0,\qquad dp=0,\qquad \nabla F=2F_0 c .
$$
The pressure differential vanishes in all spatial directions. There is
at least one curved point on $\Gamma$. Call these conclusions the axial
strength data at $F_0$.

Moreover, there is $t_*\in I$ such that $A(t)\ne0$ for every
$t\in I$ with $t<t_*$. This assertion concerns whole tori at the inner end
of the interval.

## Witnesses

Take both [fillings of 41](AngularRigidity.md#witnesses) with arbitrary
pressure constant $p_0$ and the [actions of 03](AngularDefect.md#witnesses)
restricted to $V$. Rotation about the vertical axis has pairing $1$.
For the resonant field take $\Psi=0$, $a=0$ and constant pressure. For
the other take $\Psi=-s$, $a=-1$ and $p=p_0-10s$ with $dp$ nowhere zero on
$V$. Both have $F_0=1$ and the curvature vector at every point $x$ of
the unit circle is $-x$.
