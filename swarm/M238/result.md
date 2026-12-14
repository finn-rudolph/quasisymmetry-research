# M238 result: statement 42, `QS.PreferredHelicity.proof`

GAP: none. No frozen statement or proved fact is affected.

## Status

`QS.PreferredHelicity.proof` in `lean-pressure/QS/Proofs/PreferredHelicity.lean` is **proved except for one
named `sorry` lemma**, `QS.PreferredPlane_meridian`. `check.sh` passes and reports
`QS.PreferredHelicity.proof  frozen  sorry: QS.PreferredPlane_meridian`. The frozen statement, all inputs, all
consumers and other lanes' files are unchanged. All helpers are non-public and prefixed `Preferred`. The proof does
not use statement 41 (`AngularRigidity`). The nonconstant waveform hypothesis is used: it is what gives `M p = N q`.

### The open lemma

```lean
theorem PreferredPlane_meridian {Ω : Set (ℝ × ℝ)} {σ : ℝ × ℝ → ℝ} {t : ℝ} (hΩ : IsOpen Ω)
    (h0 : (0 : ℝ × ℝ) ∉ Ω) (hσ : ContDiffOn ℝ 1 σ Ω)
    (hreg : ∀ w ∈ Ω, σ w = t → fderiv ℝ σ w ≠ 0)
    (hconn : IsConnected {w | w ∈ Ω ∧ σ w = t})
    (hcpt : IsCompact (insert 0 {w | w ∈ Ω ∧ σ w ≤ t}))
    (hnhds : insert 0 {w | w ∈ Ω ∧ σ w ≤ t} ∈ nhds (0 : ℝ × ℝ)) :
    ∃ h : ℝ → ℝ × ℝ, Continuous h ∧ h (2 * π) = h 0 ∧ (∀ v, h v ∈ Ω ∧ σ (h v) = t) ∧
      (HasWinding h 1 ∨ HasWinding h (-1))
```

This is pure planar topology with no reference to the filling. In words: if a connected regular level curve bounds
a compact sublevel region that has the origin as an interior point, then it carries a closed loop winding ±1 about
the origin.

**Why it is true.**
- R = {0} ∪ {σ ≤ t} is compact and 0 is an interior point.
- Points with σ < t are interior. Regularity shows that every point of the level set L = {σ = t} is a boundary
  point. So ∂R = L.
- L is a compact connected regular C¹ curve, i.e. one C¹ Jordan curve.
- It bounds R, which contains 0 in its interior, so it winds ±1 about 0. This is the winding part of the Jordan
  curve theorem.

The connectivity hypothesis is not needed for the truth of the lemma. Without it, some component of L winds ±1.
It is supplied because it makes the lemma weaker.

**Why it is open.** Mathlib has no classification of compact 1-manifolds, no Jordan curve theorem, and no
argument principle or degree theory for such boundaries. Building them was not feasible in the time.

**How it is used.**
1. `PreferredLeaf_meridian` (proved) applies the lemma on the meridian half-plane:
   - φ(w) = o + (r + w₁) d + w₂ e, with Ω = {w : r + w₁ > 0, φ w ∈ U \ Γ} and σ = s ∘ φ;
   - on the half-plane, `coreProjection o e r ∘ φ = id` (`PreferredMeridian_core`);
   - the hypotheses come from the filling:
     - **compactness:** {0} ∪ {σ ≤ t} is the core projection of `inside U Γ s t` cut by the closed half-plane. This
       uses the `enclosed` field, offAxis below, and the fact that the half-plane meets Γ only at φ 0;
     - **neighbourhood:** Γ ⊆ interior (inside t);
     - **regularity:** s is rotation invariant, so ∇s ⊥ e × d on the half-plane, and ∇s ≠ 0;
     - **connectivity:** L is the core projection of the connected leaf, because every rotation orbit meets the
       open half-plane (`PreferredRot_toHalfPlane`, using offAxis).
   - The result is a closed loop on the leaf S_t whose core winding is ±1.
2. `PreferredRep_main` lifts that loop through any chart X. This gives a k₁ + b k₂ = ±1, so the core windings
   (k₁, k₂) are coprime. With `M p = N q`, `p k₁ + q k₂ = 0` and `p n₁ + q n₂ = 1`, this forces
   (k₁, k₂) = ±(M, -N) and a unimodular winding matrix (`PreferredInt_main`).

A fully topological alternative avoids the half-plane: flow by ∇s/|∇s|² on the compact band {t₁ ≤ s ≤ t} to
deform a small normal circle about Γ onto S_t. It needs a global flow and homotopy invariance of the winding, which
is no easier in Mathlib.

## Route (as formalized)

For one leaf S = S_t and one primitive representation (X, M, N, b):

1. **Arguments** (`PreferredArgument_exists`). W_e∘X and Z_{e,d}∘X are nonvanishing doubly periodic maps of ℝ².
   They have continuous arguments, by lifting through `Complex.exp` with ℝ² simply connected. Their periods give
   the windings (k₁, k₂) and (n₁, n₂). Any lattice line (aτ, cτ) winds a k₁ + c k₂ (`PreferredArgument_winding`).
   Windings are unique (`PreferredWinding_unique`).
2. **Path lifting** (`PreferredChart_covering`, `PreferredChart_lift`). X : ℝ² → S is a covering map: the
   quotient by (2πℤ)², with the quotient map obtained via the compact square. Paths on S lift.
3. **The rotation orbit** through X 0 lifts to a path from 0 to 2π(p, q):
   - invariance of |B| with a nonconstant waveform gives M p = N q (`PreferredPhase_const`);
   - invariance of W_e gives p k₁ + q k₂ = 0;
   - the azimuth turns once, so p n₁ + q n₂ = 1. This needs Z_{e,d} ≠ 0 on S (`PreferredLeaf_offAxis`).
4. **Coprime core windings** come from the meridian loop above.
5. **Integer algebra** (`PreferredInt_main`) gives (k₁, k₂) = ±(M, -N) and k₁ n₂ - k₂ n₁ = ±1. This is part (2a)
   for e. Part (2a) for -e follows from the same lemma, because the hypotheses are symmetric under e ↦ -e
   (`PreferredCircle_neg`, `PreferredRotation_neg`).
6. **Existence** (part 1):
   - Re-mark by the integral matrix G = D⁻¹ diag(-1, 1) (`PreferredChart_remark`). The result is again a primitive
     representation, with pair (M a - N c, N d - M b).
   - Take f = ±e according to the sign of B(o + r d)·(e × d). This is nonzero because B is tangent to Γ and nonzero
     on it (`PreferredAxis_field`).
   - d is any unit normal, taken from the circle (`PreferredAxis_direction`).
7. **Uniqueness** (part 2b): in a preferred marking the core windings are (-1, 0). Part (2a) for f then gives
   (M, -N) = ±(-1, 0).

## Departures from the source

- The source uses homology classes and the cofinal-tube argument for the meridian, plus a Fourier argument for the
  helicity. Here the rotation is used directly: one lifted orbit gives all three linear relations at once.
- The meridian is isolated as the planar lemma on the meridian half-plane. Everything specific to the filling is
  proved.
- `PreferredLeaf_offAxis`: leaves avoid the rotation line. The source takes this from the solid-torus picture. Here
  it is proved by an elementary half-turn argument. At a point of the line the half-turn fixes the point, so B and
  ∇s are both parallel to e, which contradicts B·∇s = 0 with both nonzero.

## Proposed changes to frozen statements

None.

## Observations

- X171's remark holds: part (2b) follows from (2a) applied to f = ±e.
- The existence part uses only that B on Γ is tangent and nonzero (`IsMagneticAxis` plus `equilibrium.nonzero`).
- Without the nonconstant waveform the step M p = N q fails, and with it the identification (k₁, k₂) = ±(M, -N).
- Fields of `IsAngularFilling` that are used:
  - `axis`, `equilibrium.nonzero`, `enclosed` (at the given level only), `angular`;
  - from `label`: `isOpen`, `image_eq`, `smooth`, `regular`, `tangent`, `connected`.

  Not used: `solid`, `shrinking`, and the label's `compact` and `pressure` fields. Only the planar lemma's
  connectivity hypothesis uses `connected`, and that hypothesis is dispensable.
- Reusable lemmas, all non-public in this file and stated for general data:
  - `PreferredChart_covering`, `PreferredChart_lift`: a periodic chart of a leaf is a covering, with path lifting;
  - `PreferredArgument_exists`, `PreferredArgument_winding`: arguments and windings of doubly periodic maps;
  - `PreferredWinding_unique`;
  - `PreferredChart_remark`: GL(2,ℤ) re-marking of primitive representations;
  - `PreferredMeridian_core`;
  - the rotation identities `PreferredRot_*`.
