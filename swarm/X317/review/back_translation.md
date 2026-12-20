# X317 back-translation (blind phase)

Time: 2026-12-20 10:25:10 EST

Careful statement referee, blind phase only. I read `rules/lean/STATEMENT_REFEREE_CAREFUL.md`,
`swarm/X317/review/blind/FILES.txt`, every file in the blind packet, and these Mathlib sources:
`Analysis/Calculus/ContDiff/FTaylorSeries.lean` (the `∞` notation, `iteratedFDeriv`),
`Analysis/Calculus/Gradient/Basic.lean`, `Analysis/Calculus/IteratedDeriv/Defs.lean`,
`Analysis/Calculus/VectorField.lean` and `Analysis/Fourier/AddCircle.lean`. As this turn instructed, I read
nothing else. That means I have not yet read `rules/COMMON.md` or `lean/README.md`, which the rule also names,
and I have not read any source, `result.md` or `lean/statements/*.md`.

Targets (12 statements and their witnesses): FamilyTranslation, FiniteOrderCommonLine, FiniteOrderFrontier,
FlatFrontier, FlatFrontierEstimates, IsodynamicContinuation_of, IsodynamicJoinGeometry, IsodynamicJoinShear,
RotationIsTranslation, SymmetryOfMatch, TranslationDefect, VaryingFrontier. JointBoozerAtlas and
IsodynamicContinuation (with its witness) are not targets, but `IsodynamicContinuation_of` cannot be read without
them, so §2.13 translates them too.

---

## 0. Conventions and the meaning of the Mathlib notions used

- `E3 = EuclideanSpace ℝ (Fin 3)` is ℝ³ with the dot product ⟨·,·⟩ and the Euclidean norm. A point x has
  coordinates x 0, x 1, x 2. `!₂[a,b,c]` is the vector (a,b,c).
- `ℝ × ℝ`, `ℝ × ℝ × ℝ` and `Fin q → ℝ` carry the **sup norm**. This only changes constants in the operator
  norms of `iteratedFDeriv` and the radius in `‖u‖ ≤ δ`, so it is harmless for every statement here.
- Under `open scoped ContDiff`, `∞` means `((⊤ : ℕ∞) : WithTop ℕ∞)` (FTaylorSeries.lean:120). So every
  `ContDiff/ContDiffOn/ContDiffAt ℝ ∞` here means **C^∞**, not analytic (analytic would be `ω`). Every file that
  uses `∞` opens the scope.
- `fderiv f x` is the Fréchet derivative, and is **0 when f is not differentiable at x**. `gradient f x` is
  `(toDual ℝ E3).symm (fderiv f x)`, the Riesz representative, so it is also 0 off differentiability. `deriv`
  follows the same rule.
- `iteratedDeriv j f t = iteratedFDeriv j f t (1,…,1)`, the j-th derivative. `iteratedFDeriv` is defined
  globally by iterating `fderiv`. At a point where f is C^n on a neighbourhood it is the true derivative, and it
  depends only on the germ of f at that point.
- `cross v w` is the standard cross product, using Mathlib's `crossProduct`:
  (a₁b₂−a₂b₁, a₂b₀−a₀b₂, a₀b₁−a₁b₀).
- `partialDeriv F x j i = (DF(x) e_j)_i = ∂_j F_i(x)`.
- `curl F = (∂₁F₂−∂₂F₁, ∂₂F₀−∂₀F₂, ∂₀F₁−∂₁F₀)` and `divergence F = Σ_i ∂_iF_i`. Both are the standard operators.
- `VectorField.lieBracket ℝ V W x = DW(x)V(x) − DV(x)W(x) = ((V·∇)W − (W·∇)V)(x) = [V,W](x)`. This is the
  standard sign: `[V,W] = L_V W`.
- `LinearMap.det (fderiv … ).toLinearMap` is the ordinary 3×3 Jacobian determinant.
- `∫ v in a..b, f v` is the interval (Bochner) integral, and is 0 when f is not integrable. Every integrand
  below is continuous where it is evaluated.
- `fourierCoeffOn Real.two_pi_pos g n = (1/2π) ∫₀^{2π} e^{−inφ} g(φ) dφ` (AddCircle.lean:355).
- `x ^ (r : ℝ)` is `Real.rpow`. When x = 0 and r > 0 it gives 0. When x < 0 the value is junk, but no negative
  base occurs (see §2.11). `|n| ^ (a : ℕ)` is the ordinary power.
- `Nat.Coprime M.natAbs N.natAbs` means gcd(|M|,|N|) = 1. In particular (M,N) ≠ (0,0), because gcd(0,0) = 0.
- For L ∈ M₂(ℤ), `IsUnit L.det` means det L = ±1, i.e. L ∈ GL₂(ℤ).
- `Real.log` gives log 0 = 0 and log x = log|x|. It only enters `translationSigma`, and there |B|² > 0.
- Precedence: `A → B ∧ C → D` is `A → ((B ∧ C) → D)`, and `f a b ^ 2` is `(f a b)^2`. Every `let` in the
  statements scopes over the rest of its formula.

## 1. Project definitions, unfolded

Notation: R_v = `rotatePoint o e v` is a rigid motion, Rot_v = `rotateVector e v` is its linear part, and
𝓡(x) = `rotationField o e x` = e × (x − o).

**Geometry and fields**

- `SameAngle u v` means u − v ∈ 2πℤ.
- `leaf V s t = {x ∈ V : s(x) = t}`. For D ⊆ ℝ, write V_D := {x ∈ V : s(x) ∈ D}.
- `IsEquilibrium U B p`:
  - U is open, and B and p are C^∞ on U.
  - B ≠ 0 on U.
  - div B = 0 and (curl B) × B = ∇p on U.
- `IsRegularLabel V B p s I`:
  - V is open. I is open, order-connected and nonempty, i.e. a nonempty open interval, possibly unbounded.
  - s(V) = I, s is C^∞ on V, and ∇s ≠ 0 on V.
  - B·∇s = 0 on V.
  - For every t ∈ I, leaf t is compact and connected, and p is constant on it.
- `IsRegularBand V B p s I` = `IsEquilibrium V B p` ∧ `IsRegularLabel V B p s I`. Note that V = ⋃_{t∈I} leaf t.
- `IsBandInterval I D` means D ⊆ I and D is a nonempty open interval.
- `rotateVector e v y = cos v · y + sin v · (e×y) + (1−cos v)⟨y,e⟩e`. This is Rodrigues' formula: for |e| = 1 it
  is the right-handed rotation of y by angle v about e. `rotatePoint o e v x = o + Rot_v(x−o)`.
  `rotationField o e x = e × (x−o)` is the generator, i.e. d/dv R_v x = 𝓡(R_v x). For non-unit e, Rodrigues'
  formula is not a rotation, but every statement that uses `rotateVector` assumes |e| = 1.
- `IsRotationSymmetry U Γ B s I o e` requires, for all v ∈ ℝ:
  - R_v(U) = U;
  - B(R_v x) = Rot_v(B(x)) for every x ∈ U;
  - R_v(leaf (U∖Γ) s t) = leaf (U∖Γ) s t for every t ∈ I.

  In every use here Γ = ∅.

**Boozer-type ("joint") charts on a leaf**

- `HasBoozerCoefficients B s X v b c`: for all u ∈ ℝ², with x = X(u) and w = DX(u)v,
  ⟨B(x), w⟩ = b and ⟨∇s(x), B(x)×w⟩ / |∇s(x)|² = c.
  When B and w are tangent to the leaf, B×w is normal to it, so the second equation says exactly B×w = c∇s.
- `IsJointChart S B s X` for X : ℝ² → ℝ³:
  - X is C¹ and X(ℝ²) = S.
  - X(u) = X(u') iff u ≡ u' mod 2πℤ², componentwise.
  - DX(u) is injective for every u.
  - There are real constants bθ, cθ, bφ, cφ with the coefficient property above for v = (1,0) (∂_θ) and for
    v = (0,1) (∂_φ).

  In words: X induces a bijective C¹ immersion of the torus ℝ²/2πℤ² onto S, in which the covariant components
  B·∂_θX and B·∂_φX are constant, and B×∂_θX and B×∂_φX are constant multiples of ∇s. These are Boozer
  coordinates. A consequence I checked: if B = α∂_θX + β∂_φX, then α/|B|² and β/|B|² are constant on the
  leaf, and the rotational transform is ι = α/β = −cφ/cθ.
- `HasPrimitivePhase B X M N b`:
  - gcd(|M|,|N|) = 1;
  - b is 2π-periodic and **non-constant**;
  - |B(X(θ,φ))| = b(Mθ − Nφ) for all (θ,φ).

  b is not required to be continuous. It is forced to be continuous anyway, because Mθ − Nφ takes every real
  value.
- `IsPrimitiveRepresentation S B s X M N b` = `IsJointChart` ∧ `HasPrimitivePhase`. So the strength on S is a
  non-constant function of one primitive phase.
- `IsQuasisymmetricOn S B s`: there exist a joint chart X of S, coprime (M,N), and a C^∞ 2π-periodic b (which
  **may be constant**) with |B∘X| = b(Mθ − Nφ). The helicity (M,N) belongs to the leaf.
- `HasConstantStrength S B` means |B| is constant on S.

**Families, circle actions, translations**

- `IsJointFamily V B s D X` for X : ℝ → ℝ² → ℝ³: (t,u) ↦ X_t(u) is C^∞ on D × ℝ², and for every t ∈ D, X_t
  is a joint chart of leaf t.
- `HasFamilyPhase B D X M N`: every X_t with t ∈ D has some primitive phase with this fixed (M,N).
- `IsFreeCircleAction V Φ K`:
  - (v,x) ↦ Φ_v(x) is C^∞ on ℝ × V. K is C^∞ and nonzero on V.
  - Φ_v(V) = V, Φ_0 = id on V, and Φ_{v+w} = Φ_v∘Φ_w on V.
  - For x ∈ V, Φ_v x = x iff v ∈ 2πℤ.
  - ∂_w Φ_w(x)|_{w=v} = K(Φ_v x).

  This is a smooth free action of ℝ/2πℤ on V (every orbit has minimal period exactly 2π) with infinitesimal
  generator K.
- `HasAngularOrbit Φ K X M N ε`: with k = ε(N,M), for all u ∈ ℝ² and v ∈ ℝ, K(X u) = DX(u)k and
  Φ_v(X u) = X(u + v k). In the chart, Φ is translation by v·ε(N,M), and this preserves the phase Mθ − Nφ.
- `IsFamilyTranslation V B s I X M N Φ Z`:
  - X is a joint family over **all of I**, and gcd(|M|,|N|) = 1.
  - Φ is a free circle action on V with generator Z.
  - For every t ∈ I, Φ_v(X_t u) = X_t(u + v(N,M)) and Z∘X_t = N∂_θX_t + M∂_φX_t (here ε = 1).
- `strengthSq B x = |B(x)|²` and `angularPairing B K x = ⟨B(x), K(x)⟩`.
- `translationSigma B Z x = D(log|B|²)(x)·Z(x)`, which on V is Z·∇|B|² / |B|².
- `HasFluxStrengthJet B X t₀ n`: for every j ≤ n and all u, u′ ∈ ℝ²,
  d^j/dt^j |B(X_t u)|² at t₀ equals the same derivative at u′. So the first n t-derivatives of the strength
  along the family curves t ↦ X_t(u) do not depend on u. I write this J_n. J_0 means |B| is constant on
  leaf t₀, since X_{t₀} is onto. J_n is monotone (J_n ⇒ J_m for m ≤ n). I checked that J_n does not depend on
  the choice of family: another family has the form X_t(Lu + d(t)), and by Faà di Bruno the extra terms carry
  u-derivatives of lower jets, which vanish.

**Matching rotation, frontier**

- `MatchesRotationOn V s D K o e` means K = 𝓡 on V_D.
- `MatchesRotationToAllOrders S K o e` means D^m(K − 𝓡)(x) = 0 for every x ∈ S and every m ≥ 0 (m = 0
  included).
- `FrontierSetting V B p s I X M N Φ Z o e t₀`:
  - (V,B,p,s,I) is a regular band, and every leaf t ∈ I is quasisymmetric, each with its own helicity, which
    need not equal (M,N).
  - `IsFamilyTranslation V B s I X M N Φ Z` holds.
  - |e| = 1 and t₀ ∈ I.
  - **known side:** Z = 𝓡 on V_{I∩(−∞,t₀)} **or** on V_{I∩(t₀,∞)}. Both sets are nonempty, because I is open
    and contains t₀.
- `FrontierSetting.Continues V s I Z o e t₀`: there is an open interval E with t₀ ∈ E ⊆ I and Z = 𝓡 on V_E.

**Action primitives and averages** (only what the targets use)

- `IsActionPrimitive V B K Ψ`: Ψ is C^∞ on V and ∇Ψ = B × K on V.
- `HasRadialPrimitive V s I Ψ a`: there is a ψ, C^∞ on I with ψ′ = a on I, such that Ψ = ψ∘s on V.
- `actionMean Φ f x = (1/2π)∫₀^{2π} f(Φ_v x) dv`.
- `lieMagneticForm B K x ξ = ⟨DB(x)K(x), ξ⟩ + ⟨B(x), DK(x)ξ⟩ = (L_K B♭)_x(ξ)`, the Lie derivative of the
  1-form B♭ along K.

**Flat collar** (`FlatCollar`, `FrontierErrors`)

A record d = (V, B, p, s, I, X, M, N, Φ, Z, o, e, t₀, w, Ψ, A, l, W, χ, L, ε, F) with the following derived
objects:

- m̄ := `d.mean` = actionMean R Ψ, the rotation average of Ψ.
- `star(y) = |𝓡(y)|⁻² (𝓡(y) × ∇m̄(y) + A(m̄(y)) 𝓡(y))`, the axisymmetric reconstruction of B. When Z = 𝓡 and
  Ψ = m̄, the identity B = (⟨B,𝓡⟩𝓡 + 𝓡×(B×𝓡))/|𝓡|² gives B = star.
- `departure = Z − 𝓡`.
- `source = −l / w(s)`.
- `strip τ = [0,τ] × ℝ × ℝ`, `slab τ = χ(strip τ)`, `box = [−ε,ε] × ℝ × ℝ`.
- `rotatingMean x = (1/2π)∫₀^{2π} Rot_{−v}(departure(R_v x)) dv`, the axisymmetric projection of the departure.

`Valid d` requires all of the following:

1. `FrontierSetting(…, t₀)` holds, and Z = 𝓡 on V_{I∩(−∞,t₀)}, i.e. the known side is **below**.
2. w is C^∞ on I and **w > 0 on all of I**.
3. Ψ is C^∞ on V, ∇Ψ = B×Z, Ψ = ψ∘s with ψ′ = w, and Ψ = 0 on leaf t₀.
4. A is C^∞ on Ψ(V), and ⟨B,Z⟩ = A∘Ψ on V.
5. l is C^∞ on V, and L_Z B♭ = l ds on V.
6. W is open, W ⊆ V, W is rotation-invariant, and 𝓡 ≠ 0 on W.
7. ε > 0 and L > 0.
8. For every u = (r,m,φ) ∈ box: χ is C^∞ at u, Dχ(u) is bijective, χ(u) ∈ W, m̄(χ u) = r, and ∇m̄(χ u) ≠ 0.
9. For u, u′ ∈ box: χ(u) = χ(u′) iff r = r′, m − m′ ∈ Lℤ and φ − φ′ ∈ 2πℤ.
10. χ({0}×ℝ²) = leaf t₀.
11. There is a unit a ⊥ e such that m ↦ χ(0,m,0) has unit speed and lies in the open half-plane
    {o + ra + ze : r > 0}. It is the meridian, of length L.
12. χ(r,m,φ) = R_φ χ(r,m,0) for |r| ≤ ε.
13. ∂_rχ = ∇m̄/|∇m̄|² at χ(u).
14. For τ ∈ (0,ε], **F(τ) = max over slab τ of |Z − 𝓡|**, and this maximum is attained.

The estimate classes:

- `Bound d k S`, for S a set of functions ℝ³ → ℂ:
  (A) there is η ∈ (0,ε] such that every f ∈ S is C^∞ at every point of strip η;
  (B) for every j ∈ ℕ and every γ with 0 < γ < min(1,k), there are C > 0 and η ∈ (0,ε] such that
  ‖D^i f(y)‖ ≤ C·F(τ)^{k−γ} for all τ ∈ (0,η], f ∈ S, y ∈ strip τ and i ≤ j.
  So the estimate is uniform over S, holds on the thin layer [0,τ], and is measured by the departure size
  F(τ).
- `ModeBound d k S`, for S a set of maps ℤ → (ℝ² → ℂ): the same, for each mode f n with n ≠ 0 and y.1 ∈ [0,τ],
  with an extra weight: |n|^a ‖D^i(f n)(y)‖ ≤ C F(τ)^{k−γ} for every a ∈ ℕ. This is rapid decay in n.
- `ScalarBound d k f` = `Bound d k {(f∘χ : ℂ)}`.
- `VectorBound d k f`: every component of f has `ScalarBound d k`.
- `modesOf f n (r,m) = (1/2π)∫₀^{2π} e^{−inφ} f(r,m,φ) dφ`.
- `SmoothSubstitution d`: if every component class of S ⊆ (ℝ³ → ℝ^q) is `Bound 1`, and Ξ(y,u) is C^∞ with all
  derivatives bounded on strip ε × {‖u‖ ≤ δ} and satisfies Ξ(y,0) = 0, then {y ↦ Ξ(y, f y) : f ∈ S} is
  `Bound 1`. If moreover D_uΞ(y,0) = 0, it is `Bound 2`.
- `DisplacedEvaluation d`: suppose {f∘χ : f ∈ S} is `Bound 1`, the components of g∘χ − χ are `Bound 1` for
  g ∈ G, and the f ∈ S are C^∞ with uniformly bounded derivatives of every order on some open W′ ⊇ slab ε.
  Then {f∘g∘χ − f∘χ} is `Bound 2`.
- `ClosureRules d` is a list of rules:
  - `add`, `coeff` (multiplication by a smooth b with bounded derivatives) and `diff` (a directional
    derivative), for k ∈ {1,2};
  - the same three rules for `ModeBound` with any k > 0;
  - `product`: Bound1·Bound1 ⊆ Bound2;
  - `weaken`: Bound2 ⊆ Bound1;
  - `smooth` (SmoothSubstitution);
  - `modes`: a φ-2π-periodic Bound k class has ModeBound k Fourier modes;
  - `polynomial`: multiplying modes by |n|^a, a ∈ ℝ, keeps ModeBound;
  - `displace` (DisplacedEvaluation).

**Example data** (`FillingExample`)

- q = x₀² + x₁² = R² and s = (q−1)² + q x₂².
- U = {s < 1/4}, Γ = {q = 1, x₂ = 0} (the unit circle), I = (0, 1/4), north = (0,0,1).
- resonant = (−x₁/q, x₀/q, 0) = φ̂/R.

The facts I checked about this example:

- On U, q ∈ (1/2, 3/2), so the field is smooth.
- U∖Γ is open and s(U∖Γ) = (0, 1/4).
- ∇s vanishes exactly on Γ, and B·∇s = 0.
- Each leaf {s = t} is a torus of revolution, with compact, connected, closed meridian
  (R²−1)² + R²z² = t.
- φ̂/R is curl-free and divergence-free away from the z-axis, so it is an equilibrium with constant pressure p₀.
- |B| = 1/R is non-constant on each leaf. It is a function of the poloidal angle alone, so it is
  quasisymmetric with (M,N) = (1,0).
- In a joint chart X_t(θ,φ) = R_φ(γ_t(θ)), the field has bθ = 0, bφ = 1, cφ = 0, and cθ ≠ 0 after
  reparametrising θ.

`varying` and `pressure` are not used by any target.

**In the packet but unused by every target:** `IsClosedCurve`, `IsMagneticAxis`, `IsOpenSolidTorus`, `inside`,
`IsAngularFilling`, `ForceFreeProfileOn`, all of `Marking`, `IsFluxLabel`, `IsMagnetohydrostatic`,
`IsQuasisymmetricFilling`, `HasPreferredPhase`, `IsRegularAngularAction`, `IsExtendedAngularAction`, and the
`ActionAverage` identities (`parallelCurrentCoeff`, `currentDefect`, `defectPotential`, `labelDefect`,
`HasAngularIdentities`, `HasRegularDefect`). `JointBoozerAtlas` uses `HasJointCharts`, `HasAngularLeaves`,
`HasJointAtlas`, `changeAngles` and `HasFixedPhaseLine` (§2.13).

---

## 2. The statements

### 2.1 `FamilyTranslation`

**Statement.** Let (V,B,p,s,I) be a regular band, let X be a joint family over **all of I**, and let M, N ∈ ℤ
with gcd(|M|,|N|) = 1. Then:

- **(a)** There exist Φ and Z such that (X,M,N,Φ,Z) is a family translation on V. In each chart X_t, Φ_v is
  translation by v(N,M).
- **(b)** For **every** such pair (Φ,Z), with F = |B|² and Y = B/F:
  - (b1) for every x ∈ V and v ∈ ℝ: s(Φ_v x) = s(x); Ds(x)Z(x) = 0; DΦ_v(x)Y(x) = Y(Φ_v x), i.e. Φ_v pushes
    B/|B|² forward to itself; and det DΦ_v(x) = F(x)/F(Φ_v x).
  - (b2) there are A, w : ℝ → ℝ, C^∞ on I, with ⟨B,Z⟩ = A(s) and B × Z = w(s)∇s on V, and A(t)² + w(t)² > 0 on
    I.

**Junk.**
- Y uses F⁻¹ with F > 0 on V.
- Φ_v x ∈ V, because Φ_v(V) = V, so the denominator F(Φ_v x) is positive.
- Φ_v is C^∞ on the open set V, so DΦ_v(x) is genuine. Ds and ∇s are genuine on V.
- Nothing leaks.

**Can the hypotheses be met?** Yes. The witness is the resonant example with (M,N) = (1,0).

**Trivial?** No.
- (a) is true for every coprime (M,N): (t,u) ↦ X_t(u) is a diffeomorphism I×T² → V, since ds(∂_tX) = 1, so
  translating in the chart is smooth, and gcd = 1 makes the action free.
- (b) follows from the Boozer structure. Y has constant chart components. The Jacobian of (t,θ,φ) ↦ X is
  proportional to 1/|B|² on each leaf. A = Nbθ + Mbφ and w = Ncθ + Mcφ. If A = w = 0 then Z = 0.

Points to carry into the comparison:
- (a) is asserted for an **arbitrary** coprime (M,N), not only the helicity.
- The family must cover the whole I.

**Witness.** `∀ p₀`: the resonant band (constant pressure p₀) is a regular band, and there is a joint family X
with `IsFamilyTranslation … X 1 0 (rotatePoint 0 north) (cross north)` and a primitive (non-constant) phase
(1,0) on every leaf. So the hypotheses are jointly satisfiable, and the strength in the example is non-constant.
It does not exercise an (M,N) other than the rotation direction.

### 2.2 `RotationIsTranslation`

**Statement.** Take a regular band, a joint family X over I, any o, and a unit e. Suppose that for every v the
rotation R_v about the line o + ℝe satisfies R_v(V) = V and B(R_v x) = Rot_v B(x) on V, and maps every leaf
t ∈ I onto itself. Then there are M, N ∈ ℤ with gcd(|M|,|N|) = 1 such that the rotation action is a free circle
action on V generated by e×(x−o), and for every t ∈ I, u and v:
e×(X_t u − o) = N∂_θX_t(u) + M∂_φX_t(u) and R_v(X_t u) = X_t(u + v(N,M)).

In particular V misses the axis, and **one (M,N), with ε = 1, serves every leaf**.

**Junk.** None.

**Can the hypotheses be met?** Yes (witness).

**Trivial?** No. Plausible argument: R_v∘X_t is again a joint chart of the same leaf, so uniqueness of joint
charts up to GL₂(ℤ)-affine maps (JointBoozerAtlas `leaf_change`) gives R_v∘X_t = X_t(· + v k(t)). Here
k(t) ∈ ℤ² is primitive, by freeness, and constant in t, by continuity.

**Witness.** The resonant band, `‖north‖ = 1`, rotation symmetry about the z-axis, and a joint family with
∂_φX_t = q·resonant = north × x. This tests every hypothesis.

### 2.3 `SymmetryOfMatch`

**Statement.** Take a regular band, a family translation (X,M,N,Φ,Z) over I, a unit e, any o, and a band
subinterval E ⊆ I with Z = e×(x−o) on V_E. Then:

- (i) the rotations about o + ℝe preserve V_E, satisfy B(R_v x) = Rot_v B(x) on V_E, and preserve each leaf
  t ∈ E;
- (ii) Φ_v = R_v on V_E for every v.

**Junk.** None.

**Can the hypotheses be met?** Yes.

**Trivial?** No. Plausible argument: Φ is the flow of Z and preserves leaves, so ODE uniqueness gives (ii). Then
(b1) of 2.1 together with R_v being an isometry forces |B| to be invariant, and B equivariant.

**Witness.** Resonant, (M,N) = (1,0), Z = `cross north`, which is literally 𝓡 for o = 0, and
E = (1/16, 3/16). This tests every hypothesis. The match is trivial because Z is the rotation everywhere. The
extra clause B×Z = 0 records that the resonant field is purely toroidal.

### 2.4 `TranslationDefect`

**Statement.** Take a regular band and a family translation (X,M,N,Φ,Z), and set σ := Z·∇log|B|². Then:

- (i) on V: [Z,B] = σB and div Z = −σ.
- (ii) there is an l, C^∞ on V, such that on V:
  - L_Z B♭ = l ds, i.e. ⟨(Z·∇)B, ξ⟩ + ⟨B, (ξ·∇)Z⟩ = l⟨∇s, ξ⟩ for every ξ;
  - (B·∇l)∇s = −σ∇p;
  - the Φ-orbit means of σ and of l both vanish;
  - for **every** o, e ∈ ℝ³ (e need not be a unit vector), with v := Z − e×(·−o): div v = −σ, and
    ⟨(B·∇)v, ξ⟩ + ⟨B, (ξ·∇)v⟩ = l⟨∇s, ξ⟩ − σ⟨B, ξ⟩.

**Junk.**
- log is applied to |B|² > 0 on V.
- The integrands are continuous along orbits that stay in V.
- l is smooth on the open V, so Dl(x)B(x) is genuine.

**Remarks.**
- The last bullet is **not** `lieMagneticForm B v`. It is ⟨(Dv + Dvᵀ)B, ξ⟩. It follows algebraically from (i),
  (ii) and the skewness of D(e×(·−o)), which is why it can hold for all (o,e), unit or not.
- The vanishing mean of σ is automatic: σ(Φ_v x) = d/dv log F(Φ_v x), which is 2π-periodic in v.
- I checked the identity for B·∇l by Cartan calculus: apply L_Z to ι_B dB♭ = dp and use [Z,B] = σB.

**Can the hypotheses be met?** Yes.

**Trivial?** No.

**Witness.** Resonant, with (M,N) = (0,1), a poloidal θ-translation, and on every leaf a point where σ ≠ 0. This
shows the σ terms are not identically zero, so it is a meaningful test.

### 2.5 `VaryingFrontier`

**Statement.** FrontierSetting at t₀ and ¬J_0 (|B| is non-constant on leaf t₀) together imply Continues: Z = 𝓡
on V_E for some open interval E with t₀ ∈ E ⊆ I.

**Junk.**
- The jets are derivatives at t₀ ∈ I, with I open, of t ↦ |B(X_t u)|², which is C^∞ near t₀. They are genuine.

**Can the hypotheses be met?** Yes (witness).

**Trivial?** No. This is a research claim: unique continuation of the Killing property of Z across leaf t₀.

**Witness.** `∀ p₀, ∃ X, ∀ t₀ ∈ I`: FrontierSetting for resonant with (1,0), the rotation as (Φ,Z), a match on
**both** sides, and ¬J_0. The hypotheses are met, in an example where the conclusion is trivially true.

### 2.6 `FiniteOrderFrontier`

**Statement.** FrontierSetting, J_0 and (∃ n, ¬J_n) together imply Continues.

**Junk.** As in 2.5.

**Trivial?** No.

**Witness.** There exist (V,B,s,I,X,M,N,Φ,Z,o,e) with FrontierSetting at t₀ = 0, pressure ≡ 0, ⟨B,Z⟩ = 0 on V,
|B|² = 1 on leaf 0, J_0, and ¬J_1.
- This needs a force-free band whose field is purely poloidal and axisymmetric on the known side. That means a
  vacuum field, Δ*ψ = 0, with closed flux contours around a hole, and with |∇ψ| = R on one contour. Such fields
  exist locally (Cauchy–Kovalevskaya from an analytic closed curve). They cannot be polynomial: the maximum
  principle forbids closed contours of an entire Δ*-harmonic function.
- So the witness is a genuine but non-trivial existence claim (see §3, item 5).
- It is consistent with 2.9: with A = 0, J_1 cannot hold.

### 2.7 `FlatFrontier`

**Statement.** FrontierSetting and J_n for every n together imply Continues.

Together with 2.5 and 2.6 this covers every case: ¬J_0, J_0 ∧ ∃n ¬J_n, and ∀n J_n are exhaustive.

**Trivial?** No.

**Witness.** FrontierSetting at 0, with **|B|² = 1 on all of V**, ⟨B,Z⟩ ≠ 0 on V, and all jets (automatic,
since |B| is constant). The known side then has to be an **axisymmetric equilibrium band with |B| ≡ 1 and
B_φ ≠ 0**; see §3, item 5.

### 2.8 `FiniteOrderCommonLine`

**Statement.** Assume FrontierSetting, Z = 𝓡 on the side **below** t₀, J_0, and ∃n ¬J_n. Then there is a δ > 0
with:

1. (t₀−δ, t₀+δ) ⊆ I;
2. |B| is non-constant on every leaf t with 0 < |t−t₀| < δ, on both sides;
3. Φ preserves |B|² on {x ∈ V : |s(x)−t₀| < δ}, on both sides — the "common line";
4. Z − 𝓡 vanishes to every order (all D^m, m ≥ 0) on leaf t₀.

**Junk.** D^m(Z − 𝓡) is taken at points of the open V, where both fields are C^∞. It is genuine.

**Remarks.**
- Conjunct 1 is automatic, because I is open.
- Conjunct 4 is automatic: Z − 𝓡 ≡ 0 on the open set below, and leaf t₀ lies in its closure.
- Conjunct 2 follows from a Taylor expansion in t at the first non-matching order.
- The content is conjunct 3, on the unknown side.

**Can the hypotheses be met?** Yes, if the witness exists.

**Trivial?** No.

**Witness.** The same as 2.6, plus an explicit match below.

### 2.9 `IsodynamicJoinGeometry`

**Hypotheses.** FrontierSetting, Z = 𝓡 below t₀, and J_1. So |B| is constant on S := leaf t₀, and the first
t-derivative of |B|² along the family is constant on S.

**Notation.** With 𝓡 = e×(y−o):
- ρ = |𝓡|, the distance to the axis, and x = ρ²;
- z = ⟨y−o, e⟩;
- G = B×Z;
- T = (𝓡/ρ) × (G/|G|), the unit meridian tangent on S.

**Conclusion.** There are reals w ≠ 0, P ≠ 0, A ≠ 0, F₀ > 0 and K with A(2KF₀ − A²P) ≠ 0. With the cubic
c(r) = rF₀ − A² − r(K − Pr/2)², the following hold.

- On S:
  - ρ > 0;
  - G = w∇s;
  - ∇(p + |B|²/2) = P·G;
  - ⟨B,Z⟩ = A;
  - |B|² = F₀;
  - ⟨G, ∇ρ⟩ = ρ(K − Pρ²/2);
  - ⟨G, e⟩² = c(ρ²).
- There are x₀ < 0 < a < 2K/P < b with aF₀ > A², such that:
  - the real zeros of c are exactly x₀, a, b, and they are simple;
  - ρ²(S) = [a, b];
  - on S, ⟨G,e⟩ = 0 iff ρ² ∈ {a, b}. At such points the second derivative of ρ along the meridian,
    T·∇(T·∇ρ), equals ρ c′(ρ²)/(ρ²F₀ − A²) and is ≠ 0.
- There are zc ∈ ℝ and h, continuous on [a,b] with h(a) = h(b) = 0 and h > 0 on (a,b), such that
  {(ρ², z)(y) : y ∈ S} = {(r, zc ± h(r)) : r ∈ [a,b]}.

  So S is a torus of revolution whose meridian, in the (ρ², z) coordinates, is symmetric about z = zc and
  bounded by the radii √a and √b.

**Junk.**
- ρ⁻¹ is safe, because ρ > 0 on S is asserted.
- |G|⁻¹ is safe on S, because G = w∇s with w ≠ 0 and ∇s ≠ 0. Near S, G is continuous and so nonzero, so T and
  T·∇ρ are C^∞ near S and the `fderiv`s are genuine. The second derivative is taken in the tangential direction
  T, so it depends only on values on S.
- The divisors ρ²F₀ − A² ≥ aF₀ − A² > 0 and P ≠ 0 are safe.
- c is a polynomial, so `deriv c` is genuine.
- Nothing leaks.

**Consistency checks I did.**
- On S, G ⊥ φ̂ and |G|² = F₀ρ² − A², so ⟨G,e⟩² = |G|² − ⟨G,∇ρ⟩² gives the identity for c from the identity for
  ∇ρ.
- The ∇ρ-identity is a first integral of the meridional force balance, given |B|² = F₀ and P constant on S.
  P is constant on S exactly because of J_1.
- The second-derivative formula agrees with my own computation.
- x₀ < 0 follows from the product of the roots (c(0) = −A² < 0).
- Simplicity of the roots is **redundant**: a cubic (P ≠ 0) with three distinct roots has only simple roots.
- A = 0 would force the meridian to have curvature ∝ ρ. That is a rectangular elastica, which has no simple
  closed member, so A ≠ 0 is consistent. The condition A(2KF₀ − A²P) ≠ 0 sits exactly on the singular locus I
  find in the |B| ≡ 1 reduction (§3, item 5).

**Trivial?** No.

**Witness.** FrontierSetting at 0, a match below, |B|² = 1 and ⟨B,Z⟩ ≠ 0 on **all of V**, and J_1. This is the
same |B| ≡ 1 axisymmetric band as in 2.7 (§3, item 5).

### 2.10 `IsodynamicJoinShear`

**Statement.** Assume FrontierSetting, Z = 𝓡 below t₀, and J_2. For v ∈ {(1,0), (0,1)} let
c_v(t) := ⟨∇s(y_t), B(y_t) × ∂_vX_t(0)⟩ / |∇s(y_t)|², where y_t = X_t(0). These are the Boozer constants cθ(t)
and cφ(t) of the chart X_t, which are constant on the leaf and here sampled at u = 0. The conclusion is
cθ(t₀)cφ′(t₀) − cφ(t₀)cθ′(t₀) ≠ 0.

Since ι = −cφ/cθ, the quantity equals −cθ²ι′. So the statement says the magnetic shear at the frontier leaf is
nonzero. The Wronskian form also covers cθ(t₀) = 0. It changes only by det L = ±1 under a change of family, so
whether it vanishes does not depend on the family.

**Junk.**
- `deriv` at t₀ ∈ I, with I open. t ↦ ∂_vX_t(0) is C^∞ there, because the uncurried X is C^∞ on I × ℝ².
- |∇s|² > 0.
- The values are genuine.

**Trivial?** No.

**Witness.** As in 2.9, with J_2. The same |B| ≡ 1 band.

### 2.11 `FlatFrontierEstimates`

**Statement.** For every flat collar d with `Valid d` and J_n at t₀ for every n:

1. F(τ) ≤ C_M τ^M on (0,ε], for every M ∈ ℕ. The departure is flat at the frontier.
2. Each component of (Z−𝓡)∘χ is in Bound 1, i.e. all derivatives on strip τ are O(F(τ)^{1−γ}) for every
   γ ∈ (0,1).
3. (Ψ − m̄)∘χ and the components of (B − star)∘χ are in Bound 1.
4. σ∘χ and source∘χ are in Bound 1.
5. `ClosureRules d` holds.
6. For every γ ∈ (0,1) there are C > 0 and η such that |rotatingMean(x)| ≤ C F(τ)^{2−γ} for every x ∈ slab τ
   and τ ≤ η. The rotational average of the departure is second order.

**Junk.**
- F is only evaluated on (0,ε], where item 14 of Valid defines it as a maximum of norms. So F ≥ 0, and the
  rpow exponents k − γ > 0 and 2 − γ > 0 are safe. If F = 0, the bounds force the functions to vanish.
- χ is only evaluated on strip τ ⊆ box.
- `star`: 𝓡 ≠ 0 on W ⊇ χ(box). A is evaluated at m̄(y), which lies in the convex hull of Ψ over the rotation
  orbit of y. That orbit lies in W ⊆ V, and Ψ(V) = ψ(I) is an open interval (ψ′ = w > 0), so A is C^∞ near
  m̄(y).
- `source`: w(s) > 0.
- σ: |B|² > 0.
- Bound (A) needs f∘χ to be C^∞ at points of strip η. Every f involved is C^∞ on the open W, and χ is C^∞ at
  points of box. Box extends to r < 0, so derivatives at r = 0 are genuine two-sided derivatives.
- Nothing leaks.

**Plausibility.**
- Item 2 follows from item 1 by interpolation on a layer of width τ. The τ^{−i} loss is absorbed by flatness,
  because F(τ)^γ ≤ Cτ^i.
- `ClosureRules` are generic lemmas about the classes. They depend on d only through ε, F and χ. I checked each
  rule using what Valid implies:
  - F is non-decreasing and bounded on (0,ε];
  - F(τ) → 0, because the departure vanishes on leaf t₀ by continuity from below. SmoothSubstitution needs
    this;
  - χ is periodic in (m,φ), with bounded derivatives and bounded (Dχ)⁻¹. DisplacedEvaluation needs this.

  None of them looks false.

**Remarks for the comparison.**
- The conclusion **bundles the general closure lemmas** with the specific estimates.
- `Valid` hard-codes the known side as below, and requires **w > 0 on all of I**. That is a normalisation, and
  w ≠ 0 on all of I is not implied by FrontierSetting: 2.1 only gives A² + w² > 0. A user must shrink I first.

**Can the hypotheses be met?** See the witness.

**Trivial?** No.

**Witness.** A collar with d.t₀ = 0, s = Ψ on V (so w = 1), Z = 𝓡 on V, |B|² = 1 and ⟨B,Z⟩ ≠ 0 on V, all jets,
and F ≡ 0. The same |B| ≡ 1 axisymmetric band (§3, item 5).

### 2.12 `IsodynamicContinuation_of`

**Statement.** JointBoozerAtlas ∧ FamilyTranslation ∧ RotationIsTranslation ∧ SymmetryOfMatch ∧
VaryingFrontier ∧ FiniteOrderFrontier ∧ FlatFrontier ⟹ IsodynamicContinuation. It is an implication between
global propositions.

TranslationDefect, FiniteOrderCommonLine, IsodynamicJoinGeometry, IsodynamicJoinShear and FlatFrontierEstimates
are **not** among its hypotheses. Presumably they are lemmas towards the frontier companions; this is for the
graph comparison.

**Would it be vacuously true?** Only if one of the seven hypotheses were false. From the definitions, I found
FamilyTranslation, RotationIsTranslation, SymmetryOfMatch and JointBoozerAtlas plausible. The three frontier
statements are the research content, and I cannot refute them.

**Is the reduction coherent?** Yes, as far as I can see. Take a maximal interval J ⊇ D on which the rotation is
a symmetry, and a boundary point t₀ ∈ I.
- Use a local family over D′ ∋ t₀ (JointBoozerAtlas) and restrict the band to D′.
- RotationIsTranslation on D′ ∩ J gives (M,N), and FamilyTranslation gives (Φ,Z) with Z = 𝓡 on one side of t₀.
- The trichotomy 2.5, 2.6, 2.7 gives Continues. SymmetryOfMatch then extends J, a contradiction.

**Witness.** (the seven companions) ∧ `IsodynamicContinuation_witness`. This is **not a satisfiability test**.
It asserts that all seven companion theorems hold, which cannot be proved until they are. Only the
`IsodynamicContinuation_witness` half checks anything (§3, item 6).

### 2.13 Dependencies of 2.12 (not targets)

**`JointBoozerAtlas`.** For every regular band in which every leaf has a joint chart:

- (a) `HasJointAtlas`:
  - `local_family`: every t ∈ I lies in a band subinterval D that carries a joint family;
  - `leaf_change`: any two joint charts X, Y of the same leaf satisfy Y(u) = X(Lu + d) for some L ∈ GL₂(ℤ)
    and d ∈ ℝ²;
  - `family_change`: any two joint families over the same band subinterval D are related by a single
    L ∈ GL₂(ℤ), and locally (on a band subinterval W ∋ t of D) by a C^∞ shift d(r), with
    Y_r(u) = X_r(Lu + d(r)).
- (b) If moreover every leaf has a primitive representation, then for every band subinterval D and joint family
  X over D there is one (M,N) that is a primitive phase of every X_t, and every primitive phase of every X_t is
  ±(M,N).

I find this plausible. In equilibrium B♭|_S and ι_B(flux form) are closed, independent constant-coefficient
forms in a joint chart, and that determines joint charts up to GL₂(ℤ)-affine maps.

**`IsodynamicContinuation`.** Take a regular band in which every leaf t ∈ I is quasisymmetric, a unit e, any o,
and a band subinterval D ⊆ I. If the rotations about o + ℝe are a symmetry of V_D (they preserve V_D, B is
equivariant on V_D, and they preserve each leaf t ∈ D), then they are a symmetry of all of V: V is preserved, B
is equivariant on V, and every leaf t ∈ I is preserved. There is no junk.

**`IsodynamicContinuation_witness`.** For the resonant band:
- the band and quasisymmetry conditions hold;
- |north| = 1, D = (1/16, 3/16) is a band subinterval, and the rotation is a symmetry on V_D;
- every leaf has a primitive (1,0) representation with ∂_φX = 𝓡.

This tests the hypotheses, in an example where the conclusion is trivially true.

---

## 3. Points to carry into the comparison phase

1. **The helicity in FrontierSetting is independent of the family.** Each leaf's quasisymmetry helicity is
   existential on that leaf, and is unrelated to the family-translation (M,N). On the known side the rotation
   fixes the relevant direction anyway. Check that this matches the source.
2. **Which side is known.** FrontierSetting allows either side, and so do Varying, FiniteOrder and Flat. But
   FiniteOrderCommonLine, IsodynamicJoinGeometry, IsodynamicJoinShear and FlatCollar.Valid assume the side
   below. Also, t₀ is any point with one-sided matching, not necessarily the edge of the matched region. That is
   harmless, because the conclusion is trivially true when both sides match.
3. **Conjuncts that are automatic.**
   - FiniteOrderCommonLine conjuncts 1 and 4 follow from the hypotheses.
   - In IsodynamicJoinGeometry, "c′ ≠ 0 at the zeros of c" follows from three distinct roots.
   - In TranslationDefect, the σ-mean and the (o,e) clause are algebraic consequences.

   None of this is an error, but check the source wants them stated.
4. **What FlatFrontierEstimates bundles.**
   - It includes the generic `ClosureRules` in its conclusion.
   - `Valid` requires w > 0 on all of I and the known side below.
   - IsodynamicJoinShear samples the Boozer coefficients at u = 0. That is harmless, since they are constant on
     the leaf.
5. **Non-vacuity rests on an existence claim (check in the mechanical phase).**
   - The witnesses for FlatFrontier, FlatFrontierEstimates, IsodynamicJoinGeometry and IsodynamicJoinShear all
     need an **axisymmetric equilibrium band with |B| ≡ 1 on all of V and B_φ ≠ 0**.
   - This is delicate. Unit |B| forces (B·∇)B = ∇p, i.e. the field lines are geodesics of the leaves with normal
     curvature |∇p|. No axisymmetric isodynamic equilibrium can have a magnetic axis, but none is needed here.
   - My own reduction: ψ_R = R(P R²/2 − K) and |∇ψ|² = R² − A² with P, K, A functions of ψ. Compatibility gives
     P′ = −3P²/2, K′ = −P′A²/2 − 2PK + AA′P/2 and K′A² + K² − AA′K = 1, which are singular where K = PA²/2 —
     the same as the lane's condition 2KF₀ − A²P ≠ 0. Closure of one leaf then appears to propagate to its
     neighbours, so such bands plausibly exist.
   - This is still a substantial existence claim. Allowing |B| to be constant on each leaf, rather than |B|² = 1
     on V, would give the witnesses an extra free function and make them easier.
   - FiniteOrderFrontier_witness and FiniteOrderCommonLine_witness likewise need a non-polynomial vacuum poloidal
     band.
   - Whether these witnesses are actually proved decides whether the flat and isodynamic-join statements are
     known to be non-vacuous.
6. **The `IsodynamicContinuation_of` witness is not a witness.** It is the conjunction of the hypotheses
   (the seven companions) with `IsodynamicContinuation_witness`, so it checks nothing about satisfiability
   beyond the latter, and it cannot be proved before the companions are.
7. **No junk value leaks** in any target, as far as I can determine. Every inverse, log, division,
   `fderiv`/`gradient`/`deriv`/`iteratedDeriv`, rpow, Fourier coefficient and integral is evaluated where the
   hypotheses make it genuine, as recorded per statement above.
