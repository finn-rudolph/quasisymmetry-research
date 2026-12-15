# M255 result: 37 · rotation from the binormal trace

**GAP: none found.** The natural-language proof (X154/continuation §§1–4) is consistent with the
frozen statement. `QS.BinormalTraceRotation.proof` is **proved except for two named `sorry`
lemmas**, the two analytic estimates of the source: the fifth-derivative trace estimate (8) and
the unique continuation (12). Every other step is proved in Lean: the bridge (M247), the transport
of the test around the core, flatness of `U` and `V` on the core, the jet bookkeeping that turns
(8) into the hypothesis of (12), the union over core points, and the passage from flatness to
equality. No frozen module, no M247 module and no other lane's file was changed.

(check status: see the end of this file.)

## Per statement

| Statement | Status |
|---|---|
| `QS.BinormalTraceRotation.proof` (37) | proved except for `QS.CoreTrace.trace_estimate` and `QS.CoreTrace.unique_continuation` |

### The two open lemmas

Both are in `lean-pressure/QS/Proofs/CoreTraceLocal.lean`, with the source proof sketched in the
docstring. Notation: `U = varU B K o e = aK − R`, `V = varV B o e = [R, B]` (M247),
`pairComp U V k` the six components, `pds l` iterated coordinate derivatives, `lap` the
coordinate Laplacian, `jetNorm 4 U V y = Σ_{|l| ≤ 4} Σ_k |∂^l Z_k(y)|` (M247).

1. **`trace_estimate`** (X154 (8)–(11), §3). Hypotheses: those of 37 (`IsAngularFilling`,
   `HasCoreData`, `IsAxisCircle Γ o e r`, `MatchesRotationToAllOrders Γ K o e`), an M247
   `Setting W B K p`, a core point `x₀ ∈ Γ ∩ W` with `e·H_{x₀}e ≠ 0`. Conclusion: an open
   `O ∋ x₀`, `O ⊆ W`, and `C` with, for `y ∈ O`,
   `Σ_{l : Fin 3 → Fin 3} Σ_k |∂_l Δ Z_k(y)| ≤ C · jetNorm 4 U V y`
   (the third derivatives of `ΔU`, `ΔV` by the 4-jet).
   *What it needs:* the identities (2), (4), (5), (6), (7) of M247 (all proved), the frozen
   coefficient argument of §3: (9) from injectivity of `q ↦ (B·∇q, c·∇q, Δq)` on cubics, (10)–(11)
   for `W = ΔU₅`, `Z = ΔV₅`, and the injectivity of (10)–(11) at `x₀` from
   `β = N·(DB)L ≠ 0`, i.e. `e·H_{x₀}e = −(A/b)β ≠ 0`, plus persistence of bounded left inverses
   near `x₀`. At the core it uses `B = bT`, `c = c₀N`, `c₀ = F₀/r > 0`, `Dc` tangent, and
   `K = R`, `DK = DR` at `x₀` (all available from 04/05 and the flat agreement).
   *How it is used:* `local_vanishing`, through `jet_system`.
2. **`unique_continuation`** (X154 (12), §4). General, nothing about MHD: a finite family
   `Y : ι → E3 → ℝ` smooth on an open `O ∋ x₀`, with all `iteratedFDeriv` zero at `x₀`, and
   `Σᵢ|ΔYᵢ| ≤ C Σᵢ(|Yᵢ| + Σⱼ|∂ⱼYᵢ|)` on `O`, vanishes on an open neighborhood of `x₀`.
   This is the strong unique continuation property for the Laplacian with a Lipschitz lower
   order coupling (Carleman estimate with weight `r^{−t}`, `t ∈ ℕ + 1/2`, as in the source;
   also Aronszajn–Krzywicki–Szarski / Hörmander 17.2). *How it is used:* `local_vanishing`,
   with `Y = j³(U, V)` (`jetArray`).

## Structure of the proof (all in `lean-pressure/QS/Proofs/`)

| Step | Lean | Module | Status |
|---|---|---|---|
| Bridge: open `W ⊇ Γ` in `U`, `B·K > 0`, local hypotheses of X154 §1 | `CoreVariation.exists_setting_near_core` (M247) | CoreVariationCore | proved (M247) |
| Transport: the entry `e·H_x e` is the same at all core points | `CoreTrace.entry_eq`, `entry_ne_zero` | CoreTraceTransport | proved |
| `U`, `V` flat on the core | `CoreTrace.flat_varU`, `flat_varV`, `flat_varUV` | CoreTraceFlat, CoreTraceLocal | proved |
| Trace estimate (8) | `CoreTrace.trace_estimate` | CoreTraceLocal | **open** |
| `j³(U, V)` satisfies `|ΔY| ≤ C(|Y| + |∇Y|)` where (8) holds | `CoreTrace.jet_system`, `jetArray_flat`, `lap_pds_eqOn` | CoreTraceLocal | proved |
| Unique continuation (12) | `CoreTrace.unique_continuation` | CoreTraceLocal | **open** |
| `U = 0` near each core point | `CoreTrace.local_vanishing` | CoreTraceLocal | proved from the above |
| Flatness to equality: `U = 0` near `Γ` ⇒ `K = R` near `Γ` | `CoreTrace.matchesRotationNearCore_of_varU` | CoreTraceEquality | proved |
| Assembly (union over core points) | `QS.BinormalTraceRotation.proof` | BinormalTraceRotation | proved from the above |

## Where the route departs from the source

- **Transport (shorter, different).** The source transports the first jet of `B` by rotations
  using that `[R, B] = [R − K, B]` is flat. I use instead only `⟨∇Ψ, K⟩ = 0` (from
  `∇Ψ = B × K`), `dΨ = 0` on `Γ`, and `K = R`, `DK = DR` on `Γ` (orders 0 and 1 of the flat
  agreement). With `P = dΨ`, `Q = d²Ψ`, `T = d³Ψ`, differentiating `P(K) = 0` twice along `e` at a
  core point `z` gives `T_z(e, e, R z) = 0` (since `P_z = 0`, `DK_z e = e × e = 0`). By symmetry of
  `T_z`, the derivative of `v ↦ Q_{ρ_v x}(e, e)` along the rotation orbit is `T_z(R z, e, e) = 0`.
  The orbit is the whole core because the flow of `K` on `Γ` is the rotation (existing
  `AngularAssembly.flow_eq_rotatePoint_on`). Neither `[K, B] = 0`, nor `V`, nor the second jet of
  `K − R` is needed for the transport.
- **Flatness to equality.** As in the source: `div U = Ka` (M247's computation), so `Ka = 0`
  where `U = 0`; on a neighborhood saturated by the action (tube lemma, compact core and period
  `2π`), the curve `w ↦ Φ(aw, y)` solves the rotation ODE (`ODE_solution_unique_univ`), so
  `Φ(2πa, y) = y` and freeness gives `a ∈ ℤ`. The source compares the two least periods; I only
  use that the action returns at `2πa` and that `a` is within `1/2` of `1` near the core
  (continuity, `a = 1` on `Γ`), so `a = 1`. No connectedness and no avoidance of the rotation
  axis is needed.
- **Jet system.** The source says `Y = j³(U, V)` satisfies `|ΔY| ≤ C(|Y| + |∇Y|)` by (8).
  `jet_system` proves it: entries of order `< 3` have `ΔY` a first derivative of order-`≤ 3`
  entries; order-3 entries have `ΔY = ∂³ΔZ` (commuting derivatives on the open set), bounded by
  (8), and the 4-jet is bounded by the array and its first derivatives.

## Proposed changes to frozen statements

None.

## Observations

- **Hypotheses used by the proved steps.** The transport uses only the primitive identity
  `∇Ψ = B × K`, criticality on `Γ`, the free action on `Γ` and orders 0–1 of the agreement.
  Flatness to equality uses `U = 0` on an open set, `div K = 0`, the free action and order 0 of
  the agreement. All further hypotheses of 37 enter only through `trace_estimate` (and M247's
  bridge).
- **Reusable lemmas.**
  - `CoreTrace.IsFlatAt` kit (`CoreTraceFlat`): flatness under bilinear maps with a smooth
    partner (Leibniz bound on open sets), derivatives, linear maps, differences, coordinate
    derivatives, local congruence.
  - `CoreTrace.exists_saturated`: a neighborhood of a compact invariant set whose whole orbits
    stay in a given open set, for any continuous `2π`-periodic action.
  - `CoreTrace.matchesRotationNearCore_of_varU`: for 38 and 39 too. Their local vanishing of `U`
    on some open `W ⊇ Γ` is exactly the remaining input.
  - `CoreTrace.unique_continuation` is stated generally and is the same unique continuation 38
    may need.
  - `CoreTrace.entry_eq`: the binormal Hessian entry is constant along the core under flat
    agreement (order 1 suffices).
- **Use for 40.** 38's local vanishing would plug into the same `local_vanishing` →
  `matchesRotationNearCore_of_varU` chain.
