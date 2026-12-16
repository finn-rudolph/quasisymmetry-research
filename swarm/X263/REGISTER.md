# Register handoff for 14 and 15

Replace the existing draft M232 row for `QS/Data/RankMixedRowData.lean`.
Add the other fourteen draft rows. All hashes are for the uncompressed
Lean sources. Run each distinct generator once from the repository root.
The disk, orders, projection and face entries accept `--check` to verify
byte-for-byte regeneration. For rows, `--emit` writes the file and
`--check` separately tests the free jet identities.

| file | declarations | source | review | state | sha256 |
|---|---|---|---|---|---|
| `QS/Data/RankMixedRowData.lean` | `QS.RankMixed.Data` fd2, r31, r42, r43 and their maps | `swarm/sw run X263 lean-pressure/gen/rank_mixed_rows.py --emit` | none (generated calculation) | draft X263 | 3b752da1390b3df8a702ef3e68b24305e4f08f066283a7dba41138f0f392bc7a |
| `QS/Data/RankRowsSources.lean` | `QS.RankRows` potential, disk derivatives, longitudinal speed and Λ | `swarm/sw run X263 lean-pressure/gen/rank_mixed_disk.py` | none (generated calculation) | draft X263 | 1a3bed65242fda4442af030e470ac2e24a157a9b2d5efd762226eb55e822d3c2 |
| `QS/Data/RankMixedCubic.lean` | `QS.RankRows` common solves and free R31 and R32 in gauge L | `swarm/sw run X263 lean-pressure/gen/rank_mixed_disk.py` | none (generated calculation) | draft X263 | 8e3431267a17f7f4c759dce817ddd3ad2f9580c4f0196492df1316b4db66b42b |
| `QS/Data/RankMixedInitial.lean` | `QS.RankMixed.Four` initial curl for R30 | `swarm/sw run X263 lean-pressure/gen/rank_mixed_disk.py` | none (generated calculation) | draft X263 | 4d0f1ecf05cae7b4e88b630012c378e13a2af31c6b029008566f8669a581434c |
| `QS/Data/RankMixedQuartic.lean` | `QS.RankMixed.Four` quartic solves and the R42 and R43 comparisons | `swarm/sw run X263 lean-pressure/gen/rank_mixed_disk.py` | none (generated calculation) | draft X263 | 296fc1857eac7a89599f20bfbe8740cc6cebad3c819cebc9c3f80f9a43753344 |
| `QS/Data/MixedArcCurveRows.lean` | `QS.RankMixed.MixedArc` leading terms at regular and slow poles | `swarm/sw run X263 lean-pressure/gen/rank_mixed_orders.py` | none (generated calculation) | draft X263 | 5c70c9b4eb2109ed48818e7e10909775690edb016bb1ff2db2be27c1eae6ab67 |
| `QS/Data/MixedArcWeights.lean` | `QS.RankMixed.MixedArc` simultaneous weights for the four rows | `swarm/sw run X263 lean-pressure/gen/rank_mixed_orders.py` | none (generated calculation) | draft X263 | 5ebb9ea19cb38ab217cba786a9c2ee4fff1700f721f73467fb98d6e2e727228e |
| `QS/Data/MixedArcOrders.lean` | `QS.RankMixed.MixedArc` orders for the narrow, half, last and rising cases | `swarm/sw run X263 lean-pressure/gen/rank_mixed_orders.py` | none (generated calculation) | draft X263 | 53714c639e7d2840206968fc56e4c05a9d83d71179904c2934caf0547ebf5b47 |
| `QS/Data/MixedArcPullback.lean` | `QS.RankMixed.MixedArc.Pull` angular pullback of R31 and fd2 | `swarm/sw run X263 lean-pressure/gen/rank_mixed_projection.py` | none (generated calculation) | draft X263 | 05d62df471c758da921d0c4a90863b253dd2f24fd7b8b51ad6440218cc73c7b9 |
| `QS/Data/MixedArcCompatibility.lean` | `QS.RankMixed.MixedArc.Pull` differentiation and homogenization | `swarm/sw run X263 lean-pressure/gen/rank_mixed_projection.py` | none (generated calculation) | draft X263 | 5856bf6c63f2d4ce3136858d38eed9ed1f9d72f1632fd4bac732126f3e83cde6 |
| `QS/Data/MixedArcAngularJets.lean` | `QS.RankMixed.MixedArc.Angular.Point` Taylor comparisons in the angular chart | `swarm/sw run X263 lean-pressure/gen/rank_mixed_projection.py` | none (generated calculation) | draft X263 | dea15ba37cb384e77b7dc7a55edc338bd02cd0682734ce1af337806e94ea3b79 |
| `QS/Data/MixedArcFace.lean` | `QS.RankMixed.MixedArc.Face` three roots of the leading equations | `swarm/sw run X263 lean-pressure/gen/rank_mixed_face.py` | none (generated calculation) | draft X263 | 4a40427450d00e420bedf4c4d384a6976102ccfc170c118d2fe1403fa992ed5f |
| `QS/Data/MixedArcObstruction0.lean` | `QS.RankMixed.MixedArc.Angular.Point.Branch0` trial series, three residuals and matrix obstruction | `swarm/sw run X263 lean-pressure/gen/rank_mixed_projection.py` | none (generated calculation) | draft X263 | 06a6c629ed796a5e56adc3e6af3e99fa7404205bb7a8c0825287c4c5f79bec1e |
| `QS/Data/MixedArcObstruction1.lean` | `QS.RankMixed.MixedArc.Angular.Point.Branch1` trial series, three residuals and matrix obstruction | `swarm/sw run X263 lean-pressure/gen/rank_mixed_projection.py` | none (generated calculation) | draft X263 | db9ead212090906426464e3f1c23877dc6d5174c2759ce563bd068fe96f5f8ec |
| `QS/Data/MixedArcObstruction2.lean` | `QS.RankMixed.MixedArc.Angular.Point.Branch2` trial series, three residuals and matrix obstruction | `swarm/sw run X263 lean-pressure/gen/rank_mixed_projection.py` | none (generated calculation) | draft X263 | 37a5bf306895514e02d220a96899a3ca2b6a74f9ab1ca3cda65b4ff1691969ce |

## Obsolete paths relative to lean-pressure

The following 56 modules have no register rows. Preserve
`QS/Lib/RankRowsSrc4.lean` for the shared inverse-factor formula,
`QS/Proofs/RankMixedFourPivot.lean` for the pivot and
`QS/Proofs/MixedArcBranch{0,1,2}.lean` for the three applications.
The other mixed proofs and the history under `swarm/` stay in place.

- `QS/Lib/RankRowsCoeff3.lean`
- `QS/Lib/RankRowsCoeff31.lean`
- `QS/Lib/RankRowsCoeff4.lean`
- `QS/Lib/RankRowsRing31Elem.lean`
- `QS/Lib/RankRowsRing3Elem.lean`
- `QS/Lib/RankRowsSrc3.lean`
- `QS/Lib/RankRowsSrc3b.lean`
- `QS/Lib/RankRowsSrc4b.lean`
- `QS/Proofs/MixedArcBranch0Matrix.lean`
- `QS/Proofs/MixedArcBranch0Row.lean`
- `QS/Proofs/MixedArcBranch0Torque.lean`
- `QS/Proofs/MixedArcBranch0Trial.lean`
- `QS/Proofs/MixedArcBranch0Turn.lean`
- `QS/Proofs/MixedArcBranch1Matrix.lean`
- `QS/Proofs/MixedArcBranch1Row.lean`
- `QS/Proofs/MixedArcBranch1Torque.lean`
- `QS/Proofs/MixedArcBranch1Trial.lean`
- `QS/Proofs/MixedArcBranch1Turn.lean`
- `QS/Proofs/MixedArcBranch2Matrix.lean`
- `QS/Proofs/MixedArcBranch2Row.lean`
- `QS/Proofs/MixedArcBranch2Torque.lean`
- `QS/Proofs/MixedArcBranch2Trial.lean`
- `QS/Proofs/MixedArcBranch2Turn.lean`
- `QS/Proofs/MixedArcChart.lean`
- `QS/Proofs/MixedArcFace.lean`
- `QS/Proofs/MixedArcHalfRow.lean`
- `QS/Proofs/MixedArcJetRho.lean`
- `QS/Proofs/MixedArcJetRow.lean`
- `QS/Proofs/MixedArcJetTorque.lean`
- `QS/Proofs/MixedArcJetTurn.lean`
- `QS/Proofs/MixedArcLastFd2.lean`
- `QS/Proofs/MixedArcLastR31.lean`
- `QS/Proofs/MixedArcLastR42.lean`
- `QS/Proofs/MixedArcNarrowFd2.lean`
- `QS/Proofs/MixedArcNarrowR31.lean`
- `QS/Proofs/MixedArcPolynomial.lean`
- `QS/Proofs/MixedArcPullNormal.lean`
- `QS/Proofs/MixedArcPullRaw.lean`
- `QS/Proofs/MixedArcRegularRows.lean`
- `QS/Proofs/MixedArcRiseRow.lean`
- `QS/Proofs/MixedArcSlowRows.lean`
- `QS/Proofs/MixedArcWeightFd2.lean`
- `QS/Proofs/MixedArcWeightR31.lean`
- `QS/Proofs/MixedArcWeightR42.lean`
- `QS/Proofs/MixedArcWeightR43.lean`
- `QS/Proofs/RankMixedFourArea.lean`
- `QS/Proofs/RankMixedFourCollect.lean`
- `QS/Proofs/RankMixedFourHigh42.lean`
- `QS/Proofs/RankMixedFourLow.lean`
- `QS/Proofs/RankMixedFourNormal04.lean`
- `QS/Proofs/RankMixedFourNormal13.lean`
- `QS/Proofs/RankMixedFourNormal22.lean`
- `QS/Proofs/RankMixedFourNormal31.lean`
- `QS/Proofs/RankMixedFourRow42.lean`
- `QS/Proofs/RankMixedFourRow43.lean`
- `QS/Proofs/RankMixedFourTangent.lean`
