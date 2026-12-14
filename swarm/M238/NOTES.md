STATUS 16:43 | now: done; PreferredHelicity.proof proved except one named lemma of planar topology (PreferredPlane_meridian) | since last: PreferredLeaf_meridian proved on the meridian half-plane; level curve shown connected; check.sh PASS on 8cc9dbc; result.md written | next: none (lane finished)

# M238 notes

Target: `lean-pressure/QS/Proofs/PreferredHelicity.lean`, `QS.PreferredHelicity.proof`.

## State

`QS.PreferredHelicity.proof` depends on one `sorry`: `QS.PreferredPlane_meridian`. This is a
statement of planar topology with no reference to the filling: a connected regular level curve of
`σ` that bounds a compact sublevel region around the origin carries a closed loop winding ±1 about
the origin. Everything else is proved.

## Route (as implemented)

For one leaf S = S_t and one primitive representation (X, M, N, b):

1. `PreferredArgument_exists`: W_e∘X and Z_{e,d}∘X are nonzero continuous doubly periodic maps ℝ² → ℝ².
   Lift them through `Complex.exp` (`Complex.isCoveringMapOn_exp`, ℝ² simply connected) to continuous
   arguments A with A(u + 2π(a,b)) = A(u) + 2π(a k₁ + b k₂).
   - `PreferredArgument_winding`: the windings of lattice lines are a k₁ + b k₂.
   - `PreferredWinding_unique`: windings are unique.
2. `PreferredChart_covering`: X : ℝ² → S is a covering (quotient by (2πℤ)², quotient map via the compact
   square). `PreferredChart_lift`: path lifting over [0, 2π].
3. The rotation orbit through X 0 lifts to a path from 0 to 2π(p, q):
   - |B| invariant + b nonconstant (`PreferredPhase_const`) ⇒ Mp = Nq;
   - W_e invariant (`PreferredRot_core`) ⇒ p k₁ + q k₂ = 0;
   - Z_{e,d} turns once (`PreferredRot_azimuth`) ⇒ p n₁ + q n₂ = 1 (needs `PreferredLeaf_offAxis`).
4. `PreferredLeaf_offAxis` (proved): at a leaf point on the rotation line the half-turn fixes the point.
   So B and ∇s are parallel to e, and B·∇s = 0 with both nonzero is impossible.
5. `PreferredLeaf_meridian` (proved from the planar lemma): a loop on S with core winding ±1.
   Lifting it gives a k₁ + b k₂ = ±1, i.e. (k₁, k₂) coprime.
   - Planar data: φ(w) = o + (r + w₁) d + w₂ e, Ω = {r + w₁ > 0, φ w ∈ U \ Γ}, σ = s ∘ φ.
   - On the half-plane, `coreProjection ∘ φ = id` (`PreferredMeridian_core`).
   - Compactness: {0} ∪ {σ ≤ t} is the core projection of `inside t` ∩ (closed half-plane). The half-plane
     misses the rotation line on `inside` (offAxis) and meets Γ only at φ 0.
   - Neighbourhood: Γ ⊆ interior (inside t).
   - Regularity: s is rotation invariant, so ∇s ⊥ e × d on the half-plane, and ∇s ≠ 0.
   - Connectivity: L = core projection of the connected leaf (`PreferredRot_toHalfPlane`: every orbit meets
     the open half-plane).
6. `PreferredInt_main`: (k₁, k₂) = ±(M, -N) and the winding matrix of (W_e, Z) is unimodular.
7. Existence: re-mark by G = D⁻¹ diag(-1, 1) (`PreferredChart_remark`), and take f = ±e by the sign of
   B(o + r d)·(e × d) (`PreferredAxis_field`: B is tangent to the circle and nonzero). The hypotheses are
   symmetric under e ↦ -e (`PreferredCircle_neg`, `PreferredRotation_neg`).

## The open lemma

`PreferredPlane_meridian` is true by classical planar topology:
- R = {0} ∪ {σ ≤ t} is compact with 0 interior.
- Its boundary is the level set L = {σ = t}, a compact regular C¹ curve, so a finite union of C¹ Jordan
  curves.
- The oriented boundary winds once about the interior point 0, so some component winds nonzero, and a
  Jordan curve winds 0 or ±1.

Mathlib lacks the classification of compact 1-manifolds, the Jordan curve theorem and a degree or
argument principle for such boundaries. This is not attempted within the time limit.
