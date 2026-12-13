# X159 · Can quadratic transport support a noncircular pressure axis?

Astra Persistent in the repository, five hours, cores 8–11, 2 GB locally
(`SW_MEM_GB=2`), cluster available. Follow [LANE](../../rules/LANE.md)
and [COMMON](../../rules/COMMON.md).

## Question

Take the smooth Euclidean filling of [Question 1](../../OPEN_QUESTIONS.md#L25)
with nonconstant pressure somewhere, a definite transverse Hessian of a
smooth flux label, one fixed primitive Boozer phase
$\theta=\vartheta_B-N\varphi_B$ and strength varying on every regular torus.
Near the axis take constant $w=\iota-N=p_*/q\ne0$ in lowest terms.
Can the first nonzero transported term of the radial covariant component
$\beta$ have **degree two** on a noncircular closed embedded axis?

Prioritize **$q=2$**. Aim to exclude this case on arbitrary moving real
germs, or settle circularity by using actual spatial closure. If the
argument extends to $q=1$, keep the first degree particular and allow
both later cubic harmonics, including simultaneous activation.

## A precise finite target

Use the [disk equations](../X152/axis.md#1-necessary-rows-directly-from-the-embedding)
with arclength $l=g\varphi_B$, full length $2\pi g$, $D=d/dl$, $n=w/g$,
$k=\kappa>0$, $B_0=\eta=1$, $I_0=0$ and zero transform derivatives.
Use one common set of real profile constants, including arbitrary
$p_\psi(0)$. Impose
$$
 D\sigma=-n(1+\sigma^2+k^{-4})-2(\tau-I_2)/k^2
$$
and all ten identities through level six
$$
 Q_2=C_{32}=Q_3=C_{42}=C_{43}=Q_4=C_{52}=C_{53}=C_{54}=Q_5=0.
$$
After removing the flux mean, the difference from the particular
solution at disk degree $j$ is a sum of
$$
 (2\psi)^{j/2}(a_{jm}\cos m\theta+b_{jm}\sin m\theta),\qquad
 D(a_{jm}+i b_{jm})=imn(a_{jm}+i b_{jm}).
$$
Require $a_{22}^2+b_{22}^2>0$. Through degree four retain $(2,2),(4,2),(4,4)$
at both denominators and also $(3,1),(3,3)$ at $q=1$. Keep both phases
and the resulting changes to the reconstructed shape. Already $C_{32}$
changes by $-b_{22}/2$. No reflection symmetry is assumed.

## Where the gap lies

* [X151](../X151/applications.md) covers particular degrees one through
  three with arbitrary quartic transport. [X158](../X158/theorem.md)
  treats first transport in degree three. [X153](../X153/theorem.md)
  uses particular lower rows that change here.
* X152's [J](../X152/global.md) and [L](../X152/mixed.md) claim exclusion
  when $k,Dk$ are algebraically dependent at one Taylor germ. Its
  [remaining cases](../X152/result.md#focused-next-steps) have
  transcendence degree two or three. [Lemma W](../X152/quadratic.md)
  treats one boundary section at $q=2$. The [pilot](BRIEF_NOTES.md)
  tests the lift of its angular graph. X152 awaits review at drafting.
  Identify any dependencies. Choose your own route and order of test.

By [X154](../X154/circle.md) and [X155](../X155/continuation.md#5-consequence-for-question-1)
a circle suffices for actual rotation of the field and the given tori.
With X151, success at $q=2$ would settle that denominator on this disk.
Together with cubic exclusion, success also at $q=1$ would leave only
first-degree activation here. Other core regimes are separate.

If the full exclusion fails, seek a result removing a remaining class
of transcendental germs or identifying a surviving mechanism. A moving
finite-order germ limits a local obstruction. A closed candidate needs
periodic data, frame return and zero displacement on the same circuit,
then embeddedness. A finite test alone cannot establish an equilibrium.

Started 2026-12-13 04:40 workstation time. Finish by 2026-12-13 09:40.
