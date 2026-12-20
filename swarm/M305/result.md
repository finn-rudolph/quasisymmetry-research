Last updated 2026-12-20 13:20 by lane M305 (Claude Opus 5.5)

# M305 result: J1 `QS.IsodynamicJoinGeometry`

**No GAP found.** J1 is **proved except for one named `sorry` lemma**, `planar_two_graphs`. This is the
one-variable core of J1.6.2–4: an energy-zero orbit of `x'' = 2c'(x)` whose height `z' = -U(x)` stays bounded
traces two graphs reflected in `z = z_c`. Everything else is proved:
- J1.3 (`A ≠ 0`) and J1.6.1 (the turns), both by pointwise routes that differ from the source;
- the reduction of J1.6.2–4 to a single planar curve (`meridian_two_graphs`).

## 1. The statement

`QS.IsodynamicJoinGeometry.proof : QS.IsodynamicJoinGeometry` in `lean-pressure/QS/Proofs/IsodynamicJoinGeometry.lean`.
The statement file was not changed. All frozen files are unchanged since the lane started (`git diff` on
`QS/Statements`, `QS/Defs`, `QS/Data`, `QS/Lib` is empty).

| item | status | where |
|---|---|---|
| J1.1 `w ≠ 0` | proved | `main`, `x_not_const`, `top_point` |
| J1.2 `P ≠ 0` | proved | `main` (maximum of `⟨y - o, B⟩`) |
| J1.3 `A ≠ 0` | proved | `pairing_ne_zero_of`, `j13_algebra` |
| J1.4 first integral, `⟨G, ∇ρ⟩ = ρU`, `⟨G, e⟩² = c(x)` | proved | `first_integral`, `main` |
| J1.5 roots of `c`, `x(S) = [a, b]` | proved | `cubic_roots`, `main` |
| J1.6.1 turns at `x ∈ {a, b}`, `T²ρ = ρ c'(x)/(xF₀ - A²) ≠ 0` | proved | `turn_second_derivative`, `main` |
| J1.6.2–4, reduction: `(x, z)(S)` is the range of one curve with `x' = 2q`, `q' = c'(x)`, `z' = -U` | proved | `meridian_two_graphs`, `tangent_decomp` |
| J1.6.2–4, one variable: that range is two graphs `z_c ± h` over `[a, b]` | **open** (named lemma) | `planar_two_graphs` |
| J1.7 `A(2KF₀ - A²P) ≠ 0` | proved | `cubic_roots` |

**The reduction (proved).** The Boozer rows of `IsJointChart`, together with `B × R = w∇s`, give constant `β̂, γ`
with `DX(u)β̂ = B` and `DX(u)γ = R` for every `u`. Here `tangent_decomp` and `det ≠ 0` come from `immersion`.
`(x, z)` is constant along `γ`, because `dx(R) = 0` and `dz(R) = 0`. So `(x, z)(S)` is the range of the curve
`t ↦ (x, z)(X(tβ̂))`. Along that curve:
- `x' = 2q` with `q = ⟨G, e⟩`;
- `q' = c'(x)`, from `inner_fderiv_G_B` and `deriv_cubic`;
- `z' = -U`;
- `q² = c(x)` and `x > 0`;
- `z` is bounded, since the leaf is compact.

**Why `planar_two_graphs` is open.** It is a one-variable statement about real functions `x, q, z : ℝ → ℝ`, with no
geometry left. It still needs:
- ODE uniqueness, for the reflection at a turn;
- the existence and isolation of turns;
- periodicity, and the bounded drift giving zero drift;
- the inverse of a strictly monotone function, for continuity of `h`.

I judged this to be 400–600 lines, which did not fit the time left. A route is in §4.

## 2. Checks (README "Proof checks")

Revision: `978042a` on branch `M305` (the Lean content is final there; this file and NOTES.md are committed after it).

- `swarm/sw lean-pressure M305 lake build QS.Proofs.IsodynamicJoinGeometry`: **Build completed successfully
  (5713 jobs)**. The only `sorry` warnings are `FamilyTranslation.lean:5`, `TranslationDefect.lean:5` (inherited) and
  `IsodynamicJoinGeometry.lean:68` (`planar_two_graphs`). The other warnings are deprecations
  (`ContinuousLinearMap.*_apply`) and linter hints.
- `#print axioms QS.IsodynamicJoinGeometry.proof`: `[propext, sorryAx, Classical.choice, Quot.sound]`.
- Sorry dependencies, using check.py's walker (`qsCheckSorries` from `QS.IsodynamicJoinGeometry.proof`):
  - inherited: `QS.FamilyTranslation.proof` (B4.1a) and `QS.TranslationDefect.proof` (B4.1d), both used via
    `X.proof` as the brief allows;
  - new: `QS.IsodynamicJoin.planar_two_graphs` (private).
- Forbidden-construct scan (`check.forbidden`) on the four files: `hits: []`. No `native_decide`, no `sorry` inside
  a proof. Imports are statements, defs, Lib, cheap proofs (`FamilyTranslation`, `TranslationDefect`,
  `PropagateFlat`, `ZeroMomentBracketCross`) and Mathlib. `QS.Proofs.AngularRigidity` is not imported.
- As the brief says, no local clean build and no full `lean/check.sh`.

Files (all new, `lean-pressure/QS/Proofs/`):

- `IsodynamicJoinGeometryCubic.lean`: the cubic (J1.5, J1.7) and `j13_algebra`.
- `IsodynamicJoinGeometryLeaf.lean`: vector algebra; the tangent plane equals `range DX(u)` and equals `∇s^⊥`;
  Lagrange at an extremum on the leaf.
- `IsodynamicJoinGeometryLocal.lean`: `r⊥`; the derivatives of `R`, `x`, `ρ`; normal derivatives with constant
  factors along the joint family; `⟨DB(B), ·⟩ = d(p + F/2)`.
- `IsodynamicJoinGeometry.lean`: the inputs, the first integral, J1.3, J1.6.1, and the assembly.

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
   meridian, so the meridian cannot close. The function comes from `z + β(ρ)cos θ` for the curve with curvature
   `∝ ρ`.
4. **J1.6.1** is pointwise at each turn, with no "differentiate where `Tρ ≠ 0`, then continuity". Near a leaf point,
   `Tρ = ⟨G, e⟩/|G|`. At a turn only `⟨DG(T), e⟩/|G|` survives, with `T = (ρ|G|)⁻¹(ρ²B - AR)`,
   `⟨DG(B), e⟩ = c'(x)` and `⟨DG(R), e⟩ = 0`. No `U ≠ 0` is needed.
5. **J1.4**: the source uses connectedness of `S₀`. Here constancy comes through the joint chart: the derivative
   vanishes on `range DX(u) = span(B, R)`.
6. **Inputs.** `B·Z = A`, `B × Z = w∇s` come from B4.1a. `Z = R` and `DZ = DR` on the join come from
   `matchesRotationToAllOrders_of_below` (PropagateFlat). `[Z, B] = 0` on the join comes from B4.1d, with
   `σ = Z log F = 0` because `F` is constant on the join. `∇p = λ_p∇s` and `∇F = λ_F∇s` with constants come from
   the label derivative along the joint family, not from a flow.

## 4. Proposed route for `planar_two_graphs` (no improper integrals)

The reduction to one curve (steps 1–2 of the earlier plan) is proved, and it needs neither injectivity nor a lattice
argument: boundedness of `z` replaces closing.

1. `x(t) ∈ [a, b]`, from `q² = c(x)`, `x > 0` and `hsign`.
2. **Turns exist.** If `q` never vanished, `x` would be monotone and bounded, so `x → a` or `x → b` and `q → 0`.
   But `q' = c'(x) → c'(a or b) ≠ 0`. Contradiction. The same argument works on `[t₀, ∞)`. Turns are isolated,
   because `q' = c'(x) ≠ 0` at a turn.
3. **Reflection.** At a turn `t₁`, `(x, -q)(t₁ - s)` solves the same system as `(x, q)(t₁ + s)`. The system is
   `(x, q)' = (2q, c'(x))`, which is Lipschitz on the bounded set `[a, b] × [-M, M]` (Mathlib
   `ODE_solution_unique_of_mem_set`). So `x(t₁ + s) = x(t₁ - s)` and `z(t₁ + s) + z(t₁ - s) = 2z(t₁)` (equal
   derivatives).
4. **Closing.** Let `t₂` be the next turn and `T = t₂ - t₁`. By step 3 at `t₁` and `t₂`, `x` is `2T`-periodic and
   `z(t + 2T) - z(t) = 2(z(t₂) - z(t₁))`. `z` is bounded, so `z(t₁) = z(t₂) = z_c` and `z` is `2T`-periodic.
5. **The graphs.** `x` is strictly monotone on `[t₁, t₂]` from one root to the other. `z - z_c` vanishes at both
   ends and nowhere inside: otherwise Rolle gives two times with `U(x) = 0`, against strict monotonicity of `x`.
   Put `h = |z - z_c| ∘ (x|[t₁,t₂])⁻¹`. The range is the arc on `[t₁, t₂]` and its mirror on `[t₂, t₂ + T]`.

This gives B4.5_J1 §1 J1.6.4 (`I = 0`) as a consequence rather than an input.

## 5. Proposed changes to frozen statements

None.

## 6. What I noticed

- **A stronger conclusion than the statement.** On the join, `⟨DG(B), e⟩ = c'(x)` and `B·x = 2⟨G, e⟩`. So along
  `B`-lines, `x'' = 2c'(x)` with `x'² = 4c(x)`. The meridian is an energy-zero orbit of a one-dimensional Newton
  equation. The turn formula holds at every turn with no extra hypothesis.
- **Hypotheses.**
  - Of `HasFluxStrengthJet B X t₀ 1`, only "`F` constant on the join" and "`∂_t F` constant along the family" are
    used. Order 1 is needed: the second fact gives the constant `λ_F` in `P`.
  - Of `MatchesRotationOn`, only `Z = R` and `DZ = DR` on the join are used.
  - B4.1d's `σ = 0` is used for `[Z, B] = 0`.
  - The hypothesis `hGne` of `turn_second_derivative` (`G ≠ 0`) comes from `w ≠ 0`.
- **Lemmas worth reusing.**
  - `tangent_decomp` and the straightening in `meridian_two_graphs`: in a joint chart with Boozer rows and
    `B × R = w∇s`, both `B` and `R` have constant chart coordinates.
  - `lagrange` and `lagrange_const` (an extremum on a leaf with a joint chart kills the derivative on `∇s^⊥`).
  - `exists_fderiv_eq` (`range DX(u) = ∇s^⊥`, by dimension count).
  - `exists_gradient_const` (normal derivative with a constant factor, from the family).
  - `accel_eq` (`⟨DB(B), ξ⟩ = d(p + F/2)(ξ)`).
  - `span_identity` (`‖B×R‖²ξ = ⟨ξ×R,N⟩B + ⟨B×ξ,N⟩R + ⟨ξ,N⟩N`).
  - `fderiv_rho_apply`, `fderiv_x_apply`.
  - `cubic_roots`.
  - `inner_fderiv_G_B`.
  - The extremum trick of J1.2 and J1.3: a function on the leaf with nonvanishing `B`-derivative.

  All of these are private in the module, so they would need `public` to be reused elsewhere.
- **Source.** B4.5_J1's J1.6.1 "differentiating where `Tρ ≠ 0`, then by continuity" needs non-turn points to be
  dense near a turn. That is true but takes an argument. The pointwise computation avoids it. This is not a GAP.
