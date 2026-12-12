# X145 · Can one regular torus be QS in the explicit pressure or López families?

Read [the common rules](../../rules/COMMON.md) and [lane rules](../../rules/LANE.md).
This is S5's lane 6 for [R21](../../rounds/R21/aim.md). The target is
[Question 2](../../OPEN_QUESTIONS.md) with a nonconstant Boozer profile on a
single interior torus. The field itself must break rotations about every line.
Discrete symmetries are allowed.

## Problem

Decide whether any member of the following families can meet that target,
allowing the parameters, radius and helicity to vary together.

1. **Pressure.** Cover all three [Issan et al. arbitrary-period
   families](../../refs/equilibria_arbitrary_field_periods.tex) (§2, both
   signs and all allowed integers), and the sheared equilibria of
   [Landreman](../../refs/analytic_3d_equilibrium.tex) and
   [Issan et al.](../../refs/equilibria_without_stellarator_symmetry.tex)
   (§3 of each, including arbitrary real phase). Test every regular pressure
   torus on the displayed branches surrounding the axis, including rational
   transforms. Include the stretched integer-transform families of the same
   papers as a short corollary of the known fourth harmonic.
2. **Vacuum.** For the [López construction](../../refs/vacuum_closed_line_field.tex)
   take a global nonzero simple-root branch
   $$
   (1-z^2,i(1+z^2),2z)\cdot X=g(z),\qquad \mathbf B=\nabla\arg z.
   $$
   For polynomial $g$, decide whether **any** compact regular invariant
   torus can qualify, allowing an arbitrary choice of axis and foliation.
   Account for low degrees and translations. Try to extend the conclusion
   to every $g$ holomorphic on a circular annulus containing the root
   values. The [first test](BRIEF_NOTES.md) suggests a way to handle
   unbounded Laurent support.

## What is known

- [X141 §8](../X141/proof.md) gives a filled resonant vacuum example for
  Question 2. A transverse example and an example with active pressure
  remain of interest. [X143](../X143/result.md) controls small pressure
  levels for specific analytic inputs. Here a single isolated level at a
  finite radius matters.
- Use the angular definition. With $F=|\mathbf B|^2$ and flux label
  $s$, distinguish the transverse equation
  $(\mathbf B\times\nabla s)\cdot\nabla F=C\,\mathbf B\cdot\nabla F$
  for one constant on the leaf from resonance
  $\mathbf B\cdot\nabla F=0$. Resonance forces constant $F$ on a
  single torus with $\nabla p\ne0$ by the period and circulation argument
  in S5 lines 84–88. Check that argument on the leaf itself. The proof
  cited in [bde114cd] assumes a region. Vacuum needs its own test.
  Transverse QS on closed lines gives a common waveform up to shifts
  [91e264cc]. See [S5 §1](../../rounds/R21/strategy/strategy.tex#L58)
  for the surface argument. No normal derivatives of QS are given.
- [2e5d241d, 796115d9] and [X72 §§6, 8](../X72/lane/result.md#L339)
  give the pressure Fourier powers and the sheared axis test. The former
  already settles the stretched circles. The varying slope in pressure
  and the axis test alone leave isolated radii open.
  [C7](../C7/harmonic_morphism_class.md) uses a region of line labels.
  [X72 §3](../X72/lane/result.md#L126) gives useful unrefereed formulas
  for the logarithmic potential.

Independently assess the [S5 proposals](../../rounds/R21/strategy/strategy.tex#L276)
at lines 276–324 and 338–353 from the field and coordinate definitions.
The proposed arguments use a rational identity at fixed pressure, two
complex sections of a single sheared torus and the highest harmonic of
$1/F$ in potential time. Check all real parameter ranges, signs, branch
continuations and possible cancellations. A plot or a check of one
foliation in vacuum cannot establish the exclusions.

## Wanted

Give exact theorems with domains and any exceptional loci explicit.
For a surviving locus, identify what remains of the full angular condition
there. For an example verify equilibrium, a smooth nonvanishing filled
core, nesting through the chosen level, field-only asymmetry and the
nonconstant marked Boozer profile, with a reproducible check.
Exclusions here would also rule out 2.a and 2.b in the covered families.
Other pressure constructions, other vacuum potentials and the separate
Jacobi families remain outside this test.

## Setup

Repository branch `swarm`, Codex `gpt-6.3-astra` (Astra), xhigh. Cores
8–11, 2 GB locally via `SW_MEM_GB=2 swarm/sw run X145`. Cluster available
under the lane rules. Four hours from launch.

Started 2026-12-12 16:44:59 workstation time. Finish by 20:44:59.
