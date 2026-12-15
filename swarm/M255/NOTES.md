STATUS 19:37 | now: algebra for X154 (9): uniform injectivity on cubics | since last: check.sh PASS at 29c2206; 37.proof proved except trace_strain (9), trace_from_strain (10)-(11), unique_continuation (12); (9) for Δd proved from row5 | next: prove cubic algebra, state remaining relations precisely, final check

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

State (19:40): steps 1, 2, 4 proved; step 3 = trace_estimate (split: trace_strain open,
trace_lap_vard proved, trace_from_strain open) + jet_system (proved) + unique_continuation (open)
+ flat_varUV (proved). Modules: CoreTraceEquality, CoreTraceTransport, CoreTraceFlat,
CoreTraceLocal. Full check: `LEAN_NUM_THREADS=1 SW_TIMEOUT=3500 SW_MEM_GB=4 swarm/sw
lean-pressure M255 check.sh` (about 5 min with a warm cache); PASS at 29c2206.
