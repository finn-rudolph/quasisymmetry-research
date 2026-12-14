# M233 result — companion 15 (`QS.BinormalSliceRigidity.proof`)

No GAP found. The frozen statement is unchanged, and no change to it is proposed.

## Per statement

`QS.BinormalSliceRigidity.proof` (`lean-pressure/QS/Proofs/BinormalSliceRigidity.lean`): **proved
except for three named `sorry` lemmas of this lane**. It also uses 12 through `QS.RankOneDisk.proof`,
which belongs to another lane and is still `sorry` on this branch. `check.sh` passes; the audit row
reads `sorry: QS.RankOneDisk, QS.RankSlice.drift_arc_S_const, QS.RankSlice.row_identities,
QS.RankSlice.slice_vanishes`.

Both parts use 12 only through its second conjunct (`FreeIdentitiesOn`), and from it only the
recentered `R₂₁ = 4E' + K(d₃ - 2se + s²j) + j/K`. `RankSlice.binormalSliceRigidity_of_free` takes
exactly this hypothesis. **Lane M225 proves it without `sorry`** (`QS.RankDisk.freeIdentitiesOn`,
`QS/Lib/RankDiskFree.lean` on branch M225, same type). After integration,
`QS.BinormalSliceRigidity.proof := QS.RankSlice.binormalSliceRigidity_of_free
QS.RankDisk.freeIdentitiesOn` removes 12's open physical lemmas from 15. This was checked by a
scratch build, not committed: M225's twelve `RankDisk*.lean` were copied over this branch and the
swapped proof compiled. The `sorryAx` reachability of `check.py` then gives only
`row_identities`, `drift_arc_S_const` and `slice_vanishes`. The current proof also has
`QS.RankOneDisk.proof`.

### Open lemmas

1. **`QS.RankSlice.row_identities`** (`QS/Proofs/RankSliceRows.lean:49`), the exact third-degree
   rows.
   - Statement: in L (`h = 1`, `b = j = 0`) with `e = d₃ = 0`, `RegularOn univ`, the tilt law,
     `R₂₀ = 0` and constant energy `E`. At each point with `r = L₀² + y² > 0`:
     - `R₃₂ = 4(Φ - S'')`;
     - `R₃₁ = 8(Ψ - S' - 𝒯') + 2m R₃₂`.
   - Here `Φ = w[p₁ + 2p₂m + p₃(m² + w⁻²)]` and `Ψ = w[p₀ + 2p₁m + p₂(m² + w⁻²)]`, with
     `(p₀,p₁,p₂,p₃) = (3H₃₁/4, H₂₂/2, 3H₁₃/4, 3H₀₄)`. `𝒯 = Moments.T E (2E² - 2I²E) (2I) (2I - P)`.
   - Used by: `moment_laws` (proved from it with `LowerRowsOn`), then `driftSystem`, `part_one`
     and `part_two`.
   - Why open: it is a symbolic evaluation of `row 3 1` and `row 3 2` of `RankOneRows.lean` as
     polynomials in the jets of `k, τ, s, f₂`. This covers `shape 3`, `sources 3`, `longitudinal`
     through degree 3 and the potential through degree 4.
   - Size (`rowcheck.py size`, tilt law substituted):
     - `R₃₁` has 113 monomials over `3k⁴`;
     - `R₃₂` has 90 monomials over `6k²`;
     - jets up to `x'''`, `y⁗`, `f₂'''`.
   - Exact evidence: `swarm/M233/rowcheck.py` re-implements the Lean definitions in sympy
     (`rowcheck.txt`, PASS).
     - Control: it reproduces 12's recentered `R₂₁`.
     - Main: it substitutes `Dx = (2y - V)y - w/4` and `Dy = (V - 2y)x`, which is `E' = 0` where
       `r > 0`. It takes `Df₂` from `R₂₀ = 0`. Both identities then hold exactly.
   - What a Lean proof needs: M225's route for `R₂₁` (`RankDiskJet`, `RankDiskRecenter`,
     `RankDisk.Rep` into M201's ring `smooth J`, then `field_simp; ring`), extended from degree ≤ 2
     to degree ≤ 3. Then the substitution at a point with `r > 0`, where
     `V = 2y - ((x' + w/4)y - y'x)/r` is smooth. The alternative is the certificate technique of
     M205 (`QS/Lib/PressureInputRow3*.lean`).
2. **`QS.RankSlice.drift_arc_S_const`** (`QS/Proofs/RankSliceForcing.lean:51`), X156 §§2–4 with
   the drift.
   - Statement: on an interval where `w > 0`, `x ≠ 0 ≠ y`, and the forcing polynomial is not
     constant, `S' = 0`. The hypotheses are `w' = 2wx`, `m' = 1 + 2y/w`, `r = E - w/4`, and the
     two drifting laws `S'' = wΠ(m)` and `𝒯' = w(…) - S'`.
   - Used by: `IsDriftSystem.forcing_zero`, which is part one's travelling wave.
   - Why open: companion 10's version (`m' = 2y/w`) is M204/M207/M212's differential-field library
     (`MomentField*`, `TaylorFieldMixedArc`, about 3000 lines). It still has its own open
     `IsMixedArcState.false_of_place_mw` (`MomentFieldDependence.lean:42`).
   - What a Lean proof needs: X157/constant §1 lists the changes:
     - in §2, one extra constant component `∂_m` of the vector field;
     - in §3, `ζ̇ = e₀ - 4/N` and the cancellation in `(𝒯 + ζa)˙`;
     - in §4, the curve `(m_ν ν' - 1)² + ν'² = 4Eν² - ν`, with `m' → 1` at the poles of `w`.
3. **`QS.RankSlice.slice_vanishes`** (`QS/Proofs/RankSlicePhysical.lean:96`), X157 §§1 (5), 2, 3.
   - Statement: for the actual filling in L at `e = 0`, with drifting moments, a travelling wave,
     varying `k` and independent tests, `H(0,t) = 0` for `|t| < δ`.
   - Used by: `part_two`, through the proved contradiction `not_slice_vanishes`.
   - Why open: the remaining steps need several analytic constructions on the actual filling that
     are not formalized:
     - the local radial gauge centered at `(0,t)`;
     - the transport estimates `ρ = O(δ₀)` and `ρ_x, ρ_y = O(δ₁)`, from `Yρ = 0`, zero mean and
       `RelativeBounds`;
     - the recentered row (8) along the curves `X(·,t)`;
     - the energy estimate (9)–(10) for `D = T - T⁰`;
     - Gronwall in both directions (11).
   - The docstring lists the five steps with their exact inputs.
   - Proved for this route:
     - step 1, the reference motion (5): `axis_reference`, `RankSliceReference.lean`;
     - the Killing field along the axis: `killing_on_curve`;
     - the independence of the three tests: `tests_independent`;
     - the final contradiction: `not_slice_vanishes`.

### What is proved without `sorry` (lane modules `QS/Proofs/RankSlice*.lean`)

- **Energy** (`RankSliceEnergy`).
  - Smoothness, `w' = 2wL₀` and `m' = 1 + 2y/w` from the tilt law.
  - `R₂₁ = 4E' + w d₃` from 12.
  - `d₃ = 0` (`d₃_eq_zero`), `E` constant and `E > 0`.
  - If `k` is constant, then `τ` is constant (`constantOn_of_k_const`).
- **Conic** (`RankSliceConic`).
  - `local_wave`: `S' = 0` on an arc with `x ≠ 0` gives `2y = v + c/w`.
  - `conic_coeffs_zero`: `p₁ + 2p₂m + p₃(m² + w⁻²) = 0` on such an arc forces `p₁ = p₂ = p₃ = 0`,
    uniformly in `p₃`.
- **Forcing and wave** (`RankSliceForcing`, `RankSliceDrift`).
  - `forcing_zero`, `dd_S_zero`, `deriv_S_zero`.
  - `travelling_wave`: one pair `(v,c)` on the whole line, through M204's `stationary_S_moving`.
  - `part_one` from the free identities.
- **Reference** (`RankSliceReference`).
  - `f = (w/2 - C_*)T + k'N + k(τ - 2A_*)L` is constant on the wave.
  - `(kL + 2A_*T)' = -f × T`.
  - The Killing field `(k₀L₀ + 2A_*T₀) - f × (γ - γ(0))` equals `kL + 2A_*T` along the axis.
- **Physical** (`RankSlicePhysical`): `tests_independent`, `not_slice_vanishes` and `part_two`.
- **Entry points** (`BinormalSliceRigidity.lean`): `binormalSliceRigidity_of_free` (from the free
  identities) and `binormalSliceRigidity_of` (from 12).
- **Interface test** (`QS/Tests/RankSliceInterfaces.lean`).
  - 16 from 12–14 with `binormalSliceRigidity_of`.
  - The conic lemma on a sample.

## GAPs

None. Every step of X157/constant that was formalized or checked exactly agrees with the source:
- the two moment laws in the normalization of the Lean rows;
- the reference motion (5);
- the Killing field;
- the independence of the tests.

## Route departures

- **`d₃ = 0` without integrals.** Otherwise `E' = -w d₃/4` has a strict sign, so `E` is strictly
  monotone, which contradicts periodicity.
- **One conic lemma, uniform in `p₃`.** It replaces the case split on the forcing polynomial.
  - From `A² + B² = 4p₃Π + K` and `Am' + Bν' = 0` it gets `K m'² = B²(m'² + ν'²)`.
  - On the wave, `m' = 1 + vν + cν²` and `m'² + ν'² = 1 + (2v - 1)ν + (2c + 4E)ν²`. So a quartic in
    `ν = 1/w` vanishes on an interval.
  - The same lemma, with `P₂ = -β/2`, gives the independence of the tests `1, s, s² + ν²`.
- **Forcing on an interval with `x ≠ 0`.** Either `y ≠ 0` somewhere (a mixed arc, open lemma 2),
  or `y ≡ 0` and then `S ≡ 0`. `S''` vanishes on `r > 0` and on the interior of `r = 0`, hence
  everywhere by continuity.
- **The global wave.** It comes from M204's `stationary_S_moving` (one `(c,v)` across every zero of
  `r`), not by gluing local waves.
- **Moment laws.** They are reduced to two exact row identities in the Lean normalization (factors
  4 and 8, plus `2m R₃₂` in `R₃₁`). X157 has `R₃₂ = 4(Φ - S'')` and `R₃₁ = 8(Ξ - F)` in its own
  normalization.
- **The final contradiction.** It uses only the strictness `0 < H z` for `z ≠ 0`, at
  `t = min(δ, radius)/2`. A flat minimum is covered, and no order of the minimum is used.

## Proposed changes to frozen statements

None.

## Observations

- **One line removes 12's open lemmas from 15.** 15 needs only 12's free identities, and only
  `recentered`. M225 proves them without `sorry`. After integration, `binormalSliceRigidity_of_free
  QS.RankDisk.freeIdentitiesOn` makes 15 independent of 12's four open physical lemmas, including the
  disk construction.
- **What `row_identities` does not need.**
  - `R₃₀ = 0`: `R₃₁` and `R₃₂` do not contain `f₃`. Of the lower rows only `R₂₀` is needed, to fix
    `Df₂`. `R₂₁` holds automatically on the wave.
  - Periodicity: the identities are local at any point with `r > 0`.
  - The profile derivatives `P₁, A₁`, the quintic coefficients `H_{i,5-i}` and `H₄₀`: they do not
    occur in `R₃₁, R₃₂`. `R₃₁` has `H₀₄, H₁₃, H₂₂, H₃₁`; `R₃₂` has `H₀₄, H₁₃, H₂₂`.
  - The cubic `a₃`, together with `I` and `P`, occurs in the raw rows but cancels once `Df₂` is
    taken from `R₂₀` (`rowcheck.txt`).
- **Constant pressure.** It needs nothing extra: part one only uses `C = 2I - P`.
- **Periodicity in part one.** Part one uses periodicity only for `d₃ = 0`, for `E` constant and
  for the global wave.
- **Reusable lemmas.**
  - `conic_coeffs_zero`: any rank-one wave and any `p₃`.
  - `local_wave` and `tests_independent`.
  - `refVector_const`, `hasDerivAt_screw` and `killing_on_curve`: any unit-speed `C^∞` curve with
    `k > 0` on a wave.
  - `constantOn_of_k_const`.
  - `swarm/M233/rowcheck.py`: an independent sympy model of the Lean rank-one rows, usable for 13,
    14 and 16.
