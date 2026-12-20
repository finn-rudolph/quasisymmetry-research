# M326 result: Proposition A's four tests

**GAP: none.**

## Statements

| statement | status |
|---|---|
| `QS.IsoJoin.J_visible` | proved |
| `QS.IsoJoin.delta_visible` | proved |
| `QS.IsoJoin.quad_visible` | proved |
| `QS.IsoJoin.obs_visible` | proved |
| hence `QS.IsodynamicJoinTests.proof` (Proposition A) | proved, standard axioms only |

No named `sorry` lemma remains. The two that were open at the last status update are now proved:
`pressure_X_const` (T4′ at m = 1) and `tower` (G5, with T4, T4′ and G2 to all orders).

## Checks (lean-pressure README "Proof checks")

- Revision: Lean files as of commit `a986546` on branch `M326` (the later commits touch only `swarm/M326/`).
- Cached Lake build: `swarm/sw lean-pressure M326 lake build QS.Proofs.IsodynamicJoinTests
  QS.Proofs.IsodynamicNonzeroPairingJoin QS.Proofs.FiniteOrderFrontier_of_witness` succeeds.
  None of M326's files reports `sorry`.
- `#print axioms` (untracked `lean-pressure/scratch/M326ax.lean`):
  - `QS.IsodynamicJoinTests.proof`, `QS.IsoJoin.J_visible`, `delta_visible`, `quad_visible`,
    `obs_visible`, `QS.Meridian.Iso.Join.tower`, `pressure_X_const`, `T4'`:
    `[propext, Classical.choice, Quot.sound]`.
  - `QS.IsodynamicNonzeroPairingJoin.proof` and `QS.FiniteOrderFrontier_of_witness.proof`:
    `[propext, sorryAx, Classical.choice, Quot.sound]`.
- Remaining obligations:
  - New: none.
  - Inherited, downstream of Proposition A and not from M326's files:
    - Proposition B (`QS.IsodynamicJoinFixedModes.proof := sorry`);
    - other lanes' open lemmas, which give the `sorry` warnings in
      `IsodynamicZeroPairingJoin` and `CauchyKovalevskayaLocal`.
- Rules: no `native_decide`, `axiom`, `import Mathlib` or `maxHeartbeats` was used. No frozen
  statement or definition changed. 34's files are untouched: the ports are new generated files.
  Nothing imports `AngularRigidity`.

## Files (lean-pressure/QS/Proofs/)

| file | lines | content |
|---|---|---|
| `IsoTestJoin` | 478 | `Meridian.Iso.Join` (34's Join without zero pairing and leaves); P1, P2, P4–P7, traces |
| `IsoTestPivots` | 328 | P9, `N_dstar`, G4 `curved`, G3 `T_Lam`; J and Δ tests |
| `IsoTestPoint` | 595 | generated port of 34's Point/Real/Scalar/Physical/Shear |
| `IsoTestView` | 399 | generated port of 34's View/Track/Periodic/Ratio |
| `IsoTestFast` | 134 | shear on the join; quad test |
| `IsoTestPressure` | 205 | Lorentz form `forceAlong`, Grad–Shafranov, `pressure_X_const` |
| `IsoTestLemma2` | 171 | G2 `pressure_X`, G6 `lemma2` |
| `IsoTestTower` | 638 | 𝒯ₙ (`Tower`, T0–T3), T4, flat calculus, G2 to all orders, T4′, the induction, G5 |
| `IsoTestSlow` | 367 | `Layer₀` instance (V2–V7), E-clock N2–N4, obs test |

`IsodynamicJoinTests.lean` (M317's) now proves the four lemmas from these files. Generators:
`swarm/M326/gen_point.py` and `gen_view.py`.

## Where the route departs from the source (M287 proof.md)

1. **G4 (`curved`).** M326 takes a farthest point of the join from `o` and applies the
   second-derivative test to `|y − o|²` along the field line there (Mathlib
   `isLocalMin_of_deriv_deriv_pos`), with `N_dstar`. The source uses `⟨y, B⟩` with the
   balance and G2. This route needs neither.
2. **G2 and G3 at function level.** G2 comes from the balance read with the frame identity
   `⟨N, D star[star]⟩ = b² β` and `|star|² = Λ`, with no jet ring. G3 is `T Λ = 2 b² (g − η t)`.
3. **T4′.** The source works in `Q` with `prT`. M326 argues with functions:
   - The Lorentz form of `star` vanishes on `P` by algebra.
   - It vanishes on `R` by Grad–Shafranov: `⟨star, R⟩ = A` and `P A = 0`.
   - `B − star` is flat at every point of the join, so the balance holds there to all orders
     (`flat_force`, `flat_along_p`).
   - So `R (X^m p) = X^m (R p)` is flat on the join. `P (X^m p)` is flat by induction through
     `[X, P] = ℓ k P + m R`.
   - Constancy then follows along paths and rotations (`const_of_PR`).
4. **𝒯ₙ.** It is defined by recursion (`Tower`). The base is "smooth on `U` and equal on `S` to a
   `Trace`".
   - T0 uses M317's `Flat` (the difference is flat at every point of `S`) instead of jets in `Q`.
   - T2 (inverse) is stated for rotation-invariant functions only. Every inverse that is used is
     of such a function: `b`, `ρ`, `bρ`, `ρ²`, `2b`.
5. **The induction step for `b`.** It uses `X b = (X Λ − X(A²/ρ²)) / (2b)`, with
   `X Λ = 2 ℓ b² β − 2 ⟨curl star × star, X⟩` on `U` (`lam_X`) and `G2_flat`. This is the same
   content as the source's form of Lemma 1 for `X b`.
6. **Further departures.**
   - The V-facts are proved in `K` from function identities.
   - `track_ratio` (N1) is generalized to tracked functions; N2 is `no_pos`.
   - The E-clock is `E = W · dot` with `W = (p b)²`.
   - The ports drop 34's lemmas that use zero pairing: `k_ne`, `t_ne`, `depair`, `deshear`,
     `TC`, `View.A`, `T_A`, `eta`, `Xeta`, `Track.k_ne`.

## Proposed changes to frozen statements

None.

## Noticed

- **The nonzero pairing `α c ≠ 0` is not used.** Since `a986546` no proof reads
  `TestSetting.pairing`. Proposition A therefore holds at any pairing, including 34's zero
  pairing; the hypothesis could be dropped (a stronger statement). The order hypothesis is used
  only by the obs test. T4′ and `pressure_X_const` need neither.
- **M317's `Flat` is not exposed** (`public section` without `@[expose]`), so other modules
  cannot unfold it.
  - `flat_iter` and `flat_of_iter` in `IsoTestTower` connect it back to `iteratedFDeriv`.
  - `Flat.add`, `Flat.sub` and `Flat.iter` would fit in `IsodynamicJoinFlat.lean`.
- **Lemmas worth reusing:**
  - `fderiv_forceAlong`: the derivative of the Lorentz form depends only on the 2-jet of the
    field;
  - `flat_force`: two fields that agree to all orders have Lorentz forms that agree to all
    orders;
  - `const_of_PR`: a function with no P and R derivatives on the join is constant there;
  - the `Tower` calculus (T0–T3);
  - `X_pair`: `X^m A = α⁽ᵐ⁾ ∘ ψ`;
  - also `max_point`/`min_point` (P9), `N_dstar`, `pressure_X` (G2), `lemma2` (G6), and the
    E-clock lemmas in `IsoTestSlow`.
- **`$TMPDIR` is shared between lanes.** A build log with a fixed name in `$TMPDIR` once
  contained M327's build output. Logs need lane-specific names.
- The inbox messages of 16:05 and 16:08 were followed: after the four tests were proved, work
  went back to the named lemmas, and both are now closed.
