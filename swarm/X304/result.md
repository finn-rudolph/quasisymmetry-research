# X304 · Both large tilt charts proved

The Lean revision is `1188c4f`. The two assigned theorems are proved with no new or inherited open obligations. Both supply `Prepared`, including `ZeroLaws` when the profile parameter d vanishes. No mathematical GAP, missing hypothesis or proposed change to frozen statements arose.

| Companion | Import | Theorem |
| --- | --- | --- |
| 13 | [QS.Proofs.TransverseLargeTiltRows](../../lean-pressure/QS/Proofs/TransverseLargeTiltRows.lean) | `QS.RankTransverse.V.Path.largeTiltReady` |
| 20 | [QS.Proofs.AlgLargeTiltRows](../../lean-pressure/QS/Proofs/AlgLargeTiltRows.lean) | `QS.ParticularAlg.Fast.Branch.largeTiltReady` |

Both conclusions match the respective `raw` charts at X293 revision `cbf4ace` by definition. In each application use `largeTiltReady h hx` with the appropriate namespace. The actual inputs are the existing Path or Chart and the nonvanishing of X. The two applications remain separate from X293's consumer modules.

## Argument and normalizations

[Data.prepared](../../lean-pressure/QS/Lib/LargeTiltRows.lean) proves both cases from the unscaled equations. Write `c = 1/X`, `ℓ = 1/K`, `y = K/G` and use the derivation `c D`. The curvature unit relation and norm guard imply `K ≠ 0` and `G ≠ 0`. [Flow.prepared](../../lean-pressure/QS/Lib/LargeTiltRowsFlow.lean) gives the scaled rates. [Ambient.prepared](../../lean-pressure/QS/Lib/LargeTiltRowsRestrict.lean) recovers the pole in the generated subalgebra using its constant coefficient −12 in pressure. The polar equations give stability of the subalgebra under the scaled derivation. No profile is inverted.

[Input.test](../../lean-pressure/QS/Lib/LargeTiltRowsCheck.lean) compares the three rows directly with the shared frame. [Scale](../../lean-pressure/QS/Lib/LargeTiltRowsScale.lean) uses the norm guard and `K c² = y(u²+v²)` to match curvature powers. [Good](../../lean-pressure/QS/Lib/LargeTiltRowsSupport.lean) keeps the factors c and ℓy explicit in the prescribed spans and ideals. The pressure correction includes `d y (4 t + 12 k)` alongside `360 t + 108 k`, where t and k denote the two corrections of ZeroLaws. This yields a single check for every d. The extra term vanishes in `Laws.zero`. No generated tables are needed.

- **13.** [The V input](../../lean-pressure/QS/Proofs/TransverseLargeTiltRowsInputs.lean) uses the actual corrected Q, Qd, C and M and `Flow.diff_Q`. The curvature slot is K. The solves use `3Q, 3Qd, 24C` and pressure uses `32 K (12 M)/(24 G)`. [The check](../../lean-pressure/QS/Proofs/TransverseLargeTiltRowsCheck.lean) takes `d = 2 − e`, `16 h = 13 d² − 22 d − 48 H₂₂ + 24` and pole multiplier `4 H₁₃ − e j`. The ZeroLaws coefficients are `I², j, 0`. The last coefficient corrects the preliminary notes. The V radial row lacks the K X term, and the constant n² in the X rate also drops under the X157 weights. X293 confirmed that zero is allowed.
- **20.** [Conic20.orbit](../../lean-pressure/QS/Proofs/AlgFastConicChart.lean) and `Orbit20.identities` supply the full corrected rows. Here `K = k²`. [The check](../../lean-pressure/QS/Proofs/AlgLargeTiltRowsCheck.lean) uses `L − 2α²`, `fullB − 4α Dβ` and `32 k² fullM/(24 G)` with DL, fullB and L substituted. It takes `d = 2 − 4 b₂₀ + 2 b₀₂ − pp`, the X153 H pole multiplier `Π/n`, and coefficients `I₂², 3 b₁₁, n b₁₁`. The model supplies the frequency unit pair. Particularity through order two kills modes 19–22.

The first cluster test, 33405668, failed because the singleton zero polynomial left 14 unsupported monomials with coefficient zero in pressure. Substituting the empty polynomial in those four mode slots removes them. All nonzero coefficients are unchanged. The internal diagnostic `swarm/sw run X304 swarm/X304/diagnose.py` reproduces the failure and checks all three full rows against [X153 H](../X153/horizon.py) modulo the norm relation. The proof uses the direct kernel comparisons.

## Verification

ORCH job 33408596 built `QS.Proofs.AlgLargeTiltRows` at `1188c4f` and passed its two axiom checks. The timed cluster build took 185.82 s elapsed, 109.98 s user CPU and 7.59 s system CPU. Peak single-process RSS was 9,558,168 KiB. ORCH installed the matching artifacts. The Lean sources at the final local checks on `ec5f401` were identical to `1188c4f`. Both commands below passed.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X304 lake build QS.Proofs.AlgLargeTiltRows QS.Proofs.TransverseLargeTiltRows
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X304 lake lean scratch/X304.lean
```

The scratch file imports both roots and checks both signatures. Each of the following five declarations printed exactly `propext`, `Classical.choice` and `Quot.sound`.

- `QS.ParticularAlg.Fast.Branch.largeTiltReady`
- `QS.RankTransverse.V.Path.largeTiltReady`
- `QS.LargeTilt.Rows.Data.prepared`
- `QS.ParticularAlg.Fast.Branch.TiltRows.verified`
- `QS.RankTransverse.V.TiltRows.verified`

The concrete `[CharZero LField]` binder from the Path interface gives a linter warning. There are no remaining proof steps for X304. Frozen files and the main JOBS register are unchanged. Keep the main register at integration. The package audit and comparator remain with ORCH.

## Handoff

Carry [AGENTS.md](../../AGENTS.md) forward. At session start and after each context compaction the orchestrator follows [WORKING_MEM.md](../ORCH/WORKING_MEM.md), rereads the repository rules and full [Lean guide](../../lean/README.md) including memory and generated data, and for pressure also reads the [pressure guide](../../lean-pressure/README.md) and current user decisions in working memory.
