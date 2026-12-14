STATUS 15:50 | now: PreferredHelicity.proof proved except one named lemma (PreferredLeaf_meridian) | since last: whole assembly, windings, lifting, re-marking, offAxis proved; check.sh PASS | next: attempt the meridian loop, then result.md

# M238 notes

Target: `lean-pressure/QS/Proofs/PreferredHelicity.lean`, `QS.PreferredHelicity.proof`.

## State

`QS.PreferredHelicity.proof` depends on one `sorry`: `QS.PreferredLeaf_meridian`
(a closed loop on the leaf `S_t` winding ±1 about the core under `W_e`). Everything else is proved.

## Route (as implemented)

For one leaf S = S_t and one primitive representation (X, M, N, b):

1. `PreferredArgument_exists`: W_e∘X and Z_{e,d}∘X are nonzero continuous doubly periodic maps ℝ² → ℝ²;
   lift through `Complex.exp` (`Complex.isCoveringMapOn_exp`, ℝ² simply connected) to continuous
   arguments A with A(u + 2π(a,b)) = A(u) + 2π(a k₁ + b k₂). `PreferredArgument_winding`: the windings of
   lattice lines are a k₁ + b k₂. `PreferredWinding_unique`: windings are unique.
2. `PreferredChart_covering`: X : ℝ² → S is a covering (quotient by (2πℤ)², quotient map via the compact
   square). `PreferredChart_lift`: path lifting over [0, 2π].
3. Rotation orbit through X 0 lifts to a path from 0 to 2π(p, q):
   - |B| invariant + b nonconstant (`PreferredPhase_const`) ⇒ Mp = Nq;
   - W_e invariant (`PreferredRot_core`) ⇒ p k₁ + q k₂ = 0;
   - Z_{e,d} turns once (`PreferredRot_azimuth`) ⇒ p n₁ + q n₂ = 1 (needs `PreferredLeaf_offAxis`).
4. `PreferredLeaf_offAxis` (proved): at a leaf point on the rotation line the half-turn fixes the point,
   so B and ∇s are parallel to e; B·∇s = 0 with both nonzero is impossible.
5. `PreferredLeaf_meridian` (open): a loop on S with core winding ±1. Lifting it gives a k₁ + b k₂ = ±1,
   i.e. (k₁, k₂) coprime.
6. `PreferredInt_main`: (k₁, k₂) = ±(M, -N) and the winding matrix of (W_e, Z) is unimodular.
7. Existence: re-mark by G = D⁻¹ diag(-1, 1) (`PreferredChart_remark`), f = ±e by the sign of
   B(o + r d)·(e × d) (`PreferredAxis_field`: B is tangent to the circle and nonzero). Hypotheses are
   symmetric under e ↦ -e (`PreferredCircle_neg`, `PreferredRotation_neg`).

## The open lemma

Classical fact: the nested torus S_t carries a meridian. Possible routes (not done):
- product structure on U \ Γ (flow of ∇s/|∇s|²) deforming a small normal circle about Γ (winding 1 by
  direct computation) onto S_t;
- rotation reduces to the meridian half-plane: S_t ∩ H_d is a regular level curve of s around (r, 0);
  needs a Jordan-curve/index argument.
