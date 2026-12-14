STATUS 12:50 | now: R21 (recentered, b=0) via a degree-two coefficient calculus | since last: skeleton, central slope, FreeIdentitiesOn.change proved (all m ≥ 2) | next: staged R21, then physical easy fields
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
