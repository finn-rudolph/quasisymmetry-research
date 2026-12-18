# X272 · Right-site coefficient check for 13

**PAUSED for ORCH.** [Targeted build requested](NOTES.md#17-dec--request-the-revised-rightdirect-build)
at `4cf858b`. Keep `c357c55` and job 33419885 as fallback.
No GAP found. No frozen statement or shared input changed.

## Right.Compute.direct

The old proof passed at `9f19ad1` with `propext` alone in job 33359854.
The revised proof of the same `check = true` awaits its full cluster
reduction and axiom query. There are no admissions in this check.

Only [TransverseCenterRightDirect](../../lean-pressure/QS/Proofs/TransverseCenterRightDirect.lean)
changed in Lean. I used the private identity of X309 at `2a6e901`,
originally X271's at `121be98`. Inspecting the natural number n−i
before lookup lets the kernel reuse a coefficient across summands.
Extensional equality of the jets preserves the carry guards. Induction
on formulas transfers this identity to the solver, six fields and both
pressure inputs. They still run together through order twelve. No new
data, splits or dependencies are needed.

The [local test](check-right.sh) proved equality with the full
rewritten expression and evaluated all six field equations through
order four plus all anchors. Both axiom queries returned only
`propext` and `Quot.sound`. The [measurements](local.txt) include the
shared lock and rebuilding the solver. The local check took 14.18 s
wall, 5.59 s user and 3.80 s system with peak 1752344 KiB. The prior
full cluster build took 2780.57 s wall, 2366.89 s user and 160.53 s
system with peak process RSS 219311780 KiB. The new full-build time
and peak remain unknown.

## Path.fast_center

Still conditional. The [first report](result_1.md) gives the route and
the unused `hg` hypothesis. Since that report the eighth-order check
passed in job 33392407, and X280's `Signed.seventh` and X281's
`Signed.projection` are installed. Two local admissions remain in the
signed application. `Signed.residual_identity` awaits wiring to X276's
installed `AlgStarN`, and `Signed.star_tests` awaits the common X271
`Input.tests`. Per instruction I left both for ORCH's resumption
signal. The final targeted build and axiom report for the application
are outstanding. No changes proposed to the statement.
