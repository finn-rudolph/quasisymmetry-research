# X304 · Provisional report at 517ca55

PAUSED for ORCH's cluster job 33405668, as requested in INBOX. All local runs finished. The two theorem statements match X293's chart inputs at cbf4ace by definition. No frozen statement or definition changes, proposed changes, or mathematical GAPs. No new or inherited named admissions were found in the checked results.

## Status per target

- **13 proved.** `QS.RankTransverse.V.Path.largeTiltReady` in [TransverseLargeTiltRows](../../lean-pressure/QS/Proofs/TransverseLargeTiltRows.lean) gives `Prepared`, including `ZeroLaws`. The cached build of this root passed. The root, `QS.RankTransverse.V.TiltRows.verified` and `QS.LargeTilt.Rows.Data.prepared` each print only `propext`, `Classical.choice`, `Quot.sound`. Lean warns about the concrete `[CharZero LField]` binder inherited from the Path interface.
- **20 awaiting one verification.** The proof of `QS.ParticularAlg.Fast.Branch.largeTiltReady` in [AlgLargeTiltRows](../../lean-pressure/QS/Proofs/AlgLargeTiltRows.lean) is written. Its only unchecked input is `QS.ParticularAlg.Fast.Branch.TiltRows.verified : input.test = true` in [AlgLargeTiltRowsCheck](../../lean-pressure/QS/Proofs/AlgLargeTiltRowsCheck.lean). The direct kernel check exceeded the local 5 GB allocation (exit 137). ORCH submitted it at 4688d68. Its sources and imports are unchanged. In a scratch file I used the identical profile and input definitions and passed this equality as an explicit hypothesis. The application compiled and printed only the same three axioms under that hypothesis. This does not certify the equality or the final unconditional root.

## Route and normalizations

[Data.prepared](../../lean-pressure/QS/Lib/LargeTiltRows.lean) combines the coordinate scaling and the two polar solves with the pressure relation. Use `c=1/X`, `ℓ=1/K`, `y=K/G` and the derivation `c D`. The norm guard gives `G ≠ 0`, the curvature pair gives `K ≠ 0`, and the remaining unit is the explicit hypothesis `X ≠ 0`. The pole is the profile multiplier times `K c y`. Its constant coefficient −12 in pressure recovers it in the coordinate algebra. [Ambient.prepared](../../lean-pressure/QS/Lib/LargeTiltRowsRestrict.lean) uses the polar accelerations to prove stability of the algebra and restrict the derivation. No profile is inverted.

[Input.test](../../lean-pressure/QS/Lib/LargeTiltRowsCheck.lean) compares the degree 2, 3 and 4 equations with the shared frame. [Scale](../../lean-pressure/QS/Lib/LargeTiltRowsScale.lean) pairs factors of K with the norm guard and with `c²` using `K c² = y(u²+v²)`. [Good](../../lean-pressure/QS/Lib/LargeTiltRowsSupport.lean) checks support in the prescribed spans and ideals, keeping the factors `c` and `ℓ y`. It avoids tabulating the quadratic coefficients. The pressure correction includes `d y (4 t + 12 k)` in addition to `360 t + 108 k`, where t and k are the two corrections of ZeroLaws. This gives one support test for all d. The extra term disappears at d = 0. No generated tables are required.

- In 13 the curvature slot is K. [TransverseLargeTiltRowsInputs](../../lean-pressure/QS/Proofs/TransverseLargeTiltRowsInputs.lean) infers the polynomials from the actual corrected Q, Qd, C and M via the component rate and polar jet identities. Use `Flow.diff_Q` for Qd. The polar solves use `3Q, 3Qd, 24C` and the pressure row uses `32 K (12 M)/(24 G)`. The parameters are `d = 2 − e`, `16 h = 13 d² − 22 d − 48 H₂₂ + 24` and pole multiplier `4 H₁₃ − e j`. In the notation of ZeroLaws the three coefficients are `I², j, 0`. The last is zero because the K X term is absent in the V radial row. The constant n² in the X rate also drops under the X157 weights. X293 confirmed this correction to the preliminary notes.
- In 20 the curvature slot is k and `K=k²`. [Conic20.orbit](../../lean-pressure/QS/Proofs/AlgFastConicChart.lean) and `Orbit20.identities` supply the actual rows, including fullB and fullM. The solved variables are `L − 2α²` and `fullB − 4α Dβ`. The pressure input is `32 k² fullM/(24 G)` after substitution of DL, fullB and L. The frequency pair cancels by `model.guard_nu` and modes 19–22 vanish by particularity through order two. The proposed profile has `d = 2 − 4 b₂₀ + 2 b₀₂ − pp`, pole multiplier `Π/n` in the H normalization, and corrections `I₂², 3 b₁₁, n b₁₁`. The finite comparison with this profile is precisely the pending test.

## Checks and resume

Run from the worktree root. The first two commands passed locally. The third is the outstanding cluster target. After ORCH supplies a matching verified cache, run the last two commands. The scratch files are untracked diagnostics. X304.lean imports both applications and prints axioms for their two roots, their two verified tests and Data.prepared.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X304 lake build QS.Proofs.TransverseLargeTiltRows
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X304 lake lean scratch/X304V.lean
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X304 lake build QS.Proofs.AlgLargeTiltRowsCheck
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X304 lake build QS.Proofs.AlgLargeTiltRows QS.Proofs.TransverseLargeTiltRows
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X304 lake lean scratch/X304.lean
```

If the test fails, inspect the kernel result and distinguish exhaustion from a false comparison before changing the calculation. The pressure guide leaves the batch audit and comparator to ORCH. The sandbox mounts the Git index read-only for the sync wrapper. Named Git commits succeeded directly before sync.
