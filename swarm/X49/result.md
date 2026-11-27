Last updated 2026-11-27 14:44 by X49

# X49 continuation result

**Step 1 did not pass the earlier-pole gate.** The divided-block method
extends the accepted corner exclusion, but several earlier-pole charts
still have positive-dimensional residue systems after further chain
steps. This is a failure of the tested cover. A surviving necessary
residue does not establish a characteristic-zero zero. The continuation
ran locally from 14:08 to 14:44. It stops at Step 1 under the re-gated brief.

The first-turn verdict was too broad. The referee accepted A1 through
the level-8 quotient and the original maximal single-pole chart in
1fe0eca7. This continuation starts from those accepted strata.
See [earlier.md](earlier.md) for the arguments and
[continuation/README.txt](continuation/README.txt) for commands and hashes.

## New exclusions at 65521

Each new exclusion has CLAIM grade pending referee review. Valuations
are at the (h,s) corner with g1 a unit.

| Exclusion | What decides it |
|---|---|
| Integral raw levels 3–6, with levels 7–8 arbitrary | Exact guarded projection P_7, its s=0 graph, and the full normal Jacobian on its linear residue sheet. The separate F4 kernel and face tests agree. |
| Integral raw levels 3–5 with z reducing to 0, with levels 6–8 arbitrary | P_6 gives the integral quotient of the nine graph differences by s. At the ten remaining centres, an exact number-algebra graph and full rank 14 force h=s=0. The finite rank is checked with FLINT and Singular. |
| Single k4v0 pole, all other raw coordinates through level 5 integral | Two charts cover arbitrary order and any h:s ratio, including mild poles. Successive divided differences allow comparisons first with a graph leaving one or two upper coordinates free and then with the exact s=0 graph. The terminal Jacobians are full, and ten F4 face controls pass in each chart. Levels 6–8 are unrestricted. |
| Only z is unbounded among the three core coordinates | All 37 three-weight initial systems are empty. The nonconstant units also pass msolve controls. |
| First raw pole at level 4 or 5 with its v4 coordinate of maximal pole order | All 35 and 21 cones respectively are empty from the appropriate exact high-level projection. Ties in the maximal pole order are included. |

## What kept the gate open

- **Integral through level 5, z reducing to 1/8.** The projection leaves
  30 algebraic centres, with rank 13 of 14 and an s tangent surviving
  the quadratic test. The h=0 problem reduced from the full projection
  to three polynomials in four variables. Its exact specialization
  still vanishes at all 30 centres, and its normal determinant
  vanishes on the entire residue algebra. This did not supply a unit
  graph for comparison.
- **Level-4 and level-5 first poles.** With the next and all later levels
  eliminated, the v0, v1 and v2 projective charts have residue dimensions
  6 or 7. For simultaneous level-4 poles with the bounded lower payload,
  the exact divided block bounds hs*g1*k4v2 by (h,s). Both unit charts for
  s(k4v0−k4v1) and h*k4v1 still have dimension four. The single-v0
  closure does not cover simultaneous poles through level 5.
- **Unbounded k3v0 with bounded core coordinates.** The strict tests
  reduce this case to a z=1/8 wall with v(h)=v(s) and 3s/h reducing to 1.
  There are three occupied charts after two more strictizations,
  of dimensions 5, 5 and 4.
- **Mixed core infinity.** The three (5,1,4) weighted projective charts
  cover simultaneous poles. Of 231 initial cones, 156 are occupied.
  An exact row-cancellation refinement of z's 17 occupied cones closes
  one more. Sixteen retain positive dimension after that step. These
  are necessary systems, so 029cccaf gives no number-field point from
  their non-unit answers.

The uneliminated h=0 DRL test timed out at 90 seconds. The affine
reduction below it completed and supplies the three-row measurement.
A separate unstripped reconstruction reached the prescribed term
limit, then factoring its known guarded coefficients reduced it to
the completed system. No local runs or cluster requests are pending.

## What this says about the structure

The raw s=0 graph survives several exact high-level eliminations even
though the literal highest raw graph fails. A missing rank in a first
block can therefore be a coordinate issue, as the two single-pole
charts show. When only one raw direction is unbounded, the higher
equations repeatedly bound divided differences in the remaining
coordinates. When more directions can move, the late equations no
longer reduce to the same graph. The common corner fan also leaves
many directions after primitive row cancellation. These measurements
support a valuation-specific quotient route for the surviving cases,
with no uniform earlier-pole proof yet.

## Next steps

1. **For a future corner attempt**, derive adjusted coordinates for
   the simultaneous v1/v2 poles at levels 4 and 5 before taking another
   fan. Start from the exact U,V,D block and the eight pivots of the
   h-sector single-pole chart. Budget at least a half day on four cores
   for the first coupled charts. The whole older-pole cover is unpriced.
2. **The finite z=1/8 branch**, if revisited in isolation, has a
   reproducible degree-30 control. Compare the resultant factors of
   the three-row h=0 model at z=1/8 and test their regularity after
   reconstructing the eliminated coordinates. Budget several local
   hours to resolve the pivot divisors, then reassess. The current
   13-column rank alone supplies no exact graph.
3. **The bounded-core k3v0 wall and mixed core infinity** need chosen
   strict transforms of occupied cones. The three q-wall charts provide
   a local place to test extra split coordinates before scaling to the
   155 occupied mixed cones. No reliable total resource price is available.
4. **Deferred under the re-gate.** The Gamma_V and multiplier-centre
   lifts and the z-unit T2 remain in result_1.md. The advertised X48 and
   X50 methods belong to those later tests. This continuation made no
   new claim on them.
