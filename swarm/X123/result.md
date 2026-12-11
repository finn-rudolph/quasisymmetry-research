# X123 hierarchy proof

| Statement | Result |
| --- | --- |
| `QS.Hierarchy.ResidualSeries.cubic_rows` | Proved for W11, H03 and H12. |
| `QS.Hierarchy.ResidualSeries.quartic_rows` | Proved for W12, H04, H13 and H22. |

The two lemmas close the admissions in X103's proof of the frozen `QS.Hierarchy` with their original statements. The project audit also marks `QS.Bridge.proof` and `QS.QZero.proof` proved. Other named lemmas remain open under `QS.N.proof`. [HierarchyCoefficients.lean](../../lean/QS/Proofs/HierarchyCoefficients.lean)

## Final commit and verification

The **final Lean commit is `2fc9d6b5908cf5fbcbcc314bb02e6f449170edf3`**. Later X123 commits contain only lane records and the supplementary replay under `swarm/X123/`. The branch tip has the identical `lean/` tree, including every file imported by `Hierarchy`. The cluster-built files from job `32574899` therefore apply to the merge.

| Cluster command | Exit | Wall time | Peak RSS |
| --- | ---: | ---: | ---: |
| `lake build QS.Proofs.Hierarchy` | 0 | 12m 19s | 10,533,800 KiB |
| `./check.sh` from `lean/` | 0, PASS | 37m 49s | 4,431,632 KiB |

The audit checked 200 frozen hashes and 11,599 declarations across 653 project files. It reported zero forbidden constructs. The cluster transcript is `rounds/R20/cluster_out/X123_hierarchy_check/hierarchy_check_32574899.txt` on branch `swarm`. [Verification excerpts](check.txt)

## Derivation from the Taylor equations

At degree $d$, the longitudinal gradient equation gives the tangent coefficients, and Laplace's equation fixes the mixed potential of degree $d+1$. The norm equation gives $F_d$, and transport of $F$ fixes the mixed part of $G_d$. For a pure index, the vanishing W residual first gives the raw W coefficient from the composed weight. The volume equation then fixes the pure $G_d$, and transport of $F$ recovers the pure potential of degree $d+1$. This order uses the nonzero curvature and its conjugate as units. It recovers the quintupole needed for H04 and H13 directly from M145 (13). The alternate deduction from (16) and Lemma H″ was unnecessary.

Each elimination step checks the pivot by multiplying back into the original equation. Each intermediate identity holds throughout the open interval, so the derivative of a recovered coefficient agrees with the derivative of its jet polynomial at every point. Finally, repeated transverse derivatives recover the Cartesian derivatives of $F$ and $G$ from their complex moments. This identifies the actual composed profile to subtract from each raw field coefficient. [Elimination](../../lean/QS/Proofs/HierarchyCoefficientElimination.lean) · [Interval differentiation](../../lean/QS/Proofs/HierarchyPackedCheck.lean) · [Profile composition](../../lean/QS/Proofs/HierarchyCoefficientProfile.lean)

The generator reads the SHA-checked M145 calculation and frozen row source. Its 78 coefficient candidates are organized in nine groups. For each candidate, Lean checks its equation using only previously established coefficients. It then checks the seven residuals against the frozen polynomials by kernel reduction. The largest comparison, H04, has 2,417 numerator terms. A second, internally checked Laurent replay reconstructs all seven rows without using any of the 78 stored values. Run `swarm/sw lean X123 lake lean ../swarm/X123/replay.lean`. [Generator](../../lean/gen/hierarchy_coefficients.py) · [Local verification](check.txt) · [Data lint](lint64.txt)

## Gaps and scope

No mathematical gap was found and no change to a frozen statement is proposed. The coefficient derivation uses the pure W vanishings and their conjugates. The lower H vanishings bundled into `Satisfies` are unused in the elimination. The pivot check and the rule for differentiating a coefficient verified on an open interval can be reused with other triangular systems.

The 3 GB workstation run ended during the quartic multipole block. The cluster completed that block and all four quartic comparisons. An earlier diagnostic decoder used 32 letter slots and missed a jet at index 32 in H04 and H13. The corrected replay enforces a 34-slot bound. As a negative control, Lean rejected W11 with its denominator increased by one.
