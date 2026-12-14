# X175 — statement referee, blind back-translation

Time: 2026-12-14 03:56:07 EST (supplied in the referee prompt; this session has no shell, so `date` was not run).

Phase: blind only (`rules/lean/STATEMENT_REFEREE_CAREFUL.md`, step 1).

Read: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`; `swarm/X175/review/blind/FILES.txt`; all 30 Lean files in
`swarm/X175/review/blind/QS/` (6 targets, 24 `Defs`); Mathlib source under `lean-pressure/.lake/packages/mathlib/`.
Not read: the natural-language source, `result.md`, `lean/statements/*.md`, the un-stripped Lean files, and also
`rules/COMMON.md` and `lean/README.md` (the rule asks for these two, but the prompt said to read nothing else in this
turn; they are owed in the compare turn). Nothing was run. Nothing was committed.

Targets: `DefiniteBoozerDisk`, `DefiniteBoozerDisk_witness`, `PressureRows`, `PressureRows_witness`,
`RadialTransport`, `RadialTransport_witness`. All six are `def … : Prop` in the packet: propositions, with no proof
terms visible. Whether any is proved is a phase-3 question.

All "I checked" claims below are hand derivations made during this read, not machine checks.

---

## 0. Mathlib conventions the statements depend on

- `E3 = EuclideanSpace ℝ (Fin 3)`: ℝ³ with the ℓ² norm and the standard inner product. `ℝ × ℝ` and `ℝ × ℝ × ℝ` carry
  the product (sup) norm; this only enters through `fderiv` / `ContDiffOn`, which do not depend on the choice of norm.
- `fderiv ℝ f x` is the Fréchet derivative if `f` is differentiable at `x`, and the zero map otherwise
  (`fderiv_zero_of_not_differentiableAt`). `deriv f x = fderiv ℝ f x 1`, `gradient f x = (toDual)⁻¹ (fderiv ℝ f x)`;
  both are 0 where `f` is not differentiable.
- `derivWithin f s x = fderivWithin ℝ f s x 1`, 0 if not differentiable within `s` at `x`; equal to `deriv f x` when
  `s` is a neighbourhood of `x`; depends only on the germ of `s` at `x` (`derivWithin_congr_set`).
- `iteratedDeriv n f x`: `n`-fold `deriv` (`iteratedDeriv_succ : iteratedDeriv (n+1) f = deriv (iteratedDeriv n f)`),
  `iteratedDeriv 0 f = f`. `iteratedDerivWithin n f s x`: `n`-fold `derivWithin · s`.
- `ContDiffOn ℝ ∞ f s` with `open scoped ContDiff`: `∞ = ((⊤ : ℕ∞) : WithTop ℕ∞)`, i.e. C^∞, not analytic (`ω`).
  On a non-open set such as `Set.Ico 0 δ` it is smoothness within the set (one-sided at the endpoint 0).
- `VectorField.lieBracket ℝ V W x = fderiv W x (V x) − fderiv V x (W x)`.
- `crossProduct a b = ![a1 b2 − a2 b1, a2 b0 − a0 b2, a0 b1 − a1 b0]` (standard, right-handed).
- `∫ t in a..b, f t`: Bochner interval integral; equals 0 if `f` is not integrable on the interval.
- `Function.Periodic f c : ∀ x, f (x + c) = f x`. `StrictMonoOn`: strictly increasing on the set. `Set.BijOn f s t`:
  maps `s` into `t`, injective on `s`, onto `t`. `IsConnected`: nonempty and preconnected. `Set.OrdConnected`: order
  convex. `Nat.Coprime a b : gcd a b = 1` (so `Coprime 1 0` holds, `Coprime 0 0` fails).
- `MvPolynomial.homogeneousComponent n φ`: sum of the monomials of `φ` of total degree `n`. `MvPolynomial.pderiv i`:
  formal partial derivative. `LinearMap.det`: determinant of an endomorphism. `Module.finrank`: dimension.

---

## 1. Project definitions, unfolded

Coordinates used throughout the disk part: a point of `ℝ × ℝ × ℝ` is `y = (l, (u, v))`; `y.1 = l`, `y.2 = z = (u, v)`,
`y.2.1 = u`, `y.2.2 = v`. I write `r, θ` for polar coordinates of `z`, `u = r cos θ`, `v = r sin θ`.

### 1.1 Space, equilibrium (`Space`, `Equilibrium`)

- `cross v w` = v × w. `partialDeriv F x j i` = ∂_j F_i(x) (0 if F is not differentiable at x).
- `curl F = (∂₁F₂ − ∂₂F₁, ∂₂F₀ − ∂₀F₂, ∂₀F₁ − ∂₁F₀)` (standard curl, indices 0,1,2). `divergence F = Σ_i ∂_i F_i`.
- `IsEquilibrium U B p`: U open; B and p are C^∞ on U; B ≠ 0 on U; div B = 0 on U; (curl B) × B = ∇p on U.
- `ForceFreeProfileOn`: not used by any target.

### 1.2 Curves, axis, Frenet (`Curves`, `Frenet`)

- `IsClosedCurve γ L`: L > 0; γ : ℝ → ℝ³ is L-periodic, C¹ on ℝ, injective on [0, L), and γ′(t) ≠ 0 for all t.
- `IsMagneticAxis U Γ B`: Γ ⊆ U and there are γ, L with `IsClosedCurve γ L`, range γ = Γ, γ′(t) = B(γ(t)) for all t.
  (Γ is an embedded closed orbit of B, parametrised as an integral curve.)
- `Frenet.curvature γ s = ‖γ″(s)‖`; `Frenet.normal γ s = ‖γ″(s)‖⁻¹ γ″(s)`; `Frenet.binormal γ s = γ′(s) × normal`;
  `Frenet.torsion γ s = ⟨(normal γ)′(s), binormal γ s⟩`. For a unit-speed curve these are κ, n̂, b̂ = t̂ × n̂ and the τ
  of n̂′ = −κ t̂ + τ b̂. Junk: where γ″ = 0 the inverse is 0 and `normal` = 0.
- `HasConstantFrenetData`, `IsConstantSpeedOrbit`: not used by any target.

### 1.3 Leaf charts (`LeafAngles`)

- `SameAngle u v`: u − v ∈ 2πℤ.
- `HasBoozerCoefficients B s X v b c`: for every u ∈ ℝ², with x = X(u), w = DX(u)[v]:
  ⟨B(x), w⟩ = b and ⟨∇s(x), B(x) × w⟩ / ‖∇s(x)‖² = c. (b, c are constants.)
- `IsJointChart S B s X` (X : ℝ² → ℝ³): X is C¹ on ℝ²; range X = S; X(u) = X(v) ⇔ both coordinates differ by elements
  of 2πℤ; DX(u) injective for every u; and there are constants b_θ, b_φ, c_θ, c_φ with the two coefficient identities
  above for the directions (1,0) and (0,1). (A doubly periodic parametrisation of the torus S in which the covariant
  components of B and the normalised quantities ∇s·(B×∂X)/|∇s|² are constant: Boozer-type angles on one leaf.)
- `HasPrimitivePhase B X M N b`: gcd(|M|, |N|) = 1; b : ℝ → ℝ is 2π-periodic and not constant; and
  ‖B(X(u))‖ = b(M u₁ − N u₂) for all u ∈ ℝ².
- `IsPrimitiveRepresentation S B s X M N b` = `IsJointChart S B s X` ∧ `HasPrimitivePhase B X M N b`.

### 1.4 Filling (`Filling`, `RegularBand`)

- `solidCover = {(a, x, y) : x² + y² < 1}`.
- `IsOpenSolidTorus U`: there is F : ℝ×ℝ×ℝ → ℝ³, C^∞ on `solidCover`, with F(solidCover) = U, DF bijective at every
  point of `solidCover`, and for u, w ∈ solidCover: F u = F w ⇔ (u.2 = w.2 and u.1 − w.1 ∈ 2πℤ).
- `leaf V s t = {x ∈ V : s x = t}`. `inside U Γ s t = Γ ∪ {x ∈ U∖Γ : s x ≤ t}`.
- `IsRegularLabel V B p s I`: V open; I ⊆ ℝ open, order-convex, nonempty; s(V) = I; s is C^∞ on V; ∇s ≠ 0 on V;
  B·∇s = 0 on V; for every t ∈ I the leaf is compact and connected (in particular nonempty); p is constant on each leaf.
- `IsAngularFilling U Γ B p s I`:
  1. `IsOpenSolidTorus U`;
  2. `IsEquilibrium U B p`;
  3. `IsMagneticAxis U Γ B`;
  4. `IsRegularLabel (U∖Γ) B p s I`;
  5. for all t ∈ I: `inside U Γ s t` is compact and Γ ⊆ its interior;
  6. for every open W ⊇ Γ there is t ∈ I with `inside U Γ s t ⊆ W`;
  7. for every t ∈ I there are X, M, N, b with `IsPrimitiveRepresentation (leaf (U∖Γ) s t) B s X M N b`.

  (5)–(6) fix the orientation of the label: small values of s are near the axis.
- `IsBandInterval I D`: D ⊆ I, D open, order-convex, nonempty.
- `IsJointFamily V B s D X` (X : ℝ → ℝ² → ℝ³): (t, u) ↦ X t u is C^∞ on D × ℝ² and each X t (t ∈ D) is a joint chart
  of `leaf V s t`.
- `HasFamilyPhase B D X M N`: for every t ∈ D there is b with `HasPrimitivePhase B (X t) M N b`.
- `IsRegularBand`, `HasJointCharts`, `HasAngularLeaves`, `changeAngles`, `HasJointAtlas`, `HasFixedPhaseLine`: not
  used by any target.

### 1.5 Angular action, core data, signature (`AngularAction`, `AxialData`, `CoreAction`, `NormalJets`, `Rotation`)

- `strengthSq B x = ‖B x‖²`. `angularPairing B K x = ⟨B x, K x⟩`.
- `IsFreeCircleAction V Φ K` (Φ : ℝ → ℝ³ → ℝ³): (v, x) ↦ Φ_v(x) is C^∞ on ℝ × V; K is C^∞ on V; K ≠ 0 on V;
  Φ_v(V) = V for all v; Φ_0 = id on V; Φ_{v+w}(x) = Φ_v(Φ_w(x)) for x ∈ V; for x ∈ V: Φ_v(x) = x ⇔ v ∈ 2πℤ;
  for x ∈ V and all v: d/dw Φ_w(x) at w = v equals K(Φ_v(x)).
- `IsActionPrimitive V B K Ψ`: Ψ is C^∞ on V and ∇Ψ = B × K on V.
- `HasRadialPrimitive V s I Ψ a`: there is ψ : ℝ → ℝ, C^∞ on I, with ψ′(t) = a(t) for t ∈ I and Ψ = ψ∘s on V.
- `HasAngularOrbit Φ K X M N ε`: with k = (εN, εM) ∈ ℝ²: for all u ∈ ℝ², K(X u) = DX(u)[k], and for all v ∈ ℝ,
  Φ_v(X u) = X(u + v k).
- `IsRegularAngularAction V B s I Φ K Ψ A a`:
  - `IsFreeCircleAction V Φ K`;
  - (orbit) for every t ∈ I and every primitive representation (X, M, N, b) of `leaf V s t` there is ε ∈ {1, −1} with
    `HasAngularOrbit Φ K X M N ε`;
  - (orientation) for every band interval D ⊆ I, every joint family X over D, and every (M, N) with
    `HasFamilyPhase B D X M N`, there is one ε ∈ {1, −1} with `HasAngularOrbit Φ K (X t) M N ε` for all t ∈ D;
  - on V: s∘Φ_v = s; ‖B‖²∘Φ_v = ‖B‖²; DΦ_v(x)[B x] = B(Φ_v x); det DΦ_v(x) = 1; Ds(x)[K x] = 0;
    D(‖B‖²)(x)[K x] = 0; [K, B](x) = 0; div K = 0;
  - A, a are C^∞ on I, and for every t ∈ I, A(t) ≠ 0 or a(t) ≠ 0;
  - `IsActionPrimitive V B K Ψ`; `HasRadialPrimitive V s I Ψ a`;
  - on V: ⟨B, K⟩ = A(s); ∇Ψ = a(s) ∇s; ‖B‖² K = A(s) B + a(s) ∇s × B.
- `IsExtendedAngularAction U Γ B s I Φ K Ψ A a`: `IsRegularAngularAction (U∖Γ) …` ∧ `IsFreeCircleAction U Φ K` ∧
  `IsActionPrimitive U B K Ψ`.
- `fieldTangent B x = ‖B x‖⁻¹ B x`; `fieldCurvature B x = D(fieldTangent B)(x)[fieldTangent B x]` (curvature vector
  (b̂·∇)b̂ of the field line).
- `HasAxialStrength Γ B p F₀`: F₀ > 0; ‖B‖² = F₀ on Γ; p is constant on Γ; Dp = 0 on Γ;
  ∇‖B‖² = 2F₀ · fieldCurvature on Γ; ‖fieldCurvature‖ > 0 at some point of Γ.
- `HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀`:
  - `IsExtendedAngularAction U Γ B s I Φ K Ψ A a`;
  - on all of U: ‖B‖²∘Φ_v = ‖B‖²; DΦ_v(x)[B x] = B(Φ_v x); det DΦ_v(x) = 1; [K, B] = 0; div K = 0;
  - `HasAxialStrength Γ B p F₀`; ‖fieldCurvature B‖ > 0 at every point of Γ;
  - for x ∈ Γ: {Φ_v(x) : v ∈ ℝ} = Γ;
  - A₀ > 0; ⟨B, K⟩ = A₀ on Γ; K = (A₀/F₀) B on Γ; Ψ = Ψ₀ on Γ; DΨ = 0 on Γ.
- `IsOrbitProduct`, `HasCoreProducts`, `orbitDisk`: not used by any target.
- `primitiveHessian Ψ x = D(∇Ψ)(x)`; `primitiveRank Ψ x` = rank of that map.
- `HasPrimitiveSignature Γ K Ψ d σ`: d ∈ {0,1,2}; σ ∈ {1,−1}; on Γ: rank Hess Ψ = d; Hess Ψ is symmetric;
  Hess Ψ (K) = 0; σ⟨v, Hess Ψ v⟩ ≥ 0 for all v; and if d = 2: σ⟨v, Hess Ψ v⟩ > 0 for every v ≠ 0 with v ⟂ K(x).
- `HasIdentityTransverseReturn`: not used by any target.
- `rotateVector e v y = cos v · y + sin v · (e × y) + (1 − cos v)⟨y, e⟩ e` (Rodrigues; rotation by angle v about the
  unit vector e); `rotatePoint o e v x = o + rotateVector e v (x − o)`. `IsAxisCircle`, `IsRotationSymmetry`: unused.

### 1.6 Boozer disk (`BoozerDisk`)

`BoozerDisk` is a bare record: reals δ, g; X : ℝ×ℝ×ℝ → ℝ³; b : ℝ² → ℝ; β : ℝ×ℝ×ℝ → ℝ; G, I, J, omega (ω), pPhys : ℝ → ℝ.

- `q z = u² + v²`, `ψ z = q z / 2`; `disk = {z : ψ z < δ}`; `domain = ℝ × disk`; `fluxes = [0, δ)`;
  `period = 2πg`; `axis l = X(l, (0,0))`; `w h = g ω(h)`; `n = ω(0)`.
- `Xu, Xv, Xl` = ∂_u X, ∂_v X, ∂_l X (Fréchet derivative applied to (0,1,0), (0,0,1), (1,0,0)).
- `S y = ⟨Xu, Xv × Xl⟩` = det[Xu, Xv, Xl] (Jacobian of (u, v, l) ↦ X).
- `W y = Xl + ω(ψ z)(u Xv − v Xu)` = ∂_l X + ω(ψ) ∂_θ X.

`IsBoozerDisk U B p d`:
1. `IsEquilibrium U B p`; δ > 0; g > 0.
2. X is C^∞ on `domain`; X(domain) ⊆ U (inclusion, not equality).
3. For y, y′ ∈ domain: X y = X y′ ⇔ z = z′ and l − l′ ∈ (2πg)ℤ.
4. S > 0 on domain.
5. `axis` is a closed curve of period 2πg (so injective on [0, 2πg), nonvanishing derivative), C^∞ on ℝ, with
   ‖axis′‖ = 1 and ‖axis″‖ > 0 everywhere.
6. b is C^∞ on `disk`, b > 0 on `disk`, b(0,0) = 1, Db(0,0)[z] = u (so ∂_u b(0) = 1, ∂_v b(0) = 0).
7. β is C^∞ on domain and, for each z ∈ disk, 2πg-periodic in l.
8. G, I, J, ω, pPhys are C^∞ on [0, δ) (one-sided at 0); G(0) = 1; I(0) = 0; I(h) = 2h J(h) on [0, δ);
   g ω(h) ≠ 0 on [0, δ); ω(0) ≠ 0 (redundant given the previous item and g > 0).
9. On domain: ‖B(X y)‖ = b(z); p(X y) = pPhys(ψ z); B(X y) = S(y)⁻¹ W(y);
   S(y) = (G(h) + ω(h) I(h)) / b(z)² with h = ψ z; ⟨B, Xl⟩ = G(h); ⟨B, Xu⟩ = u β − v J(h); ⟨B, Xv⟩ = v β + u J(h).

In words: (ψ, θ, l) with ψ = r²/2 are flux/poloidal/longitudinal coordinates, smooth at the axis in the Cartesian
form (u, v); contravariant form B = (∂_l X + ω ∂_θ X)/√g; covariant form B♭ = β dψ + I dθ + G dl (since
u·⟨B,Xv⟩ − v·⟨B,Xu⟩ = 2ψJ = I and u·⟨B,Xu⟩ + v·⟨B,Xv⟩ = 2ψβ); Jacobian √g = (G + ωI)/|B|²; and |B| = b(u, v) does
not depend on l (the symmetry direction is ∂_l). Normalisations: |B| = 1 on the axis, l is arclength on the axis,
G(0) = 1, and b = 1 + u + O(2). I checked that the axis normalisations are mutually consistent: at z = 0,
S = 1, B = Xl is the unit tangent, ⟨B, Xl⟩ = 1 = G(0).

Values of X, β outside `domain`, of b outside `disk`, and of G, I, J, ω, pPhys outside [0, δ) are unconstrained.

### 1.7 Scaling and covering (`DiskScaling`)

`DiskScale` = two reals (b₀, d). `dilate x = d·x`; `original y = d⁻¹·y`; `field B y = b₀⁻¹ B(d⁻¹y)`;
`pressure p y = p(d⁻¹y)/b₀²`; `primitive Ψ y = d² Ψ(d⁻¹y)/b₀`.

I checked: for b₀, d > 0 this maps equilibria on U to equilibria on d·U, and if ∇Ψ = B × K then the scaled primitive
has gradient (scaled B) × (y ↦ d·K(d⁻¹y)), which is the generator used in `CoversCore.generator`.

`CoversCore U Γ s I Φ K Ψ F₀ A₀ ε a d` (a : DiskScale, d : BoozerDisk):
1. a.b₀ > 0; a.d > 0; a.b₀² = F₀; d.g = a.d · A₀ / a.b₀.
2. range(d.axis) = a.d · Γ.
3. For z ∈ disk and all l, t ∈ ℝ: X(l + g t, z) = a.d · Φ_t(a.d⁻¹ · X(l, z)).
4. For y ∈ domain: g · Xl(y) = a.d · K(a.d⁻¹ · X(y)).
5. For y ∈ domain and every v ∈ ℝ×ℝ×ℝ: D((a.primitive Ψ)∘X)(y)[v] = w(ψ z) · (u v.2.1 + v v.2.2); i.e.
   d(Ψ̃∘X) = w(ψ) dψ with w = gω, and no l-component.
6. For all h ∈ [0, δ): ε · w(h) > 0.
7. There are t₀ ∈ I and t : ℝ → ℝ, strictly increasing on (0, δ), a bijection from (0, δ) onto I ∩ (−∞, t₀), with
   X({y ∈ domain : ψ z = h}) = a.d · leaf(U∖Γ, s, t(h)) for every h ∈ (0, δ).

### 1.8 Gauges and radial force (`DiskGauges`)

- `turn t z` = rotation of z by angle t. `mean f y = (1/2π) ∫₀^{2π} f(l, turn t z) dt` (angular average on the circle
  through z at fixed l). `R f y = Df(y)[(0, −v, u)]` = ∂_θ f. `along speed f y = ∂_l f + speed(ψ z) ∂_θ f`.
- `slope f = derivWithin f [0, ∞)`: f′(h) for h > 0 (when f is differentiable there), right derivative at h = 0.
- `c03 d = (1/6) d³/dv³ b(0, v)|_{v=0}`: the v³ Taylor coefficient of b at the origin.
- `InGauge d`: c03 = 0 and `mean β y = 0` for every y ∈ domain.
- `HasRadialForce d`: for every y ∈ domain, with h = ψ z:
  - (force) ∂_l β + ω(h) ∂_θ β = G′(h) + ω(h) I′(h) + p′(h) S(y);
  - (averaged) G′(h) + ω(h) I′(h) = −p′(h) · mean S(y);
  - (combined) (G + ωI)′(h) = −p′(h) · mean S(y) + ω′(h) I(h);
  - (mean_profile) there is f, C^∞ on [0, δ), with mean β(y) = f(ψ z) on domain.

  Here ′ on G, I, pPhys, ω, G + ωI is `slope`.
- `IsGaugeChange d e V` (d old, e new): e.δ ≤ d.δ; e.g = d.g; on [0, e.δ): e.G = d.G, e.I = d.I, e.J = d.J,
  e.ω = d.ω, e.pPhys = d.pPhys; V is C^∞ on [0, e.δ); V(0) = 0; and for every y ∈ e.domain, with h = ψ z,
  c = −d.c03, z′ = turn(c·q(z)) z, y′ = (l + V(h), z′):
  e.X(y′) = d.X(y), e.b(z′) = d.b(z), e.β(y′) = d.β(y) − 2c·d.I(h) − d.G(h)·V′(h).

  In words: new angle θ′ = θ + c r² = θ + 2cψ, new longitudinal coordinate l′ = l + V(ψ); the β rule is what the
  covariant form β dψ + I dθ + G dl gives under this substitution (checked). I also checked that with c = −c03 the new
  b has zero v³ coefficient, and that the Jacobian of (ψ, θ, l) ↦ (ψ, θ′, l′) is 1.

### 1.9 Transport and radial split (`DiskTransport`)

- `particular d y = (p′(h)/ω(h)) · (1/2π) ∫₀^{2π} t · (S − mean S)(l, turn t z) dt`, h = ψ z, p′ = `slope pPhys`.
  I checked: with S̃ = S − mean S, the function P(θ) = (1/2π)∫₀^{2π} t S̃(θ + t) dt satisfies ∂_θ P = S̃ and has zero
  angular mean, so `particular` is the mean-free angular antiderivative of p′ S̃ / ω.
- `H d = β − particular`.
- `radialJet f j l θ = (1/j!) d^j/dr^j f(l, r cos θ, r sin θ)|_{r=0}` (r ranges over a two-sided neighbourhood of 0).
- `Flat f`: `radialJet f j l θ = 0` for all j ∈ ℕ, l, θ ∈ ℝ (infinite-order vanishing at the axis; not f ≡ 0).
- `IsTransported δ g speed f`: f is C^∞ on {y : ψ z < δ}; for ψ z < δ, l ↦ f(l, z) is 2πg-periodic;
  ∂_l f + speed(ψ) ∂_θ f = 0 where ψ z < δ; mean f = 0 where ψ z < δ; ∫₀^{2πg} f(l, z) dl = 0 for ψ z < δ.
- `IsReducedSpeed w p h` (p ∈ ℤ, h ∈ ℕ): p ≠ 0, h > 0, gcd(|p|, h) = 1, w = p/h.
- `HasPlateau d c`: there are p, h, δ₀ with `IsReducedSpeed (g ω(0)) p h`, 0 < δ₀ ≤ δ, gω(t) = gω(0) for all
  t ∈ [0, δ₀), and for all j, m ∈ ℕ with h ∤ m: c.a j m ≡ 0 ≡ c.b j m on ℝ.
- `HasRadialSplit d c`:
  1. `particular` is C^∞ on domain;
  2. `particular(l, z) = particular(0, z)` for z ∈ disk and all l;
  3. `mean particular = 0` on domain;
  4. on domain: ω(h) ∂_θ particular = p′(h)(S − mean S);
  5. on domain: if p′(ψ z) = 0 then H = β (immediate from the definition);
  6. `IsTransported δ g ω H`;
  7. `c.IsPeriodicFamily (ω(0)) (2πg)` (see 1.10);
  8. for all j ∈ ℕ, l, θ ∈ ℝ: `radialJet H j l θ = Σ_{m=1}^{j} (c.a j m l · cos(mθ) + c.b j m l · sin(mθ))`
     (for j = 0 the sum is empty: H(l, 0) = 0);
  9. either (H is Flat and every c.a j m, c.b j m ≡ 0) or (H is not Flat and `HasPlateau d c`).

### 1.10 Transport pairs (`TransportPairs`)

`TransportPairs` = two families a, b : ℕ → ℕ → ℝ → ℝ (indexed by radial order j and harmonic m).

- `slot j m`: 1 ≤ m ≤ j and j ≡ m (mod 2).
- `OscillatesOn c n J j m`: a_{jm}, b_{jm} are C^∞ on J and for l ∈ J: a′ = −m n b, b′ = m n a (`deriv`).
- `AbsentOn c J j m`: a_{jm} = 0 = b_{jm} on J.
- `without c r`: the same family with a_{r,·} and b_{r,·} replaced by 0 (all harmonics at order r).
- `IsPeriodicFamily c n L`: non-slots are absent on ℝ; every (j, m) oscillates on ℝ with rate m n; every a_{jm}, b_{jm}
  is L-periodic; and for every (j, m) either absent on ℝ or a² + b² is a positive constant. (The last clause follows
  from the ODE; it is redundant.)

Sign convention: a(l) cos mθ + b(l) sin mθ is annihilated by ∂_l + n ∂_θ exactly when a′ = −mnb, b′ = mna (checked).

### 1.11 Polynomial algebra (`DiskPolynomial`)

`Pressure.Poly = MvPolynomial (Fin 2) (ℝ → ℝ)`: polynomials in two variables u, v whose coefficients are functions of
l ∈ ℝ (pointwise ring).

- `u, v` the variables; `q = u² + v²`; `axial f` = the constant polynomial with coefficient f; `scalar r` = constant
  polynomial with constant coefficient r.
- `coeff f i j` = the coefficient function of u^i v^j. `degreePart f m` = homogeneous part of degree m.
  `through f m` = truncation to total degree ≤ m.
- `du, dv` formal partials; `R f = u ∂_v f − v ∂_u f` (formal ∂_θ).
- `D f`: differentiate each coefficient in l with `deriv` (so 0 at points where a coefficient is not differentiable).
- `integralV f`: formal v-antiderivative with no v-independent term: c u^i v^j ↦ c u^i v^{j+1}/(j+1).

### 1.12 Pressure data and its conditions (`PressureProfiles`)

`PressureProfiles`: b : ℕ → ℕ → ℝ and reals g, n, I₂, I₄, I₆, j₂, j₄, pp, pp2, pp4.
`PressureData`: profiles, functions k, τ, σ : ℝ → ℝ, and modes : TransportPairs.

- `kSq = k²`; `x = −n σ`; `pD = k′/k + x`; `Yc = τ − I₂ + n/k²`; `Gc = pD² + Yc²` (unused by targets).
- `RegularOn d J`: J open; n ≠ 0; k > 0 on J; k, τ, σ are C^∞ on J; for every j ≤ 4 and slot (j, m), the mode (j, m)
  oscillates on J with rate m n.
- `CompatibleOn d J`: g > 0; b 0 3 = 0; and either all slot modes with j ≤ 4 are absent on J, or
  (j₂ = 0, j₄ = 0, and there are p, h with `IsReducedSpeed (g n) p h` such that slot modes (j ≤ 4) with h ∤ m are
  absent on J).
- `RiccatiOn d J`: for l ∈ J: 2τ + k² σ′ + n(k⁻² + k²(1 + σ²)) = 2 I₂.
- `RatesOn d J`: for l ∈ J: k′ = k (pD − x) and x′ = x² + n²(1 − k⁻⁴) + 2n·Yc/k².
  I checked: for k ≠ 0 the first equation is an identity, and for k ≠ 0, n ≠ 0 the second is equivalent to the Riccati
  equation above. So under `RegularOn`, `RatesOn` ⇔ `RiccatiOn`.
- `without d j`: same data with `modes.without j`.

### 1.13 Source polynomials (`PressureSources`)

For r : PressureProfiles:
- `strength r = 1 + u + Σ_{m=2}^{5} Σ_{j=0}^{m} b(m−j, j) u^{m−j} v^j` (Taylor polynomial of |B| to degree 5, with the
  constant and linear terms hard-wired to 1 + u).
- `invStrengthSq r` = truncation to degree ≤ 5 of Σ_{a=0}^{5} (−1)^a (a+1)(strength − 1)^a = 1/strength² to degree 5.
- `angular r = I₂ + I₄ q + I₆ q²`; `speed r = n + j₂ q + j₄ q²`; `pressureSlope r = pp + pp2 q + pp4 q²`.
- `mean₂ s = ½ (s₂₀ + s₀₂)`; `mean₄ s = ⅛ (3 s₄₀ + s₂₂ + 3 s₀₄)` (as constant-in-(u,v) polynomials): the coefficients of
  q and q² in the angular mean of s.
- `combined r = 1 − (pp/2) q + ¼(2 j₂ I₂ − pp2 − pp·μ₂) q² + ⅙(2 j₂ I₄ + 4 j₄ I₂ − pp4 − pp·μ₄ − pp2·μ₂) q³`,
  where μ₂ = mean₂(invStrengthSq · (1 − (pp/2) q)) and μ₄ = mean₄(invStrengthSq · (first three terms)).
  I checked that this is the Taylor polynomial in q = 2ψ, through q³, of the solution Γ = G + ωI of
  Γ′ = −p′ · mean(Γ/b²) + ω′ I with Γ(0) = 1, when ω = n + j₂q + j₄q² + …, I = I₂q + I₄q² + I₆q³ + …,
  p′ = pp + pp2 q + pp4 q² + ….
- `longitudinal r` = truncation to degree ≤ 6 of `combined − speed · q · angular` (= G = Γ − ωI, with I = qJ).
- `density r` = truncation to degree ≤ 5 of `invStrengthSq · combined` (= S = (G + ωI)/b²).
- `angularInverse f = −R f₁ − ¼ R f₂ − (1/9)(10 R f₃ + R³ f₃) − (1/64)(20 R f₄ + R³ f₄)`, f_k = degree-k part.
  I checked this inverts R on degrees 1–4 when the even parts have no rotation-invariant component (harmonics 1; 2;
  1,3; 2,4). Degree 0 and degrees ≥ 5 of f are ignored.
- `particular r` = truncation to degree ≤ 4 of `(n⁻¹ − (j₂/n²) q) · angularInverse(pressureSlope · (s − 1 − mean₂ s · q
  − mean₄ s · q²))` with s = `density r`: the Taylor polynomial of the analytic `particular` of 1.9 to degree 4.
- `harmonic m = (Re (u + iv)^m, Im (u + iv)^m)`.
- `transported c j = Σ_{m=1..j, m ≡ j mod 2} q^{(j−m)/2} (a_{jm} Re(u+iv)^m + b_{jm} Im(u+iv)^m)`: the degree-j
  homogeneous polynomial equal to r^j Σ_m (a cos mθ + b sin mθ). Only slot modes enter.
- `radial d = particular d.profiles + Σ_{j=1}^{4} transported d.modes j` (model of β to degree 4; no degree-0 term).

### 1.14 Shape recursion (`PressureShape`)

A `Triple` (N, L, T) of polynomials stands for the components of X − axis(l) along the Frenet normal, binormal and
tangent of the axis at l.

- `dot`, `det`: the dot product and the determinant of three triples with (N, L, T) as a right-handed basis.
- `Xu X`, `Xv X`: componentwise ∂_u, ∂_v.
- `Xl d X = (D N + k T − τ L, D L + τ N, 1 + D T − k N)`: ∂_l of the position by the Frenet–Serret formulas with
  curvature k and torsion τ (checked against t̂′ = k n̂, n̂′ = −k t̂ + τ b̂, b̂′ = −τ n̂).
- `W d X = Xl + speed · R X` (componentwise): ∂_l X + ω ∂_θ X.
- `Pu = W·Xu − density·(u·radial − v·angular)`; `Pv = W·Xv − density·(v·radial + u·angular)`: residuals of the two
  covariant equations of 1.6 item 9, multiplied by S.
- `euler = u Pu + v Pv`; `longResidual = W·Xl − density·longitudinal`; `jacResidual = det(Xu, Xv, Xl) − density`.
- `terminal d X m = (1/(m+1)) · (degree m−1 part of ∂_u Pv − ∂_v Pu)`;
  `column d X m i` = its coefficient of u^{m−1−i} v^i.
- `leading d = (u/k, k(σ u + v), 0)`.
- `beforeFree d m X`: T ← T − (1/m)·(degree-m part of `euler`); then N ← N + (1/(2k))·(degree-m part of
  `longResidual`, computed with the new T); then L ← L − k·`integralV`(degree-(m−1) part of `jacResidual`, computed
  with the new T, N).
- `free d m X l = (m+1)·column d X m 1 (l) / (m (m−1) n k(l))`.
- `advance d m X`: Y = `beforeFree d m X`; then L ← L + (free d m Y)·u^m.
- `shape d 0 = 0`, `shape d 1 = leading d`, `shape d (m+2) = advance d (m+2) (shape d (m+1))`.

I checked, order by order, that these are the right signs and factors for solving the three scalar equations
(Euler/radial, longitudinal covariant, Jacobian) for the degree-m parts T_m, N_m, L_m, that L_m is determined up to
f(l) u^m, and that the stated `free` is exactly the f that cancels `column m 1`
(adding f u^m to L changes column 1 by −k n m (m−1) f/(m+1), and changes only columns 0 and 1).

### 1.15 Rows and increments (`PressureRows` in `Defs`)

- `C d m i = column d (shape d m) m i`; `Q d m = (m − 1) · n · C d m 0`.
- `P4 d J`: `RiccatiOn d J` and for l ∈ J: Q 2 = 0, C 3 2 = 0, Q 3 = 0.
- `P5 d J`: P4 and for l ∈ J: C 4 2 = 0, C 4 3 = 0, Q 4 = 0.
- `P6 d J`: P5 and for l ∈ J: C 5 2 = 0, C 5 3 = 0, C 5 4 = 0, Q 5 = 0.
  (Together with the built-in C m 1 = 0, these are all coefficients of the planar curl of the covariant residual at
  degrees 1–4, plus the Riccati equation, which I checked is exactly the degree-0 curl computed with `leading`.)
- `initialTerminal d m = terminal d (beforeFree d m (shape d (m−1))) m` (terminal before the free-function step).
- `deltaQ d m = Q d m − Q (d.without (m−1)) m`; `deltaC d m i = C d m i − C (d.without (m−1)) m i`.
- `HasIncrementsOn d J`:
  - (direct) for 2 ≤ m ≤ 5, i < m, l ∈ J: the u^{m−1−i} v^i coefficient of
    `initialTerminal d m − initialTerminal (d.without (m−1)) m` equals that of `R(transported d.modes (m−1))`
    divided by m + 1;
  - (pivot) for 2 ≤ m ≤ 5, l ∈ J: C d m 1 = 0;
  - (linear) deltaQ 2 = 2(pD·a₁₁ + n·b₁₁)/3;
  - (quadratic) deltaQ 3 = 2 pD a₂₂ + 3 n b₂₂ and deltaC 3 2 = −b₂₂/2;
  - (cubic) deltaQ 4 = (2 pD (a₃₁ + 9 a₃₃) + 4 n (b₃₁ + 9 b₃₃))/5, deltaC 4 2 = (b₃₁ − 9 b₃₃)/5,
    deltaC 4 3 = (3 a₃₃ − a₃₁)/5;
  - (quartic) deltaQ 5 = (4 pD (a₄₂ + 4 a₄₄) + 8 n (b₄₂ + 5 b₄₄))/3, deltaC 5 2 = −4 b₄₄,
    deltaC 5 3 = (−2 a₄₂ + 8 a₄₄)/3, deltaC 5 4 = (−b₄₂ + 2 b₄₄)/3;

  all at every l ∈ J, with a_{jm}, b_{jm} = d.modes.a/b j m l.

### 1.16 Physical rows (`PhysicalPressureRows`)

- `jet f i j = (1/(i! j!)) ∂_u^i ∂_v^j f (0, 0)` (inner v-derivatives at v = 0 as a function of u, then u-derivatives
  at 0): the u^i v^j Taylor coefficient.
- `fluxCoeff f a = f^{(a)}(0⁺)/(2^a a!)` (one-sided iterated derivative on [0, ∞)): the coefficient of q^a when f(ψ) is
  expanded in q = 2ψ.
- `profiles d`: b = `jet d.b`; g = d.g; n = ω(0); I₂, I₄, I₆ = fluxCoeff I 1, 2, 3; j₂, j₄ = fluxCoeff ω 1, 2;
  pp, pp2, pp4 = fluxCoeff (slope pPhys) 0, 1, 2 (= p′(0), p″(0)/2, p‴(0)/8).
  Consistent with 1.13: I = I₂q + I₄q² + I₆q³ + …, so J = I/q = I₂ + I₄q + I₆q² + … = `angular`.
- `tilt d l = ⟨Xu(l, 0), binormal(l)⟩ / curvature(l)`.
- `rowData d c`: profiles = `profiles d`, k = curvature of the axis, τ = torsion of the axis, σ = `tilt d`, modes = c.
- `Matches a f m`: for all i + j ≤ m and all l ∈ ℝ, the u^i v^j coefficient of the polynomial a at l equals
  `jet (z ↦ f(l, z)) i j`.
- `component d e y = ⟨X(y) − axis(l), e(l)⟩`.
- `HasReconstruction d c`: `density` matches S to degree 5; `longitudinal` matches y ↦ G(ψ z) to degree 6; `radial`
  matches β to degree 4; the N, L, T parts of `shape (rowData c) 5` match the components of X − axis along the Frenet
  normal, the binormal and axis′ to degree 5.
- `HasPressureRows d c`, with s = `rowData d c`: `s.RegularOn ℝ` ∧ `s.CompatibleOn ℝ` ∧ k, τ, σ are 2πg-periodic ∧
  `s.RatesOn ℝ` ∧ `HasReconstruction d c` ∧ `P6 s ℝ`.

---

## 2. `DefiniteBoozerDisk`

### Statement in plain mathematics

For all U, Γ ⊆ ℝ³, B : ℝ³ → ℝ³, p, s : ℝ³ → ℝ, I ⊆ ℝ such that (U, Γ, B, p, s, I) is an angular filling (1.4):
an open solid torus U carrying a smooth nowhere-zero MHD equilibrium (B, p), with a closed field line Γ and a label s
on U∖Γ whose level sets are compact connected tori shrinking onto Γ as s decreases, each carrying Boozer-type angles in
which |B| is a non-constant function of one primitive combination Mθ − Nφ;

and for all Φ, K, Ψ, A, a, F₀, A₀, Ψ₀, ε such that
- `HasCoreData`: Φ is a free 2π-periodic circle action on U with generator K, preserving s, |B|², B and volume,
  commuting with B, divergence free, with ∇Ψ = B × K on U; on U∖Γ the action is tied to every primitive
  representation of every leaf (K = ±(N ∂_θ + M ∂_φ) X), ⟨B, K⟩ = A(s), ∇Ψ = a(s)∇s, Ψ = ψ(s) with ψ′ = a,
  |B|² K = A(s) B + a(s) ∇s × B, (A, a) never both zero; on Γ: |B|² = F₀ > 0, p constant and critical,
  ∇|B|² = 2F₀κ with κ ≠ 0 everywhere on Γ, Γ is one Φ-orbit, ⟨B, K⟩ = A₀ > 0, K = (A₀/F₀)B, Ψ = Ψ₀, DΨ = 0;
- `HasPrimitiveSignature Γ K Ψ 2 ε`: ε = ±1 and at every point of Γ the Hessian of Ψ is symmetric, has rank 2, kills
  K, and ε·Hess Ψ is positive definite on K^⊥;

there exist a scale c = (b₀, d) and a `BoozerDisk` record 𝔡 such that
- `IsBoozerDisk (d·U) (B(·/d)/b₀) (p(·/d)/b₀²) 𝔡` (1.6), and
- `CoversCore` (1.7): b₀ > 0, d > 0, b₀² = F₀, g = d A₀/b₀; the axis of 𝔡 traces d·Γ; translation in l by g t is the
  rescaled circle action Φ_t; g ∂_l X is the rescaled generator; the rescaled primitive pulled back to the disk has
  differential g ω(ψ) dψ; ε g ω(h) > 0 for all h ∈ [0, δ); and there are t₀ ∈ I and a strictly increasing bijection
  t : (0, δ) → I ∩ (−∞, t₀) such that the flux surface ψ = h of 𝔡 is exactly d times the leaf {s = t(h)}.

### Quantifiers

∀ (U Γ B p s I), filling → ∀ (Φ K Ψ A a F₀ A₀ Ψ₀ ε), core data → signature → ∃ (c, 𝔡), disk ∧ covering. The
existential is inside all universals, so c, 𝔡, t₀, t may depend on everything. A, a, Ψ₀ occur only in the hypotheses.
The rank argument is the literal `2`; ε enters `HasPrimitiveSignature` as the sign σ and `CoversCore` as the sign of
gω. The Hessian sign and the sign of the rotation rate are therefore tied by the conclusion, not by a hypothesis.

### Junk values

- All derivatives in the hypotheses are taken at points of open sets on which the function is assumed C^∞ (U, or U∖Γ
  which `IsRegularLabel.isOpen` makes open), or of globally C¹ maps (γ, X). `IsFreeCircleAction … U` gives smoothness
  of each Φ_v and of K on U, so `fderiv (Φ v)`, `lieBracket K B`, `divergence K` on U are genuine. Ψ is C^∞ on U
  (`IsExtendedAngularAction.primitive`), so `primitiveHessian Ψ x` for x ∈ Γ ⊆ U is the true Hessian; note this
  smoothness comes from `HasCoreData`, not from `HasPrimitiveSignature` itself.
- `‖∇s‖⁻²` in `HasBoozerCoefficients`: ∇s ≠ 0 on the leaf. `‖B‖⁻¹` in `fieldTangent`: B ≠ 0 on U. `A₀/F₀`: F₀ > 0.
- `IsClosedCurve` only asks C¹; for the axis γ this is harmless (an integral curve of a smooth field is smooth).
- Conclusion: `DiskScale` uses d⁻¹, b₀⁻¹, /b₀², /b₀, all junk at 0; `CoversCore.strength_pos/length_pos` force
  b₀, d > 0, so the existential cannot be met with a degenerate scale. `S⁻¹` and `/b²` in `IsBoozerDisk`: S > 0 and
  b > 0 on the relevant sets. `fderiv b 0`: 0 ∈ disk since δ > 0, b smooth there. `fderiv ((primitive Ψ)∘X) y`:
  genuine since X(y) ∈ d·U and Ψ is smooth on U.
- Unconstrained but harmless: t outside (0, δ); the record fields outside domain / disk / [0, δ).
- No hypothesis is discharged by a junk value that I can find.

### Can the hypotheses be met? Is it trivial?

- `DefiniteBoozerDisk_witness` (§3) asserts the hypotheses for an explicit axisymmetric example with both signs. I
  checked the main identities by hand (§3) and found no inconsistency. Subject to that witness being proved, the
  statement is not vacuous.
- Not trivially true: the conclusion asserts existence of coordinates smooth at the axis with all of the
  contravariant/covariant/Jacobian identities, plus exact identification of flux surfaces with leaves.
- Not trivially false, as far as I can see: the normalisations in `IsBoozerDisk` are mutually consistent at the axis
  (1.6); the two scale parameters are exactly what is needed (b₀ = √F₀ sets |B| = 1 on the axis; d sets the
  first-order coefficient of |B| in the area-normalised transverse coordinates to 1, which a rotation of (u, v) and a
  rescaling of (u, v) cannot do because ψ = (u²+v²)/2 is pinned by the Jacobian identity); g = d A₀/b₀ is the length
  of d·Γ over 2π, consistent with K = (A₀/F₀)B on Γ and unit speed; item 5 of `CoversCore` agrees with
  B × ∂_l X = ω ∇ψ, which follows from the contravariant form; the sign condition agrees with the Hessian sign;
  the orientation S > 0 with ∂_u b = 1 > 0 is compatible with either sign of ω.
- The conclusion is local: only leaves with label below some t₀ are covered, and δ is free.

---

## 3. `DefiniteBoozerDisk_witness`

### Statement in plain mathematics

Example data (`FillingExample`): q = x₀² + x₁², s = (q − 1)² + q x₂², U = {s < 1/4}, Γ = {q = 1, x₂ = 0} (unit circle),
I = (0, 1/4), north = e₂ (the z-axis), resonant = (−x₁/q, x₀/q, 0) = ∇φ (φ the toroidal angle),
varying = resonant + (−2x₀x₂, −2x₁x₂, 4(q − 1) + 2x₂²) = ∇φ + ∇s × ∇φ (checked), pressure p₀ = p₀ − 10 s.

Claim: for all real p₀ and all ε ∈ {1, −1}, with B = varying if ε = −1 and B = 2·resonant − varying = ∇φ − ∇s × ∇φ if
ε = 1, and Ψ = ε s:
- `IsAngularFilling U Γ B (p₀ − 10 s) s I`;
- `HasCoreData U Γ B (p₀ − 10 s) s I Φ K Ψ A a 1 1 0` with Φ_v = rotation by angle v about the z-axis through 0,
  K(x) = e₂ × x = (−x₁, x₀, 0), A ≡ 1, a ≡ ε, F₀ = 1, A₀ = 1, Ψ₀ = 0;
- `HasPrimitiveSignature Γ K Ψ 2 ε`.

So it asserts exactly the three hypotheses of `DefiniteBoozerDisk` for one explicit instance, for each sign.

### Checks made by hand

- Equilibrium: for B = ∇φ + ∇φ × ∇ψ̂ with ψ̂ = ∓s, (curl B) × B = −(Δ*ψ̂/R²)∇ψ̂ and Δ*s = 10R², giving
  ∇p = −10∇s for both signs. div B = 0. On U, (q − 1)² < 1/4 so q > 1/2: the 1/q is harmless and U avoids the z-axis.
- ∇s vanishes on U only on Γ; B·∇s = 0; s(U∖Γ) = (0, 1/4); leaves {s = t} are compact tori.
- B × K = ε∇s = ∇Ψ; ⟨B, K⟩ = 1; |B|²K = B + ε∇s × B; |B|² = (1 + |∇s|²)/q = 1 on Γ; K = B on Γ;
  ∇|B|² = −2(x₀, x₁, 0) = 2·(curvature vector of the unit circle) on Γ; Ψ = 0 and DΨ = 0 on Γ.
- Hess s on Γ = 8 (x₀,x₁,0)(x₀,x₁,0)ᵀ + 2 e₂e₂ᵀ: rank 2, kernel spanned by K, positive definite on K^⊥; so
  ε·Hess(εs) ≥ 0 with the required definiteness.
- |B| is not constant on any leaf (compare the two points with x₂ = 0), as `HasPrimitivePhase` requires.
- The "for every primitive representation" clause in `IsRegularAngularAction.orbit` needs every joint chart of a leaf
  to be an integer-unimodular change of the standard one. I checked that the four constant-coefficient conditions of
  `IsJointChart` do pin the chart up to such changes and translations (also on rational surfaces), and that the vector
  (N, M) transforms correctly up to the sign that ε absorbs. Not checked in detail: existence of the joint charts and
  the solid-torus parametrisation (routine but not done here).

### Does it test the hypotheses?

Yes: it instantiates every hypothesis of `DefiniteBoozerDisk` (same argument order), with nonzero pressure gradient,
nonconstant |B| on leaves, and both signs of ε. It does not exhibit the conclusion. p₀ is a free parameter that plays
no role beyond showing the additive constant is irrelevant.

---

## 4. `RadialTransport`

### Statement in plain mathematics

For every U, B, p and every record 𝔡 with `IsBoozerDisk U B p 𝔡`:

(a) Radial force balance (`HasRadialForce`): on the domain, with ′ the derivative in the flux h = ψ (one-sided at 0),
- ∂_l β + ω ∂_θ β = G′ + ω I′ + p′ S;
- G′ + ω I′ = −p′ ⟨S⟩_θ;
- (G + ωI)′ = −p′ ⟨S⟩_θ + ω′ I;
- ⟨β⟩_θ is a C^∞ function of ψ on [0, δ) (in particular independent of l).

(b) Gauge normalisation: there are a record 𝔢 and V : ℝ → ℝ such that `IsBoozerDisk U B p 𝔢` (same U, B, p),
`IsGaugeChange 𝔡 𝔢 V` (1.8: possibly smaller δ, same g and same flux functions, θ′ = θ − c03·r², l′ = l + V(ψ),
V(0) = 0, β′ = β + 2 c03 I − G V′), and 𝔢 is in gauge (its b has no v³ term and ⟨β⟩_θ ≡ 0).

(c) If 𝔡 is in gauge, there is a `TransportPairs` c with `HasRadialSplit 𝔡 c` (1.9): β = particular + H where
`particular` is the explicit l-independent, mean-free solution of ω ∂_θ(·) = p′(S − ⟨S⟩); H is smooth, 2πg-periodic
in l, satisfies ∂_l H + ω ∂_θ H = 0, has zero angular mean and zero l-integral; the radial Taylor coefficients of H at
the axis are Σ_{m=1}^{j}(a_{jm}(l) cos mθ + b_{jm}(l) sin mθ) with (a, b) supported on slots, smooth and 2πg-periodic
on ℝ, rotating at rate m·ω(0) with constant amplitude; and either H is flat at the axis and all (a, b) vanish, or H is
not flat and gω is constant, equal to a nonzero rational p/h in lowest terms, on an initial interval [0, δ₀), with
only harmonics m divisible by h present.

### Quantifiers

∀ U B p 𝔡, disk → (a) ∧ (∃ 𝔢 V, …) ∧ (in-gauge → ∃ c, …). (a) and (b) are unconditional on the gauge; (c) needs it.
Existence only; no uniqueness is asserted (c is in fact forced by item 8 and the support clause).

### Junk values

- `slope` at h = ψ z ∈ [0, δ): the function is C^∞ on [0, δ), [0, ∞) and [0, δ) have the same germ at h, and [0, ∞)
  has unique derivatives at 0; so `slope` is the true (one-sided at 0) derivative. Same for `slope (G + ω·I)` and
  `slope V` on [0, 𝔢.δ).
- `mean`: integrand continuous on [0, 2π] because rotation keeps the point in the domain where S, β, particular are
  smooth; no non-integrability junk.
- `fderiv β y`, `fderiv particular y`: y in the open domain, functions smooth there (smoothness of `particular` is
  itself item 1 of the conclusion).
- `c03`, `radialJet`: iterated derivatives at 0 of functions smooth near 0.
- `p′/ω` in `particular`: ω(h) ≠ 0 on [0, δ) from `transverse` and g > 0. `p/h` in `IsReducedSpeed`: h > 0.
- `deriv (c.a j m)`: a, b are required C^∞ on ℝ in the same clause.
- ω, G, I, pPhys are only evaluated at ψ z with z ∈ disk, i.e. inside [0, δ).

### Hypotheses satisfiable? Trivial?

- `IsBoozerDisk` is satisfiable if `DefiniteBoozerDisk` and its witness hold; `RadialTransport_witness` (§5) asserts
  existence directly, both out of gauge and in gauge.
- Not trivial. I re-derived each part and found it consistent:
  (a) is the ψ-component of (curl B) × B = ∇p in the covariant/contravariant form, then its angular average (using
  that S is l-independent and ⟨β⟩ is l-periodic), then the product rule.
  (b): c = −c03 kills the v³ coefficient; V′ = (⟨β⟩ + 2 c03 I)/G is solvable near 0 because G(0) = 1, which is why
  𝔢.δ ≤ 𝔡.δ is allowed; the transformed record satisfies every field of `IsBoozerDisk` (the map is the identity on the
  axis and tangent to the identity at z = 0, has unit Jacobian, preserves radii).
  (c): transport of H follows from (a); zero l-integral follows from transport, ω ≠ 0 and zero angular mean; the
  flat/plateau alternative follows from l-periodicity of a transported function (a nonzero harmonic m at small radii
  forces m·gω(ψ) ∈ ℤ, hence gω locally constant and rational, and h | m); in the plateau case the jets rotate at the
  single rate m·ω(0), which is what makes the "all j, all m" ODE clause true.
- I found no clause that is false for a generic disk and none that is automatically true except item 5 of
  `HasRadialSplit` and the amplitude clause of `IsPeriodicFamily`.

---

## 5. `RadialTransport_witness`

Three conjuncts.

1. There exist U, B, p and a Boozer disk 𝔡 with ω(0) < 0, p′(0) ≠ 0, c03 ≠ 0 and `mean β 0 ≠ 0`. Here `0` is the
   point (l, z) = (0, (0, 0)), where the mean reduces to β(0, 0, 0). So: a disk with pressure gradient that violates
   both gauge conditions.
2. There exist U, B, p and a Boozer disk 𝔡 with ω(0) < 0, p′(0) ≠ 0 and `InGauge`. So: the hypothesis of (c) is met
   with nonzero pressure gradient.
3. With f(l, u, v) = (u² − v²) cos l − 2uv sin l = r² cos(2θ + l): `IsTransported 1 1 (−1/2) f` and
   `radialJet f 2 0 0 = 1`. Checked: f is smooth, 2π-periodic in l, (∂_l − ½∂_θ) f = 0, zero angular mean, zero
   l-integral, and its second radial coefficient at l = θ = 0 is 1. Here gω = −1/2 = p/h with p = −1, h = 2, and the
   only harmonic is m = 2.

What it tests: (1) tests that the gauge step (b) is not vacuous; (2) tests the hypothesis of (c); (3) shows the
transported class contains a non-flat function at a rational plateau. It does not test:
- the non-flat branch of `HasRadialSplit.alternative` for an actual Boozer disk (f in (3) is not attached to any
  equilibrium);
- ω(0) > 0 (both existence clauses ask ω(0) < 0);
- p′ ≡ 0.

Conjuncts 1 and 2 are plausible given one disk: starting from an in-gauge disk, the inverse of a gauge change with
c ≠ 0 and V(h) = h gives c03 ≠ 0 and β(·, 0) = V′(0) = 1 (since I(0) = 0, G(0) = 1).

---

## 6. `PressureRows`

Two independent conjuncts.

### 6.1 First conjunct: statement in plain mathematics

For every U, B, p and every in-gauge Boozer disk 𝔡 there is a `TransportPairs` c such that `HasRadialSplit 𝔡 c`
(exactly §4(c)) and `HasPressureRows 𝔡 c`, i.e. with k, τ the curvature and torsion of the axis,
σ(l) = ⟨∂_u X(l, 0), b̂(l)⟩/k(l), n = ω(0), and the Taylor data of 1.16:
- regularity: n ≠ 0, k > 0, k, τ, σ are C^∞ on ℝ, and the slot modes with j ≤ 4 rotate at rate m n;
- compatibility: g > 0; the v³ coefficient of b is 0; and either all slot modes with j ≤ 4 vanish, or ω′(0) = ω″(0) = 0
  (j₂ = j₄ = 0) and g n = p/h in lowest terms with only harmonics divisible by h present among them;
- k, τ, σ are 2πg-periodic;
- `RatesOn` on ℝ (equivalent to the Riccati equation, 1.12);
- reconstruction: the universal polynomials `density`, `longitudinal`, `radial` built from the Taylor data and c agree
  with the Taylor coefficients in (u, v) of S (degree ≤ 5), G∘ψ (degree ≤ 6) and β (degree ≤ 4) for every l, and the
  recursively defined `shape … 5` agrees with the Taylor coefficients (degree ≤ 5) of the components of X − axis in the
  Frenet frame of the axis;
- `P6` on ℝ: the Riccati equation 2τ + k²σ′ + n(k⁻² + k²(1 + σ²)) = 2I₂, and the vanishing for all l of
  Q₂; C₃,₂, Q₃; C₄,₂, C₄,₃, Q₄; C₅,₂, C₅,₃, C₅,₄, Q₅, where C_{m,i} is the u^{m−1−i}v^i coefficient of the order-m
  solvability residual and Q_m = (m − 1) n C_{m,0}.

### 6.2 Second conjunct: statement in plain mathematics

For every abstract `PressureData` d and every set J ⊆ ℝ with `d.RegularOn J` (J open, n ≠ 0, k > 0 and k, τ, σ smooth
on J, slot modes with j ≤ 4 smooth on J and rotating at rate m n there): `HasIncrementsOn d J` (1.15). That is, for
each order m = 2, …, 5: the pre-correction solvability residual depends on the order-(m−1) transported modes exactly
through R(transported_{m−1})/(m + 1); the corrected residual has zero u^{m−2}v coefficient; and the effect of the
order-(m−1) modes on Q_m and on the remaining C_{m,i} is given by the listed explicit linear formulas in
a_{m−1,·}, b_{m−1,·}, pD = k′/k − nσ and n.

No periodicity, compatibility, gauge or physical-disk hypothesis is required; b, g, I₂, … are arbitrary reals.

### Quantifiers

(∀ U B p 𝔡, disk → in-gauge → ∃ c, split ∧ rows) ∧ (∀ d J, regular → increments). The same c serves both the split and
the rows. In the second conjunct m, i, l are universally quantified inside the structure.

### Junk values

- `jet`, `fluxCoeff`: iterated derivatives at 0 of functions smooth near 0 (two-sided for b, S, β, G∘ψ, components of
  X; one-sided on [0, ∞) for I, ω, slope pPhys, with the same germ argument as in §4). `G∘ψ` is smooth on the disk
  because G is smooth on [0, δ) and ψ maps the disk into [0, δ).
- `Frenet.normal`, `tilt`: division by the curvature, positive by `IsBoozerDisk.curvature_pos`.
- `Pressure.D`: `deriv` of coefficient functions. First conjunct: all coefficient functions are C^∞ on ℝ (k, τ, σ
  smooth; all modes smooth on ℝ by the split), so no junk. Second conjunct: smooth on the open set J and every claim
  is at l ∈ J, so every `deriv` that is evaluated is genuine; values outside J are never used.
- Inverses: `(k l)⁻¹`, `1/(2k)`, `/(m(m−1) n k)` (m ≥ 2 whenever `advance` is called), `n⁻¹`, `j₂/n²`, `k′/k`,
  `(k⁴)⁻¹`, `n/k²`: all excluded by n ≠ 0 and k > 0 on the set in question (`RegularOn`). In the first conjunct
  `RegularOn ℝ` is part of the conclusion, and is supplied by the disk (ω(0) ≠ 0, curvature > 0).
- Natural-number subtraction: `m − 1`, `m − 1 − i`, `m − j`, `(j − m)/2` are used only with m ≥ 2, i ≤ m − 1, j ≤ m
  and m ≤ j of equal parity respectively, so no truncation occurs in any clause of the two conjuncts.
- `profiles.b 0 3` unfolds to exactly `c03` (i = 0: no u-derivative, /(0!·3!)).

### Hypotheses satisfiable? Trivial?

- First conjunct: hypotheses are those of §4(c); `PressureRows_witness` (§7) asserts an in-gauge disk with
  p′(0) ≠ 0 and ω(0) < 0. Not vacuous if that holds.
- Not trivially true: `P6` contains real constraints (e.g. by the second conjunct C₃,₂ changes by −b₂₂/2 when the
  (2,2) mode is switched on, so it is not identically zero).
- Not trivially false, as far as I can check: for a genuine disk the residuals Pu, Pv, `longResidual`,
  `jacResidual` vanish to infinite order; the degree-(m−1) planar curl of (Pu, Pv) depends on X only through degree m
  (the degree-(m+1) tangential term enters as a gradient); each recursion step determines its unknown uniquely given
  k ≠ 0, n ≠ 0, m ≥ 2; and the truncation degrees of `density` (5), `radial` (4), `angular` (q²), `speed` (q²),
  `combined` (q³) are enough for orders ≤ 5. `leading` is forced by ∂_u b = 1, ∂_v b = 0, S = 1 and the vanishing of
  ⟨B, Xu⟩, ⟨B, Xv⟩ on the axis: X_u = n̂/k + kσ b̂, X_v = k b̂. The Riccati equation is the m = 1 solvability condition
  with exactly the stated signs. `CompatibleOn` follows from the gauge and the flat/plateau alternative
  (constant ω near 0 gives j₂ = j₄ = 0; g·n = gω(0)).
- `longitudinal` is matched to degree 6 although the recursion to order 5 only uses it to degree 5; the degree-6
  claim is an extra, true-looking assertion (it only needs Γ through q³ and ωI through q³, both present).
- Second conjunct: hypothesis satisfiable (§7). I re-derived every formula. With Rδβ := R(transported_{m−1}) =
  Σ_i ρ_i u^{m−1−i} v^i, and using that `shape (m−1)` and `beforeFree m` do not see the order-(m−1) modes at all:
  `direct` holds identically; the free-function change is δf = ρ₁/(m(m−1) n k); hence
  deltaC m i = ρ_i/(m+1) for i ≥ 2 and deltaQ m = ((m−1) n ρ₀ + ρ₁′ − 2 pD ρ₁)/(m+1), with ρ₁′ from the mode ODEs.
  Evaluating for m = 2, 3, 4, 5 reproduces all eleven stated formulas exactly (including the factors 2/3; 2, 3, −1/2;
  2/5, 4/5, 9, 1/5; 4/3, 8/3, 4, 5, −4, 8/3, 1/3). So the second conjunct looks true, and it is not trivial.

---

## 7. `PressureRows_witness`

Two conjuncts.

1. There exist U, B, p and a Boozer disk 𝔡 that is in gauge, with ω(0) < 0 and p′(0) ≠ 0. (Same as conjunct 2 of
   `RadialTransport_witness` up to order of clauses.) Tests the hypotheses of the first conjunct of `PressureRows`
   with a nonzero pressure gradient. Does not ask for any nonzero transported mode, nor for ω(0) > 0.
2. There exists an abstract `PressureData` d with `RegularOn ℝ`, `CompatibleOn ℝ`, `RiccatiOn ℝ`, g = 1, n = −1,
   j₂ = j₄ = 0, pp = pp2 = pp4 = 0, and a² + b² ≡ 1 for every slot mode with j ≤ 4, i.e. all six of (1,1), (2,2),
   (3,1), (3,3), (4,2), (4,4) present with unit amplitude. Satisfiable: e.g. k ≡ 1, σ ≡ 0, τ constant, I₂ = τ − 1,
   b 0 3 = 0, a_{jm} = cos(m l), b_{jm} = −sin(m l); g n = −1 = p/h with h = 1, so no harmonic is excluded.
   Tests that the hypothesis of the second conjunct (`RegularOn`) holds with every mode that the increment formulas
   mention switched on; it also asserts compatibility and Riccati, which the second conjunct does not need.

Not tested by either conjunct: a physical in-gauge disk whose H is not flat (the plateau branch of `CompatibleOn` for
`rowData`), and the pressure-driven case (pp ≠ 0) of the abstract data.

---

## 8. Consistency between the statements

- `RadialTransport` (c) and the first conjunct of `PressureRows` assert the same `HasRadialSplit` under the same
  hypotheses; the second is strictly stronger. No conflict.
- `DefiniteBoozerDisk` produces records satisfying `IsBoozerDisk` for the rescaled field; `RadialTransport` (b) then
  produces in-gauge ones for the same field. The normalisations assumed by `PressureSources`/`PressureShape`
  (b = 1 + u + …, constant term of `density` = 1, `leading` with η̄ = 1) are exactly those of `IsBoozerDisk`.
- Sign conventions agree across files: `R` (u∂_v − v∂_u) in `DiskGauges` and in `DiskPolynomial`; mode ODE vs
  transport operator; Frenet torsion in `Frenet` vs `Pressure.Xl`; (N, L, T) right-handed vs `S = ⟨Xu, Xv × Xl⟩ > 0`.
- `n` is ω(0) everywhere (`BoozerDisk.n`, `profiles.n`, the rate in `IsPeriodicFamily` and `RegularOn`); the reduced
  speed is g·ω(0) in both `HasPlateau` and `CompatibleOn`.

---

## 9. Points to carry into the comparison

Choices the Lean makes that a prose source could state differently; none can be classified until the source is read.

1. Label orientation: s increases outward (`inside` uses s ≤ t; leaves are matched by a strictly increasing t(h)).
2. The disk covers exactly the leaves with label in I ∩ (−∞, t₀) for some t₀ ∈ I; X(domain) ⊆ U is an inclusion.
3. Flux functions G, I, J, ω, pPhys are smooth on the half-open [0, δ), one-sided at the axis; ω ≠ 0 on all of
   [0, δ), not only at 0.
4. Normalisations of the disk: |B| = 1 and arclength on the axis, G(0) = 1, b = 1 + u + O(2), S > 0; two scale
   constants (b₀ = √F₀, d) and g = d A₀/b₀.
5. `DefiniteBoozerDisk` takes `HasCoreData` (including κ ≠ 0 on all of Γ, the axial identities and K ∥ B on Γ) and the
   rank-2 signature as hypotheses; Ψ₀, A, a do not appear in the conclusion; ε is both the Hessian sign and the sign
   of gω.
6. Gauge: c03 = 0 and ⟨β⟩_θ = 0 on the whole domain; the gauge change may shrink δ; it is θ′ = θ − c03 r²,
   l′ = l + V(ψ) with V(0) = 0.
7. `particular` is the specific mean-free solution; `Flat` means infinite-order vanishing at the axis, not H ≡ 0;
   the plateau is exact constancy of gω on an initial interval [0, δ₀) at a nonzero rational value.
8. The mode ODE and periodicity in `HasRadialSplit.family` are asserted for all (j, m), on all of ℝ.
9. `PressureRows`: orders are fixed (shape and density to 5, longitudinal to 6, radial to 4, constraints through
   order 5 = "P6"); the Riccati equation is included in `P6` and again, equivalently, as `RatesOn`.
10. The second conjunct of `PressureRows` is purely algebraic: arbitrary open J, only `RegularOn`.
11. Witness coverage gaps noted in §5 and §7: no physical disk with non-flat H; ω(0) > 0 only via
    `DefiniteBoozerDisk_witness` with ε = 1; all three witnesses are propositions in the packet, proofs not visible.
12. Redundant clauses (harmless): `IsBoozerDisk.n_ne_zero`; `IsPeriodicFamily.amplitude`;
    `HasRadialSplit.zero_slope`; first equation of `RatesOn`.
13. Definitions in the packet not reached by any target: `ForceFreeProfileOn`, `HasConstantFrenetData`,
    `IsConstantSpeedOrbit`, `IsRegularBand`, `HasJointCharts`, `HasAngularLeaves`, `HasJointAtlas`,
    `HasFixedPhaseLine`, `IsOrbitProduct`, `HasCoreProducts`, `HasIdentityTransverseReturn`, `IsAxisCircle`,
    `IsRotationSymmetry`, `PressureData.Gc`.
