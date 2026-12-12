# X143 · Can changing the analytic pressure series make one torus QS?

Round 21, S5 lane 5. Read `rules/COMMON.md` and `rules/LANE.md`. The target is
[Question 2](../../OPEN_QUESTIONS.md#2-can-a-non-axisymmetric-equilibrium-be-exactly-quasisymmetric-on-one-flux-surface).
Discrete rotations are allowed. The field itself must break continuous axial symmetry.

## Problem

In the de Lacy–Sato closed-line construction keep the circular axis and first transverse
coefficient fixed. Write $y_1+i y_2=r e^{i\alpha}$ for the line label, $t$ for magnetic
time of period $2\pi$, and $\zeta=a_1+i a_2=r e^{i(2t+\alpha)}$. Thus $X_0=e_R$,
$X_1=a_1e_R-a_2e_\phi+a_2e_z$, $B\circ X=X_t$ and the volume Jacobian is one.
Starting at the axisymmetric member, vary the physical harmonic data

$$
H_N=\nabla_a\Re\left[\frac{g_N(t)}{N+1}\zeta^{N+1}\right],\qquad N\ge2.
$$

Can one regular pressure level $p=-2r_0^2$, $r_0>0$, have nonconstant strength in
exact Boozer form? The equilibrium must extend smoothly to the axis and past the selected
level, with nested tori in between. The level may move with the data. Remove relabelings,
time-origin changes and rigid motions when identifying a physical deformation.

## What is known

- [De Lacy and Sato](https://arxiv.org/pdf/2611.16688), Lemma 2.1, Definition 2.2,
  Remark 3.2 and Appendix A give the reduced equilibrium equations, recursion, gauge and
  first coefficients. Their convergence theorem covers their specified family. New data
  need their own justification.
- [S5](../../rounds/R21/strategy/strategy.tex), lines 58–93, 326–336, 823–850 and
  877–878, gives the one-leaf test and the proposed calculation. With volume density
  normalized to depend only on the level, put $F=|X_t|^2$ and $A=X_t\cdot X_\alpha$
  on the actual torus. Transverse QS requires a periodic $v(\alpha)$ satisfying
  $$F_\alpha+vF_t=0,\qquad A+vF=\text{constant}.$$
  The second condition tests label dependence even when the first holds. The parallel
  case would make the strength constant on a regular pressure leaf.
- [Checked first test](BRIEF_REVIEW.md) and [pilot code](brief/dls_lin.py).
  The published family at fixed $0<\epsilon\le1$ fails QS on all sufficiently small
  positive levels of $-p$ by the winding of harmonics two and nine. At $\epsilon=0$
  the odd-sector linear test reduces to $\delta F=0$. Even sectors allow time averages,
  contour motion and phase corrections. The odd-sector matrix ranks and coefficient
  growth are numerical observations. They settle neither the even problem nor
  invertibility at a selected radius.

## Wanted

Use exact Laurent polynomials to reproduce the ninth harmonic independently from the
field and compute the physical trace responses through degrees 6–10 for a fixed pair of
even input frequencies and an axisymmetric control. Frequencies 2 and 4 with both signs
are one useful choice. Include all generated harmonics. Account for the pressure contour
through one degree beyond the strength order, label density, phase, winding and both
equations above. Time frequencies $0,\pm2$ need particular care.

Aim for a proof that a lowest harmonic is unavoidable for a specified nontrivial class,
or a symmetry-breaking kernel with control of the tail, first compatibility conditions
and radius estimates for continuation. Distinguish failure at all sufficiently small
radii for each fixed input from an exclusion uniform over adjustable inputs at one
chosen radius. A finite matrix alone cannot settle the latter. For a candidate example
verify convergence, embedding, equilibrium, the full QS trace and field-only symmetry.
Try a second distinct radius in the same field (2.b) only if a physical kernel survives
the first trace.

An obstruction would identify which inputs must change to evade it. Untested modes,
isolated radii, other axis data or equilibria away from this branch may still work.
If the calculation stalls, identify the first undetermined compatibility condition or
missing estimate and the freedom it leaves. A surviving linear direction gives a
candidate for continuation. Only an actual equilibrium answers Question 2 positively.

## Setup

Main repository, branch `swarm`. Codex `gpt-6.3-astra`, effort xhigh. Cores 12–15,
3 GB on the workstation via `swarm/sw run X143`. Cluster available under
`rules/LANE.md`. Time limit 4 h from launch.

Started 2026-12-12 15:19 workstation time. Finish by 19:19.
