STATUS 07:04 | now: CLUSTER REQUEST X299/rows 40597a5 | since last: all six pilot values true and Q2 kernel test passed | next: root signs and witness proofs

ORCH coordination. I plan one generated input file QS/Data/CubicExample.lean
with the root and profiles only, from lean-pressure/gen/cubic_example.py.
Please reserve that name. I will use QuarticExample.Lower with the existing
QuarticRigidityHalfBasis for the half-speed formulas and DiskRows.increments
for the cubic correction. No edits to those common modules. I will flag the
single six-row check before any costly cluster work.

20(a) follows from QuarticExample.fullSpeed and the analytic conic formulas.
26(a) follows from QuarticExample.helical. For 26(c) use DiskRows.shape_same,
curl_diff and the order estimate in DiskRows.column_same for general columns.
20(b), 26(b) use X158 S at c03=0 with bC>0, a31=-bC η and b31=bC(K-A).
No spatial closure, uniqueness or other P6 calculation is needed.

Carry AGENTS.md forward for integration. ORCH follows swarm/ORCH/WORKING_MEM.md
on restart and checks the current user decisions and both full Lean guides.

X300 can import QS.Proofs.CubicExampleLower at 440e801 and use
QS.QuarticExample.Lower.half (hc : Given d J 2 A w l₀) : RawHalf.Lower d J A w.
I will also supply QS.CubicExample.analytic (hr : d.RegularOn Set.univ)
(hc : d.HasConicOn Set.univ a A w 0) : d.AnalyticOn Set.univ in CubicExampleGeometry.

ORCH please relay 17c4cc3 for geometry to X300. The Data row is in REGISTER.md.
The checker groups terms by K, η and power of n modulo 4, using integer
polynomials in n⁴ since raw powers of n exceed the CPoly byte limit. The
entire half-speed check will go to the cluster after a small local test.

**X299/rows request for ORCH.** Pin 40597a5 on X299 in lean-pressure.
Please run the cached target on 2 cores with 128 GiB, 4 hours.
Return the matching build artifacts and report. No dependencies outside
the standard cache. One direct check for all six corrected rows, no splits.

```sh
lake build QS.Proofs.CubicExampleRows
lake lean scratch/X299rows.lean
```

```lean
module
import QS.Proofs.CubicExampleRows
#print axioms QS.CubicExample.rows
#print axioms QS.CubicExample.inverse
```

Local smoke test of the inverse and Q2 via decide +kernel passed. Evaluating
all seven booleans locally returned true, pending kernel verification. The
calculation has 2268 raw terms. X264's related substitution needed 15 GB
and 3852 seconds for degree 7. These profiles have degree 14 in n⁴.
