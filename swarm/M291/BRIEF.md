# M291 · An explicit constant for the fourth-order vacuum barrier to quasisymmetry

Read `rules/COMMON.md` and `rules/LANE.md`. This lane is outside the aim of round R25; the user asked for it
(20 Dec): "we had some quantitative statement about a barrier to quasisymmetry, but the constant was unknown. … it
would be interesting to make that constant explicit and see whether it has implications on real-world stellarator
design."

## The problem

The statement is [cb049dac](../../knowledge/graph/cb049dac.md) (X166, ACCEPTED), proved in
[X166 tracing.md §§2–5, 7](../X166/tracing.md#2-what-it-takes-for-this-relaxation-to-give-a-nonzero-floor) and
[strength.md](../X166/strength.md). Its class: a curl-free, divergence-free field on an embedded normal tube of radius
$d$ about a closed field line (the axis) of length in $[L_-,L_+]$, with $b_-\le|\mathbf B|\le b_+$ on the tube, and
linear return trace $\tau=2\cos 2\pi\iota_0$ in a compact subset $T$ of $(-2,2)\setminus\{-1\}$. On three regular
invariant tori at enclosed fluxes $2\pi\psi_i=\pi a^2t_i$ inside the radius-$Ca$ tube,
$$
\max_i E_{1,N_i}(\psi_i)\ \ge\ C_1a^4\qquad(0<a<a_0),\qquad
E_{M,N}=\frac{\|(N\partial_\theta+M\partial_\phi)(1/|\mathbf B|)\|_2}{\|1/|\mathbf B|\|_2}
$$
in Boozer angles, for all integers $N_i$. A filled core has the same order for the volume RMS (tracing.md (3) and B).
**The constants $a_0$, $C_1$ are nonconstructive** (compactness, tracing.md lines 136, 189). Wanted:

1. **Explicit constants.** An explicit $C_1$ and onset radius $a_0$ as functions of $(L_\pm,d,b_\pm,T,C,t_i)$, or of a
   smaller, named set of parameters on a subclass you choose (for example a lower bound on $|\iota_0-N|$ or on
   axis curvature, a bound on torsion, stellarator symmetry). An inequality $E\ge c\,a^4-C'a^5$ with explicit $c$ and
   $C'$ is just as good. Say which steps of the proof you made effective and which you replaced. The filled-core
   (volume) version or the one-torus bound for a fixed field (tracing.md §7, (11)) may be the easier first target.
2. **Which parameters the constant must depend on, and how.** By [365e972e](../../knowledge/graph/365e972e.md) the
   constant must vanish as $w_0=\iota_0-N\to0$: circular zero-transform vacuum fields break symmetry at any late
   degree. The trace exclusions at $\tau=-2,-1$ ($\iota_0\equiv\tfrac12,\pm\tfrac13$) enter only through the
   field-line method (tracing.md line 97); the jet theorem needs only $w_0\ne0$ in vacuum. Decide whether $C_1$
   really degenerates there, and give rates where it does. Note that $w_0$ uses $N$ itself, the trace uses
   $\iota_0 \bmod 1$.
3. **The true constant, numerically.** The best constant for a class is an infimum over fields of the leading
   coefficient of $E$ (degree at most four). Estimate it, for example as a near-axis minimization of the degree-4
   vacuum residual over axis shapes and free near-axis data at fixed $\iota_0$, nfp, helicity and aspect ratio, and
   compare with the measured near-axis floor [358b7994](../../knowledge/graph/358b7994.md) (M13: non-symmetric
   $|\mathbf B|$ amplitude about $3\times10^{-5}\rho^4$ in one QA basin; a different statistic from $E$, convert it).
4. **Design consequences.** Compare with published vacuum QA and QH configurations: what the bound and the numerical
   constant predict at their aspect ratio, transform and field periods, against the residual they achieve. Say which
   design parameters (aspect ratio, $\iota_0$ and its distance to low-order rationals, $|\iota_0-N|$, nfp, axis
   curvature and torsion, mirror ratio, distance to the coils through $d$) move the floor, and whether any present
   or proposed design (compact low-aspect QA or QH in particular) sits near it.

Keep exact or rigorous statements, numerical estimates and design readings apart, each with its evidence level.

## What is known that the problem needs

- **The proof chain.** (A) on one elliptic, nonresonant orbit the fitted residual has a nonzero transverse
  coefficient of degree at most four; it rests on the particular vacuum P5 classification
  ([3a5e47e5](../../knowledge/graph/3a5e47e5.md), [X164 vacuum.md](../X164/vacuum.md)): P5 forces constant curvature,
  torsion and tilt, a closed such curve is a planar circle, contradicting $I=0$, $n\ne0$
  ([X166 core.md (1)](../X166/core.md)). (B) compactness gives the uniform constant; (C) three tori, by limiting
  ellipses. Referee check of the uniform argument: [X166 REVIEW, "Independent check of the uniform vacuum
  argument"](../X166/REVIEW.md#independent-check-of-the-uniform-vacuum-argument). The two compactness steps and the
  P5 step are what an explicit constant must replace; harmonic estimates on the tube are already explicit in
  principle.
- **Two tori are open** ([1a143520](../../knowledge/graph/1a143520.md)); do not rely on two.
- **The pointwise jet version** [365e972e](../../knowledge/graph/365e972e.md): $E=o(r^4)$ with $w_0\ne0$ is impossible
  in vacuum; at $w_0=0$ the late-breaking examples ([X166 core.md §6](../X166/core.md)).
- **Near-axis numerics.** M13's floors ([M13 result](../M13/result.md)) and the fourth-order floor
  $0.10\,\epsilon^2$ in axis non-circularity on one P2 family ([P2 near_axis2.md §4](../P2/near_axis2.md); a
  residual of the near-axis equations, not $E$). Reconcile the second with a uniform positive $C_1$: either the
  family leaves the class (vacuum, trace margin) or the statistics differ.
- **First test (this brief).** [brief/escale.py](brief/escale.py), [brief/escale.txt](brief/escale.txt): $E_{1,N}(s)$ on
  the public Boozer files of [M182](../M182/data.py). Precise QA (Landreman–Paul, vacuum, aspect 6, nfp 2,
  $\iota\approx0.42$): $E\approx2\times10^{-4}$, nearly flat in $s$, including next to the axis, with a dip near
  $s=0.4$; $E/s^2\ge1.3\times10^{-4}$. It is far from the asymptotic $a^4$ regime. NCSX (finite $\beta$, outside the
  vacuum class) $E\sim4\times10^{-3}$ to $0.15$. Float64, Boozer data near the axis unvalidated.
- **Data.** Public wout and boozmn files in `swarm/M182/scratch/public/` (precise QA, QA and QH reactor scale, QH
  $\beta=5\%$, HSX, NCSX, Landreman–Sengupta 5.3/5.4); reader and VMEC→Boozer transform in
  [M182 data.py](../M182/data.py). pyQSC, simsopt and booz_xform are not installed; ask the orchestrator if you need
  them.

## What we learn

**If it works.** An explicit, design-readable floor $E\ge c(\text{parameters})\,(a/L)^4$ below an explicit radius, and
a numerical estimate of how far it is from the true constant. Either it constrains some design regime (name it), or
it does not, and then the residual of present designs is set by choices, not by this barrier. Both are answers to
the user's question. Where a counterexample to the exact problem could still live is unchanged: this is a vacuum,
small-radius, nonresonant statement; pressure, $w_0=0$, isolated single tori and finite radius remain where they were.

**If it fails.** Name the step that resists an effective version (most likely the P5 gap: a quantitative form of
"small P5 residual forces nearly constant curvature and torsion"), and give the best explicit statement on a
subclass.

## Setup

Opus 5.5, max effort, in the repository (main checkout). Cores 12–13, at most 3 GB locally
(`SW_MEM_GB=3 swarm/sw run M291 ...`). The cluster is available under `rules/LANE.md`. Four hours from launch; the
orchestrator adds the start time. Write `result.md`: the statements with hypotheses and evidence levels, the
parameter dependence, a table comparing designs, and what remains open.

## Reading

[cb049dac](../../knowledge/graph/cb049dac.md), [365e972e](../../knowledge/graph/365e972e.md),
[358b7994](../../knowledge/graph/358b7994.md); [X166 tracing.md](../X166/tracing.md) §§2–7,
[strength.md](../X166/strength.md), [core.md](../X166/core.md) §§1, 6; the X166 REVIEW verdicts 5, 9, 11 and its
open question 2; [X164 vacuum.md](../X164/vacuum.md) (particular P5 ending).
