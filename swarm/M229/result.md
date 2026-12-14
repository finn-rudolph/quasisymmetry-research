# M229 result: `QS.ZeroMoment.bracket_second_order` (companion 09)

**GAP: none.** M216's alternative argument (lemma 2 of [M216's report](../M216/result.md), checked
in [the review](../M216/REVIEW.md#2-bracket_second_order)) is correct and is now formalized
without any open lemma.

## Per statement

**`QS.ZeroMoment.bracket_second_order` (`QS/Proofs/ZeroMomentPhysics.lean`): proved.** Its
axioms are `propext`, `Classical.choice` and `Quot.sound` (`#print axioms`). The statement and its
consumers are unchanged. In `ZeroMomentPhysics` only this theorem's proof
(`fun _ hx => H.bracket_flat hx`), its docstring, the module docstring and one private import
changed.

`swarm/sw lean-pressure M229 check.sh` (cores 4-7, 4096 MB scope) passes on commit `54708e3`
(exit 0). Hashes: 161 rows, 124 frozen. Forbidden constructs: 0 hits. Build: OK.
Axioms: 9086 declarations checked. Status table:

| Proof | Named `sorry` dependencies |
|---|---|
| `QS.ZeroHessianMoments.proof` | `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroMoment.trace_core` (was four, with `bracket_second_order`) |
| `QS.ZeroHessianCircle.proof` | `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw`, the same three |

Through `transport_second_order`, the proof now makes the following sorry-free:
`first_transport`, `second_transport`, `exists_first_current` and `exists_second_current`.
These are the constancy of α and β.

No new open lemmas.

## The proof (new modules, prefix `ZeroMomentBracket`)

Notation: `T = B/|B|`, `κ = D_T T`, `V = T × κ`, `f = log|B|` (`logStrength`), `g = ∇f`,
`ξ = Tf` (`tangentLog`), `ρ = κ − g` (`curvatureDefect`).

1. **`ZeroMomentBracketIdentity.bracket_eq`.** On all of `U` (no `Γ`):
   `[T, V] = T × ∇ξ + ξ (T × g) + T × (Dρ·T) − DT (T × ρ)`. The inputs are as follows.
   - `DV·T = T × (Dκ·T)`, by the cross product Leibniz rule and `κ × κ = 0`.
   - `dξ(v) = ⟨Dg·T, v⟩ + ⟨g, DT v⟩`, by the Hessian symmetry of `f` (`inner_fderiv_gradient`).
   - `⟨DT v, T⟩ = 0`, since `|T| = 1`.
   - `div T = −ξ`, from `div B = 0` (`divergence_fieldTangent`).
   - The linear algebra is `bracket_algebra`.
2. **Force balance** (`curvatureDefect_eq`): `ρ = ∇p/|B|² − ξ T`. Also `ξ = BF/(2|B|³)`
   (`tangentLog_eq`), hence `‖ρ‖ ≤ ‖dp‖/|B|² + |ξ|` (`norm_curvatureDefect_le`).
3. **06's estimates** (`Setting.exists_cubic_bounds`). On `W ∩ {|B| > 1/2}`,
   `|ξ| ≤ 4|BF|` and `‖ρ‖ ≤ 4‖dp‖ + 4|BF|`. Both are at most `8C‖y − x‖³`.
4. **Cubic implies flat** (`cubic_scalar`, `cubic_vec`). `ξ`, `Dξ`, `D²ξ`, `ρ`, `Dρ` and `D²ρ`
   vanish at every core point (`Setting.tangentLog_flat`, `Setting.curvatureDefect_flat`).
5. **Assembly** (`Setting.bracket_flat`). Each of the four terms satisfies `FlatTwo` at `x`,
   meaning its value and first derivative vanish. This follows from the bilinear rules of
   `FlatTwo`. The bracket agrees with the sum near `x`, so its derivative is `0`.

## Where the route departs from the source

- **X156 line 75** derives `[T, V] = O₂` from the second-order frame (2). As M216 proposed, this
  proof uses an exact identity on `U` plus the cubic bounds of 06 instead. There is no Frenet
  frame, no transverse expansion and no third derivative of `B`.
- **M216's planar identity** `JAᵀ + AJ = (tr A)J` on `T^⊥` is replaced by a frame-free identity
  valid for every linear `D` on ℝ³ (`inner_cross_trace`):
  `⟨D(a×b), c⟩ + ⟨D(c×a), b⟩ + ⟨a, D(b×c)⟩ = tr D · ⟨a×b, c⟩`.
  With `a = T`, the last term vanishes because `⟨T, DT ·⟩ = 0`.
- **M216 used `F = |B|²`** in its other proofs. Here `f = log|B|` as in X156, because `∇f` gives
  the Hessian symmetry directly and `ρ = κ − ∇f` is exactly cubic.

## Check against the review, X156 and the vanishing quartic

- The identity, `ρ = ∇p/F − ξT`, `div T = −ξ` and the Hessian relation agree with
  [the review](../M216/REVIEW.md#2-bracket_second_order) and with X156's equilibrium relations
  `∇_T T = ∇f − ξT + ∇p/|B|²`, `div T = −ξ` ([X156 moments](../X156/moments.md#frame-and-trace)).
- **Vanishing quartic.** The lemma does not involve the quartic or `Ψ`'s fourth jet at all. It
  holds equally when `exists_quartic` returns all-zero coefficients. From 06 the proof uses only
  the `‖dp‖` and `|BF|` parts of `HasZeroRankData.estimates`. It uses neither `cubic`,
  `linear_return`, nor the `Ψ`, `A` and Boozer parts of the estimates.

## Proposed changes to frozen statements

None.

## What I noticed

- **Hypotheses not needed.** `bracket_flat` uses only these parts of `Setting`:
  - `IsEquilibrium`;
  - `Γ ⊆ U`;
  - `|B| = 1` on `Γ`, used only for a positive lower bound of `|B|` near `x`, so any `B ≠ 0` works;
  - the two cubic bounds `‖dp‖, |BF| ≤ C·dist³`.

  The general fact: at any point `x` of an equilibrium where `‖dp‖ + |BF| = O(|y − x|³)`, the
  bracket `[T, V]` has zero derivative. Curvature, Frenet data, `λ` and periodicity play no role.
- **Reusable for `trace_core` and the moments.**
  - `Setting.tangentLog_flat` gives `D²ξ = 0` on `Γ`, hence `Δξ = 0` there. This is X156's
    `Δξ = O₁`, used in (3) and in `trace_core`.
  - `curvatureDefect_eq` is X156's exact acceleration formula `κ = ∇f − ξT + ∇p/|B|²` on `U`.
  - `divergence_fieldTangent` is `div T = −ξ`.
  - `inner_fderiv_gradient` is the Hessian of `f` through `∇f`.
  - `FlatTwo` and its rules handle "O₂" bookkeeping.
  - `cubic_vec` is the vector cubic lemma M216 asked for.
  - `hasFDerivAt_cross` is the spatial cross product rule. FrenetCross's `crossCLM` is
    private and only for curves.
- **Duplication.** `cubic_fderiv_fderiv` repeats M216's `fderiv_fderiv_zero_of_cubic`
  (`ZeroMomentSecondOrder`). That module imports `ZeroMomentPhysics` and could not be imported
  here, and I left the other lane's file untouched. A later cleanup can let
  `ZeroMomentSecondOrder` use `cubic_scalar` and drop its copy.
- **Check pitfalls.**
  - A name clash with `ZeroMomentJetTransport` (`differentiableAt_of_contDiffOn'`) passed
    `lake build` and failed only in the check's axiom step, which imports every module. I renamed
    my helpers to `differentiableAt_of_equilibrium` and `differentiableAt_fderiv_of_equilibrium`.
  - In a fresh worktree, the check first compiled the unrelated heavy modules
    `PressureQuarticStagePvL` and `PuL` in parallel, and both were OOM-killed in the 4 GB scope.
    Building them one at a time beforehand fixes it (about 40 s each).
