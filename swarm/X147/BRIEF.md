# X147 · Can the ellipsoidal force-free family have even one QS torus?

Round 21, S5 lane 8. Read `rules/COMMON.md` and `rules/LANE.md`. Use the
angular definition in [OPEN_QUESTIONS.md §2](../../OPEN_QUESTIONS.md).
[X141 §8](../X141/proof.md) gives a resonant vacuum example. Transverse QS
on one torus, a shell (2.a) and two distinct nested QS tori (2.b) remain open.

## Problem

Test the constant nonzero curl eigenvalue family of
[Sengupta, Bhattacharjee, Klotz and Brown, (2)–(5), Fig. 1](https://arxiv.org/pdf/2611.31603#page=2).
Can **any** regular interior torus have nonconstant strength depending on
one primitive Boozer angle combination? Include the closed lines at $q=1$
in E1. Cover the component about the stated axis, all admissible parameters
and at least the guaranteed range $0<\psi<\psi_*$. Distinguish the displayed
levels from possible other smooth nested fillings of the same field.

## Starting point

The Letter gives the separated ansatz but defers details to its ref. 38.
Reconstruct the phase primitives and weight from the actual field equations.
Check orientation, periods, normalization, curl, divergence and tangency.
The [vacuum paper's map](../../refs/vacuum_nested_surfaces.tex#L272) supplies
the geometry. Graph facts 796115d9 and 2e5d241d concern the earlier
**vacuum** fields. [S5](../../rounds/R21/strategy/strategy.tex#L409), lines
409–460, proposes a reconstruction and an exclusion by analytic continuation
along a single level. Check both independently. If the reconstruction differs,
identify which field solves the equations and exactly what the Letter fixes.

For $F=|\mathbf B|^2$, $G=\mathbf B\cdot\nabla F$, transverse QS on a regular
leaf of a label $s$ requires
$(\mathbf B\times\nabla s)\cdot\nabla F=C\,G$ for a single constant $C$,
including zero. Parallel resonance requires $G=0$ throughout the torus and
counts under §2 even when no finite $C$ works. See [S5 lines 58–80](../../rounds/R21/strategy/strategy.tex#L58).
No normal derivative of QS is available.

## Wanted

Give an exact decision on the displayed surfaces independent of shear.
Check the real component, continuation path, possible singularities and leading
terms if using S5. Use E1 as a control with $m_g=1/2$, $(R_0,S_0)=(0.9,0.5)$,
$a=b=1$, $\lambda=9/4$. Relate the reconstructed periods to (4) and the
crossing in (5), $q(0)<1<q(1/2)$. The quoted $\psi\simeq0.172$ is approximate.

Can other invariant tori evade this test? The [hand test](BRIEF_NOTES.md)
suggests that (4) forbids a constant safety factor on any interval. Audit
that argument or find another route. Explain how the return dynamics
constrain a different filling, including at an isolated rational level.
State the domain on which this conclusion holds.

An exclusion for all fillings would remove these fields from 2.a and 2.b
in that region. Other Beltrami fields, including constructions with variable
current parameter, remain separate. If a step fails, identify the surviving
parameters, levels or alternative tori and the missing condition. For a
positive answer verify the full angular profile, asymmetry of the field
itself, smooth nonvanishing equilibrium and nesting through the core and past
the leaf. Look for a second leaf in the same filling, allowing different
helicities first, then the same helicity.

## Setup

Main repository, branch `swarm`. Codex `gpt-6.3-astra`, effort xhigh. Cores 8–11,
2 GB locally via `SW_MEM_GB=2 swarm/sw run X147`. Cluster available under
`rules/LANE.md`. Time limit 4 h from launch.

Started 2026-12-12 17:09 workstation time. Finish by 21:09.
