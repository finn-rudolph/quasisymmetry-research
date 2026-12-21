STATUS 07:46 | now: URGENT: REQ splits | since last: moves, NL2b §6.2 closure pass, N10 + curvature checked locally | next: 25F
Revision 0836bd28b4ee851214689efffe43182b003402bc on X332. Check splits and both old roots with the cluster driver.
The local cache lacks 158 modules under Spin. Workstation --small passes,
all nine helper axioms standard. Run bash swarm/X332/check_splits.sh for
M329's scan with the header precondition on the actual core and extra
unsimulated checks. X313 cut hits for Local and Spin dropped from 27 to 0.
P5.taylorRowsThrough and generalized curvature_algebraic (bounds last)
are in CubicFirstExclusionTaylor. Other N10 helpers in QS.Lib.PressureSubarc.

25F plan: extend functions on J to analytic periodic functions on ℝ, closed
under differentiation and ring operations. Use RankDisk coefficient
identities for Pressure.shape. An implicit step in NL2a §5 is dropping
quartics from radial before translation. DiskRowsDirect.shape_same plus
curl_diff and highOrder do this without a selection rule.
