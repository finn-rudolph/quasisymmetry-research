STATUS 19:21 | now: closing flat_varUV, jetArray_flat, jet_system | since last: 37.proof assembled; flatness-to-equality and transport proved | next: open lemmas trace_estimate (8) and unique_continuation (12) stay sorry

# M255 notes

Target: `QS.BinormalTraceRotation.proof` in `lean-pressure/QS/Proofs/BinormalTraceRotation.lean`.
Helpers: `lean-pressure/QS/Proofs/CoreTrace*.lean`.

Plan (X154/continuation):
1. Bridge: M247 `exists_setting_near_core` (W with B·K > 0 and `Setting`).
2. Transport: the binormal entry at one core point gives it at every core point (first jet of B
   carried by rotations, since [R,B] = [R−K,B] is flat on Γ).
3. Local vanishing at each core point with nonzero entry: trace estimate (8) + Carleman unique
   continuation (12) give U = V = 0 near the point.
4. Flatness to equality: U = 0 near Γ ⇒ R = aK, Ka = 0, periods ⇒ a = 1 ⇒ K = R near Γ.
