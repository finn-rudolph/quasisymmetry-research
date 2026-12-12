# X146 · Can either Jacobi vacuum field have a QS torus?

Round 21, S5 lane 7. Read `rules/COMMON.md` and `rules/LANE.md`. Use the angular
definition in [OPEN_QUESTIONS.md §2](../../OPEN_QUESTIONS.md). X141 has a resonant
one-torus example. The transverse case, a QS shell (2.a) and two distinct nested
QS tori of one field (2.b) remain targets.

## Problem

For the two undeformed Jacobi profile families in
[Sengupta et al.](../../refs/vacuum_nested_surfaces.tex), can **any one** interior
regular torus have nonconstant strength in exact Boozer form? Cover both the
paraboloidal and ellipsoidal maps, all admissible parameters and all regular
levels in the paper's chart around its stated axis. Distinguish two questions.

* Does any leaf of the displayed foliation work, even at an isolated radius?
* Does the same physical field admit a different smooth nested filling with a
  QS leaf in that regular region? Include closed-line fields. Specify the axis
  and domain covered by any exclusion.

For a positive result verify the actual field breaks every continuous rotational
symmetry, regular force balance and nesting through the axis, continuation past
the leaf, and the full angular test. If one leaf works, look for another in
the same filling, allowing different helicities first, then the same helicity.

## Starting point

* The paper, lines 113–131 and 250–339, gives the potential, label, maps,
  metric, periods and example parameters. Use its regular charts with
  $|x|,|y|<K$. Its profile repetition count $N_f$ is unrelated to the QS
  helicity. Graph facts 796115d9 and 2e5d241d
  ([X72 §8](../X72/lane/result.md)) use nonconstant **axial** strength to
  obstruct a finite two-term condition throughout the displayed filling.
  This leaves a single positive radius open.
* [S5](../../rounds/R21/strategy/strategy.tex), lines 57–93, 354–407 and
  883–884. Put $F=|\mathbf B|^2$, $G=\mathbf B\cdot\nabla F$. For a regular
  label $s$, transverse QS requires
  $(\mathbf B\times\nabla s)\cdot\nabla F=C\,G$ with one constant $C$ on the
  torus, including $C=0$. Parallel resonance requires $G=0$ throughout the
  torus and counts under §2 even though finite $C$ fails for varying $F$.
* [First test](BRIEF_NOTES.md). The real sections suggest that **any**
  compact invariant torus with $G=0$ requires $N_f=1$ and a phase aligned
  with a reflection of the metric. These exceptional fields have identity
  return. Check this argument.

## Wanted

Reconstruct the field, metric, section and flux from the original formulas.
Independently audit S5's proposed continuation along one level and the common
pole obstruction. Check especially the ellipsoidal strip, possible zeros of
metric factors and the parallel case. Include high-precision checks on the
paper's examples. Give the precise range of any theorem.

Push the result to the field itself. Dense irrational levels constrain every
other smooth first integral. Justify the transform hypotheses where used.
On constant rational intervals examine the actual return on a section and the
periods and strength profiles of its closed lines. A transverse symmetry must
transport entire profiles up to phase. Changing the label may change the
transverse test. Determine which closed-line exceptions still allow a QS
torus, or isolate the exact remaining condition on a section curve.

An exclusion for all fillings removes these fields from 2.a and 2.b at every
regular radius covered. An exclusion for the displayed leaves alone can leave
other fillings on rational intervals. If a continuation or return argument
breaks, identify the surviving parameters, levels or curves and the failed
step. Sampled shear or a surviving necessary condition cannot settle existence.

## Setup

Main repository, branch `swarm`. Codex `gpt-6.3-astra`, effort xhigh. Cores 12–15,
1 GB locally via `SW_MEM_GB=1 swarm/sw run X146`. Cluster available under
`rules/LANE.md`. Time limit 4 h from launch.

Started 2026-12-12 16:45:02 workstation time. Finish by 20:45:02.
