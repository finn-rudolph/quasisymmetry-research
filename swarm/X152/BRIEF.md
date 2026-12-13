# X152 · Can closed field lines support a nonzero current defect?

Astra Persistent, in the repository, 5 hours, cores 0–3, 3 GB locally,
cluster available. Follow [LANE](../../rules/LANE.md) and
[COMMON](../../rules/COMMON.md).

## Problem

Try to construct an equilibrium for [Question 1 with pressure](../../OPEN_QUESTIONS.md#L25)
using the freedom specific to closed lines, or find an obstruction to
that freedom. Start with constant $w=\iota-N=p_*/q\ne0$ in lowest terms,
**$q=1,2$ first**. Take a smooth nonvanishing Euclidean MHD field, a closed
axis and a solid tube filled by embedded regular flux tori with nonconstant
pressure law. Require nonconstant strength on **each** torus in the same
primitive Boozer phase $\theta=\vartheta_B-N\varphi_B$ throughout.
Question 1 asks whether one rotation axis works for both field and
foliation. Aim for a field that itself breaks rotational symmetry. A definite
pressure Hessian and active pressure on every regular leaf are welcome
for a construction. State the hypotheses of any exclusion.

In toroidal flux $\psi$, put $\phi=\varphi_B$, $K=\partial_\phi$ at fixed
$\theta$, $d\Psi=w\,d\psi$, $p=\mathcal P(\Psi)$ and $A=B^\flat(K)$. Then
$$
J=-\mathcal P'K-(A'+h)B,\qquad B(h)=0,\qquad
\langle h\rangle_K=0,\qquad \mathcal L_K B^\flat=-h\,d\Psi .
$$
Can $h\ne0$ survive Euclidean embedding and force balance? Angular QS
allows it on a rational plateau. A flux profile for the coefficient of
$B$ would already set it to zero. The case $w=0$ is separate and
[excluded on active tori](../../knowledge/graph/caa0259d.md).
X151 is handling the particular branch $h=0$.

## Starting points

Choose your own route. [S6 §7.3](../../rounds/R22/strategy/strategy.tex#L380)
suggests deriving the embedding constraints independently. The
[angular equations](../../rounds/R22/strategy/strategy.tex#L797) and
[first two forced harmonics](../../rounds/R22/strategy/strategy.tex#L1034)
give comparisons. In the definite-label disk $r^2=2\psi$, after the mean
gauge, $\partial_\phi\beta=-wh$. At degree $j$ add to the particular
$\beta$ every allowed $e^{im(\theta-w\phi)}$ with $0<|m|\le j$,
$m\equiv j\bmod 2$ and $q\mid m$. For arclength $l=g\phi$ use $\nu=w/g$.
At $q=1$ both first pairs can occur, at $q=2$ the second can. Allow all
phases, fix the gauge consistently and set **all transform derivatives
to zero**. Compare with zero amplitudes at the same shear.

Keep $\beta_j$ at degree $j+1$ in the radial equation, $j+2$ after
multiplication by $r$, including its effect on the next tangential
displacement. Recompute changed columns and offsets. In
[X87's level-six coordinates](../X87/level6.md#L7)
$3a+3c+e-f=16j_4/\nu=0$. [Q5's Cartesian disk](../../rounds/R22/strategy/review/rows.py)
is available for checks. The [pilot](BRIEF_NOTES.md) gives a moving
closed control at $w=3/2$ with nonzero homogeneous $\beta_2$ through
level four. One level-five obstruction survives and another changes.

If studying symmetry breaking near a circular solution, a new linear
kernel needs the forced doubled frequency including any allowed $\beta$
there. The [X30](../../knowledge/graph/549701ca.md) and
[X34](../X34/x30/theorem.md) pure modes 2–4 at $|\eta|=1$ on the reflected
particular branch are controls. For [X148's construction](../X148/pressure.md)
the trace condition must hold on the entire disk. [One tuned radius](../X148/isolation.md)
already works. Denominators 3 and 4 enter later if a method extends.

Aim for an exact field or a theorem eliminating a genuine class of
possible defects. A closed real survivor of the forced hierarchy beyond
known failures would locate a new extension problem. Separate finite
orders, all jets and actual existence. Excluding the extra jets through
degree four puts the level-six test back on X151's branch. That leaves
the particular obstruction itself, possible smooth flat departures and
regions beyond the hypotheses of the test.

Started 2026-12-12 23:33 workstation time. Finish by 2026-12-13 04:33.
