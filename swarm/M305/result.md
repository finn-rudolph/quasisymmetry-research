Last updated 2026-12-20 13:50 by lane M305 (Claude Opus 5.5)

# M305 result: J1 `QS.IsodynamicJoinGeometry`

**No GAP found.** J1 is **proved, with no `sorry` lemma of its own**. `QS.IsodynamicJoinGeometry.proof` depends on
`sorryAx` only through the two inherited stubs it uses via `X.proof`, as the brief allows:
`QS.FamilyTranslation.proof` (B4.1a) and `QS.TranslationDefect.proof` (B4.1d). Three steps are proved by routes that
differ from the source:
- J1.3 (`A ≠ 0`), without the area formula;
- J1.6.1 (the turns), pointwise;
- J1.6.2–4 (the meridian), without improper integrals.

## 1. The statement

`QS.IsodynamicJoinGeometry.proof : QS.IsodynamicJoinGeometry` in `lean-pressure/QS/Proofs/IsodynamicJoinGeometry.lean`.
The statement file was not changed. All frozen files are unchanged since the lane started: `git diff` on
`QS/Statements`, `QS/Defs`, `QS/Data` and `QS/Lib` is empty.

| item | status | where |
|---|---|---|
| J1.1 `w ≠ 0` | proved | `main`, `x_not_const`, `top_point` |
| J1.2 `P ≠ 0` | proved | `main` (maximum of `⟨y - o, B⟩`) |
| J1.3 `A ≠ 0` | proved | `pairing_ne_zero_of`, `j13_algebra` |
| J1.4 first integral, `⟨G, ∇ρ⟩ = ρU`, `⟨G, e⟩² = c(x)` | proved | `first_integral`, `main` |
| J1.5 roots of `c`, `x(S) = [a, b]` | proved | `cubic_roots`, `main` |
| J1.6.1 turns at `x ∈ {a, b}`, `T²ρ = ρ c'(x)/(xF₀ - A²) ≠ 0` | proved | `turn_second_derivative`, `main` |
| J1.6.2–4, reduction: `(x, z)(S)` is the range of one curve with `x' = 2q`, `q' = c'(x)`, `z' = -U` | proved | `meridian_two_graphs`, `tangent_decomp` |
| J1.6.2–4, one variable: that range is two graphs `z_c ± h` over `[a, b]` | proved | `planar_two_graphs` and the `planar_*` lemmas |
| J1.7 `A(2KF₀ - A²P) ≠ 0` | proved | `cubic_roots` |

## 2. Checks (README "Proof checks")

Revision: `0790a27` on branch `M305`. The Lean content is final there; this file and NOTES.md are committed after it.

- `swarm/sw lean-pressure M305 lake build QS.Proofs.IsodynamicJoinGeometry`: **Build completed successfully
  (5821 jobs)**. The only `sorry` warnings are `FamilyTranslation.lean:5` and `TranslationDefect.lean:5`, both
  inherited. The other warnings are deprecations (`ContinuousLinearMap.*_apply`, `push_neg`) and linter hints.
- `#print axioms QS.IsodynamicJoinGeometry.proof`: `[propext, sorryAx, Classical.choice, Quot.sound]`.
- Sorry dependencies, using check.py's walker (`qsCheckSorries` from `QS.IsodynamicJoinGeometry.proof`):
  `QS.TranslationDefect.proof` and `QS.FamilyTranslation.proof`, both inherited. **No new named obligation.**
- Forbidden-construct scan (`check.forbidden`) on the five files: `hits: []`. There is no `native_decide` and no
  `sorry`. Imports:
  - statements, defs and Lib;
  - cheap proofs: `FamilyTranslation`, `TranslationDefect`, `PropagateFlat`, `ZeroMomentBracketCross`;
  - the lane's own helper files and Mathlib.

  `QS.Proofs.AngularRigidity` is not imported.
- As the brief says, no local clean build and no full `lean/check.sh`.

Files (all new, `lean-pressure/QS/Proofs/`, 2,494 lines in total):

- `IsodynamicJoinGeometryCubic.lean`: the cubic (J1.5, J1.7, `c'(a) > 0 > c'(b)`) and `j13_algebra`.
- `IsodynamicJoinGeometryLeaf.lean`: vector algebra; the tangent plane equals `range DX(u)` and equals `∇s^⊥`;
  Lagrange at an extremum on the leaf.
- `IsodynamicJoinGeometryLocal.lean`: `r⊥`; the derivatives of `R`, `x`, `ρ`; normal derivatives with constant
  factors along the joint family; `⟨DB(B), ·⟩ = d(p + F/2)`.
- `IsodynamicJoinGeometryPlanar.lean`: J1.6.2–4 in one variable (pure real analysis).
- `IsodynamicJoinGeometry.lean`: the inputs, the first integral, J1.3, J1.6.1, the reduction of J1.6.2–4, and the
  assembly.

## 3. Where the route departs from B4.5_J1

1. **J1.1** has no cylinder or open-closed argument. At a maximum of the height on the leaf, `⟨r⊥, ∇s⟩ = 0`. If `x`
   were constant on the leaf, `r⊥ ∥ ∇s`, so `r⊥ = 0` there. Contradiction.
2. **J1.2** uses no integral curves. `g = ⟨y - o, B⟩` has `B·∇g = F₀ + P⟨y - o, G⟩`. If `P = 0`, this is `F₀ > 0`
   at a maximum of `g` on the leaf. Contradiction (Lagrange: `B` is tangent).
3. **J1.3** uses no area formula. If `A = 0`, put `q = ⟨G, e⟩ = ⟨B, r⊥⟩`. Then `q² = x(F₀ - U²)`. Put
   `H = z + νq + μq/x` with `ν = P/D`, `μ = (1 - 2Kν)/P` and `D = 2K² + 3P² + F₀ + 1`. Along `B`:
   `z' = -U`, `x' = 2q`, `q' = PxU + F₀ - U²`. This gives
   `D·P·x·(B·∇H) = -2P²U²x + (F₀ - U²)(4KP - 2PU - D)`, and the right side is `< 0` on the leaf. So `B·∇H ≠ 0`
   everywhere on the leaf, which fails at a maximum of `H`. Geometrically, `H` decreases strictly along the
   meridian, so the meridian cannot close.
4. **J1.6.1** is pointwise at each turn, with no "differentiate where `Tρ ≠ 0`, then continuity". Near a leaf point,
   `Tρ = ⟨G, e⟩/|G|`. At a turn only `⟨DG(T), e⟩/|G|` survives, with `T = (ρ|G|)⁻¹(ρ²B - AR)`,
   `⟨DG(B), e⟩ = c'(x)` and `⟨DG(R), e⟩ = 0`. No `U ≠ 0` is needed.
5. **J1.6.2–4** uses no arclength parametrization, no improper integral `∫ U/√c`, and no "a closed curve inside a
   simple closed curve is all of it":
   1. **Straightening** (`tangent_decomp`, `meridian_two_graphs`). By the Boozer rows of `IsJointChart` and
      `B × R = w∇s`, the vectors `∂_θX, ∂_φX` have constant coefficients in the frame `(B, R)`. So there are
      constant `β̂, γ` with `DX(u)β̂ = B` and `DX(u)γ = R` (the determinant is nonzero by `immersion`). `(x, z)` is
      constant along `γ`, so `(x, z)(S)` is the range of the curve `t ↦ (x, z)(X(tβ̂))`. Along it:
      - `x' = 2q` and `q' = c'(x)`, so `x'' = 2c'(x)` with energy `x'² = 4c(x)`;
      - `z' = -U`;
      - `z` is bounded, since the leaf is compact.
   2. **Turns after every time** (`planar_turn_after`, `turn_generic`). If `q > 0` forever: either `x` comes close
      to `b`, where `q' < c'(b)/2 < 0`; or `x` stays in a compact part of `(a, b)`, where `q ≥ √min c > 0` and `x`
      passes `b`. Mirror the argument for `q < 0`.
   3. **Reflection** (`planar_reflect`). At a turn, `(x, -q)(t₁ - s)` solves the same system as `(x, q)(t₁ + s)`.
      The system is Lipschitz on `[a, b] × ℝ` (`ODE_solution_unique_univ`). So `x(t₁ + s) = x(t₁ - s)` and
      `z(t₁ + s) + z(t₁ - s) = 2z(t₁)`.
   4. **Next turn and arc** (`planar_next_turn`, `planar_arc`). Turns are isolated because `q' = c'(x) ≠ 0` at
      them. Between consecutive turns, `q` has one sign. Reflect once if needed to get an arc from `x = a` to
      `x = b`.
   5. **Closing** (`planar_close`). The reflections at `t₁` and `t₂` make `x` `2T`-periodic and give
      `z(t + 2T) = z(t) + 2(z(t₂) - z(t₁))`. Bounded `z` forces `z(t₁) = z(t₂)`. This is J1.6.4's `I = 0`, as a
      consequence.
   6. **Graphs** (`planar_graph`). `x` is strictly monotone on the arc. Its inverse `φ` is continuous: a
      continuous bijection of compact intervals is a homeomorphism (`homeoOfEquivCompactToT2`). Put
      `h = |z∘φ - z_c|`. Then `h > 0` inside: by Rolle twice, a zero would give two times with `x = 2K/P`. The range
      is the arc together with its mirror image at `t₂` (`Periodic.exists_mem_Ico`).
6. **J1.4**: the source uses connectedness of `S₀`. Here constancy comes through the joint chart: the derivative
   vanishes on `range DX(u) = span(B, R)`.
7. **Inputs.**
   - `B·Z = A` and `B × Z = w∇s` come from B4.1a.
   - `Z = R` and `DZ = DR` on the join come from `matchesRotationToAllOrders_of_below` (PropagateFlat).
   - `[Z, B] = 0` on the join comes from B4.1d, with `σ = Z log F = 0` because `F` is constant on the join.
   - `∇p = λ_p∇s` and `∇F = λ_F∇s` with constants come from the label derivative along the joint family, not from
     a flow.

## 4. Proposed changes to frozen statements

None.

## 5. What I noticed

- **A stronger conclusion than the statement.** On the join, `⟨DG(B), e⟩ = c'(x)` and `B·x = 2⟨G, e⟩`. So along
  `B`-lines, `x'' = 2c'(x)` with `x'² = 4c(x)`. The meridian is an energy-zero orbit of a one-dimensional Newton
  equation. The turn formula holds at every turn with no extra hypothesis.
- **Not needed.**
  - The J1 statement's hypotheses are all used. Of `HasFluxStrengthJet B X t₀ 1`, only "`F` constant on the join"
    and "`∂_t F` constant along the family" are used. Order 1 is needed: the second fact gives the constant `λ_F`
    in `P`.
  - Of `MatchesRotationOn`, only `Z = R` and `DZ = DR` on the join are used.
  - Of `IsJointChart`, `fibers` is not used, and no topology of the leaf is needed. The straightened chart gives
    the meridian as one curve, and compactness gives bounded height, which replaces "closed curve" and "simple
    closed curve".
- **Lemmas worth reusing.**
  - `tangent_decomp` and the straightening in `meridian_two_graphs`: in a joint chart with Boozer rows and
    `B × R = w∇s`, both `B` and `R` have constant chart coordinates.
  - `lagrange` and `lagrange_const` (an extremum on a leaf with a joint chart kills the derivative on `∇s^⊥`).
  - `exists_fderiv_eq` (`range DX(u) = ∇s^⊥`, by dimension count).
  - `exists_gradient_const` (normal derivative with a constant factor, from the family).
  - `accel_eq` (`⟨DB(B), ξ⟩ = d(p + F/2)(ξ)`).
  - `span_identity`.
  - `cubic_roots`.
  - The pure one-variable lemmas of the planar file: `turn_generic`, `planar_reflect`, `planar_close`,
    `planar_graph`, `le_of_deriv_ge`, `le_of_deriv_le`.
  - The extremum trick of J1.2 and J1.3: a function on the leaf with a nonvanishing `B`-derivative.

  The lemmas of the main file (`inner_fderiv_G_B`, `pairing_ne_zero_of`, `meridian_two_graphs`, ...) are private to
  it; the helper files are `public section`.
- **Source.** B4.5_J1's J1.6.1 "differentiating where `Tρ ≠ 0`, then by continuity" needs non-turn points to be
  dense near a turn. That is true but takes an argument. The pointwise computation avoids it. B4.5_J1 §4 estimated
  J1.6 at 600–1,000 lines. Here J1.6.2–4 took about 880: about 240 for the reduction in the main file and 640 for
  the planar file. This is not a GAP.
