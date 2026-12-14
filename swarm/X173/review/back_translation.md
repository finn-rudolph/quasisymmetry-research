# X173 statement referee: blind back-translation

Time: 2026-12-14 02:32:04 EST (as supplied with the task; this session has no shell, so I did not run `date` myself).

Read before writing this: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, the blind packet `swarm/X173/review/blind/`
(`FILES.txt` and all 15 project files, comments removed), and Mathlib source under
`lean-pressure/.lake/packages/mathlib/`. Not read: the natural-language sources, `result.md`, `lean/statements/*.md`,
and also `rules/COMMON.md` and `lean/README.md` (the rule names them, but the task said to read nothing else yet).

All six targets are `def Name : Prop`. The packet contains propositions only, no proofs. Every "true" or "holds"
below is my own hand check, not a Lean check.

Targets:

| File | Shape |
|---|---|
| `QS/Statements/ClosedFrenetCircle.lean` | conjunction of two universally quantified implications |
| `QS/Statements/ClosedFrenetCircle_witness.lean` | six closed facts about one explicit circle |
| `QS/Statements/MagneticTimeAnalytic.lean` | universally quantified implication with two conclusions |
| `QS/Statements/MagneticTimeAnalytic_witness.lean` | universally quantified family of explicit shear fields |
| `QS/Statements/PeriodicMomentRigidity.lean` | one universally quantified implication |
| `QS/Statements/PeriodicMomentRigidity_witness.lean` | universally quantified family of constant solutions |

## 0. Shared notions, unfolded

### 0.1 Mathlib notions, as read in source

- `E3 = EuclideanSpace ℝ (Fin 3)` is ℝ³ with the Euclidean norm `‖x‖ = √(x₀² + x₁² + x₂²)` and inner product
  `⟨x, y⟩ = Σ xᵢ yᵢ`. Coordinates are indexed 0, 1, 2. `!₂[a, b, c]` is the vector (a, b, c)
  (`Analysis/InnerProductSpace/PiL2.lean:131`).
- `crossProduct a b = (a₁b₂ − a₂b₁, a₂b₀ − a₀b₂, a₀b₁ − a₁b₀)` (`LinearAlgebra/CrossProduct.lean:47`): the usual
  right-handed cross product.
- `fderiv ℝ F x` is the Fréchet derivative. It is the zero map when F is not differentiable at x.
- `deriv f t = fderiv ℝ f t 1`. It is 0 when f is not differentiable at t.
- `gradient f x = (toDual ℝ E3).symm (fderiv ℝ f x)` (`Analysis/Calculus/Gradient/Basic.lean:83`): the vector
  representing the derivative. It is 0 when f is not differentiable at x.
- `ContDiff ℝ n f` with `n = 1` or `3`: f is C¹ or C³ on the whole space.
- `∞` under `open scoped ContDiff` is `((⊤ : ℕ∞) : WithTop ℕ∞)` (`ContDiff/FTaylorSeries.lean:120`): C^∞, not the
  analytic level `ω`. `ContDiffOn ℝ ∞ f U` on an open U is ordinary smoothness on U, and gives differentiability at
  every point of U.
- `Function.Periodic f c`: `∀ x, f (x + c) = f x` (`Algebra/Ring/Periodic.lean:43`). c is a period, not necessarily
  the least one.
- `IsIntegralCurveOn γ v s`: `∀ t ∈ s, HasDerivWithinAt γ (v t (γ t)) s t` (`Analysis/ODE/Basic.lean:44`), with v a
  time-dependent field. On an open s this is the ordinary two-sided derivative.
- `AnalyticOnNhd ℝ f s`: `∀ x ∈ s, AnalyticAt ℝ f x` (`Analysis/Analytic/Basic.lean:119`). `AnalyticAt` means f equals
  the sum of a convergent power series on a ball of positive radius around x. This is real-analyticity on a full
  neighbourhood, the stronger of Mathlib's two "analytic on a set" notions.
- `Set.InjOn`, `Set.MapsTo`, `Set.BijOn f s t` (maps s into t, injective on s, onto t), and
  `Set.OrdConnected I` (I contains `[a, b]` whenever it contains a and b, so I is an interval) are the usual ones.
- Real division and inverse are total: `a / 0 = 0`, `0⁻¹ = 0`.

### 0.2 Project definitions used by the targets

`QS/Defs/Space.lean`

- `cross v w` = v × w, the cross product above carried to E3.
- `partialDeriv F x j i` = the i-th component of the derivative of F at x in direction e_j, that is ∂F_i/∂x_j (x).
  The first index is the direction and the second is the component.
- `curl F x = (∂₁F₂ − ∂₂F₁, ∂₂F₀ − ∂₀F₂, ∂₀F₁ − ∂₁F₀)`: the usual curl.
- `divergence F x = ∂₀F₀ + ∂₁F₁ + ∂₂F₂`.

`QS/Defs/Curves.lean`

- `IsClosedCurve γ L` for γ : ℝ → ℝ³ means: L > 0; γ is L-periodic; γ is C¹ on ℝ; γ is injective on [0, L);
  γ′(t) ≠ 0 for all t. So γ is a regular C¹ parametrisation of a simple closed curve and L is its least period.

`QS/Defs/Frenet.lean`, for γ : ℝ → ℝ³ with γ′ = `deriv γ` and γ″ = `deriv (deriv γ)`

- `Frenet.curvature γ s = ‖γ″(s)‖`.
- `Frenet.normal γ s = ‖γ″(s)‖⁻¹ · γ″(s)`.
- `Frenet.binormal γ s = γ′(s) × normal γ s`.
- `Frenet.torsion γ s = ⟨(normal γ)′(s), binormal γ s⟩`. For a unit-speed curve this is the standard sign
  convention N′ = −κT + τB.
- `HasConstantFrenetData γ P κ τ` means: P > 0; γ is P-periodic; γ is C³ on ℝ; ‖γ′(s)‖ = 1 for all s; κ > 0;
  curvature γ s = κ for all s; torsion γ s = τ for all s. There is no injectivity requirement, so P may be any
  multiple of the least period.
- `IsConstantSpeedOrbit Γ K η c` means: `IsClosedCurve η (2π)`; the image of η is Γ; η′(v) = K(η(v)) for all v;
  ‖η′(v)‖ = c for all v. So η is a simple closed C¹ parametrisation of Γ of least period exactly 2π, it is an
  integral curve of K, and its speed is the constant c. K is an arbitrary map ℝ³ → ℝ³, used only on Γ.

`QS/Defs/Rotation.lean`

- `IsAxisCircle Γ o e r` means: ‖e‖ = 1; r > 0; Γ = {x : ⟨x − o, e⟩ = 0 and ‖x − o‖ = r}. So Γ is the whole round
  circle with centre o and radius r in the plane through o orthogonal to e. Γ fixes o and r, and fixes e up to sign.

`QS/Defs/MagneticTime.lean`

- `IsScalarMHD U B p` means: U ⊆ ℝ³ is open; B : ℝ³ → ℝ³ is C^∞ on U; p : ℝ³ → ℝ is C^∞ on U; div B = 0 on U;
  (curl B) × B = ∇p on U. B is not required to be nonzero. Nothing is required of B or p outside U.
- `IsMagneticTrajectory U B I γ` means: I ⊆ ℝ is open, an interval, and nonempty; γ(t) ∈ U for t ∈ I; and
  γ′(t) = B(γ(t)) for every t ∈ I.
- `magneticTimes D x = {t : (t, x) ∈ D}`: the time slice of D ⊆ ℝ × ℝ³ over x.
- `IsLocalMagneticFlow U B D Φ` for D ⊆ ℝ × ℝ³ and Φ : ℝ → ℝ³ → ℝ³ means:
  1. D is open;
  2. (t, x) ↦ Φ_t(x) is C^∞ on D, jointly in (t, x);
  3. for every x with a nonempty time slice: (0, x) ∈ D and Φ₀(x) = x;
  4. for every x with a nonempty time slice: t ↦ Φ_t(x) is a magnetic trajectory on the slice. So the slice is an
     interval (it is open automatically), Φ_t(x) ∈ U on it, and ∂_t Φ_t(x) = B(Φ_t(x));
  5. if (s, x) ∈ D, (t, Φ_s(x)) ∈ D and (t + s, x) ∈ D, then Φ_{t+s}(x) = Φ_t(Φ_s(x)).

  D need not be maximal, need not cover U, and may be empty.

`QS/Defs/Moments.lean`, for E, g, λ, C ∈ ℝ and w, x, y, m : ℝ → ℝ

- `Moments.r` : r = x² + y².
- `Moments.S` : S = x y′ − y x′ + (E + r) y.
- `Moments.G` : G = g + w²/16 − (x′ − 2y²)² − (y′ + 2xy)² − λ S.
- `Moments.T` : T = G / w − C y − m S′.
- `IsPeriodicMomentSolution L E g λ C α β p₀ p₁ p₂ p₃ w x y m` means all of:
  - (H1) L > 0;
  - (H2) w, x, y, m are each L-periodic;
  - (H3) w, x, y, m are each C^∞ on ℝ;
  - (H4) w(s) > 0 for all s;
  - (H5) E > 0;
  - (H6) w′ = 2 w x;
  - (H7) m′ = 2 y / w;
  - (H8) x² + y² = E − w/4;
  - (H9) S″ = w · (p₁ + 2 p₂ m + p₃ (m² + w⁻²)) − α;
  - (H10) T′ = w · (p₀ + 2 p₁ m + p₂ (m² + w⁻²)) − β.

  I checked the Lean precedence: `(w s)⁻¹ ^ 2` is (1/w)², and `G … / w s - C * y s - m s * deriv (S E x y) s` is
  (G/w) − C y − m S′. Argument orders at every use site match the definitions.

### 0.3 In the packet but not used by the targets

`IsMagneticAxis` (Curves), all of `Equilibrium.lean`, `Filling.lean`, `LeafAngles.lean`, and from `Rotation.lean`
the definitions `rotateVector`, `rotatePoint`, `IsRotationSymmetry`. They enter only because `Rotation.lean` imports
`Filling.lean`. I read them and did not unfold them further. `IsEquilibrium` is `IsScalarMHD` plus "B ≠ 0 on U"; the
target uses `IsScalarMHD`, the version without that clause.

---

## 1. `ClosedFrenetCircle`

### 1.1 Statement in plain mathematics

The proposition is the conjunction of two claims.

**Part 1 (constant Frenet data forces a round circle).** Let γ : ℝ → ℝ³ be C³, unit speed, and periodic with some
period P > 0. Suppose its curvature ‖γ″‖ is a constant κ > 0 and its torsion ⟨N′, T × N⟩, with N = γ″/κ, is a
constant τ. Then:

- (a) τ = 0.
- (b) There are a point o and a unit vector e such that the image of γ is exactly the circle of centre o and radius
  1/κ in the plane through o orthogonal to e, and for every s the centre of curvature γ(s) + N(s)/κ equals o and the
  binormal T(s) × N(s) equals e.
- (c) If in addition γ is injective on [0, P), then P = 2π/κ and γ maps [0, P) bijectively onto the image of γ.

**Part 2 (a constant-speed orbit on a circle is a unit rotation).** Let Γ be the round circle with centre o, unit
axis e and radius r > 0. Let K : ℝ³ → ℝ³ be any map, and let η : ℝ → ℝ³ be C¹ with η′ never zero, 2π-periodic,
injective on [0, 2π), with image Γ, with η′ = K ∘ η, and with constant speed ‖η′‖ = c. Then:

- c = r;
- there is exactly one vector n such that n ∈ {e, −e} and K(x) = n × (x − o) for every x ∈ Γ.

### 1.2 Quantifiers and scope

- Part 1 quantifies universally over γ, P, κ, τ. The pair (o, e) is existential, with scope over both the circle
  claim and the "for all s" claim, so the same o and e serve both. The "for all s" binds both equations
  (`∀ s, (… = o ∧ … = e)`).
- (a), (b), (c) are three conjuncts under the one hypothesis. (c) is an implication whose antecedent is injectivity
  on [0, P).
- Part 2 quantifies universally over Γ, o, e, r, then K, η, c. `∃! n, (n = e ∨ n = −e) ∧ ∀ x ∈ Γ, …` asks for
  uniqueness among vectors satisfying both clauses.
- `2 * Real.pi / κ` parses as (2π)/κ.

### 1.3 Junk values

| Where | Junk | Excluded? |
|---|---|---|
| `deriv γ`, `deriv (deriv γ)` in curvature, normal, binormal | 0 where not differentiable | Yes: γ is C³ |
| `(curvature γ s)⁻¹` in `normal` | 0 if the curvature is 0 | Yes: curvature ≡ κ > 0 |
| `deriv (normal γ)` in torsion | 0 where N is not differentiable | Yes: N = γ″/κ is C¹ |
| `κ⁻¹` and `2π/κ` in the conclusion | 0 if κ = 0 | Yes: κ > 0 |
| `deriv η` in Part 2 | 0 where not differentiable | Yes: η is C¹ by `IsClosedCurve` |
| K off Γ | arbitrary | Harmless: hypothesis and conclusion only mention K on Γ |

No junk value survives the hypotheses.

### 1.4 Can the hypotheses be met; is the statement trivial?

Both parts have satisfiable hypotheses (the witness, section 1.5). Neither part is vacuous, trivially true or
trivially false. My hand check says both are true:

- Part 1. With T = γ′, N = γ″/κ, B = T × N the Frenet equations T′ = κN, N′ = −κT + τB, B′ = −τN hold, using only
  C³, unit speed and κ > 0. The vector τT + κB is then constant, and ⟨γ, τT + κB⟩′ = τ, so
  ⟨γ(s), τT + κB⟩ = τs + const. Periodicity makes the left side bounded, so τ = 0. Then B is constant (call it e) and
  (γ + N/κ)′ = T − T = 0 (call the constant o). This gives ‖γ − o‖ = 1/κ, ⟨γ − o, e⟩ = 0 and
  T = κ e × (γ − o), a uniform rotation, so the image is the whole circle. γ(s) = γ(s′) exactly when s − s′ is a
  multiple of 2π/κ, which gives (c).
- Part 2. Lifting η to an angle on the circle, constant speed and continuity of η′ force a constant angular rate
  ±c/r. Period 2π with injectivity on [0, 2π) forces c/r = 1. Then η′ = (±e) × (η − o), which is the claim on K
  since Γ is the image of η. The two signs cannot both work, because e × (x − o) ≠ 0 on Γ.

Each hypothesis is doing work: without periodicity a helix has τ ≠ 0; without injectivity in (c) P can be any
multiple of 2π/κ; without injectivity of η on [0, 2π) one gets c = k·r for an integer k.

### 1.5 Witness `ClosedFrenetCircle_witness`

Data: γ(s) = (2 cos(s/2), 2 sin(s/2), 0); η(v) = (2 cos v, −2 sin v, 0); K(x) = (x₁, −x₀, 0). The proposition asserts
all of:

1. γ has constant Frenet data with P = 4π, κ = 1/2, τ = 0;
2. γ is injective on [0, 4π);
3. γ has constant Frenet data with P = 8π, κ = 1/2, τ = 0;
4. γ is not injective on [0, 8π);
5. the image of γ is the circle with centre 0, axis (0, 0, 1), radius 2;
6. η is a constant-speed orbit of K on that circle with c = 2.

Hand check: γ′ = (−sin(s/2), cos(s/2), 0) has norm 1; γ″ has norm 1/2; N = (−cos(s/2), −sin(s/2), 0);
T × N = (0, 0, 1); ⟨N′, T × N⟩ = 0; γ + 2N = 0; γ(0) = γ(4π). η′ = (−2 sin v, −2 cos v, 0) = K(η(v)) with norm 2, and
η is injective on [0, 2π) with the same image as γ. All six hold.

What it exercises: the hypothesis of Part 1 with the least period (items 1–2, where (c) applies and gives
4π = 2π/κ) and with a non-least period (items 3–4, where the antecedent of (c) fails, as it must since 8π ≠ 4π);
the hypotheses of Part 2 (items 5–6). Here K(x) = (0, 0, −1) × x, so the selected vector is n = −e: the `n = −e`
branch is needed and is exercised. c = 2 = r agrees with the conclusion. The witness states the hypotheses only; it
does not restate the conclusions for this example.

### 1.6 Things to hold against the source in the compare phase

- Regularity is C³ and the parametrisation is unit speed; "closed" is expressed as periodicity only, with P not
  assumed least and the curve not assumed simple except in (c).
- Torsion sign convention is τ = ⟨N′, B⟩ with B = T × N. It does not affect the conclusion τ = 0.
- e in (b) is the binormal, which fixes the sense of travel: T = κ e × (γ − o). The Lean does not say this
  separately.
- In (c) only "P = 2π/κ" carries content. The `BijOn` conjunct repeats the injectivity hypothesis and adds
  surjectivity onto the image, which already follows from periodicity.
- In Part 2 the orbit period is fixed at exactly 2π (least period). "c = r" depends on that normalisation.
- K has no regularity hypothesis and the conclusion constrains K only on Γ.
- The uniqueness of n would hold even without the restriction n ∈ {e, −e}; the restriction strengthens existence.

---

## 2. `MagneticTimeAnalytic`

### 2.1 Statement in plain mathematics

Let U ⊆ ℝ³ be open, and let B : ℝ³ → ℝ³ and p : ℝ³ → ℝ be C^∞ on U with div B = 0 and (curl B) × B = ∇p on U.
Then both of the following hold.

**(1) Trajectories are real-analytic in time.** For every nonempty open interval I ⊆ ℝ and every γ : ℝ → ℝ³ with
γ(I) ⊆ U and γ′(t) = B(γ(t)) for t ∈ I, the curve γ is real-analytic at every t ∈ I.

**(2) The full first spatial variation is real-analytic in time.** For every local magnetic flow (D, Φ) of B in U
(section 0.2) and every x whose time slice D_x = {t : (t, x) ∈ D} is nonempty, the map
t ↦ DΦ_t(x) ∈ L(ℝ³, ℝ³) — the Fréchet derivative of y ↦ Φ_t(y) at y = x, with the operator norm — is real-analytic
at every t ∈ D_x.

### 2.2 Quantifiers and scope

- U, B, p are universal. (1) and (2) are two conjuncts under the single hypothesis `IsScalarMHD U B p`.
- (1) is universal over I and γ. (2) is universal over D, Φ and then x.
- In (2) the point x is fixed and analyticity is in t alone. Nothing is claimed about joint analyticity in (t, x) or
  analyticity in x.
- Analyticity is asserted at times in the open sets I and D_x only, that is at interior times. Nothing is claimed at
  endpoints or about extension.

### 2.3 Junk values

| Where | Junk | Excluded? |
|---|---|---|
| `fderiv ℝ B x` inside `divergence`, `curl` | 0 if B not differentiable at x | Yes: x ∈ U, U open, B smooth on U |
| `gradient p x` | 0 if p not differentiable at x | Yes, same reason |
| B, p outside U | arbitrary | Harmless: every clause is restricted to U, and derivatives at points of the open set U see only values in U |
| `HasDerivWithinAt … I t` | one-sided derivative on a non-open set | Yes: I is open, so this is the ordinary derivative |
| γ outside I | arbitrary | Harmless: `AnalyticAt` at t ∈ I depends on γ near t, and I is open |
| `fderiv ℝ (Φ t) x` | 0 if Φ_t not differentiable at x | Yes for t ∈ D_x: D is open and Φ is smooth on D, so Φ_t is differentiable at x; D_x is open, so this holds for all times near t as well |
| Φ outside D | arbitrary | Harmless, as above |

No junk value survives the hypotheses.

### 2.4 Can the hypotheses be met; is the statement trivial?

- Satisfiable: the witness (section 2.5) gives equilibria on U = ℝ³ with a global flow. In general, for any U, B, p
  satisfying the hypothesis with U nonempty, the standard local flow of B on U is a local magnetic flow with
  nonempty D, so (2) is never vacuous for a real equilibrium.
- Degenerate cases are consistent: U = ∅ satisfies the hypothesis and both conclusions are then vacuous; D = ∅ is an
  allowed flow and makes (2) vacuous for that flow.
- Not trivially true: for a general smooth vector field trajectories are C^∞ and no better. The hypothesis must be
  used. The witness has B non-analytic in space, so the claim is not a corollary of analyticity of B.
- Not trivially false, as far as I can see blind. The equations say that B is a steady incompressible Euler flow
  (B·∇B = ∇(p + |B|²/2), div B = 0), and the claim is the steady, local form of analyticity of Lagrangian
  trajectories. I have not proved it. Checks I did:
  - At a zero of B the trajectory is constant, by uniqueness for the smooth field B on U, and DΦ_t(x) = exp(t·DB(x)).
    Both are analytic, so allowing zeros of B does not produce an immediate counterexample.
  - For the shear fields of the witness and for planar circular flows B = Ω(ρ) ρ e_θ with Ω smooth and
    non-analytic, γ and DΦ_t(x) are polynomial or trigonometric in t.
- Reformulation (mine, to help the comparison). Since γ′ = B ∘ γ, (1) says t ↦ B(γ(t)) is analytic. Since DΦ_t(x)
  is the fundamental matrix of the linearised equation M′ = DB(Φ_t(x)) M with M(0) = Id, (2) says exactly that
  t ↦ DB(Φ_t(x)) is analytic on D_x. So (2) is a statement about B alone and does not depend on which flow (D, Φ) is
  chosen. Neither of (1), (2) obviously implies the other.

Redundancies, all harmless:

- Clause 5 of `IsLocalMagneticFlow` (the group law) follows from clauses 1–4 by uniqueness of integral curves.
- The guard "D_x nonempty" in (2) is redundant, since analyticity on an empty set is vacuous.
- Openness of the slice in clause 4 follows from openness of D.

### 2.5 Witness `MagneticTimeAnalytic_witness`

For all C^∞ functions f, g : ℝ → ℝ and every real p₀, put

- B(x) = (f(x₁), 0, g(x₁)),
- p(x) = p₀ − (f(x₁)² + g(x₁)²)/2,
- Φ_t(x) = (x₀ + t f(x₁), x₁, x₂ + t g(x₁)).

The proposition asserts: (U, B, p) = (ℝ³, B, p) satisfies `IsScalarMHD`; (D, Φ) = (ℝ × ℝ³, Φ) is a local magnetic
flow; and for every x, t ↦ Φ_t(x) is a magnetic trajectory on I = ℝ and
DΦ_t(x)·(0, 1, 0) = (t f′(x₁), 1, t g′(x₁)) for all t.

Hand check: div B = 0; curl B = (g′, 0, −f′); (curl B) × B = (0, −(f f′ + g g′), 0) = ∇p; ∂_t Φ_t(x) = B(x) =
B(Φ_t(x)) because the middle coordinate is preserved; Φ₀ = id; the group law holds; the derivative formula is
direct. All clauses hold.

What it exercises: the hypothesis of the main statement and the hypotheses of both (1) and (2), with B allowed to
be non-analytic and allowed to vanish (even identically, f = g = 0), and with a first variation that really depends
on t when f′ or g′ is nonzero. It states the hypotheses and the explicit first variation; it does not itself assert
analyticity. The trajectory clause repeats clause 4 of the flow clause.

### 2.6 Things to hold against the source in the compare phase

- No nonvanishing hypothesis on B (`IsScalarMHD`, not `IsEquilibrium`).
- "Smooth" is C^∞ on U; the conclusion is real-analyticity in t.
- Force balance is written (curl B) × B = ∇p.
- (1) covers every trajectory on every open interval, not only flow lines of a chosen flow.
- (2) is the whole Jacobian DΦ_t(x) as a linear map, at fixed x, on the open time slice.
- The flow axioms: open D, joint smoothness, slices are intervals containing 0, no maximality.

---

## 3. `PeriodicMomentRigidity`

### 3.1 Statement in plain mathematics

Let L, E, g, λ, C, α, β, p₀, p₁, p₂, p₃ be real numbers and w, x, y, m : ℝ → ℝ be C^∞ functions, all periodic with
the same period L > 0, with w > 0 everywhere and E > 0. Write

- r = x² + y²,
- S = x y′ − y x′ + (E + r) y,
- G = g + w²/16 − (x′ − 2y²)² − (y′ + 2xy)² − λ S,
- T = G/w − C y − m S′.

Suppose that for all s

- w′ = 2 w x,
- m′ = 2 y / w,
- x² + y² = E − w/4,
- S″ = w (p₁ + 2 p₂ m + p₃ (m² + w⁻²)) − α,
- T′ = w (p₀ + 2 p₁ m + p₂ (m² + w⁻²)) − β.

Then x(s) = 0 and y(s) = 0 for every s.

Immediate consequences of the conclusion, not stated in the Lean: w ≡ 4E, m is constant, S ≡ 0, T is constant,
α = 4E (p₁ + 2 p₂ m + p₃ (m² + (4E)⁻²)) and β = 4E (p₀ + 2 p₁ m + p₂ (m² + (4E)⁻²)).

### 3.2 Quantifiers and scope

- All eleven real parameters and all four functions are universally quantified, with no restriction on g, λ, C, α,
  β, p₀, …, p₃. The conclusion is pointwise for all s and is a conjunction.
- One common period L for all four functions; L need not be the least period.
- α and β are quantified freely but are not free. Integrating the last two equations over a period, and using that
  S′ and T are periodic, gives α = (1/L)∫₀ᴸ w (p₁ + 2p₂m + p₃(m² + w⁻²)) and the analogous formula for β. So α and
  β are the period averages of the two right-hand sides.
- The first moment equation uses (p₁, p₂, p₃) and the second uses (p₀, p₁, p₂), with the same pattern
  (a + 2b m + c (m² + w⁻²)) multiplied by w.

### 3.3 Junk values

| Where | Junk | Excluded? |
|---|---|---|
| `deriv x`, `deriv y` in S, G | 0 where not differentiable | Yes: x, y are C^∞ |
| `deriv (deriv S)`, `deriv S`, `deriv T` | 0 where not differentiable | Yes: S, G, T are C^∞, being built from C^∞ functions and a quotient by w > 0 |
| `2 * y s / w s`, `G / w s`, `(w s)⁻¹` | 0 where w = 0 | Yes: w > 0 everywhere |
| `deriv w`, `deriv m` | 0 where not differentiable | Yes: C^∞ |

No junk value survives the hypotheses.

### 3.4 Can the hypotheses be met; is the statement trivial?

- Satisfiable: the witness (section 3.5) gives a solution for every choice of L > 0, E > 0, g, λ, C, p₀, …, p₃ and
  every constant value of m, with α and β the forced values. The hypotheses are consistent and the conclusion
  holds on these solutions.
- Not trivially true: the hypotheses are not contradictory, and I see no one-line reason for x = y = 0.
- Not trivially false, as far as I can see blind. I have not proved the statement. Checks I did by hand:
  - The periodicity of m is essential. Take x ≡ 0, y ≡ y₀ with 0 < y₀² < E, w ≡ 4(E − y₀²),
    m(s) = 2 y₀ s / w + const, all p_i = 0, α = β = 0, and any g, λ, C, L. Every hypothesis except "m is L-periodic"
    holds (S and T are constants), and y ≠ 0. So without `m_periodic` the statement is false.
  - Under w′ = 2wx and x² + y² = E − w/4 alone, r·(G − g + λS) = −S·(S − w y/2). With all p_i = 0 and α = β = 0, S
    is a constant S₀, and (x, y) moves on the level curves of (w y/2 − S₀)/r. Many of these are closed curves, and
    constants g and C can be chosen so that T is constant along them. So (w, x, y) has nonconstant periodic solutions
    of everything except the closing of m. On the ones I examined m does not close: y has one sign on the loops that
    do not surround the origin, and on those that do a direct computation gave ∮ y/w ds < 0. This last computation
    is my own and is not double-checked.
  - To first order around a constant solution the perturbation of m satisfies m‴ = c·m + const with
    c = 4(p₂ + p₃m)/E, which has no nonconstant periodic solution. So the constant solutions are infinitesimally
    rigid using only the first moment equation and periodicity.

  These checks find no counterexample and show the statement is delicate rather than empty. They do not establish
  it for arbitrary p₀, …, p₃.
- Reading aid (mine): with ζ = m + i/w in the upper half-plane, ζ′ = −2i (x + iy)/w, the constraint
  x² + y² = E − w/4 is an energy identity for the hyperbolic speed 2√r, and m² + w⁻² = |ζ|².

Redundancy, harmless: E > 0 follows from x² + y² = E − w/4 and w > 0.

### 3.5 Witness `PeriodicMomentRigidity_witness`

For all reals L, E, g, λ, C, p₀, p₁, p₂, p₃, h with L > 0 and E > 0, put W = 4E,
α = W (p₁ + 2 p₂ h + p₃ (h² + W⁻²)) and β = W (p₀ + 2 p₁ h + p₂ (h² + W⁻²)). The proposition asserts that the constant
functions w ≡ W, x ≡ 0, y ≡ 0, m ≡ h form a periodic moment solution with these parameters.

Hand check: w′ = 0 = 2W·0; m′ = 0; 0 = E − W/4; S ≡ 0 so S″ = 0 = W(…) − α; G is constant and T = G/W is constant,
so T′ = 0 = W(…) − β; W = 4E > 0. All clauses hold.

What it exercises: consistency of the full hypothesis for arbitrary coefficients p₀, …, p₃ and arbitrary g, λ, C, L,
with both corrections α, β nonzero in general. These are exactly the solutions the theorem says are the only ones,
so the witness shows the conclusion cannot be strengthened to exclude them, and it does not probe any single
hypothesis for necessity.

### 3.6 Things to hold against the source in the compare phase

- The exact formulas for S, G, T, including the constants 1/16, 2, 4 and the signs.
- Which of p₀, …, p₃ enters which moment equation, and the factor w and the term w⁻² in each.
- The roles of α and β as free constants that are in fact the period averages.
- That m is required periodic (essential, see 3.4), and that all four functions share one period.
- Smoothness C^∞; w > 0; E > 0.
- The conclusion is x ≡ 0 and y ≡ 0 only; the consequences for w, m, α, β are left implicit.

---

## 4. Summary of the blind phase

| Statement | Junk excluded | Hypotheses satisfiable | Trivially true / false | My hand check of truth |
|---|---|---|---|---|
| `ClosedFrenetCircle` Part 1 | yes | yes (witness items 1–4) | neither | true, classical argument sketched in 1.4 |
| `ClosedFrenetCircle` Part 2 | yes | yes (witness items 5–6) | neither | true, argument sketched in 1.4 |
| `MagneticTimeAnalytic` (1), (2) | yes | yes (witness; any local flow) | neither | not proved; no counterexample found; examples agree |
| `PeriodicMomentRigidity` | yes | yes (witness) | neither | not proved; no counterexample found; false without `m_periodic` |

All three witnesses are true by hand check and satisfy the hypotheses they are meant to satisfy. Internally I found
no error in the three statements. The open questions are whether they match the sources, listed in 1.6, 2.6 and 3.6.
