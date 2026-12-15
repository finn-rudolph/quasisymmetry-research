# M249 result — `QS.NonzeroPairingJoin.proof` (companion 33), continuation at nonzero pairing

No GAP. No frozen statement changed, none proposed. `swarm/sw lean-pressure M249 check.sh` on the last Lean commit `3bbfbc2` gave **PASS**, exit 0. Forbidden constructs: 0 hits. The status table reads `QS.NonzeroPairingJoin.proof  frozen  sorry: QS.NonzeroJoin.carleman_unique_continuation, QS.ResonantAzimuthal`.

## Per statement

**`QS.NonzeroPairingJoin.proof`
([NonzeroPairingJoin.lean:208](../../lean-pressure/QS/Proofs/NonzeroPairingJoin.lean#L208)): proved
except for one named `sorry` lemma of this lane, `QS.NonzeroJoin.carleman_unique_continuation`.** It
also uses 32 through `ResonantAzimuthal.proof`, which is still the stub of its own lane.

```
NonzeroPairingJoin.proof :=
  NonzeroJoin.nonzeroPairingJoin_of ResonantAzimuthal.proof MagneticTimeAnalytic.proof AngularDefect.proof
```

31 and 03 are proved, so they add no `sorry`. `#print axioms` gives `propext, sorryAx, Classical.choice,
Quot.sound` for `NonzeroPairingJoin.proof` and `local_cauchy`. The `sorryAx` comes only from
`carleman_unique_continuation` and `ResonantAzimuthal.proof`. Every other lemma of the lane uses only the
three standard axioms. For example `normalized_system`, `lines_meet_orbits`, `orbit_patch`,
`exists_transverse_orbit`, `flow_eq_rotatePoint_along` and `strain_sub_rotation`. Both directions and the
speed-zero case are covered. `nonzeroPairingJoin_of` treats the sides `s < t₀` and `s > t₀` together. Leaves
with `a = 0` go through 32.

### The open lemma

**`carleman_unique_continuation`
([NonzeroJoinCarleman.lean:39](../../lean-pressure/QS/Proofs/NonzeroJoinCarleman.lean#L39)), S6
lines 577–616, Q5 §5c.2–3.** This is a pure PDE statement with no MHD hypothesis. The data are:
- `W` open;
- `B` smooth, nonzero and divergence-free on `W`;
- `H` and `r` smooth, with `B r = 0`;
- `U` smooth with `U ⊥ B`;
- smooth coefficients `ℓ₀, ℓ₁ : W → E3 →L ℝ` and `M₀, M₁ : W → E3 →L E3`.

`U` satisfies the normalized system (eq:normalized):

  `div U = ℓ₁(BU) + ℓ₀(U)`,  `B(BU) = -∇⟪U, ∇H⟫ + M₁(BU) + M₀(U)`.

Assume the guard `dH(∇r × B)(x₀) ≠ 0` at `x₀ ∈ W`, and that `U = 0` near `x₀` on one side `r < r(x₀)` or
`r > r(x₀)`. Then `U = 0` near `x₀`.

- **Why it is open.** It is the analytic core of S6: the decomposition `U = (u/|∇H^⊥|) N + z L` and the
  jet bounds (eq:ulap) and `|L j¹z| ≲ |j²u| + |j¹U| + |j¹Z₁|`, then three weighted estimates with
  `φ = -r + b r² - ε|x|²`. These are the Carleman estimate for `Δ`, the transport estimate along `L`,
  and the magnetic estimate (eq:bint), which uses `div B = 0` and `B r = 0`. Last comes absorption after a
  cutoff. Mathlib has no Carleman estimates, and no weighted `L²` integration by parts on compactly
  supported functions in the form needed. This is a separate analysis formalization. It is not a
  missing calculus step.
- **What it needs.** I checked the S6 argument against the hypotheses. Each step uses only the system,
  `div B = 0`, `B r = 0`, `U ⊥ B` and the guard. The guard gives `∇r ≠ 0` and `B × ∇H ≠ 0` near `x₀`
  (S6's `κ > 0`), and `L r ≠ 0` for the binormal `L ∝ B × ∇H` (S6's `L ⋔ {s = const}`). `B ≠ 0` is
  implied near `x₀` by the guard; it is kept only for readability.
- **How it is used.** [`local_cauchy`](../../lean-pressure/QS/Proofs/NonzeroJoinCauchy.lean#L73)
  applies it with:
  - `W = V ∩ {A ∘ s ≠ 0}`, `r = s` and `H = 𝓗 = p + F/2`;
  - `U = v - (⟪B, v⟫ / A) K` (`acrossPart`);
  - coefficients from `normalized_system`.

  It converts the lane's geometric guard `⟪B × ∇F, ∇s⟫ ≠ 0` into `d𝓗(∇s × B) ≠ 0` through
  `pressure_deriv_tangent`, since `dp = 0` on leaf tangent planes. `local_cauchy` is then applied to
  `v = K - R` all around one `K` orbit.
- **A possible split for a later lane.** (i) The pointwise jet bounds as calculus. (ii) The three
  weighted estimates as statements on `C_c^∞` functions in a small ball. (iii) The absorption.

### Proved in this lane (no `sorry`)

| module | content |
|---|---|
| `NonzeroJoinGeometry` | The label is an open map (`label_image_mem_nhds`). Affine rotation fields that agree on a nonempty open set are equal. `orbit_patch`: local proportionality `K - R ∥ K` near a compact `K` orbit, plus divergence and least periods, gives an open `Φ`-saturated patch with `Φ_w = ρ_w`. `flow_eq_rotatePoint_along`: 31 along `Φ_w ∘ γ` and `ρ_w ∘ γ`. No strength variation is used. |
| `NonzeroJoinLines` | In a joint chart `B/F` has a constant coefficient vector `β` (`chart_field_direction`). It is independent of the orbit vector `k = ε(N, M)` when `a ≠ 0` (`chart_independent`). The chart is onto leaf tangent planes (`chart_tangent_surj`). `exists_trajectory_reparam` reparametrizes the `B/F` line by `∫ 1/F` into a magnetic trajectory on all of ℝ. `lines_meet_orbits`: every magnetic line of a leaf with `a ≠ 0` meets every `K` orbit of that leaf. No strength variation is used. |
| `NonzeroJoinVariation` | Strength variation on the leaf gives a tangent `dF ≠ 0`. It holds on a whole `K` orbit, and there `⟪B × ∇F, ∇s⟫ ≠ 0` when `A ≠ 0` (`exists_transverse_orbit`). |
| `NonzeroJoinNormal` | **`normalized_system` (S6 563–575)** with explicit smooth coefficients, see below. Also `field_convective`, i.e. `(B·∇)B = ∇(p + F/2)`. |
| `NonzeroJoinCauchy` | `local_cauchy`, from `normalized_system` and Carleman. `pressure_deriv_tangent`. `strain_sub_rotation`: 03, `[K, B] = 0` and `R` Killing give the strain hypothesis for `K - R`. |
| `NonzeroPairingJoin` | `matches_of_zero_interval` (32 plus affine identification), `eq_of_side`, and the assembly `nonzeroPairingJoin_of`. |

## Route

The route follows S6 lines 553–620, Q5 §5c and X162 §5.
1. Strength variation gives a `K` orbit on the joining leaf with `⟪B × ∇F, ∇s⟫ ≠ 0`.
2. Along that orbit, `local_cauchy` for `v = K - R` gives `A(K - R) = ⟪B, K - R⟫ K` near each orbit point.
3. `orbit_patch` gives an open saturated patch `P` on which `Φ_w = ρ_w`.
4. On leaves with `a ≠ 0`, every `B` line meets `P` (`lines_meet_orbits`), and 31 propagates `Φ_w = ρ_w`, hence `K = R`.
5. On open intervals with `a = 0`, 32 gives a single rotation, which equals `R` on `P`.
6. The bad labels form an open set (the label is open) inside `{a = 0}`, so they lie in an open zero interval. That is a contradiction.

### Departures from the source

- **No case split on the zero set of `a`.** Step 6 replaces S6's "remaining zero leaves follow by
  continuity" by openness of the failure set and 32 on open zero intervals.
- **Least periods.** `orbit_patch` needs only the multiplier `c ∈ (1/2, 3/2)`, which comes from
  continuity. Then `Φ_{2πc} x = ρ_{2π} x = x` and freeness force `c = 1`. Neither the full "least period
  2π" argument nor a sign argument is needed.
- **31.** Only the trajectory clause of 31 is used, not the variation clause.
- **S6's guard.** S6's `κ > 0, L ⋔ {s = const}` is taken in the form `⟪B × ∇F, ∇s⟫ ≠ 0`, which is what
  strength variation produces directly. It equals `2⟪∇𝓗, ∇s × B⟫` because `dp` vanishes on leaf tangent
  planes. The pressure is constant on leaves; the derivative goes through the joint chart.
- **Normalized system.** It is derived by differentiating the strain identity of `U` along `B` against a
  fixed test vector `w`. This uses the symmetry of second derivatives of `f` and `s`. The source uses
  the Cartan formula for `𝓛_B ξ`; the result is the same. The coefficients are explicit, with
  `α = ⟪B, K⟫ = A(s)` and `G = DB(B) = ∇𝓗`:
  - `ℓ₁ = ⟪K, ·⟫/α`;
  - `ℓ₀ = (−⟪DB K, ·⟫ + (|K|²/α)⟪G, ·⟫)/α`;
  - `M₁ z = −(⟪z, G⟫/α) K`;
  - `M₀ = (·)ᵀ` of `w ↦ λ(w) G + D²B(B, w) + DB DB w − (⟪K, w⟫/α) DG(B)`, where
    `λ = (dα − ⟪K, DB ·⟫ + h_s ds − ⟪DK(B), ·⟫)/α`.

  The transpose is in coordinates (`transposeE`).

## Observations

- **`M₁` is rank one.** In the second equation the `(DB)ᵀ(BU)` terms cancel, so
  `M₁ z = −(⟪z, ∇𝓗⟫/A) K`.
- **`normalized_system` needs no angular leaves.** It uses 03 only through `HasRegularDefect`:
  `label_lie_eq`, `label_transport` and `label_smooth`. It holds for any solenoidal `v` with transported
  strain. The leaves (`HasAngularLeaves`) enter `local_cauchy` only through `pressure_deriv_tangent`.
- **The Carleman lemma is MHD-free.** Any future use of the continuation argument can reuse it, for
  example X186.
- **Lemmas worth reusing.** In `Geometry` and `Lines` no lemma uses strength variation, which is
  useful for X186:
  - `lines_meet_orbits`, `exists_trajectory_reparam`, `chart_tangent_surj`;
  - `orbit_patch`, `flow_eq_rotatePoint_along`, `label_image_mem_nhds`;
  - `pressure_deriv_tangent`, `field_convective`;
  - `innerL` and `transposeE`, for smooth families of linear maps in `E3`.
- **Imports.** `NonzeroJoinGeometry` imports 35's helper `QS.Proofs.PropagateFlow`, which imports only
  `Defs` and `Lib`, so there is no cycle. It does not use 35 or 40.
