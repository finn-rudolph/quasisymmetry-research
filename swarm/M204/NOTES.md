STATUS 06:15 | now: optional extras | since last: open step split along the source into mixed_arc_dependent (§§2–3) and mixed_arc_S_const_of_dependent (§4); result.md written; check.sh PASS | next: final check and sync

# M204 notes · periodic moment rigidity (companion 10)

## State
- `QS.PeriodicMomentRigidity_witness.proof`: **proved** (standard axioms).
- `QS.PeriodicMomentRigidity.proof`: proved except for X156/rigidity §§2–4 (`S` constant on a
  mixed arc, `mixed_arc_S_const`), itself split into the open lemmas `mixed_arc_dependent`
  (§§2–3, `q(m, w) = 0` for a nonzero real polynomial) and `mixed_arc_S_const_of_dependent` (§4).
- `lean-pressure/check.sh` passes.

## Files (all `lean-pressure/QS/Proofs/`)
| File | Content |
|---|---|
| `PeriodicMomentCalculus.lean` | generic: `periodic_deriv`, `periodic_const_deriv_eq_zero`, `div_const_of_wronskian`, `deriv2_eq_of_eqOn`, `clopen_glue` (abstract gluing across stops) |
| `PeriodicMomentIdentities.lean` | `r ≥ 0` lemmas; minimal-hypothesis identities `smooth_r_of`, `smooth_S_of`, `deriv_r_of`, `energy_deriv_of`, `twist_of`, `r_mul_u_of`, `r_mul_v_of`; `IsPeriodicMomentSolution.*` wrappers |
| `PeriodicMomentConstant.lean` | `deriv_S_eq_zero_of_const`; `PeriodicMoment.stationary_S_moving` (m-free); `rigid_of_stationary_S` (any P); `rigid_of_const` |
| `PeriodicMomentMixedArc.lean` | open `mixed_arc_dependent`, `mixed_arc_S_const_of_dependent`; `mixed_arc_S_const` from them; `quartic_coeffs_zero`; `injOn_of_deriv_ne`; `IsPeriodicMomentSolution.no_mixed_arc` (X156 §5 "A mixed arc", proved) |
| `PeriodicMomentNonconstant.lean` | `const_of_x_arc` (X156 §5 "Other directions"); `rigid_of_nonconst` |
| `PeriodicMomentRigidity.lean` | split on `p₁ = p₂ = p₃ = 0` |
| `PeriodicMomentRigidity_witness.lean` | witness |

## Mathematical route
Global identities from energy alone (no division by r): `u = x' + w/4`, `v = y'`, `Q = 2Ey - S`:
`xu + yv = 0`, `xv - yu = -Q`, hence `r u = yQ`, `r v = -xQ`. With `F = wQ`:
`rF' - r'F = -w r S'`.

1. Constant P: `S'' = -α`, periodic ⇒ `S' ≡ 0`.
2. `S' ≡ 0` (any P) ⇒ `x = y = 0`: if `r(s₁) > 0`, `c = F/r (s₁)`, `ψ = F - c r`, `φ = x' + w/4 - cy/w`,
   `χ = y' + cx/w`; `rψ' = r'ψ`, `rφw = yψ`, `rχw = -xψ`. `clopen_glue`: the set where `φ, χ` vanish
   near a point is clopen; at a stop `x' = -w/4 ≠ 0` (isolated zero) and `r'' = w²/8 ≠ 0`, so the two
   constants `ψ/r` on either side agree by continuity of `ψ''`. Then `(x - cm/2)' = -w/4 < 0`
   contradicts periodicity (no integral needed).
3. Nonconstant P, mixed arc (`xy ≠ 0` on `(a,b)`): open lemma gives `S' = 0` there. Then
   `F = cr`, `x' = -w/4 + cy/w`, `y' = -cx/w`, `k = 2y - c/w` constant, `m' = ν(k + cν)`,
   `m'² + ν'² = 4Eν² - ν`, `Π := p₁ + 2p₂m + p₃(m²+ν²) - αν = 0`. Uniform identity
   `Π_m² + Π_ν² = 4p₃Π + K`, `K = 4p₂² - 4p₁p₃ + α²`, plus `Π_m m' + Π_ν ν' = 0` give the quartic
   `K ν²(k + cν)² = (2p₃ν - α)²(4Eν² - ν)`; `ν` injective (Rolle) ⇒ coefficients vanish ⇒
   `α = p₃ = 0`, then `p₂ = 0` (⇒ `p₁ = 0`) or `k = c = 0` (⇒ `y = 0`). Only the first row is used.
4. Nonconstant P, other directions: on an interval with `x ≠ 0` (no mixed subarc) `y = 0`, `m`
   const, `S ≡ 0`, `x' = -w/4`, `T = g/w`; first row is a quadratic in `ν` ⇒ `p₃ = α = 0`,
   `p₁ + 2p₂m = 0`; the squared second row is a quartic in `ν` ⇒ `g = β = p₂ = 0` ⇒ `p₁ = 0`.
   So `x ≡ 0`, `w`, `y²`, `y` constant; periodic `m` with constant `m' = 2y/w` ⇒ `y = 0`.

## Open lemma
`mixed_arc_S_const`: global smooth `w,x,y,m`, equations on `Ioo a b`, `(p₁,p₂,p₃) ≠ 0`,
`x, y ≠ 0` on the arc ⇒ `S' = 0` on the arc. Source X156 §2 (transcendence degree ≤ 2),
§3 (algebraic dependence of `m, w`), §4 (no pole of `S` on the compact curve). Needs a
differential-field/Puiseux/compact-curve library; not attempted in Lean.

## Lean pitfalls met
- `set c := ...` lets `field_simp` unfold `c`; use `obtain ⟨c, hc⟩ : ∃ c, c = ... := ⟨_, rfl⟩`.
- `hψs.deriv'.deriv'` fails to unify `∞ = ?n + 1 + 1`; use `(hψs.iterate_deriv 2).continuous`.
- `Π` is a token: do not name hypotheses `hΠ`.
- Pass all coefficients explicitly to `quartic_coeffs_zero` (the `by` block is elaborated last).
