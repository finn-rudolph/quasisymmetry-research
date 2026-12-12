# X150 · A transverse quasi-helical torus with magnetic shear

Read `rules/COMMON.md` and `rules/LANE.md`. This is the user's follow-up to
[X144](../X144/result.md) on [Question 2](../../OPEN_QUESTIONS.md).

## Problem

Find a smooth nonvanishing scalar-pressure MHD equilibrium in a Euclidean
solid torus, with exact force balance and solenoidality through a closed
magnetic axis and nested regular flux tori filling the punctured tube.
The field itself must break rotations about every line. Pressure is free.
On **one and the same interior regular torus** require

$$
|\mathbf B|=H(M\vartheta_B-N\varphi_B),\qquad
MN\ne0,\qquad M\iota-N\ne0,\qquad
\frac{d\iota}{d\psi}\ne0 .
$$

Here $H$ is nonconstant and $2\pi$-periodic, $(M,N)$ is primitive and
$\psi$ is a regular flux label. Mark the Boozer angles by the positively
linking meridian and oriented zero-linking longitude transported from the
core. The transform may be rational. Non-resonance refers to the phase.
No QS condition is imposed on neighboring tori.

## Starting point

[X144's shear results](../X144/result.md#shear-follow-up) were accepted
within the [stated hypotheses](../X144/REVIEW.md#errors-and-overstatements).
The two exact transverse QH constructions have constant transform. Changing
the phase passes a first shear compatibility test. The sheared realization
in [flat.md](../X144/flat.md) still has a force error off the leaf, invisible
to every radial jet there. [resonances.md](../X144/resonances.md) explains
the missing conditions at finite shear and the homogeneous cylinder test.

One promising route is the **forced** crossing in
[bending-series.md §§1–3](../X144/bending-series.md). At fixed nonzero
shear the spectrum encounters $n+j b(r)=0$ even if the prescribed QH
wave never does. [The hand test](BRIEF_NOTES.md) puts the first mixed
harmonic at a simple crossing at the design radius, with a nonzero
first-order wave response. It gives a local scalar test for the full
second-order forcing and Boozer trace. Check any identities you use.
Keep the first-order change of Boozer angles in that test. At a
multiple crossing the scalar value test alone may be insufficient.
The profiles, phase, location of the crossing and route are open.

[X148's pressure construction](../X148/helical.md) is a separate CLAIM
for transverse QH with a nonzero pressure gradient and zero shear. Check
any part you use. Track pressure gradient and magnetic shear separately.

## Wanted

Aim for an exact example or a proof of impossibility. For an example
establish smooth existence and embedding through an exterior collar,
the equilibrium and filling, field-only asymmetry, the marked periods,
full angular trace and shear. Give a reproducible check. This would
answer the strengthened one-leaf question while leaving QS on an
interval open.

If the full problem resists, seek a rigorous obstruction for a meaningful
family, or a way to meet the actual forced conditions at nonzero shear.
Identify which adjustable data affect the obstruction and what remains
possible. A failure on the proposed branch could leave other pitch and
pressure profiles, off-surface crossings and different geometries open.
Separate any perturbative exclusions from conclusions about a fixed
curved equilibrium. Further formal orders avoiding the crossings or a
force error flat on the torus leave the central issue unresolved.

## Setup

Repository branch `swarm`, Astra `gpt-6.3-astra`, effort xhigh.
Cores 4–7, 3 GB locally via `swarm/sw run X150`. Cluster available
under `rules/LANE.md`. Four hours from launch.

Started 2026-12-12 18:05 workstation time. Finish by 22:05.
