Last updated 2026-12-20 13:10 by lane M305 (Claude Opus 5.5)

# M305 result: J1 `QS.IsodynamicJoinGeometry`

**No GAP found.** J1 is **proved except for one named `sorry` lemma**, `meridian_two_graphs` (J1.6.2–4, the
two-graph shape of the meridian). J1.3 (`A ≠ 0`) and J1.6.1 (the turns) are proved, both by pointwise routes that
differ from the source.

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
| J1.6.2–4 `(x, z)(S)` is two graphs `z_c ± h` over `[a, b]` | **open** (named lemma) | `meridian_two_graphs` |
| J1.7 `A(2KF₀ - A²P) ≠ 0` | proved | `cubic_roots` |

**Why `meridian_two_graphs` is open.** It needs the global structure of the meridian curve: turns are isolated, the
arcs between turns are graphs over `x`, consecutive arcs are mirror images, and closing the curve leaves exactly two
turns. None of this is pointwise. I judged it to be over 1,000 lines, which did not fit in the time. The lemma now
takes every fact `main` establishes as a hypothesis: `w, P, A, F₀, K`; `G = w∇s`; `∇(p+F/2) = PG`; `B·Z = A`;
`F = F₀`; `⟨B, e⟩ = -U`; `⟨G, e⟩² = c(x)`; the roots `x₀ < 0 < a < b`, `c > 0` on `(a, b)`, simple roots;
`x(S) = [a, b]`. The open part is therefore exactly the global step. A proposed route is in §4.

## 2. Checks (README "Proof checks")

Revision: `3f28b42` on branch `M305` (the Lean content is final there; this file and NOTES.md are committed after it).

- `swarm/sw lean-pressure M305 lake build QS.Proofs.IsodynamicJoinGeometry`: **Build completed successfully
  (5713 jobs)**. The only `sorry` warnings are `FamilyTranslation.lean:5`, `TranslationDefect.lean:5` (inherited) and
  `IsodynamicJoinGeometry.lean:62` (`meridian_two_graphs`). The other warnings are deprecations
  (`ContinuousLinearMap.*_apply`) and linter hints.
- `#print axioms QS.IsodynamicJoinGeometry.proof`: `[propext, sorryAx, Classical.choice, Quot.sound]`.
- Sorry dependencies, using check.py's walker (`qsCheckSorries` from `QS.IsodynamicJoinGeometry.proof`):
  - inherited: `QS.FamilyTranslation.proof` (B4.1a) and `QS.TranslationDefect.proof` (B4.1d), both used via
    `X.proof` as the brief allows;
  - new: `QS.IsodynamicJoin.meridian_two_graphs` (private).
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

## 4. Proposed route for `meridian_two_graphs` (no improper integrals)

1. **Straighten the chart.** By the Boozer rows of `IsJointChart` and `B × R = w∇s`, the vectors
   `∂_θX, ∂_φX` have constant coefficients in the frame `(B, R)`. The coefficients are
   `β = c_•/w` and `α = (b_• - βA)/F₀`. So `R = DX(u)γ` and `B = DX(u)β̂` with constant `γ, β̂`.
2. **Reduce to one curve.** `(x, z)∘X` is constant along `γ`, so `(x, z)∘X = g∘λ` with `λ` linear, `λ(γ) = 0`.
   `X(u + τγ)` is the rotation by `τ` (uniqueness for the linear ODE `y' = e × (y - o)`). With `fibers`, this gives
   `γ ∈ ℤ²`, so `g` is `L`-periodic. Two points with the same `(x, z)` lie on one rotation circle, so `g` is
   injective on `[0, L)`.
3. **A Newton equation.** Along `B`: `x' = 2q`, `q' = c'(x)` (proved here, as `inner_fderiv_G_B` with
   `deriv_cubic`), and `z' = -U(x)`. So `x'' = 2c'(x)` with energy `x'² = 4c(x)`. The turns are where `x ∈ {a, b}`,
   and there `x'' ≠ 0`.
4. **Symmetry at turns.** By uniqueness for the system `(x, v)' = (v, 2c'(x))` (Lipschitz), `x(t₁ + s) = x(t₁ - s)`
   at a turn `t₁`. Then `z(t₁ + s) + z(t₁ - s) = 2z(t₁)`.
5. **Closing.** By 4, `x` has period `2T` (`T` the time between turns) and `z(t + 2T) - z(t) = Δ` is constant.
   `L = 2mT`, and `mΔ = 0` gives `Δ = 0`. Injectivity on `[0, L)` gives `m = 1`. Then the two turn heights agree
   (`z_c`). On a half-period, `x` is monotone and `z - z_c` is unimodal (`U` changes sign once), so it is a graph
   `z_c ± h` with `h` continuous, `h(a) = h(b) = 0`, `h > 0` inside.

This also gives B4.5_J1 §1 J1.6.4 (`I = 0`) as a consequence rather than an input.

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
