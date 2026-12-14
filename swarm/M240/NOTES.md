STATUS 16:20 | now: package check running on 98c4dbc | since last: 32 proved except one named lemma (local_rotation) | next: check, then refine/attack the open lemma

# M240 notes · 32 `QS.ResonantAzimuthal`

## State (commit 98c4dbc)

`QS.ResonantAzimuthal.proof` builds. Its only `sorry` is the named lemma
`QS.ResonantBand.local_rotation` (`QS/Proofs/ResonantBandLocal.lean`): near every point of the band
over D, `K =ᶠ[𝓝 x] rotationField o e` for some o, e (any length, any sign). This is S6 662–730.

Modules (lean-pressure/QS/Proofs/), all sorry-free except Local:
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
- `ResonantBandLocal.lean`: the open lemma.
- `ResonantAzimuthal.lean`: assembly.

Sources: S6 648–730, Q5 §§3a–b, review/moments.md, X164/audit §1, X182 result/review.
Not used: 35, 40, 41. PropagateFlow.lean (lane M235, for 35) has similar flow lemmas; restated with own
names in ResonantBandFlow so 32 does not import the proof of 35.
