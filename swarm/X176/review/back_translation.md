# X176 back-translation (blind phase)

Time: 2026-12-14 04:55:45 EST

Read for this file: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, the packet `swarm/X176/review/blind/` (all 23 files),
and Mathlib source. Nothing else: not the source, not `result.md`, not `lean/statements/*.md`, not `rules/COMMON.md`
or `lean/README.md`.

Targets: `ZeroHessianCircle`, `ZeroHessianCircle_witness`, `ZeroHessianMoments`, `ZeroHessianMoments_witness`.
All four are `def … : Prop` (statements, no proofs in the packet).

Hand checks in sections 5 to 9 are mine, done on paper, not in Lean.

## 1. Mathlib meanings used (source read where marked *)

- `E3 = EuclideanSpace ℝ (Fin 3)`: ℝ³ with ⟨x,y⟩ = Σ xᵢyᵢ and the Euclidean norm; coordinates `x 0, x 1, x 2`.
  `!₂[a,b,c]` is the vector (a,b,c) *.
- `cross`: Mathlib `crossProduct` *, (a₁b₂−a₂b₁, a₂b₀−a₀b₂, a₀b₁−a₁b₀). Right-handed, standard.
- `partialDeriv F x j i` = ∂ⱼFᵢ(x) (Fréchet derivative applied to eⱼ, then component i).
  `curl F` = (∂₁F₂−∂₂F₁, ∂₂F₀−∂₀F₂, ∂₀F₁−∂₁F₀), `divergence F` = Σ ∂ᵢFᵢ. Standard.
- `fderiv`, `deriv`, `gradient` * are total: value 0 where the function is not differentiable.
  `gradient f x` is the Riesz vector of `fderiv ℝ f x`.
- `ContDiffOn ℝ ∞ f S` *: `∞` is the `ContDiff`-scope notation for `(⊤ : ℕ∞)`, i.e. C^∞, not analytic. Within-set
  smoothness; on an open S it is ordinary smoothness at every point of S. `ContDiff ℝ n f`: Cⁿ on the whole space.
- `Function.Periodic f c` *: ∀ x, f(x+c) = f(x). c is a period, not necessarily the least one.
- `VectorField.lieBracket ℝ V W x` * = DW(x)(V x) − DV(x)(W x).
- `iteratedFDeriv ℝ n f x` *: the n-th Fréchet derivative as a continuous n-linear map, built by iterating `fderiv`
  (so each stage is 0 where the previous one is not differentiable).
- `∫ l in a..b, f l` *: Lebesgue interval integral; 0 if f is not integrable.
- `LinearMap.det`: determinant of an endomorphism of ℝ³. `Module.finrank ℝ (range A)`: the rank of A.
- In ℝ, `x⁻¹` and `x / 0` are 0 at 0.
- `Set.OrdConnected`: order-convex (an interval). `IsConnected`: nonempty and connected.

## 2. Project definitions unfolded

### 2.1 `IsAngularFilling U Γ B p s I`

Data: sets U, Γ ⊆ ℝ³; B : ℝ³ → ℝ³; p, s : ℝ³ → ℝ; I ⊆ ℝ. Write V = U \ Γ, `leaf(t)` = {x ∈ V : s(x) = t},
`inside(t)` = Γ ∪ {x ∈ V : s(x) ≤ t}. `SameAngle u v` means u − v ∈ 2πℤ.

1. **solid.** There is F : ℝ×ℝ×ℝ → ℝ³, C^∞ on ℝ × D (D the open unit disk), with F(ℝ × D) = U, DF bijective at
   every point of ℝ × D, and F(u) = F(v) ⇔ the disk coordinates agree and the first coordinates differ by a
   multiple of 2π. So U is a smoothly embedded open solid torus S¹ × D.
2. **equilibrium.** U open; B, p ∈ C^∞(U); B ≠ 0 on U; div B = 0 on U; (curl B) × B = ∇p on U.
3. **axis.** Γ ⊆ U, and there are γ : ℝ → ℝ³ and L with: L > 0, γ L-periodic, γ ∈ C¹(ℝ), γ injective on [0, L),
   γ′ ≠ 0 everywhere, γ(ℝ) = Γ, γ′(t) = B(γ(t)) for all t. So Γ is an embedded closed field line of B.
4. **label** (`IsRegularLabel V B p s I`). V open; I open, an interval, nonempty; s(V) = I; s ∈ C^∞(V); ∇s ≠ 0 on V;
   B·∇s = 0 on V; each leaf(t), t ∈ I, is compact and connected; p is constant on each leaf(t).
5. **enclosed.** For t ∈ I: inside(t) is compact and Γ ⊆ interior(inside(t)).
6. **shrinking.** For every open W ⊇ Γ there is t ∈ I with inside(t) ⊆ W. (So s increases away from Γ.)
7. **angular.** For every t ∈ I there are X : ℝ² → ℝ³, integers M, N and b : ℝ → ℝ with
   `IsPrimitiveRepresentation (leaf t) B s X M N b`, i.e.
   - joint chart: X ∈ C¹(ℝ²); X(ℝ²) = leaf(t); X(u) = X(v) ⇔ both coordinates agree mod 2π; DX(u) injective for
     all u; and there are constants b_θ, b_φ, c_θ, c_φ such that for all u, with x = X(u):
     ⟨B(x), ∂_θX(u)⟩ = b_θ, ⟨∇s(x), B(x) × ∂_θX(u)⟩ / ‖∇s(x)‖² = c_θ, and the same with φ.
     (Boozer-type angles: covariant components of B constant on the surface, and B^θ√g, B^φ√g constant.)
   - primitive phase: gcd(|M|,|N|) = 1; b is 2π-periodic; b is not constant; ‖B(X(u))‖ = b(M u₁ − N u₂) for all u.

   X, M, N, b may depend on t. Only existence of one representation per leaf is required.

In words: a quasisymmetric MHD equilibrium on a solid torus with closed axis Γ, foliated outside Γ by compact
connected pressure surfaces s = t that shrink to Γ, with ‖B‖ non-constant on every surface.

### 2.2 `HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀`

Extra data: Φ : ℝ → ℝ³ → ℝ³, K : ℝ³ → ℝ³, Ψ : ℝ³ → ℝ, A, a : ℝ → ℝ, reals F₀, A₀, Ψ₀. Write V = U \ Γ.

`IsFreeCircleAction S Φ K` means: (v,x) ↦ Φ_v(x) is C^∞ on ℝ × S; K ∈ C^∞(S); K ≠ 0 on S; Φ_v(S) = S for all v;
Φ₀ = id on S; Φ_{v+w}(x) = Φ_v(Φ_w(x)) on S; Φ_v(x) = x ⇔ v ∈ 2πℤ (for x ∈ S); d/dw Φ_w(x) at w = v is K(Φ_v(x)).

`IsActionPrimitive S B K Ψ` means: Ψ ∈ C^∞(S) and ∇Ψ = B × K on S.

`HasAngularOrbit Φ K X M N ε` means: with k = ε·(N, M) ∈ ℝ², for all u ∈ ℝ²: K(X(u)) = DX(u)k and
Φ_v(X(u)) = X(u + v k) for all v. (k is the direction along which M u₁ − N u₂ is constant.)

**extended** (`IsExtendedAngularAction`):
- `IsFreeCircleAction U Φ K` and `IsActionPrimitive U B K Ψ` (on all of U, axis included);
- `IsRegularAngularAction V B s I Φ K Ψ A a`:
  - `IsFreeCircleAction V Φ K`;
  - orbit: for every t ∈ I and **every** primitive representation (X, M, N, b) of leaf(t) there is ε ∈ {1, −1}
    with `HasAngularOrbit Φ K X M N ε`;
  - orientation: for every nonempty open interval D ⊆ I, every family X_t (t ∈ D) with (t,u) ↦ X_t(u) C^∞ on
    D × ℝ² and each X_t a joint chart of leaf(t), and all M, N such that each X_t has a primitive phase with
    (M, N): there is one ε ∈ {1, −1} with `HasAngularOrbit Φ K X_t M N ε` for all t ∈ D;
  - on V: s∘Φ_v = s; ‖B‖²∘Φ_v = ‖B‖²; DΦ_v(x)B(x) = B(Φ_v x); det DΦ_v(x) = 1; ds(K) = 0; d(‖B‖²)(K) = 0;
    [K, B] = 0; div K = 0;
  - A, a ∈ C^∞(I); for every t ∈ I, A(t) ≠ 0 or a(t) ≠ 0;
  - `IsActionPrimitive V B K Ψ`;
  - radial: there is ψ ∈ C^∞(I) with ψ′ = a on I and Ψ = ψ∘s on V;
  - on V: B·K = A(s); ∇Ψ = a(s)∇s; ‖B‖² K = A(s) B + a(s) ∇s × B.

**on all of U:** ‖B‖²∘Φ_v = ‖B‖²; DΦ_v(x)B(x) = B(Φ_v x); det DΦ_v(x) = 1; [K, B] = 0; div K = 0.

**axial** (`HasAxialStrength Γ B p F₀`), with T = B/‖B‖ (`fieldTangent`) and κ_B = DT(x)·T(x) (`fieldCurvature`,
the curvature vector of the field line): F₀ > 0; ‖B‖² = F₀ on Γ; p constant on Γ; dp = 0 on Γ;
∇(‖B‖²) = 2F₀ κ_B on Γ; κ_B ≠ 0 at some point of Γ.

**on Γ:** κ_B ≠ 0 at **every** point; {Φ_v(x) : v ∈ ℝ} = Γ for every x ∈ Γ; A₀ > 0; B·K = A₀; K = (A₀/F₀)B;
Ψ = Ψ₀; dΨ = 0.

Remarks. These are hypotheses of both theorems, not conclusions. They include: the axis has nowhere-vanishing
curvature; the symmetry extends smoothly and freely across the axis; K points along +B on the axis.
From K = (A₀/F₀)B and the free 2π-periodic action, the B-period of the axis is L = 2πA₀/F₀ and its length is
2πA₀/√F₀ (not stated in Lean, follows).

### 2.3 `HasPrimitiveSignature Γ K Ψ 0 σ`

`primitiveHessian Ψ x` = D(∇Ψ)(x) : ℝ³ → ℝ³ (the Hessian, ambient 3×3). `primitiveRank` = its rank.
With d = 0 the structure reads: σ ∈ {1, −1}, and Hess Ψ(x) has rank 0, i.e. Hess Ψ(x) = 0, for every x ∈ Γ.
The other fields (symmetric, tangent, semidefinite) are then automatic, and `definite` has the false premise d = 2.

So in both theorems σ carries no information: "∀ σ, (σ = ±1 ∧ Hess Ψ = 0 on Γ) → C" is the same as
"Hess Ψ = 0 on Γ → C". σ does not occur in either conclusion.

### 2.4 Circle and Frenet data

- `IsAxisCircle Γ o e r`: ‖e‖ = 1, r > 0, Γ = {x : ⟨x − o, e⟩ = 0 and ‖x − o‖ = r}. A round circle, centre o,
  radius r, in the plane through o normal to e.
- `IsClosedCurve η P`: P > 0; η P-periodic; η ∈ C¹(ℝ); η injective on [0, P); η′ ≠ 0 everywhere.
- Frenet: curvature(l) = ‖η″(l)‖; N(l) = η″(l)/‖η″(l)‖; Bn(l) = η′(l) × N(l); torsion(l) = ⟨N′(l), Bn(l)⟩
  (sign convention N′ = −κT + τBn).
- `HasConstantFrenetData η P κ τ`: P > 0; η P-periodic; η ∈ C³(ℝ); ‖η′‖ = 1; κ > 0; curvature ≡ κ; torsion ≡ τ.

### 2.5 `HasIdentityTransverseReturn Γ B`

For every (γ, L) with `IsClosedCurve γ L`, γ(ℝ) = Γ, γ′ = B∘γ, and every w ∈ ℝ³, there is ξ : ℝ → ℝ³ with
ξ(0) = w, ξ′(t) = DB(γ(t)) ξ(t) for all t, and ξ(L) − w = c·B(γ(0)) for some real c.
The linearised flow of B once around the axis is the identity modulo the flow direction.

### 2.6 `HasPhysicalMoments B Ψ η P A₀ E lam γ m α β a₄ b₄ c₄ d₄ e₄`

Notation: λ = (curl B · B)/‖B‖² (`parallelCurrentCoeff`); κ(l), N, Bn, τ(l) the Frenet data of η;
V = T × κ_B (a vector field; on the axis V = κ Bn); Vλ = dλ(V) (`Vlambda`, a function);
W(l) = N(l)/κ(l) (a vector along the curve).

Fields:
1. η ∈ C^∞(ℝ); ‖η′‖ = 1; κ(l) > 0 for all l.
2. λ(η(l)) = lam for all l.
3. dλ(η(l))(W(l)) = γ for all l.
4. (Vλ)(η(l)) = 0 for all l.
5. α = d(Vλ)(η(l))(V(η(l))) / 8 for all l.
6. β = d(Vλ)(η(l))(W(l) − m(l) V(η(l))) / 8 for all l.
7. quartic: for all l, a₁, b₁, with d = a₁N(l) + b₁Bn(l), u = κ(l)a₁, v = b₁/κ(l) + m(l)u:
   D⁴Ψ(η(l))(d,d,d,d)/24 = a₄u⁴ + 4b₄u³v + 6c₄u²v² + 4d₄uv³ + e₄v⁴.
   ((u, v) are the coordinates dual to the frame (W − mV, V), since d = u(W − mV) + vV.)
8. solution (`IsPeriodicMomentSolution`), with
   w = κ², x = κ′/κ, y = τ − lam/2, g = 2E² − lam²E/2, C = lam − γ/2,
   (p₀, p₁, p₂, p₃) = (3/A₀)·(b₄, c₄, d₄, e₄), and
   r = x² + y², S = x y′ − y x′ + (E + r) y,
   G = g + w²/16 − (x′ − 2y²)² − (y′ + 2xy)² − lam·S, T = G/w − C y − m S′:
   - P > 0; w, x, y, m are P-periodic and C^∞ on ℝ; w > 0; E > 0;
   - w′ = 2wx (automatic from w = κ², x = κ′/κ);
   - m′ = 2y/w;
   - r = E − w/4, i.e. (κ′/κ)² + (τ − lam/2)² + κ²/4 = E;
   - S″ = w(p₁ + 2p₂m + p₃(m² + w⁻²)) − α;
   - T′ = w(p₀ + 2p₁m + p₂(m² + w⁻²)) − β.
9. α = (1/P)∫₀ᴾ w(p₁ + 2p₂m + p₃(m² + w⁻²)) dl; β = (1/P)∫₀ᴾ w(p₀ + 2p₁m + p₂(m² + w⁻²)) dl.

a₄ occurs only in field 7. Field 9 follows from field 8 by integrating over a period (S′ and T are periodic), so
it is redundant but consistent.

## 3. `ZeroHessianCircle`

For all U, Γ, B, p, s, I with `IsAngularFilling` (2.1), all Φ, K, Ψ, A, a, F₀, A₀, Ψ₀, σ with `HasCoreData` (2.2),
if σ = ±1 and Hess Ψ = 0 at every point of Γ, then:

1. (curl B · B)/‖B‖² = 0 at every point of Γ;
2. there are o, e ∈ ℝ³, κ ∈ ℝ, η : ℝ → ℝ³, P ∈ ℝ with
   - Γ is the round circle of centre o, unit normal e, radius 1/κ (and 1/κ > 0, so κ > 0);
   - η is a closed curve of period P (2.4) with η(ℝ) = Γ and η′(l) = B(η(l))/‖B(η(l))‖ for all l;
   - η ∈ C³, unit speed, P-periodic, curvature ≡ κ, torsion ≡ 0.

In words: if the primitive Ψ (∇Ψ = B × K) has vanishing Hessian along the axis, then the parallel current
coefficient vanishes on the axis and the axis is a round planar circle.

Notes.
- F₀ is arbitrary positive here.
- The η clauses add nothing beyond the circle: the arclength parametrisation along B always exists from 2.1(3),
  and a unit-speed parametrisation of a circle of radius 1/κ has curvature κ and torsion 0. The same κ is used
  for both, consistently. P = 2π/κ and κ = √F₀/A₀ follow but are not stated.
- Nothing is concluded about B off the axis (no axisymmetry claim).

## 4. `ZeroHessianMoments`

Same hypotheses as section 3 but with **F₀ fixed to 1** (so ‖B‖ = 1 on Γ, K = A₀B on Γ, ∇‖B‖² = 2κ_B on Γ).
Conclusion:

1. D³Ψ(x) = 0 (as a trilinear map) at every x ∈ Γ;
2. `HasIdentityTransverseReturn Γ B` (2.5);
3. there are reals E, lam, γ such that for every (η, P) with `IsClosedCurve η P`, η(ℝ) = Γ, η′ = B∘η,
   and for every real h, there are m : ℝ → ℝ and reals α, β, a₄, b₄, c₄, d₄, e₄ with m(0) = h and
   `HasPhysicalMoments B Ψ η P A₀ E lam γ m α β a₄ b₄ c₄ d₄ e₄` (2.6).

In words: with Hess Ψ = 0 on the axis and ‖B‖ = 1 there, Ψ − Ψ₀ vanishes to fourth order on the axis, the
linearised return map is trivial transversally, the axis parallel current λ is a constant lam, its
normal derivative is γκ, its binormal derivative vanishes, and the axis curvature and torsion together with the
second normal derivatives of λ and the quartic normal jet of Ψ satisfy the periodic moment system of 2.6(8).

## 5. `ZeroHessianCircle_witness`

`FillingExample`: q(x) = x₀² + x₁², s(x) = (q−1)² + q x₂², U = {s < 1/4}, Γ = {q = 1, x₂ = 0} (unit circle in the
plane x₂ = 0), I = (0, 1/4), north = (0,0,1), resonant(x) = (−x₁/q, x₀/q, 0) = ∇φ (toroidal vacuum field).
`rotatePoint 0 north v` is rotation by angle v about the x₂-axis (Rodrigues formula); `cross north` is its
generator x ↦ (−x₁, x₀, 0).

Statement: for all real b, p₀, c with b > 0, the data
B = b∇φ, p ≡ p₀, label s, I = (0,1/4), Φ = rotations about the x₂-axis, K = (−x₁, x₀, 0), Ψ ≡ c, A ≡ b, a ≡ 0,
F₀ = b², A₀ = b, Ψ₀ = c, σ = 1
satisfy `IsAngularFilling`, `HasCoreData` and `HasPrimitiveSignature … 0 1`.

These are exactly the three hypotheses of `ZeroHessianCircle` (with d = 0). The witness does not state the
conclusion for this example.

Hand check (each field): on U, q ∈ (1/2, 3/2), so B is smooth and nonzero; curl B = 0, div B = 0, ∇p = 0;
s = 0 exactly on Γ and ∇s = 0 only there; the level sets s = t, 0 < t < 1/4, are compact connected tori; U is
S¹ × (a disk); ‖B‖ = b/√q is non-constant on each torus and a Boozer chart with (M, N) = (1, 0) exists;
every joint chart of a torus turns the rotation into translation along ±(N, M) (because B = b∇φ forces the
toroidal angle to be an integer-linear function of the chart angles); B·K = b; ‖B‖²K = bB; ∇Ψ = 0 = B × K;
on Γ: ‖B‖² = b², κ_B = −e_R, ∇‖B‖² = −2b²e_R = 2F₀κ_B, K = e_φ = (A₀/F₀)B. I found no field that fails.
The conclusion of `ZeroHessianCircle` also holds for it (curl B = 0; unit circle, κ = 1, τ = 0, P = 2π).

It is a degenerate instance: Ψ is constant on all of U, a ≡ 0, K ∥ B everywhere, the field is a vacuum field.
The Hessian vanishes because Ψ is constant, not because of a quartic minimum.

## 6. `ZeroHessianMoments_witness`

`rankOneField Ψ x` = q⁻¹·(K × ∇Ψ + K) with K = (−x₁, x₀, 0), i.e. B = ∇φ × ∇Ψ + ∇φ.

Statement: for all real p₀ and ε ∈ {1, −1} there **exist** a set W, a real b and a function v : ℝ³ → ℝ such that,
with Ψ = εv², B = ∇φ × ∇Ψ + ∇φ, p = p₀ − 32v³/3, η(l) = (cos l, sin l, 0):
- b > 0; q > 0 on W; v ∈ C^∞(W);
- `IsAngularFilling W Γ B p v (0, b)` (label v);
- `HasCoreData` with Φ = rotations, K = (−x₁, x₀, 0), Ψ, A ≡ 1, a(t) = 2εt, F₀ = 1, A₀ = 1, Ψ₀ = 0;
- `HasPrimitiveSignature Γ K Ψ 0 ε`;
- `IsClosedCurve η 2π`, η(ℝ) = Γ, η′ = B∘η;
- `HasPhysicalMoments` with P = 2π, A₀ = 1, E = 1/4, lam = 0, γ = 0, m ≡ 1, α = 4ε, β = −4ε,
  (a₄, b₄, c₄, d₄, e₄) = ε·(4, −2, 4/3, −1, 1).

So it states the hypotheses of `ZeroHessianMoments` (F₀ = 1) and one instance of conclusion 3 (one η, h = 1).
It does not state conclusions 1 and 2, nor the "for every h" part.

Hand check of the numbers:
- κ = 1, τ = 0, so w = 1, x = 0, y = 0, m′ = 0, r = 0 = E − 1/4; S = 0; G = 1/8 + 1/16, T = 3/16 constant.
  First equation: 0 = 3c₄ + 6d₄ + 6e₄ − α = (4 − 6 + 6 − 4)ε. Second: 0 = 3b₄ + 6c₄ + 6d₄ − β = (−6 + 8 − 6 + 4)ε.
  Both means agree. All correct.
- The quartic with u = a₁, v = a₁ + b₁ is ε(v² − 2uv + 2u²)² = ε(a₁² + b₁²)². So Ψ = ε·(distance to Γ)⁴ + O(5).
- The equilibrium equation for this B and p is Δ*(v²) = 16 q v with Δ* = 4q∂_q² + ∂_z². Its quadratic part forces
  v = (q−1)²/4 + z² + O(3) (the only positive definite solution), which matches the quartic above.
- λ = 16εqv/(1 + ‖∇Ψ‖²): λ = 0 and dλ = 0 on Γ (lam = 0, γ = 0, binormal clause), V = e_z, W = −e_R on Γ,
  α = λ_zz/8 = 4ε, β = (−λ_Rz − λ_zz)/8 = −4ε. Correct.

Caveat: the witness is not closed-form. Its truth needs a smooth v near Γ solving the degenerate equation
4q(v²)_qq + (v²)_zz = 16qv with v vanishing exactly on Γ, plus the filling properties of its level sets.
A formal power series exists and is unique order by order (I computed the cubic term: (q−1)³/64 + 9(q−1)z²/16,
no closed form in sight), but convergence or a smooth solution is an analytic existence claim that I could not
confirm from the packet.

## 7. Junk values

Total-function junk (derivative 0 off the domain of differentiability):
- B, p, K, Ψ, Φ_v are evaluated and differentiated only on U (Γ ⊆ U, η(l) ∈ Γ, Φ_v(U) = U); U is open and all of
  them are C^∞ there. So curl B, div B, ∇p, [K,B], div K, DΦ_v, ∇‖B‖², κ_B, Hess Ψ, D³Ψ, D⁴Ψ, dλ, d(Vλ), DB on Γ
  are genuine derivatives.
- s is differentiated only on U \ Γ, which the label hypothesis makes open, and s is C^∞ there. `inside` and
  `leaf` never evaluate s on Γ. A(s x), a(s x) are used only where s x ∈ I.
- γ, η are C¹ at least where `deriv` is taken; in the Frenet clauses η is C³ (Circle) or C^∞ (Moments) and the
  curvature is positive, so N, Bn, τ and κ′ are genuine.
- Values of B, p, s, K, Ψ, Φ outside U are unconstrained and never used.

Division by zero:
- ‖B‖² in λ and ‖B‖ in the unit tangent B/‖B‖: B ≠ 0 on U.
- ‖∇s‖² in the Boozer coefficients: ∇s ≠ 0 on U \ Γ.
- A₀/F₀ and 3/A₀: F₀ > 0 and A₀ > 0 are hypotheses.
- κ⁻¹ as a radius: `0 < κ⁻¹` forces κ > 0, and `0 < κ` is stated again.
- 1/κ(l) in N, W, b₁/κ, κ′/κ, G/w, 2y/w, w⁻²: positivity of the curvature is itself part of the conclusion
  (`curvature_pos`, `w_pos`), so a zero-curvature curve cannot satisfy the conclusion through junk.
- 1/P: P > 0. Witnesses: q > 0 on W is stated; on `FillingExample.U`, q > 1/2 follows from s < 1/4.

Integrals: the two means have continuous integrands (w > 0, m smooth), so no junk.
No natural-number subtraction or truncation occurs. The literal `0` is a natural number in the rank slot and a
real in the torsion slot, as intended.

I found no junk value that the hypotheses (or the conclusion's own positivity clauses) fail to exclude.

## 8. Quantifiers

- Both theorems: everything is universally quantified; Φ, K, Ψ, A, a, constants are given data, not chosen.
  Ψ is fixed by the data up to an additive constant.
- Inside `HasCoreData`, the orbit and orientation clauses quantify over **all** Boozer charts and chart families,
  while `IsAngularFilling` only asserts one chart per leaf.
- Circle: ∃ o e κ η P, one tuple.
- Moments: ∃ E lam γ first; then ∀ (η, P), ∀ h; then ∃ m, α, β, a₄…e₄. So E, lam, γ are independent of the base
  point and of h; the rest may depend on both. The premise on (η, P) is non-vacuous (the axis hypothesis supplies
  one), and any two such η differ by a shift of the parameter, with P the least period.
- "∀ h" is a gauge statement: replacing m by m + h changes v to v + hu, the quartic coefficients covariantly,
  the first forcing term not at all, and β to β − hα. I checked this is consistent with fields 5 to 8, so the
  clause for one h implies it for all h. Everything in conclusion 3 is determined by the data once h is fixed
  (lam, γ, E, the quartic coefficients, α, β and m are each pinned by one clause), so it is a list of identities
  and cannot be met by a clever choice.

## 9. Satisfiability, triviality, consistency

- Hypotheses of `ZeroHessianCircle`: met by the vacuum example of section 5 (hand-checked), for every b > 0.
- Hypotheses of `ZeroHessianMoments`: met by the same example with b = 1 (then F₀ = 1, A₀ = 1), and by the
  section 6 example if its v exists. For the vacuum example the conclusion holds with zero quartic,
  lam = γ = α = β = 0, E = 1/4, m ≡ h.
- Neither statement is trivially true: the circle, λ = 0, D³Ψ = 0, the return map and the moment identities are
  all substantive. D³Ψ = 0 is the easy one (a nonzero cubic would change sign on small surfaces where Ψ is
  constant).
- Neither is trivially false as far as I can test: for axisymmetric fields B = F∇φ + ∇φ × ∇Ψ with F constant,
  axis radius R₀, ‖B‖ = 1 on the axis, I get λ = Δ*Ψ/F to the needed order, A₀ = F, κ = 1/R₀, and the two moment
  equations reduce to α = (3κ²/A₀)(c₄ + e₄κ⁻⁴), β = (3κ²/A₀)(b₄ + d₄κ⁻⁴) at h = 0, which are identities for
  λ_vv/8 and λ_uv/8. So the factors 3/A₀, 1/8, 1/24 and the frame (W − mV, V) are mutually coherent.
- The two targets are consistent with each other: on a circle with lam = 0 the system 2.6(8) collapses to
  w = κ², x = y = 0, m ≡ h, E = κ²/4, S = 0, T = 3κ²/16 and the two algebraic relations
  α = (3κ²/A₀)(c₄ + 2d₄h + e₄(h² + κ⁻⁴)), β = (3κ²/A₀)(b₄ + 2c₄h + d₄(h² + κ⁻⁴)).
  γ is then unconstrained by the system (it enters only through C·y).

## 10. Points to settle in the comparison

1. `ZeroHessianMoments` assumes F₀ = 1; `ZeroHessianCircle` does not. With F₀ ≠ 1 the Moments conclusion as written
   would fail (η′ = B∘η would not be unit speed), so the normalisation is built in. Does the source state it?
2. σ is a dummy in rank zero. Does the source attach a sign to the rank-zero case?
3. "Zero Hessian" is the full ambient Hessian of Ψ vanishing at every axis point.
4. `HasCoreData` is assumed, including nowhere-zero axis curvature, A₀ > 0, K = (A₀/F₀)B on Γ, and the smooth free
   extension of the action across the axis. Is this the source's hypothesis, or supplied by an earlier node?
5. Circle: only the axis is concluded to be a circle; κ = √F₀/A₀ and P = 2π/κ are implied, not stated; the Frenet
   clause is redundant.
6. Moments: quantifier order (E, lam, γ uniform; coefficients after h); the "∀ h" gauge; lam = 0 and circularity
   are not asserted here; a₄ is defined but unused by the system; the two mean clauses are redundant.
7. Slot conventions to match against the source: (p₀…p₃) = (3/A₀)(b₄…e₄), g = 2E² − lam²E/2, C = lam − γ/2,
   w = κ², x = κ′/κ, y = τ − lam/2, u = κa₁, v = b₁/κ + mu, the factors 1/8 and 1/24, torsion sign ⟨N′, Bn⟩,
   V = T × κ_B, W = N/κ.
8. Circle witness is degenerate (Ψ constant, vacuum); the non-degenerate rank-zero case is tested only by the
   Moments witness.
9. Moments witness is existential in (W, b, v) and rests on an existence claim for a degenerate nonlinear
   equation; it fixes h = 1 and omits conclusions 1 and 2.
