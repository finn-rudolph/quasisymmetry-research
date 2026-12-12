# X144 · A transverse quasi-helical torus in a filled equilibrium

Read `rules/COMMON.md` and `rules/LANE.md`. The target is [Question 2](../../OPEN_QUESTIONS.md)
with the additional conditions below. Discrete symmetries are allowed.

## Problem

Construct a smooth, nonvanishing, scalar-pressure Euclidean MHD equilibrium with a
closed magnetic axis and nested regular flux tori filling the punctured tube.
The **field itself** must break rotations about every line. At one **interior**
regular torus require a nonconstant strength profile $b(M\vartheta_B-N\varphi_B)$
in surface Boozer angles, with coprime $(M,N)$.

Prioritize **transverse QS**, $M\iota-N\ne0$, ideally with **genuine QH**,
$MN\ne0$. Either advance is useful on its own. Report resonance separately.
Use the positively linking meridian and the oriented longitude of linking number
zero with the core, transported through the nested tube. Compute the periods,
helicity and transform in that marking. A shear of the angles cannot convert
QA into a QH example. Non-resonance here concerns the QS phase along the field.
The transform itself may be rational and every line may close.

## A starting point

Try constant pressure and allow a current parallel to the field. In coordinates
$(t,y_1,y_2)$ on a circle of period $2\pi$ times a disk, put $h=|X_t|^2$.
Seek a smooth embedding with

$$
\det(X_t,X_{y_1},X_{y_2})=h,\qquad
X_t\cdot d_y X=h\,\beta(y),\qquad B\circ X=X_t/h .
$$

Here $\beta$ is a disk one-form, free to vary. These equations give
$X^* B^\flat=dt+\beta$, $\operatorname{div} B=0$ and
$\operatorname{curl} B=(\partial_1\beta_2-\partial_2\beta_1)B$.
Thus $t$ measures the integral of $B^\flat$ along a line. The magnetic time
element is $h\,dt$. The return and the filling are built in **if** the bulk
equations have an embedded solution on a disk extending past the test circle.

Write $y=r(\cos\alpha,\sin\alpha)$, $s=r^2/2$. On a circle let
$I=\langle\beta_\alpha\rangle_\alpha$ and
$\chi=t+f(\alpha)$ with $f'=\beta_\alpha-I$. Then
$B=\nabla s\times\nabla\alpha$ and $B^\flat|_S=d\chi+I\,d\alpha$.
For an integer $m$ and physical winding $\iota$ of a field line,
$(\vartheta_B,\varphi_B)=(\alpha+\iota\chi,\chi)$ are marked Boozer angles.
The exact one-leaf target in this chart is

$$
h(r_0,\alpha,t)=H(\alpha+m\chi),\qquad H>0\ \text{nonconstant}.
$$

This gives $(M,N)=(1,\iota-m)$ and $M\iota-N=m$. At $m\ne0$ the
generator $\partial_\chi-m\partial_\alpha$ in $(\chi,\alpha)$ has
$B\times u=m\nabla s$ and $B\cdot u=1-mI$. At $m=0$ it is parallel and
there is no finite two-term coefficient. Equality of individual waveform
amplitudes alone does not suffice.

## What is known

- [The first test](BRIEF_NOTES.md) gives an explicit nonplanar core of Frenet
  linking $5$. A periodic first derivative of $X$ at the axis solves the
  leading bulk and strength conditions for $m=1$, with $\iota=6$ and
  $(M,N)=(1,5)$. It also admits $m=0$ with $\iota=5$. The test is an
  internally checked argument. Check it independently before using it.
  It gives neither an exact filling nor QS at any positive radius.
- [X141 §8](../X141/proof.md) realizes resonant QA in a filled vacuum.
  Its small reflection class excludes transverse QS by the magnetic period
  test in [X72 §5](../X72/lane/result.md). [X142](../X142/result.md)
  illustrates why a linear kernel can fail at the forced next harmonic.
  [X143](../X143/result.md) excludes a single sufficiently small transverse
  pressure leaf for specified inputs with fixed circular leading data.
  Its [trace analysis](../X143/calculation.md) uses magnetic time and
  pressure contours. Here the period can vary between lines and pressure
  does not prescribe the contours.
- For the general one-leaf coframe test see
  [S5 §1](../../rounds/R21/strategy/strategy.tex) lines 58–94.
  No normal derivative of QS is assumed.

## Wanted

Aim for an exact example, by this route or a better one. The selected radius,
shape of the section, axis and bulk data may be adjusted together. In particular
a constant-speed core in the limiting test need not have constant speed at a
positive design radius. An obstruction to QS throughout a tube does not settle
the trace problem.

For an example prove smooth existence, injectivity, equilibrium, a regular
axis and filling through an exterior collar, field-only asymmetry, the full
angular trace and its variation. Supply a reproducible check. If exact
construction stalls, locate the first real compatibility condition or missing
estimate. An exact obstruction with its surviving freedoms, or a converged
equilibrium with controlled trace errors and a continuation criterion, would
help. Distinguish a fixed-field exclusion near the axis from one uniform over
adjustable data. Separate finite jets and numerical evidence from proofs.

Success at $m=1$ on the proposed branch would meet both targets even with
closed field lines. Success at $m=0$ would give resonant QH alone. A failure
for this core, frame or section still leaves other leading data, finite radii,
nonperiodic return and pressure equilibria open. State precisely what failed.

## Setup

Repository branch `swarm`, Codex `gpt-6.3-astra` (Astra), effort xhigh.
Cores 4–7, 3 GB locally via `swarm/sw run X144`. Cluster available under
`rules/LANE.md`. Four hours from launch.

Started 2026-12-12 16:37 workstation time. Finish by 20:37.
