STATUS 16:14 | MEMORY: full lean/check.sh on 6f6098a33bf2 requested on cluster, initially 32 GiB and one Lean thread; verified peaks 6.9 GB for C3 order 560, 7.3 GB for M155 R2, 4.7 GB for M164 norms | now: closing under context limit | since last: 38 of 245 kernel acceptances passed, including both M165 vertices and both M164 specializations | next: merge check and unchecked targets in kernel_status.txt

Families on the D1 route (R19 inventory, M165 §Certificates, M152/M155 coverage tables). “Stored” distinguishes data from a transcript of a recomputation. Consumer names are in QS.

| Source family | Kind | Consumer | Frozen form / work needed |
|---|---|---|---|
| M160/M165 C1, X89 rows 0–8 | 1,3 | NineRowsGenericFibre | CertTable/CertCheck; row hashes and generator stored |
| C2, five lifts9.json syzygies | 2 | NineRowsGenericFibre, VelocityBoundary | checkSum |
| C3, state_minors9.json, 560/161/203 in each of 135/123 | 8 | NineRowsGenericFibre | MinorCert + row tie; M177's 161 witness concerns an extracted square matrix |
| C4, three centres, four truncations at each of two positions | 8 | NineRowsGenericFibre | minor lower bound and kernel-vector identities for upper bounds; ranks recomputed, witnesses not stored |
| C5, symbolic four-jets | 9 | NineRowsGenericFibre | no format |
| C6, pivot of order three | 8 | NineRowsGenericFibre | DetCert already in CertDetC6 with acceptance |
| C7, nine axis-layer identities | 2 | CollisionFirstLayer, NineRowsGenericFibre | checkSum; axis9.py computes |
| C8, Newton faces, two resultants and guard gcd | 7,10,11,16 | NineRowsGenericFibre, CollisionBoundaryOrders | ResCert/CoprimeCert, CertSeries/Weighted for appropriate coefficients; 135 and gcd already in M177; order scans have no format |
| V, boundary restrictions and orders at the two lines | 2,10,16 | CollisionBoundaryOrders | polynomial identities, supported series only; order tables excluded |
| M152 curve_ii_{alt2,full}, both normalized branches, including resultant chain | 2,5,6,7,10 | CurveNoPoleII | CertBranch, CertElim, CertPlaceCurve; full contains restricted alternative; actual eliminants are recomputed in original checker |
| M155 alt1_R1, alt1_R2 finite, alt3_finite | 2,5,6,10 | CurveNoPoleI, CurveNoPoleIII | CertBranch + CertPlaceCurve |
| M155 alt1_R2_sqrt finite W2ne1,W0p1,W0m1; alt1_R4_3_sqrt finite | 2,5,6,10 | CurveNoPoleI | CertBranch, CertTwisted, curve coefficients |
| M155 first_exponent (R1,R2,R2_sqrt,R4_3_sqrt,alt3) | 2,5,6,10,12 | CurveNoPoleI, CurveNoPoleIII | finite polynomial parts available; symbolic exponent tests have no format |
| M152 static_M148_prop2; prop3 side1/side2, w1/w2/w3 | 2,5,11,13 | ThreefoldDominance | CertWeighted, CertBranch/checkSum; C4 irreducibility excluded |
| M152 static_M146_6.4_scaling | 5,11 | CurvePoleCells (leading forms only) | CertWeighted, CertBranch |
| M152 dreg_a5f03b8f_first | 5,10 | RegularSlope and regular-place leaves (pilot) | CertPlaceRegular; the two residual witnesses already in X99 |
| M164 G_cert, phi.txt, census8 row source | 2,5,6,7,13 | NoSurfaceAlgCentre; ThreefoldDominance | CertBranch/CertElim for identities, specialized resultants and coprimality. G_cert.txt records checks and hashes, not a stored unit lift. Generic specialization and irreducibility need mathematical arguments. |
| M158 fan; M152 clause G and mixed regular residue-field series; X88 Hilbert, M145 PDE, M162/M165 order tables | 12; 10; 14,15,16 | CurvePoleCells; regular surface leaves; ThreefoldDimension; Hierarchy; RadialDepths/CollisionBoundaryOrders | no corresponding frozen formats in D1 |

Worktree branch X106. Use SW_CORES=12-15 SW_MEM_GB=6 on current runs. The intake allocation was 4 GiB. Lean reads the main worktree's core assignment.

14:59. Read 14:54 inbox (memory is not a design constraint). The first 560 and the M155 bounded-spin R2 terminal cofactor run exited 137 with a cgroup OOM event. On C3, keep the requested separate equality of the stored indices with the canonical shifted generators and direct form-8a segments. No longer pursuing the extra packing proof. The original four direct order-161/203 proofs passed shape, homogeneity, head and all segments before adding the explicit stored-row equality.

15:09. Reread inbox. The separate theorem `QS.Cert.Data.C3.tieD135N560` built in 408 seconds. Then the form-8a acceptance file exited 137 after 36 seconds (third cgroup OOM kill). The exact build target and resource request are in cluster/README.md.

15:12. Reread inbox. M164 step 3 (`QS.Proofs.M164NormsAccept`) hit the 4 GiB cap in 43 seconds. M164 conic inclusion, the three z-pseudodivisions and factorization, the two line divisions and the specialized line gcd passed. All five C2 syzygies and all 25 C8(123) points passed in the Lean kernel.

15:20. Read 15:13 inbox. The requested M164 step-3 target was already committed in cluster/README.md, in the same commit as the M164 proof and data. The three targets in 32549735 stay fixed. M152's last gcd needs multiple data modules to satisfy the 2 MB rule; the individual input polynomials and the mathematical target remain the same.

15:45. Read the 15:32 inbox. The orchestrator reports that `QS.Proofs.M164NormsAccept` passed in cluster job 32550352 at 8ebdf705, exit 0 in 65 seconds, largest Lean process 4.7 GB. Local share now 6 GiB. The remaining original cluster job is 32549735. Locally, all four order-161/203 acceptances passed with the explicit ties; the complete W0=+1 tree built in 7.8 seconds. A tool transport interruption left the active Lake invocation running under its original timeout; its output file is being monitored.

15:50. Read the 15:49 inbox. Job 32549735 on f9956642 returned exit 0 on all three targets. The 135 and 123 order-560 acceptances took 7m36s and 7m00s respectively, with largest Lean processes of 6.9 GB each. M155Alt1R2FiniteClosings took 1m48s, largest Lean process 7.3 GB. These three targets are unchanged. The queued local full-project build was canceled before it started, as directed. The full merge check needs either their trusted compiled artifacts or a larger runner. The 900-second finite-tree batch timed out while checking W2ne1; that timeout has no checker verdict.
