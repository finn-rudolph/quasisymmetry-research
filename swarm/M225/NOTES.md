STATUS 13:20 | now: R21 final step (derivative identity under Riccati, smooth ring of PressureRowModelRing) | since last: RankDiskSources (b=0 source coefficients), RankDiskRecenter stages 1-4: w, n, l of before 2 and curl_two_one (R21 = -2K n20' + K Hu11 - 2K(h+s')n11 + 4w02 - 2n02'/K + j/K) | next: Rep transfer to smooth J, then result
# M225 notes

Plan: 12 = (physical existence ∧ HasRows) ∧ (free identities on Data).
- Free identities (`FreeIdentitiesOn`): `change` is an exact polynomial identity given
  the low-degree structure of `before m` (no Riccati needed, by hand computation);
  `recentered` (b = 0) is an explicit degree-two computation using Riccati.
- Physical part: split into the construction (named sorry) and the finite
  equations from `IsStrengthDisk` (named sorry), with the easy fields proved.

## Progress
- `QS/Lib/RankDiskOrder.lean`: `HighOrder`/`LowDeg` on `Poly`, closure lemmas.
- `QS/Lib/RankDiskChange.lean`: shape of `before m`, `change_coeff` (the free change, exact,
  for every m ≥ 2, no smoothness of f, no tilt law).
- `QS/Lib/RankDiskJet.lean`: degree ≤ 2 coefficients via constantCoeff of du/dv; product rules.
- `QS/Lib/RankDiskPhysical.lean`: physical split, `central` proved.
- Hand computation (b = 0): R21 = E₂[uv] − 2E₁[vv] of `before 2`
  = K(d₃ − 2se + s²j) + j/K + 2K L₀ − 2K Dn₂₀ − (2/K) Dn₀₂ − 2K(h + s′) n₁₁, with
  n₂₀ = L₀²/(2K) + Kα²/2 − 1 + Ph/2 + D(L₀/(2K)) − K(h+s′)²/2, α = h + s′ + τ/K,
  n₁₁ = 2L₀τ − D(K(h+s′))/2, n₀₂ = Kτ²/2 + K L₀²/2 − D(K L₀)/2,
  w = −L₀/(2K) x² + K(h+s′)/2 xz + K L₀/2 z², ℓ = −(1+2n₂₀) xz − (n₁₁/2) z².

## 13:20 R21 stages (QS/Lib/RankDiskRecenter.lean)
- `before 2 = (x + n₂, z - l₂, 0 - w₂)` by rfl; coefficients pointwise where `K l ≠ 0`.
- w₂: (-L/2K, K(h+s')/2, KL/2). n₂ with w-atoms; l₂₁₁ = 1 + 2 n₂₂₀, l₂₀₂ = n₂₁₁/2 (exact, no K).
- `curl_two_one`: E₂(before 2)₁₁ - 2 E₁(before 2)₀₂ = -2K n20' + K Hu11 - 2K(h+s')n11 + 4w02 - 2n02'/K + j/K.
- Build time of the module ≈ 13 min (stage 4 simp/field_simp); acceptable, optimise only if needed.
