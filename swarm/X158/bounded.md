# Review path for bounded tilt with first transport

**Surface theorem, CLAIM pending independent review.** Assume
[X152 R](../X152/theorem.md), in particular the smooth definite
disk through level at least six, fixed primitive phase, constant
nonzero rational transform difference and fixed real profiles.
Assume the degree-one pair is active. At a real Taylor germ let
the differential field of the axial data have transcendence
degree two over $\mathbb C$. Then at **every** place over generic
curvature and either clock endpoint the tilt has a pole. The
place is on the complex algebraic surface. No endpoint of the
physical arclength variable is assumed. Both degree-two and
degree-three transport, with both phases, are allowed throughout.

This is the review entry point for the whole bounded case.
It combines [the ordinary shift](first_surface.md) and
[Proposition Z](zero_shift.md) using one section. It requires
neither the separate [cubic theorem](theorem.md), nor the
quadratic-first or dimension-three conclusions of any lane.
The [pole comparison at degree three](zero_angle.md#a-pole-of-degree-three)
is the repair after the initial audit. Keep Z open in downstream
uses until independently reviewed.

## Inputs and notation

* [X152 S, part 1](../X152/transcendental.md) gives independence
  of $k$ and the clock, a divergent $p$ and the signed direction
  in the bounded case. [X152 U](../X152/signed.md) supplies
  its §1 equations at both shifts and the complete list at the
  ordinary shift only. The [X152 review](../X152/REVIEW.md)
  includes the four reduced forced rows $Q,C,M,N_{43}$ and
  the second-pair transfer. We use the sign $j$ of U, opposite
  to the letter in S.
* Use the base polar field, signed lift and grading construction
  of [X153 S](../X153/boundary.md) and the first two comparisons
  of [X153 F](../X153/fast.md#jet-comparison). We change the field
  for **both** earlier pairs. The only matching result needed
  is [X160's algebraic lemma](../X160/continuation.md) inside
  [the final scale](zero_scale.md). These inputs have
  [X153](../X153/REVIEW.md) and [X160](../X160/REVIEW.md) reviews.
* X159 inspired the projections, a weighted membership target
  and the fast-clock combination. The necessary computations
  here include the first pair. No conclusion about the
  quadratic-first problem is an input.

Take $D\log\xi=In$ with $I^2=-1$ chosen for the growing clock,
$h=1/\xi$. At the other endpoint invert $\xi$ and change $I$.
The powers of $\xi$ and the clock in S give the same finite
extension problem. Equivalently the real Taylor structure
conjugates $u=\exp(i l/g)$ to its inverse, fixes the real data
and carries each place at zero to one at infinity. By reality
the growing first amplitude is nonzero at either end. Use
$$
\begin{gathered}
 X=-n\sigma,\quad K=k^2,\quad p=D\log k+X,\quad T=\tau-I_2+n/K,
 \quad G=p^2+T^2,\quad \alpha=DG/(2G),\quad \beta=(pDT-TDp)/G,\\
 r=1/p,\quad\ell=1/K,\quad Y=K/G,\quad t=jrT,\quad j^2=-1,\quad
 a=r\alpha,\quad b=-jr\beta,\quad s=-jr^2D\beta,\quad
 \lambda=a-bt,\quad\delta=rD .
\end{gathered}
$$
Here $\beta$ is a polar rate, separate from the disk covariant.
The first and second cosine-sine pairs are
$(a_++a_-,-I(a_+-a_-))$ and $(I(d_+-d_-),d_++d_-)$,
where $a_\pm=A_\pm\xi^{\pm1}$ and $d_\pm=D_\pm\xi^{\pm2}$.
Keep $X,h$ and the four products of [the projected chart](zero_chart.md)
$$
 \Lambda=X/n+I,\quad
 (F,B)=(j\Lambda,\ell)rY a_+,\qquad
 (U,V)=(\Lambda,j\ell)r^3Y d_+ .
$$
All closures are images of the original regular open set.
They are surfaces since they retain $K$ and $h$ rationally.
The pole of $p$ justifies the chart. Also $G\ne0$ in the
field by reality. Where a reciprocal chart replaces $h$ or
$\ell$, both are recovered by the displayed identities there.

## Proof in five steps

1. **Reach a fixed point or the singular scale.** The residue
   of $X$ is $s_0+jn/K$ with $t\to1$. If $s_0\ne-In$, use U
   and just [the limits in I](early.md#from-u-to-four-fixed-point-types),
   treating $s_0$ as a scalar. At $K=\infty$ on that residue
   curve $X=s_0$, $B=V=0$, and the point is $E_*,P$ or $B_\nu$.
   If $s_0=-In$, use [the classification and table](zero_shift.md).
   This adds $D_4,D_8(y)$ and entry 1 of step 5. In either case
   the fixed points have $h=r=\ell=0$.
2. **Two general facts.** Use [the projected rows and positive
   curves](zero_chart.md) for all these points. In the ordinary
   case $\Lambda$ is a unit so $B=V=0$ everywhere on the section
   with this $X$, and [I, equations (1)–(2)](early.md#two-scalar-coordinates-suffice-on-the-section)
   give the same field and rows there. Only $R=H=0$ is needed,
   where $H=(\delta+2a+5\lambda)N$ and $N$ omits the direct
   cubic. In *both* cases exclude the fast point by
   [the clock comparison](first_surface.md#at-the-fast-point-the-clock-cannot-tend-to-either-endpoint).
   In all uses $B,V$ and their decaying counterparts vanish
   and $h=0$. These coordinates extend to the needed limits,
   including in the reciprocal charts. Thus the stronger
   dimension-three logarithmic comparison in I can be skipped.
3. **When $B=0$ on the positive curve**, use
   [the two series tests](zero_chart.md#departures-with-b0).
   For $V\ne0$ the clock gives $F=N=0$ and the only remaining
   graph reaches $Q_*$ with no departure. For $V=0$ use the
   [coefficients and graphs](first_curves.md#exact-coefficient-tests)
   with the $H$ substitutions in the two series tests. This
   excludes $E_*,B_\nu$ and handles the additional point at
   $t=i$. Follow the remaining conic to a pole of $F$.
   [The two reciprocal charts](zero_reciprocal.md) give the
   rules for both shifts. Inside them use the finite-angle
   calculations of [I](first_reciprocal.md#regular-equations-and-the-first-departures)
   and equations (11) onward in [the infinite-angle calculation](first_horizon.md#the-first-chart).
   At zero angle use the divisor in the reciprocal charts.
   This exhausts the ordinary shift.
4. **When $B$ is nonzero generically**, only the exceptional
   shift is possible. Obtain a new Euler variable on the
   [section divisor](zero_angle.md#an-euler-variable-on-the-curve).
   [Moving angles](zero_angle.md) are impossible. Thus $t=1$
   at every remaining curve through the original points. The
   [constant-angle calculation](zero_stationary.md) excludes
   $D_4,D_8(y)$ using a new positive departure, and leaves
   only the $B=2Y$ curve at $P$. This step is independent
   of step 5, including the exclusion when $g=o(K)$ at zero.
5. **The two entries into the singular scale** now give the
   [same matching problem](zero_scale.md). The endpoint at
   exponent $1/2$ rules out either a quadratic or an index-three
   cubic. Otherwise the first correction at $2/3$ requires
   incompatible velocity multipliers. This finishes the proof.

## Exact checks

The [joint Laurent substitution](shift_audit.py) is a short
second check of the two most sensitive changes of variables.
It verifies the reduced representatives against X160's complex
disk, both signed projections and the 68 first-correction
coefficients. [Output](shift_audit.txt). At the fast point the
[free Taylor check](first_surface.md#direct-free-coefficient-check)
uses the same exporter and verifies the whole comparison at
once. [angle_audit.py](angle_audit.py) verifies the pole matrix
again by a different substitution. These are internal checks.
For just the repaired pole run

~~~sh
PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X158 swarm/X158/shift_pole.py
PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X158 swarm/X158/angle_audit.py
~~~

The [full serial replay](replay.sh) compares the list in
[I](early.md#proof-organization-and-replay), then
[first_clock.py](first_clock.py), [Z](zero_shift.md#replay) and
the checks fast_audit and angle_audit with
[the 24 checked-in transcripts](replay_bounded.txt).
The [comparison](replay.py) retains every polynomial and
solver input digest and drops run times and peak memory.
Run from the repository root.

~~~sh
bash swarm/X158/replay.sh bounded
~~~

The rational rank tests use modular arithmetic only to choose
columns. All membership decisions use characteristic zero.
