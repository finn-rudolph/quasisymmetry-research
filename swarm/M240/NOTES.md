STATUS 17:12 | now: reducing the open lemma to the source's scalars x, τ, λ (time-boxed to 19:05) | since last: check PASS on 98c4dbc; k > 0 proved; direct finish (frame calculus) proved; open lemma narrowed to `unitField_transverse` (3abaa58) | next: frame components, then final check.sh, result.md

# M240 notes · 32 `QS.ResonantAzimuthal`

## State (commit 3abaa58)

`QS.ResonantAzimuthal.proof` builds. Its only `sorry` is the named lemma
`QS.ResonantBand.unitField_transverse` (`QS/Proofs/ResonantBandFrenet.lean`): on the band over D,
`T = B/|B|` has no transverse derivative, `DT(w) = 0` for `w ⊥ B`. This is the output of the moment
argument (x = y = 0) and closure (τ = λ = 0), S6 702–718, Q5 §3b ("Now T has no transverse
derivatives").

History of the open part: `local_rotation` (98c4dbc) → `frame_rigid` (138fd5e, direct finish proved)
→ `frame_rigid` without `∇F ≠ 0` (720be6f) → `unitField_transverse` (3abaa58).

Modules (lean-pressure/QS/Proofs/), all sorry-free except Frenet:
- `ResonantBandPairing.lean`: dp = 0 and A' = 0 at zero speed from 03 `zero_speed`; A ≡ c ≠ 0 on D;
  F K = A B at zero speed.
- `ResonantBandCurl.lean`: `curl_congr`, `curl_azimuthal` (any e, off the line), coordinates via
  `FillingExampleCalculus` (lane M192).
- `ResonantBandFlow.lean`: `crossCLM`, `flow_eq_rotatePoint` (on an invariant W where K = e×(x-o),
  Φ v = rotation by ‖e‖ v about e/‖e‖), `norm_eq_one_of_free` (stabilizer 2πℤ ⇒ ‖e‖ = 1),
  `image_leaf_eq`.
- `ResonantBandGlue.lean`: `rotationField_eq_of_eventuallyEq` (affine uniqueness),
  `image_mem_nhds_of_gradient_ne_zero` (s open map), `exists_rotationField_of_local` (gluing over D by
  connected leaves + D preconnected; no connectedness of the band needed).
- `ResonantBandField.lean`: `field_eq_azimuthal` (B = (c/‖R‖²) R from F K = c B, B·K = c, K = R).
- `ResonantBandCurvature.lean`: `strengthGrad_ne_zero` (∇F ≠ 0 on the band over D: a critical point
  of F stays critical along the action (det = 1), there DB(B) = 0, the orbit is affine, contradiction
  with Φ_{2π} = id).
- `ResonantBandFrame.lean`: `FrameHyp W T f` (unit T, T ⊥ ∇f ≠ 0, DT(w) = ⟨T,w⟩∇f) ⇒ Hessian of f,
  `FrameHyp.rigid`: L fixed, centres project to one point ⊥ L, e^{2f}/|∇f|² constant (S6 719–724).
- `ResonantBandFrenet.lean`: `unitField`, `logStrength`, B·∇F = 0, DB(B) = ∇F/2 (dp = 0),
  ∇_T T = ∇f, `frameHyp_band`; the open lemma `unitField_transverse`.
- `ResonantBandLocal.lean`: `frame_rigid` (from `FrameHyp.rigid` + conversions), `local_rotation`
  (K = (c/(2|B|³/|∇F|)) L × (X − o) near each point).
- `ResonantAzimuthal.lean`: assembly.

Package check: `check.sh` PASS on 98c4dbc (≈ 20 min).

Sources: S6 648–730, Q5 §§3a–b, review/moments.md, X164/audit §1, X182 result/review.
Not used: 35, 40, 41. PropagateFlow.lean (lane M235, for 35) has similar flow lemmas; restated with own
names in ResonantBandFlow so 32 does not import the proof of 35.
No GAP found: every formalized step agrees with S6 / Q5.
