# X158 · Can cubic transport support a noncircular pressure axis at denominator three?

Astra Persistent in the repository, five hours, cores 4–7, 2 GB locally
(`SW_MEM_GB=2`), cluster available. Follow [LANE](../../rules/LANE.md)
and [COMMON](../../rules/COMMON.md).

## Question

Take the smooth Euclidean filling in [Question 1](../../OPEN_QUESTIONS.md#L25)
with nonconstant pressure somewhere, one fixed primitive Boozer phase
$\theta=\vartheta_B-N\varphi_B$ and strength varying on every regular
torus. Assume a definite transverse flux Hessian and a constant
$w=\iota-N=p_*/3$ in lowest terms near the axis. Can a **nonzero
transported degree-three term** in the radial covariant component
$\beta$ support a noncircular closed embedded axis?

Aim to exclude such a term on arbitrary real smooth germs through
level six, or settle circularity using actual spatial closure. A proof
at another order also serves the physical question. If the same
obstruction extends to denominator one with first transport in degree
three, include both cubic harmonics there, also simultaneously.

## Precise finite test

Use the [disk equations and recurrence](../X152/axis.md#1-necessary-rows-directly-from-the-embedding).
Write $s=g\varphi_B$ for arclength, $2\pi g$ for the full length,
$n=w/g$, $D=d/ds$, $B_0=\eta=1$, $I_0=0$, $k=\kappa>0$.
All transform derivatives vanish. Keep one common choice of all real
profile constants, including arbitrary $p_\psi(0)$, and both phases
without reflection symmetry. Require
$$
 D\sigma=-n(1+\sigma^2+k^{-4})-2(\tau-I_2)/k^2
$$
and the ten identities
$$
 Q_2=C_{32}=Q_3=C_{42}=C_{43}=Q_4=C_{52}=C_{53}=C_{54}=Q_5=0
$$
with the **forced** reconstruction. For disk radius $r=\sqrt{2\psi}$
subtract the particular zero-mean solution after fixing the flux mean.
The allowed degree-$j$ differences are
$$
 r^j\sum_m(a_{jm}\cos m\theta+b_{jm}\sin m\theta),\qquad
 D(a_{jm}+i b_{jm})=imn(a_{jm}+i b_{jm}).
$$
Through degree four at denominator three only $(j,m)=(3,3)$ occurs.
In the denominator-one extension set degrees one and two particular,
allow $(3,1),(3,3)$ and retain $(4,2),(4,4)$. The cubic changes the
shape used in the level-six rows even when degree four is particular.

## What is known

* [X151](../X151/closed.md) and its [quartic extension](../X151/quartic.md)
  settle the case of zero cubic transport here. [X153](../X153/theorem.md)
  proves algebraicity of moving germs from the particular
  $Q_2,C_{32},Q_3,C_{43}$. Only the first three remain unchanged.
  Their regular polar flow still works on $G>0$ with
  $G=(D\log k-n\sigma)^2+(\tau-I_2+n/k^2)^2$.
* [X152](../X152/theorem.md), still unreviewed at drafting, claims
  exclusion if $k,Dk$ are algebraically dependent at even one real
  Taylor germ, including constant curvature with free torsion.
  Its general restrictions leave transcendence degrees two and three.
  Seek a result reaching the transcendental case. Identify precisely
  any dependency on that work. The [pilot](BRIEF_NOTES.md) eliminates
  the cubic amplitudes at level five for both denominators. Choose
  your own approach.

## Consequences

For a smooth angular filling a circle suffices for actual local
rotation by [X154](../X154/result.md), and for global rotation of the
field and given tori by [X155](../X155/result.md). With
[X151's mode coverage](../X151/applications.md), success would leave
only denominators one and two on the definite disk with nonzero
leading speed. The other core regimes are separate.

A moving finite-order germ would defeat a local obstruction. For a
closed candidate require periodic data, Frenet frame return and zero
total displacement on the same circuit, then check embeddedness.
A finite-order survivor still needs higher orders and an actual
equilibrium. If circularity remains open, seek an exclusion of a
remaining class of transcendental orbits or identify a specific
surviving mechanism and its extension conditions.

Started 2026-12-13 04:15 workstation time. Finish by 2026-12-13 09:15.
