# X161 · First-degree transport with an unbounded tilt in dimension two

Astra Persistent in the repository, five hours, cores 0–3, 3 GB locally,
cluster available. Follow [LANE](../../rules/LANE.md) and
[COMMON](../../rules/COMMON.md).

## Question

Can a real Taylor germ of the forced level-six disk with a nonzero first
transported pair have **even one pole of the tilt over generic curvature
at clock infinity** in transcendence degree two?

Use the smooth Euclidean filling of [Question 1](../../OPEN_QUESTIONS.md#L25),
pressure nonconstant somewhere, a definite transverse flux Hessian, and
strength varying on every regular torus in one primitive phase
$\theta=\vartheta_B-N\varphi_B$. Near the axis take a constant nonzero
integer $w=\iota-N$. All transform derivatives vanish.

## Precise local target

Use [X152's disk in toroidal flux](../X152/axis.md#1-necessary-rows-directly-from-the-embedding)
with $k>0$, $B_0=\eta=1$, $I_0=0$, arclength $l=g\varphi_B$,
$D=d/dl$, $n=w/g$, $u=e^{il/g}$ and $\xi=u^{|w|}$.
Keep one set of real profiles with arbitrary $p_\psi(0)$.
Assume neither reflection symmetry nor a parallel-current flux profile.

In mean gauge the homogeneous part of the radial covariant component
$\beta$ at degree $j$ is
$$
 (2\psi)^{j/2}\sum_m(a_{jm}\cos m\theta+b_{jm}\sin m\theta),
 \qquad D(a_{jm}+i b_{jm})=imn(a_{jm}+i b_{jm}).
$$
Require $a_{11}^2+b_{11}^2>0$. Retain both phases and all later
harmonics on this same clock, including simultaneous
$(2,2),(3,1),(3,3),(4,2),(4,4)$ through degree four. Use the shape changes
in the reconstruction. Impose the identities of axial Taylor series
$$
\begin{aligned}
 D\sigma&=-n(1+\sigma^2+k^{-4})-2(\tau-I_2)/k^2,\\
 Q_2&=C_{32}=Q_3=C_{42}=C_{43}=Q_4=C_{52}=C_{53}=C_{54}=Q_5=0 .
\end{aligned}
$$

By [X160](../X160/proof.md) and [X152 S](../X152/transcendental.md),
both accepted, $\mathcal F=\mathbb C\langle k,\sigma,\tau,u\rangle_D$
has transcendence degree two, with $k,x=-n\sigma,u$ pairwise
algebraically independent. Write $p=D\log k+x$, $Y=\tau-I_2+n/k^2$.
Here $p$ is a component. Work over $\mathbb C(k,\xi)$ at a place
over $\xi=\infty$ with $k$ transcendental in the residue field.
In Puiseux notation the target is
$$
 x\sim \xi^\nu X(k),\qquad \nu\in\mathbb Q_{>0},\qquad
 0\ne X\in\overline{\mathbb C(k)},\qquad
 D=(p-x)k\partial_k+i\,\mathrm{sgn}(w)n\,\xi\partial_\xi .
$$
This is a place of an algebraic function field. No continuation of the
physical axis is assumed.

## Starting information and scope

* The [pilot](brief/pilot.md) gives an internally checked claim that
  $p=o(x)$ forces $Y=o(x)$. Then Riccati gives $X=B/k$ for a nonzero
  constant $B$. The cases where $p$ is comparable to or larger than
  $x$ are open too.
* [X160's conditional differential](../X160/result.md#suggestion-for-the-separate-unbounded-tilt-lane)
  gives an exactness test when $p=O(1)$ and $Y=O(x)$. With the pilot
  this requires $(\lim p)\,dk$ to have an algebraic primitive.
  [X159's suggestions](../X159/result.md#recommendations-for-a-first-pair-lane)
  address the changed forcing. Its main argument assumes no first pair
  and is under review at drafting. Choose your route.

An exclusion would force every surviving first-pair germ to have
bounded tilt at **all** such places. [X158](../X158/first_surface.md)
is studying the bounded case separately. Together the two exclusions would
remove first activation on this disk. Second activation with the first
absent is separate. A proof with fewer rows suffices.

If the full exclusion resists, seek to remove a remaining growth range
or identify a surviving branch and the conditions for its extension.
Leading balances alone give no Taylor solution. A real finite-order
germ would limit this local test. A closed axis still needs periodic
data, frame return, zero displacement and embeddedness. An equilibrium
requires the full equations.

Started 2026-12-13 06:39 workstation time. Finish by 2026-12-13 11:39.
