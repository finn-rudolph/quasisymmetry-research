STATUS 06:57 | now: X158 S in a power basis | since last: found X264 and DiskRows reuse | next: six half-speed rows with increments and positive signs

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
