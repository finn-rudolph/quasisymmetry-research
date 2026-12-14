# M195 · Result: a closed curve with constant Frenet data (companion 08)

**No GAP.** Both frozen declarations are **proved**. Their axioms are only `propext`, `Classical.choice` and
`Quot.sound`. Checked by `swarm/sw lean-pressure M195 check.sh`, which gives PASS on the last Lean commit `2606e89`
([evidence/check.txt](evidence/check.txt)). The frozen files are unchanged and their hashes match.

| Declaration | Status | File |
|---|---|---|
| `QS.ClosedFrenetCircle.proof` | **proved**, no `sorry` | [QS/Proofs/ClosedFrenetCircle.lean](../../lean-pressure/QS/Proofs/ClosedFrenetCircle.lean) |
| `QS.ClosedFrenetCircle_witness.proof` | **proved**, no `sorry` | [QS/Proofs/ClosedFrenetCircle_witness.lean](../../lean-pressure/QS/Proofs/ClosedFrenetCircle_witness.lean) |

`#print axioms` gives `[propext, Classical.choice, Quot.sound]` for both declarations, and also for the three
strengthenings listed below. The check's status table lists both as `frozen  proved`. 1531 declarations were
audited, with 0 forbidden-construct hits.

**Comparator.** I did not run it. `lean-pressure/` has no `comparator.json`, so `check.sh --comparator` cannot run
there. The README's "final comparison must check the frozen target separately" is still for the orchestrator to set
up.

## What is proved, conjunct by conjunct

**Closure** (`closedFrenetCircle_closure`, [ClosedFrenetCircleClosure.lean](../../lean-pressure/QS/Proofs/ClosedFrenetCircleClosure.lean)).
This covers every `γ, P, κ, τ` with `HasConstantFrenetData γ P κ τ`. The period P may count several turns.
- `τ = 0`.
- There are a centre `o = γ s + κ⁻¹ N(s)` and a binormal `e = L(s)`, both the same for every s, with
  `IsAxisCircle (range γ) o e κ⁻¹`. The range is the **whole** circle, as an exact set equality.
- If γ is injective on `[0, P)`, then `P = 2π/κ` and `BijOn γ [0,P) (range γ)`.

**Corollary** (`closedFrenetCircle_orbit`, [ClosedFrenetCircleOrbit.lean](../../lean-pressure/QS/Proofs/ClosedFrenetCircleOrbit.lean)).
- `c = r`.
- There is exactly one `n ∈ {e, −e}` with `K x = n × (x − o)` on Γ.

**Witness.** I computed the radius-two data directly: T, T', curvature 1/2, N, `L = (0,0,1)`, N' and torsion 0. It
is C³ and has the periods 4π and 8π. It is injective on `[0,4π)` (by `cos(a−b) = 1`) but not on `[0,8π)`, since
`γ 0 = γ 4π`. The orbit is `η v = γ(−2v)`, so it has the same range, speed 2, and `η' = K ∘ η`. The circle conjunct
comes from `QS.ClosedFrenetCircle.proof` applied to the 4π data, with `o = 0` and `e = (0,0,1)` read off.

**Orientation and period checks** ([QS/Tests/ClosedFrenetCircleChecks.lean](../../lean-pressure/QS/Tests/ClosedFrenetCircleChecks.lean)).
- On the witness the corollary's unique normal is **−e**, not e. The clockwise test selects the opposite normal, as
  the English statement intends. The frozen witness `Prop` itself does not state this.
- For the doubly traversed witness, `8π = 2·(2π/κ) ≠ 2π/κ`. So the injectivity hypothesis of the one-turn
  conclusion is needed, and the frozen implication form is exact.

## Route, and where it departs from the source

The source is X162/geometry §3: "`τT + κL` is fixed; its scalar product with total displacement is `τ·length`". I
used the same idea, but without integrals. Since `c = τT + κL` is constant (`L' = −τN`), the function
`s ↦ ⟨c, γ(s)⟩ − τs` has zero derivative, and periodicity gives `τP = 0`. The rest is not spelled out in the source,
and I added it:
1. **Frenet equations from the frozen definitions.**
   - `T' = κN` holds by the definition of `normal`.
   - `⟨T, N⟩ = 0` comes from unit speed.
   - `N' = −κT + τL` comes from the frame decomposition `v = ⟨v,T⟩T + ⟨v,N⟩N + ⟨v,T×N⟩(T×N)`, proved in coordinates.
   - `L' = −τN` comes from a Leibniz rule for `cross`, built from a continuous bilinear map.
2. **The whole circle and `P = 2π/κ`.** With `τ = 0`, both `L` and `γ + N/κ` have zero derivative. Then `y = γ − o`
   satisfies `y' = κ e × y`, using `L × N = −T`. One shared uniqueness lemma, `eq_of_rotation_ode`, gives
   `y(s) = cos(κs) y₀ + sin(κs) e × y₀`. It is an energy argument: `|y − z|²` has zero derivative, so no ODE theory
   is needed. Points of the circle are hit through an angle from `Complex.arg`. If `P < 2π/κ`, then
   `cos κP = 1` with `0 < κP < 2π`, which is impossible. If `P > 2π/κ`, injectivity fails at 0 and `2π/κ`.
   Bijectivity uses only periodicity, via `Periodic.exists_mem_Ico₀`.
3. **The corollary** is not proved in the source; X173 calls it the internal corollary.
   - On the circle, the velocity is orthogonal to `η − o` and to `e`, so it equals `σ(v) e × (η − o)` with
     `|σ| = c/r > 0`.
   - `σ` is continuous because η is C¹. By the intermediate value theorem it cannot change sign, so it is a constant ω.
   - The rotation lemma gives the explicit orbit. Period 2π gives `cos 2πω = 1`, so ω is an integer.
   - If `|ω| ≥ 2`, then `η(2π/|ω|) = η(0)` with `0 < 2π/|ω| < 2π`, against injectivity. So `ω = ±1`, `c = r`, and
     `n = ω e`.
   - Uniqueness: `e × (η₀ − o) ≠ 0`.

I ported nothing from `lean/`; it has no cross-product calculus. Every auxiliary file is new. They depend only on
Mathlib and on the frozen `QS/Defs/{Space, Curves, Frenet, Rotation}`. `Rotation` imports `Filling`, but nothing from
`Filling` is used.

## Stronger results proved (public, for downstream lanes)

- `HasConstantFrenetData.eq_rotatePoint` gives `γ s = rotatePoint o e (κ s) (γ 0)`, in the frozen Rodrigues
  convention.
- `HasConstantFrenetData.exists_nat_period`: without injectivity, `P = n·2π/κ` for some `n ≥ 1`.
- `constantSpeedOrbit_eq_rotatePoint` gives `η v = rotatePoint o n v (η 0)` together with `K x = n × (x − o)`. The
  orbit is the unit angular-speed rotation about the selected normal. This is the value statement 36 and 40 need,
  in the frozen rotation.
- `constantSpeedOrbit_core` additionally gives `deriv η v = ω • e × (η v − o)` with `ω = ±1`.

## Reusable lemmas (files prefixed `Frenet`)

- [QS/Lib/FrenetCross.lean](../../lean-pressure/QS/Lib/FrenetCross.lean)
  - The coordinates of `inner`, `‖·‖²` and `cross` on `E3`, with bilinearity.
  - The triple product `u×(v×w) = ⟨u,w⟩v − ⟨u,v⟩w` and Lagrange's identity.
  - The orthonormal frame decomposition `eq_frame_sum`.
  - `hasDerivAt_cross` and `continuous_cross`.
- [QS/Lib/FrenetPlanar.lean](../../lean-pressure/QS/Lib/FrenetPlanar.lean)
  - Derivatives of a constant pairing or a constant norm.
  - The rotation ODE `eq_of_rotation_ode`.
  - `exists_cos_sin_eq`, and `exists_angle_of_mem_circle`, which says the rotation covers the circle.
  - The return condition `cos_eq_one_of_rotation_eq`.
  - The tangent on a circle, `eq_smul_cross_of_perp`.
- [QS/Lib/FrenetFrame.lean](../../lean-pressure/QS/Lib/FrenetFrame.lean): the three Frenet equations under
  `HasConstantFrenetData`. The proofs never use the periodicity fields. A version for open arcs needs only a
  different hypothesis structure.
- [QS/Lib/FrenetVec3.lean](../../lean-pressure/QS/Lib/FrenetVec3.lean): `HasDerivAt`, `ContDiff` and norm of
  explicit curves `!₂[f, g, h]`.

## Noticed, and proposed changes

- **No change to the frozen statements is needed.** The conclusions are exact: the full range, one centre and one
  binormal for all s, the injective one-turn period, and the unique sign.
- **Hypotheses not needed.**
  - In the corollary, `IsClosedCurve.deriv_ne_zero` is redundant: constant speed plus injectivity on `[0,2π)`
    already exclude `c = 0`. I used it only for `c > 0`.
  - The C¹ part of `IsClosedCurve` is used only to make σ continuous.
  - In the closure, periodicity is used only for `τ = 0`, for bijectivity and for the period. The Frenet
    equations use the other fields only: C³, unit speed, constant κ > 0 and constant τ.
- **For other lanes.** The X173 review points out a small lemma that is still unwritten: `IsFreeCircleAction ⇒
  IsClosedCurve` for a K-orbit. With it, 36 and 40 can apply the corollary, or `constantSpeedOrbit_eq_rotatePoint`,
  without taking `IsClosedCurve` as an input. It is outside this assignment.
- **Process.** `swarm/sw` ran under the sandbox scope with a 4 GB cap. Each build took seconds; memory never came
  close to the cap. The sandbox placeholders (`.bashrc`, `.claude/` …) appear as untracked files in the worktree.
  I did not stage them.
