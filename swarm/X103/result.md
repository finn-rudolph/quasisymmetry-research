# X103 proof lane

Two of the three frozen statements are proved. The level-three equivalence in the third statement is also proved. Two named coefficient lemmas remain at levels four and five. The full `lean/check.sh` passed on proof commit `d563e3d982b1c7c9339c9b3cb399ef3a8b668041` in cluster job 32558584.

| Frozen statement | Result | Proof |
| --- | --- | --- |
| `QS.ChartIdentities` | Proved, including all four row identities for independent barred variables | `lean/QS/Proofs/ChartIdentities.lean` |
| `QS.BridgeOfHierarchy` | Proved from its four stated hypotheses. Lean reports only `propext`, `Classical.choice` and `Quot.sound`. | `lean/QS/Proofs/BridgeOfHierarchy.lean` |
| `QS.Hierarchy` | Proved except for `QS.Hierarchy.ResidualSeries.cubic_rows` and `QS.Hierarchy.ResidualSeries.quartic_rows` | `lean/QS/Proofs/HierarchyCoefficients.lean` and `lean/QS/Proofs/Hierarchy.lean` |

## Chart and bridge

The chart proof derives the vector field from the level-two equations, determinant relation and C3 and W11 on the interval. It differentiates along that field to obtain the normalized quadrupole derivatives needed by the raw rows. Integer polynomial identities then identify H03, W12, W21 and H04 with the four chart rows after clearing the prescribed units. Each identity holds for the symbolic chart variables. This closes the four-point test left open in M175 review A1. The four whole-row certificates involve 11,159, 50,080, 48,243 and 185,269 monomial products. Their generators are `lean/gen/chart_jets.py` and `lean/gen/chart_row_cert.py`. The separate FLINT calculation and its output are `swarm/X103/chart_exact.py` and `swarm/X103/chart_exact.txt`.

The proof of `ChartIdentities` uses smoothness of Q and its barred partner and the first-order equations for K, its barred partner and g. The separate smoothness hypotheses for K, its barred partner, g and its barred partner, the barred g evolution, and the separate nonzero determinant hypothesis are unnecessary for this implication. Once the normalized jets are known at a point, `ChartRows.four_rows_of_normalized_jets` also needs the four raw row vanishings only there.

The bridge uses the actual field, its Bishop frame and the smooth profile to instantiate all four hypotheses. The vacuum field equation and frame ODE give smoothness of the axis data on an open interval. Arclength differentiation commutes with complex conjugation at every order. The resulting chart and raw jet evaluations agree with their physical definitions. Reusable results include `IsVacuumArc.contDiffOn_axisData`, `iteratedDeriv_conj_realCurve` and `curveJets_conj_axis`. The bridge proof consumes the hierarchy as an explicit argument, so the two open row lemmas do not enter its axioms.

## Hierarchy

`QS.Hierarchy.level_three_iff` proves the first conjunct of the frozen statement in both directions. Under level two and the pure W equation on the interval, `QS.Hierarchy.quadratic_residual` proves the two identities
`K * conj K * R11 = C3` and `2 * (conj K)^2 * R02 = C3`. Here R is the H residual. Nonzero curvature and conjugation then give all degree-two H and degree-one W coefficients. Lean reports only the three standard axioms for both theorems.

The proof starts with a smooth local scalar potential for the vacuum field and derives the eight Taylor equations in Bishop coordinates. The proof of `BishopTube.Equation.coefficients` handles arclength derivatives, transverse derivatives and products. In the quadratic step, the pure W equation first determines the pure coefficients of G at degree two. The transport equation then determines the octupole. Those equalities hold on an open interval and can be differentiated there. Two universal polynomial identities verify the remaining comparison with C3. This order of elimination is a departure from solving for the octupole first in M145.

For the higher degrees, `QS.Hierarchy.exists_residual_series` proves that every admissible arc yields local Taylor arrays satisfying the field equations, the preceding level, the new pure W constraint and the profile equations. `ProfileJet.value_profileDerivative` and `ProfileJet.Weight.partial_weight` handle all finite orders. `ProfileJet.Composition.partial_comp` supplies the actual profile compositions. The realization theorem has only the standard axioms. The open lemmas are now statements about these arrays and the frozen integer row tables.

| Open lemma | Exact comparison still needed | Why open |
| --- | --- | --- |
| `ResidualSeries.cubic_rows` | W11 in the degree-two W residual, H03 and H12 in the degree-three H residual | The proof needs the next mixed potential coefficients, the pure W elimination of the quartic multipole and the symbolic comparison with three frozen tables. |
| `ResidualSeries.quartic_rows` | W12 in the degree-three W residual, H04, H13 and H22 in the degree-four H residual | The corresponding elimination goes through the quintic potential. The proof still needs to propagate the previous multipole on the interval and compare the four remaining coefficients. |

The conjugate partners at both levels and the assembly of the two equivalences are kernel-checked. M145's exact checker reproduces all 15,182 terms of (13), including these seven rows. It was replayed here and exited successfully. It supplies a reference calculation for the missing Lean certificates. The source proof revealed no mathematical gap or counterexample. An optional strengthening of the chart statement would retain smooth Q and Q̄, the three equations for K′, K̄′ and g′, the determinant equality, the chart units, and C3 = W11 = 0 on the interval. Its conclusions would be the same chart ODE and the implication from the four raw rows at the selected point to the four chart rows there. The frozen statement already suffices for the bridge. All frozen source hashes were preserved.

## Verification and memory

The local hierarchy and bridge builds passed. The source audit checked 189 frozen hashes across 448 project files with zero register errors and zero forbidden-source hits. The supplemental project axiom scan returned 6540 declarations checked across 437 imported modules with zero failures. Its proof walk identifies exactly the two named hierarchy gaps. Targeted axiom results and the M145 replay are in `swarm/X103/check.txt`.

Cluster job **32551911** checked the two largest whole certificates at `acff89e`, with both actual proof bodies present. Both targets exited 0. R6 took 37 seconds and peaked at 5,914,244 KiB. H04 took 75 seconds and peaked at 10,448,968 KiB. The three smaller whole-row checks passed in the 4 GB share. Their individual peaks were not instrumented. The 2 GB and 4 GB trials of direct row substitution and the first serial 6 GB runs of the two largest whole checks were killed. A later local run built R6 in 38 seconds in the 6 GB share. All 441 modules outside the H04 dependency closure, excluding the empty library root, then built successfully. Job 32549242 used an earlier pair of placeholders and supplies no evidence for the two certificates. The successful transcript is `rounds/R20/cluster_out/X103_whole_checks2/whole_checks2_32551911.txt` on branch `swarm`.

Cluster job 32556063 built all of `cc346e8` and confirmed that ChartIdentities and BridgeOfHierarchy use no unfinished lemmas. The overall check failed its source scan on misplaced instances, a tactic macro and an undocumented heartbeat limit. The corrections are in `d563e3d`. The final project-wide `lean/check.sh` **passed** on that commit in cluster job **32558584**, with build exit 0, zero forbidden-source hits and 6,614 declarations checked. Its proof walk marks ChartIdentities and BridgeOfHierarchy proved and lists exactly the same two remaining lemmas for Hierarchy and the downstream Bridge. The final check reused previously checked chart artifacts. The standalone memory figures above apply to building those proofs from source. The full transcript is `rounds/R20/cluster_out/X103_full_check2/full_check2_32558584.txt` on branch `swarm`.

## Continuation

One unpursued approach is to use the Taylor arrays in `ResidualSeries.Satisfies` to verify M145's sparse coefficient tables a degree at a time. W11 is the smallest outstanding comparison and is independent of the free quartic multipole. It provides a bounded first test of that approach.
