# X149 · Can a filled vacuum have one transverse quasi-poloidal torus?

Round 21, S5 lane 10. Read `rules/COMMON.md` and `rules/LANE.md`.
Use [OPEN_QUESTIONS.md §2](../../OPEN_QUESTIONS.md). Seek a vacuum field
with nonconstant quasi-poloidal (QP) strength on one regular interior
torus. The field itself must be non-axisymmetric, smooth and nonvanishing
throughout a Euclidean solid torus, with a smooth closed axis and nested
flux tori up to and beyond the selected leaf. Constant pressure suffices.

## Starting point

In a filled vacuum normalize the circulation to $2\pi$, write
$B=\nabla\chi$, $F=|B|^2$. The QP target on the selected torus is
$F=f(\chi)$ with $f$ nonconstant and periodic. This gives $(M,N)=(0,1)$
up to sign, a transverse symmetry with finite $C=0$, and geodesic
magnetic lines on that surface. Verify the Boozer coordinates and the
field-only asymmetry for any example.

* [S5 lines 668–687 and 892–893](../../rounds/R21/strategy/strategy.tex#L668)
  suggests reversible harmonic potentials
  $\chi=\phi+\sum h_k(R,z)\sin(k\phi)$ on a neighborhood of a swept disk.
  Positive angular velocity and reflection give identity return provided
  all the trajectories exist in the chart. This supplies the filling
  and a common origin for the even profiles in potential angle.
  See [X141 §§8–9](../X141/proof.md#L391) and graph d67d502a.
  X141's resonant QA examples have $B\cdot\nabla F=0$ on the leaf
  and fail finite two-term QS.
* In this one-turn class, on a QP contour the magnetic time period
  $T=\int_0^{2\pi}F^{-1}\,d\chi$ must be constant. Such a closed contour
  requires a critical point inside. This excludes the small perturbations
  in X141 for each fixed reference. Equal periods alone leave the
  **entire waveform** to match at the same $\chi$ on all lines.
* [First test](BRIEF_NOTES.md) gives a reversible family with closed
  period contours and an exact common waveform in the straight limit.
  A proposed stress identity obstructs weak modulation in a range that
  already passes the period test. Check it and investigate whether the
  obstruction persists at finite modulation or can be overcome.

## Wanted

Seek an exact example away from the small class, or a rigorous obstruction
covering fields where the period test is inconclusive. The scaled family
in the notes and the harmonic or exterior-source search in S5 are possible
starts. A stronger identity for general vacuum fillings would matter even
if the reversible search fails. A restriction proved only for cyclic
thin tubes leaves other reversible fields and general vacuum dynamics open.

For numerical evidence track the disk and its collar, positivity, profile
variation, and discrepancies at fixed potential angle under independent
refinement. Distinguish a branch with a residual and an inverse worth
validating from a limit of shrinking contours, vanishing modulation or
vanishing curvature. State the scope of any negative result and the
surviving regimes. If one leaf works, look for another in the same field.

## Setup

Main repository, branch `swarm`. Codex `gpt-6.3-astra`, effort xhigh. Cores 8–11,
2 GB locally via `SW_MEM_GB=2 swarm/sw run X149`. Cluster available under
`rules/LANE.md`. Time limit 4 h from launch.

Started 2026-12-12 17:38 workstation time. Finish by 21:38.
