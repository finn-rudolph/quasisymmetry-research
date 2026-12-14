STATUS 14:50 | now: check.sh on cd0faec; then exact row check (rowcheck.py) of moment_laws | since last: 15 reduced to 3 named open lemmas, all modules build | next: rowcheck, sharpen moment_laws, result.md

# M233 notes

Lean files (all `lean-pressure/QS/Proofs/`):

| file | content | open |
|---|---|---|
| `RankSliceEnergy.lean` | smoothness, `Dw = 2wx`, `Dm = 1 + 2y/w`, `R₂₁ = 4E' + w d₃` (from 12), `d₃ = 0`, `E` const, `E > 0`, constant k ⇒ constant τ | — |
| `RankSliceRows.lean` | `moment_laws`: both moment laws where `r > 0` from the lower rows | **open** (exact R₃₂, R₃₁ evaluation) |
| `RankSliceConic.lean` | `local_wave` (S' = 0 on an arc with x ≠ 0 ⇒ 2y = v + c/w), `conic_coeffs_zero` (Π = 0 on such an arc ⇒ p₁ = p₂ = p₃ = 0, uniform in p₃) | — |
| `RankSliceForcing.lean` | `IsDriftSystem`; `drift_arc_S_const`; `forcing_zero`, `dd_S_zero`, `deriv_S_zero`, `travelling_wave` (via M204's `stationary_S_moving`) | **open**: `drift_arc_S_const` (X156 §§2–4 with the drift) |
| `RankSliceDrift.lean` | `part_one` from 12's free identities | — |
| `RankSlicePhysical.lean` | `tests_independent`, `slice_vanishes`, `not_slice_vanishes`, `part_two` | **open**: `slice_vanishes` (X157 §§1(5),2,3) |
| `BinormalSliceRigidity.lean` | `binormalSliceRigidity_of : RankOneDisk → BinormalSliceRigidity`; `.proof` with `RankOneDisk.proof` | — |

Route notes:
- 12 enters only via `FreeIdentitiesOn.recentered` (R₂₁ = 4E' + K(d₃ − 2se + s²j) + j/K).
- `d₃ = 0`: E' = −K d₃/4 has a strict sign otherwise; contradicts periodicity (no integrals).
- Forcing: on an interval with x ≠ 0 either a mixed arc (open lemma gives S' = 0) or y ≡ 0 (S ≡ 0).
  Then `local_wave` and `conic_coeffs_zero`. The conic lemma: A²+B² = 4P₃Π + K, Am' + Bν' = 0 ⇒
  K m'² = B²(m'²+ν'²), m' = 1 + vν + cν², m'²+ν'² = 1 + (2v−1)ν + (2c+4E)ν² ⇒ quartic in ν.
- Part two's contradiction uses only `strict` (0 < H z for z ≠ 0), so flat minima are covered.
- `swarm/M233/rowcheck.py`: sympy re-implementation of Lean's rank-one rows (independent of
  X157/disk.py); control: 12's recentered R₂₁; main: R₃₂ = 4(Φ − S''), R₃₁ = 8(T-target − T') + 2m R₃₂.
