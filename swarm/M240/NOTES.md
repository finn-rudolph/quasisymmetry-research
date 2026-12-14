STATUS 17:28 | now: done; result.md written | since last: check.sh PASS on 0f808d2 (only sorry: QS.ResonantBand.frenet_moment) | next: none (handoff: split frenet_moment into bracket identities along field lines + ODE endgame S6 706–712)

# M240 notes · 32 `QS.ResonantAzimuthal`

## State (commit 6596292)

`QS.ResonantAzimuthal.proof` builds. Its only `sorry` is the named lemma
`QS.ResonantBand.frenet_moment` (`QS/Proofs/ResonantBandFrenet.lean`): on the band over D,
`frenetRate (unitField B) (logStrength B) x = 0` (x = k'/k = 0) and
`2 * frenetTorsion .. x = frenetTwist .. x` (y = τ − λ/2 = 0). This is exactly the output of the
moment argument, S6 690–712 ("Thus x = y = 0 everywhere"), Q5 §3b.

History of the open part: `local_rotation` (98c4dbc) → `frame_rigid` (138fd5e, direct finish proved)
→ `frame_rigid` without `∇F ≠ 0` (720be6f) → `unitField_transverse` (3abaa58) → x = τ = λ = 0
(0597c95) → `frenet_moment` (6596292, closure proved via 08).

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
- `ResonantBandTwist.lean`: `FrenetHyp` (unit, div-free T with ∇_T T = ∇f ⊥ T, ∇f ≠ 0); frame trace;
  transverse components of ∇T are (−x, −τ; λ−τ, x); `toFrameHyp` from x = τ = λ = 0.
- `ResonantBandFrenet.lean`: `unitField`, `logStrength`, B·∇F = 0, DB(B) = ∇F/2 (dp = 0),
  ∇_T T = ∇f, div T = 0, `frenetHyp_band`; the open lemma `frenet_moment`.
- `ResonantBandClosure.lean`: J = λB (dp = 0), Bλ = 0 (div J = 0), λ = curl T·T; the field line
  γ(u) = Φ(μu) x0 (μ = |B(x0)|/c) is closed, unit speed, C³, with k and τ constant when x = 0,
  2τ = λ; 08 (`ClosedFrenetCircle.proof`) gives τ = 0; `frenet_scalars_eq_zero`, `frameHyp_band`.
- `ResonantBandLocal.lean`: `frame_rigid` (from `FrameHyp.rigid` + conversions), `local_rotation`
  (K = (c/(2|B|³/|∇F|)) L × (X − o) near each point).
- `ResonantAzimuthal.lean`: assembly.

Package check: `check.sh` PASS on 98c4dbc and on 0f808d2 (Lean = 6596292).

Sources: S6 648–730, Q5 §§3a–b, review/moments.md, X164/audit §1, X182 result/review.
Used: 03 (AngularDefect, for dp = 0 and dA = 0), 08 (ClosedFrenetCircle, closure). Not used: 35, 40, 41. PropagateFlow.lean (lane M235, for 35) has similar flow lemmas; restated with own
names in ResonantBandFlow so 32 does not import the proof of 35.
No GAP found: every formalized step agrees with S6 / Q5.
