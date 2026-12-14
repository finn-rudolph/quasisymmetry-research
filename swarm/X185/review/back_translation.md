# X185 — blind back-translation (careful statement referee)

Time: 2026-12-14 14:25:44 EST (the time supplied in the prompt; this turn had no shell, so it is not from my own `date` call).

Phase: blind only. Read: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, `swarm/X185/review/blind/FILES.txt`, all 21 files
of the blind packet, and Mathlib source. Not read: the natural-language source, `result.md`, `lean/statements/*.md`, the
original Lean files with comments, `rules/COMMON.md`, `lean/README.md` (the prompt said to read nothing else yet).

Targets:

| # | File | Lean name |
|---|------|-----------|
| S1 | `QS/Statements/CircleRotation.lean` | `QS.CircleRotation` |
| W1 | `QS/Statements/CircleRotation_witness.lean` | `QS.CircleRotation_witness` |
| S2 | `QS/Statements/ZeroHessianRotation.lean` | `QS.ZeroHessianRotation` |
| W2 | `QS/Statements/ZeroHessianRotation_witness.lean` | `QS.ZeroHessianRotation_witness` |
| W3 | `QS/Statements/ZeroHessianRotation_witness_quartic.lean` | `QS.ZeroHessianRotation_witness_quartic` |

All five are `def Name : Prop := …`. The packet contains propositions only: no `theorem`, no proof. Whether any of
them is proved is a question for the mechanical phase.

Things in this file marked **[derived]** are my own consequences of the Lean text, not part of it.

---

## 1. Mathlib notions, as checked in source

| Notion | Meaning | Junk value | Where read |
|---|---|---|---|
| `E3 = EuclideanSpace ℝ (Fin 3)` | ℝ³ with norm √(Σ xᵢ²) and inner product Σ xᵢyᵢ; coordinates indexed 0,1,2 | — | `Analysis/InnerProductSpace/PiL2.lean` 103–105, 113–114, 160–161 |
| `!₂[a,b,c]` | the vector (a,b,c) of E3 (`WithLp.toLp 2 ![a,b,c]`) | — | same file 131–139 |
| `EuclideanSpace.single j 1` | j-th standard basis vector | — | same file 318 |
| `crossProduct a b` | (a₁b₂−a₂b₁, a₂b₀−a₀b₂, a₀b₁−a₁b₀): the usual right-handed cross product | — | `LinearAlgebra/CrossProduct.lean` 47–49 |
| `fderiv ℝ f x` | Fréchet derivative at x | **0** if f is not differentiable at x | `Analysis/Calculus/FDeriv/Defs.lean` 150–162 |
| `gradient f x` | Riesz representative of `fderiv ℝ f x` | **0** if not differentiable | `Analysis/Calculus/Gradient/Basic.lean` 83–84 |
| `iteratedFDeriv ℝ m f x` | order 0: the value f x (as a 0-linear map); order m+1: `fderiv` of the order-m map | built from `fderiv`, so inherits its 0 | `Analysis/Calculus/ContDiff/FTaylorSeries.lean` 804–806 |
| `∞` (scope `ContDiff`) | `((⊤ : ℕ∞) : WithTop ℕ∞)`: infinitely differentiable, **not** analytic (`ω` is the analytic exponent) | — | same file 116–120 |
| `ContDiffOn ℝ ∞ f S` | `ContDiffWithinAt` at every point of S; for open S this is ordinary C^∞ on S | — | `Analysis/Calculus/ContDiff/Defs.lean` 130–135, 471–472 |
| `VectorField.lieBracket ℝ V W x` | DW(x)[V x] − DV(x)[W x] | via `fderiv` | `Analysis/Calculus/VectorField.lean` 58–59 |
| `LinearMap.det` | determinant of an endomorphism | **1** if the module has no finite basis | `LinearAlgebra/Determinant.lean` 164–166 |
| `Function.Periodic f c` | ∀ x, f(x+c) = f x | — | `Algebra/Ring/Periodic.lean` 43–44 |
| `Set.OrdConnected S` | x,y ∈ S ⇒ [x,y] ⊆ S | — | `Order/Interval/Set/Defs.lean` 91–93 |
| `IsConnected S` | nonempty and preconnected | — | `Topology/Connected/Basic.lean` 50–56 |
| `Set.EqOn f g S`, `Set.InjOn f S` | f = g on S; f injective on S | — | `Data/Set/Operations.lean` 288, 308 |

Used with their standard meaning, source not re-read: `deriv` and `HasDerivAt` (`deriv` is 0 where not
differentiable), `Module.finrank` (0 for infinite rank), `Nat.Coprime` (gcd = 1, so (0,0) is not coprime),
`IsCompact`, `interior`, `Real.cos`, `Real.sin`, `Real.pi`, `Set.Iio`, `Set.Ioo`, `Set.Ico`.

Operator precedence checked wherever it matters: `P = Q ↔ R ∧ S` parses as `(P = Q) ↔ (R ∧ S)`; a `∀` after `∧`
scopes to the end of the term; `a - 32 * v x ^ 3 / 3` is a − (32·v(x)³)/3.

---

## 2. Project definitions used by the targets, unfolded

All functions are total: B, K : ℝ³→ℝ³; p, s, Ψ : ℝ³→ℝ; Φ : ℝ→ℝ³→ℝ³; A, a : ℝ→ℝ. Values off the sets named in each
clause are unconstrained.

### 2.1 `Space`

- `cross v w` = v × w.
- `partialDeriv F x j i` = (DF(x) eⱼ)ᵢ = ∂ⱼFᵢ(x).
- `curl F x` = (∂₁F₂−∂₂F₁, ∂₂F₀−∂₀F₂, ∂₀F₁−∂₁F₀): the standard curl (checked index by index).
- `divergence F x` = Σᵢ ∂ᵢFᵢ(x).

### 2.2 `Curves`

- `IsClosedCurve γ L`: L > 0; γ(t+L) = γ(t) for all t; γ ∈ C¹(ℝ; ℝ³); γ injective on [0,L); γ′(t) ≠ 0 for all t.
  (A regular simple closed C¹ curve, L its least period.)
- `IsMagneticAxis U Γ B`: Γ ⊆ U and there are γ, L with `IsClosedCurve γ L`, range γ = Γ, γ′(t) = B(γ(t)) for all t.
  (Γ is a closed embedded field line of B inside U, parametrised by the flow of B.)

### 2.3 `Equilibrium`

- `IsEquilibrium U B p`: U open; B ∈ C^∞(U); p ∈ C^∞(U); B ≠ 0 on U; div B = 0 on U; (curl B) × B = ∇p on U.
  Note that nonvanishing of B on all of U is part of this definition.

### 2.4 `LeafAngles`

- `SameAngle u v`: u − v ∈ 2πℤ.
- `HasBoozerCoefficients B s X w b c` (X : ℝ²→ℝ³, w ∈ ℝ², b, c ∈ ℝ): for every u ∈ ℝ², with x = X(u) and
  W = DX(u)[w]: ⟨B(x), W⟩ = b and ⟨∇s(x), B(x) × W⟩ / ‖∇s(x)‖² = c.
- `IsJointChart S B s X`: X ∈ C¹(ℝ²; ℝ³); range X = S; X(u) = X(v) ⇔ u₁ ≡ v₁ and u₂ ≡ v₂ (mod 2π); DX(u) injective
  for all u; there are constants bθ, bφ, cθ, cφ with `HasBoozerCoefficients B s X (1,0) bθ cθ` and
  `HasBoozerCoefficients B s X (0,1) bφ cφ`.
  **[derived]** With J := ⟨∇s, ∂θX × ∂φX⟩/‖∇s‖², the c-conditions say B = (cφ ∂θX − cθ ∂φX)/J, and with the
  b-conditions ‖B‖² = (cφbθ − cθbφ)/J. So X is a C¹ torus chart of S in Boozer angles: straight field lines, constant
  covariant components, Jacobian ∝ 1/‖B‖².
- `HasPrimitivePhase B X M N b` (M, N ∈ ℤ, b : ℝ→ℝ): gcd(|M|,|N|) = 1; b is 2π-periodic; b is not constant;
  ‖B(X(u))‖ = b(M u₁ − N u₂) for all u ∈ ℝ².
- `IsPrimitiveRepresentation S B s X M N b` = `IsJointChart S B s X` ∧ `HasPrimitivePhase B X M N b`.
  (Quasisymmetry of ‖B‖ on S with primitive helicity (M,N) and genuinely varying ‖B‖.)

### 2.5 `Filling`

- `solidCover` = {(v, z₁, z₂) ∈ ℝ×ℝ×ℝ : z₁² + z₂² < 1}.
- `IsOpenSolidTorus U`: there is F : ℝ×ℝ×ℝ → ℝ³, C^∞ on `solidCover`, with F(`solidCover`) = U, DF(u) bijective at
  every u ∈ `solidCover`, and for u, v ∈ `solidCover`: F(u) = F(v) ⇔ (u₂,u₃) = (v₂,v₃) and u₁ ≡ v₁ (mod 2π).
  (U is the diffeomorphic image of S¹ × open disc; in particular U is open.)
- `leaf V s t` = {x ∈ V : s(x) = t}.
- `inside U Γ s t` = Γ ∪ {x ∈ U∖Γ : s(x) ≤ t}.
- `IsRegularLabel V B p s I`: V open; I ⊆ ℝ open, order-connected, nonempty (a nonempty open interval, possibly
  unbounded); s(V) = I; s ∈ C^∞(V); ∇s ≠ 0 on V; ⟨B, ∇s⟩ = 0 on V; for every t ∈ I the leaf {x ∈ V : s = t} is
  compact and connected; p is constant on each such leaf.
- `IsAngularFilling U Γ B p s I`:
  1. `solid`: `IsOpenSolidTorus U`.
  2. `equilibrium`: `IsEquilibrium U B p`.
  3. `axis`: `IsMagneticAxis U Γ B`.
  4. `label`: `IsRegularLabel (U∖Γ) B p s I`.
  5. `enclosed`: for every t ∈ I, `inside U Γ s t` is compact and Γ ⊆ its interior.
  6. `shrinking`: for every open W ⊇ Γ there is t ∈ I with `inside U Γ s t` ⊆ W.
  7. `angular`: for every t ∈ I there are X, M, N, b with `IsPrimitiveRepresentation (leaf (U∖Γ) s t) B s X M N b`.

  **[derived]** 5–6 put the axis at the lower end of I: the sets Γ ∪ {s ≤ t} are compact neighbourhoods of Γ shrinking
  to Γ. Nothing fixes inf I (it need not be 0), and s on Γ itself is unconstrained. (M,N) may depend on t.

### 2.6 `RegularBand` (only what the targets reach)

- `IsBandInterval I D`: D ⊆ I, D open, order-connected, nonempty.
- `IsJointFamily V B s D X` (X : ℝ→ℝ²→ℝ³): (t,u) ↦ X t u is C^∞ on D×ℝ², and for every t ∈ D, X t is a joint chart
  of `leaf V s t`.
- `HasFamilyPhase B D X M N`: for every t ∈ D there is b with `HasPrimitivePhase B (X t) M N b`.

### 2.7 `AngularAction`

- `strengthSq B x` = ‖B(x)‖². `angularPairing B K x` = ⟨B(x), K(x)⟩.
- `IsFreeCircleAction V Φ K`:
  1. `smooth`: (v,x) ↦ Φᵥ(x) is C^∞ on ℝ×V;
  2. `generator_smooth`: K ∈ C^∞(V);
  3. `nonzero`: K ≠ 0 on V;
  4. `image_eq`: Φᵥ(V) = V for all v;
  5. `zero`: Φ₀(x) = x on V;
  6. `add`: Φ_{v+w}(x) = Φᵥ(Φ_w(x)) for x ∈ V;
  7. `free`: for x ∈ V, Φᵥ(x) = x ⇔ v ∈ 2πℤ;
  8. `velocity`: for x ∈ V and all v, d/dw Φ_w(x) at w = v equals K(Φᵥ(x)).

  (A free action of ℝ/2πℤ on V with generator K; every orbit has least period exactly 2π.)
- `IsActionPrimitive V B K Ψ`: Ψ ∈ C^∞(V) and ∇Ψ = B × K on V.
- `HasRadialPrimitive V s I Ψ a`: there is ψ : ℝ→ℝ, C^∞ on I, with ψ′(t) = a(t) for t ∈ I and Ψ(x) = ψ(s(x)) on V.
- `HasAngularOrbit Φ K X M N ε`: with k = ε·(N, M) ∈ ℝ², for every u ∈ ℝ²: K(X(u)) = DX(u)[k], and
  Φᵥ(X(u)) = X(u + v k) for all v. (In the chart X the action is translation along ε(N,M), the direction along
  which Mθ − Nφ is constant.)
- `IsRegularAngularAction V B s I Φ K Ψ A a`:
  1. `action`: `IsFreeCircleAction V Φ K`.
  2. `orbit`: for every t ∈ I and **every** (X, M, N, b) with `IsPrimitiveRepresentation (leaf V s t) B s X M N b`,
     there is ε ∈ {1,−1} with `HasAngularOrbit Φ K X M N ε`.
  3. `orientation`: for every band interval D of I, every joint family X on D, every M, N with
     `HasFamilyPhase B D X M N`: there is one ε ∈ {1,−1} with `HasAngularOrbit Φ K (X t) M N ε` for all t ∈ D.
  4. `label_invariant`: s(Φᵥx) = s(x) on V.
  5. `strength_invariant`: ‖B‖²(Φᵥx) = ‖B‖²(x) on V.
  6. `field_invariant`: D(Φᵥ)(x)[B(x)] = B(Φᵥx) on V.
  7. `volume_invariant`: det D(Φᵥ)(x) = 1 on V.
  8. `tangent`: Ds(x)[K(x)] = 0 on V.
  9. `strength_deriv`: D(‖B‖²)(x)[K(x)] = 0 on V.
  10. `commute`: [K,B](x) = DB(x)[K] − DK(x)[B] = 0 on V.
  11. `solenoidal`: div K = 0 on V.
  12. `pairing_smooth`, `speed_smooth`: A, a ∈ C^∞(I).
  13. `no_common_zero`: for every t ∈ I, A(t) ≠ 0 or a(t) ≠ 0.
  14. `primitive`: `IsActionPrimitive V B K Ψ`.
  15. `radial`: `HasRadialPrimitive V s I Ψ a`.
  16. `pairing`: ⟨B,K⟩(x) = A(s(x)) on V.
  17. `speed`: ∇Ψ(x) = a(s(x)) ∇s(x) on V.
  18. `decomposition`: ‖B‖² K = A(s) B + a(s) ∇s × B on V.
- `IsExtendedAngularAction U Γ B s I Φ K Ψ A a`: `IsRegularAngularAction (U∖Γ) B s I Φ K Ψ A a`;
  `IsFreeCircleAction U Φ K`; `IsActionPrimitive U B K Ψ`.

### 2.8 `AxialData`

- `fieldTangent B x` = B(x)/‖B(x)‖. `fieldCurvature B x` = D(B/‖B‖)(x)[B(x)/‖B(x)‖] = κ(x), the curvature vector of
  the field line through x.
- `HasAxialStrength Γ B p F₀`: F₀ > 0; ‖B‖² = F₀ on Γ; p is constant on Γ; Dp = 0 on Γ; ∇(‖B‖²) = 2F₀ κ on Γ;
  κ(x) ≠ 0 for some x ∈ Γ.

### 2.9 `CoreAction`

- `HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀`:
  1. `extended`: `IsExtendedAngularAction U Γ B s I Φ K Ψ A a`.
  2. `strength_invariant`: ‖B‖²∘Φᵥ = ‖B‖² on U.
  3. `field_invariant`: D(Φᵥ)(x)[B(x)] = B(Φᵥx) on U.
  4. `volume_invariant`: det D(Φᵥ)(x) = 1 on U.
  5. `commute`: [K,B] = 0 on U.
  6. `solenoidal`: div K = 0 on U.
  7. `axial`: `HasAxialStrength Γ B p F₀`.
  8. `curvature_pos`: κ(x) ≠ 0 for every x ∈ Γ.
  9. `orbit`: for every x ∈ Γ, {Φᵥx : v ∈ ℝ} = Γ.
  10. `pairing_pos`: A₀ > 0.
  11. `pairing`: ⟨B,K⟩ = A₀ on Γ.
  12. `generator`: K = (A₀/F₀) B on Γ.
  13. `value`: Ψ = Ψ₀ on Γ.
  14. `critical`: DΨ = 0 on Γ.

  p enters only through 7; s and I only through 1.

### 2.10 `Rotation`, `RotationMatch`, `RotationJets`, `CoreRotation`, `NormalJets`

- `IsAxisCircle Γ o e r`: ‖e‖ = 1, r > 0, Γ = {x : ⟨x−o, e⟩ = 0 and ‖x−o‖ = r}. (The round circle of centre o and
  radius r in the plane through o normal to e. Γ determines o and r, and e up to sign.)
- `rotateVector e v y` = cos v · y + sin v · (e × y) + (1 − cos v)⟨y,e⟩ e (Rodrigues: rotation by angle v about e,
  counterclockwise seen from the tip of e, for unit e). `rotatePoint o e v x` = o + `rotateVector e v (x − o)`.
- `rotationField o e x` = e × (x − o): the velocity field of that rotation, unit angular speed.
- `MatchesRotationOn V s D K o e`: for every t ∈ D and every x ∈ V with s(x) = t, K(x) = e × (x − o).
- `MatchesRotationToAllOrders S K o e`: for every x ∈ S and every m ∈ ℕ, the m-th iterated Fréchet derivative of
  K − e × (· − o) at x is zero. Order m = 0 is K(x) = e × (x − o). This is the full jet in all directions of ℝ³, at
  every point of S.
- `MatchesRotationNearCore U Γ K o e`: there is an open W with Γ ⊆ W ⊆ U and K = e × (· − o) on W.
- `primitiveHessian Ψ x` = D(∇Ψ)(x) : ℝ³→ℝ³. `primitiveRank Ψ x` = dim range of that map.
  `primitiveRank Ψ x = 0` ⇔ the whole 3×3 Hessian of Ψ at x is zero.

### 2.11 Example data (`FillingExamples`, `RankExamples`), for the witnesses

Write x = (x₀,x₁,x₂), q = x₀² + x₁² (= R²), z = x₂, and 𝐊(x) := north × x = (−x₁, x₀, 0).

- `q x` = x₀² + x₁². `s x` = (q−1)² + q z². `U` = {s < 1/4}. `Γ` = {q = 1, z = 0}. `I` = (0, 1/4).
  `north` = (0,0,1).
- `resonant x` = (−x₁/q, x₀/q, 0) = 𝐊/q = ∇φ (φ the toroidal angle): the vacuum field e_φ/R.
- `varying x` = (−2x₀z − x₁/q, −2x₁z + x₀/q, 4(q−1) + 2z²). **[derived]** = (∇s × 𝐊 + 𝐊)/q.
- `pressure p₀ x` = p₀ − 10 s(x).
- `rankOneField Ψ x` = q⁻¹ (𝐊 × ∇Ψ(x) + 𝐊). **[derived]** `varying` = `rankOneField (−s)`.

---

## 3. S1 — `CircleRotation`

### 3.1 Literal back-translation

For all U, Γ ⊆ ℝ³, B, p, s, I with `IsAngularFilling U Γ B p s I` (§2.5), for all Φ, K, Ψ, A, a, F₀, A₀, Ψ₀ with
`HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀` (§2.9), and for all o, e ∈ ℝ³, r ∈ ℝ such that Γ is the round circle of
centre o, radius r, unit normal e:

there exist n ∈ {e, −e} and t₀ ∈ I such that, with D := I ∩ (−∞, t₀),

1. D is a nonempty open order-connected subset of I;
2. N := Γ ∪ {x ∈ U∖Γ : s(x) < t₀} is open in ℝ³;
3. K(x) = n × (x − o) for every x ∈ Γ;
4. K(x) = n × (x − o) for every x ∈ U∖Γ with s(x) ∈ D.

### 3.2 In one sentence

In a smooth quasisymmetric equilibrium filling a solid torus, with symmetry generator K extending across the axis as
a free 2π-periodic circle action: if the magnetic axis is a round circle, then K coincides, on an open neighbourhood
of the axis, with the unit-speed rigid rotation field about the line through the circle's centre normal to its
plane, for one of the two orientations of that line.

### 3.3 Remarks **[derived]**

- **Conclusions 1 and 2 carry no content.** 1: I is an open interval and t₀ ∈ I, so I ∩ (−∞,t₀) is open,
  order-connected, nonempty. 2: {x ∈ U∖Γ : s < t₀} is open (U∖Γ open, s continuous there); and for any t ∈ I with
  t < t₀, `enclosed` gives Γ ⊆ interior(`inside U Γ s t`) ⊆ interior N. They are true for every t₀ ∈ I, and only
  display that the set is a neighbourhood.
- **4 simplifies.** s(U∖Γ) = I, so "s(x) ∈ D" is "s(x) < t₀". Conclusions 3–4 together: K = n × (· − o) on N.
- **Equivalent form.** By `shrinking`, the conclusion is equivalent to: ∃ n ∈ {e,−e},
  `MatchesRotationNearCore U Γ K o n`. The sublevel-set shape of the neighbourhood is not a restriction.
- **3 alone follows easily from the hypotheses.** On Γ, K = (A₀/F₀)B is tangent to the circle with constant speed
  A₀/√F₀; the orbit is Γ with least period 2π, so 2πr = 2π·A₀/√F₀. Thus the hypotheses force **A₀ = r√F₀**, and
  K = ±e × (x−o) on Γ with a constant sign. The content of S1 is the open neighbourhood.
- **n is determined, and both signs occur.** A₀ > 0 makes K point along B on Γ, so n is the unit normal about which
  B runs counterclockwise along Γ. Since e is only given up to sign by Γ, the disjunction is needed (W1 is set up
  with e = −north to exercise n = −e).
- **Unit angular speed** is forced by the least-period-2π convention in `free`.
- **The conclusion is about K only.** It does not say Φᵥ is the rotation by angle v, nor that U, B, p, s are
  rotation-invariant near Γ. Both follow on N (flow uniqueness, then `field_invariant`, `label_invariant`), but are
  not stated. The packet's `IsRotationSymmetry` is not used by any target.
- **No nondegeneracy hypothesis.** Nothing is assumed about a (it may vanish identically, as in W1's first example)
  or about the Hessian of Ψ on Γ (rank 0, 1 or 2 are all allowed).
- `curvature_pos` and `axial.curved` are automatic once Γ is a round circle traversed by B (‖κ‖ = 1/r).

---

## 4. S2 — `ZeroHessianRotation`

### 4.1 Literal back-translation

Same data and the same three hypotheses as S1 (`IsAngularFilling`, `HasCoreData`, `IsAxisCircle Γ o e r`, identical
argument lists). Suppose in addition

- (J) for every x ∈ Γ and every m ≥ 0, D^m(K − e × (· − o))(x) = 0, and
- (H) for every x ∈ Γ, the Hessian D(∇Ψ)(x) has rank 0, i.e. is the zero map.

Then there is an open W with Γ ⊆ W ⊆ U and K = e × (· − o) on W.

### 4.2 In one sentence

In the setting of S1, if K agrees with the rotation field about (o, e) to infinite order along the circular axis and
the Hessian of the primitive Ψ (∇Ψ = B × K) vanishes along the axis, then K equals that rotation field on a
neighbourhood of the axis.

### 4.3 Remarks **[derived]**

- Here the orientation e is fixed, not chosen: (J) at m = 0 gives K = e × (x−o) on Γ, which excludes −e because
  ‖e × (x−o)‖ = r > 0 on Γ.
- (J) is infinite-order contact in all directions; for K smooth near Γ it is the same as vanishing of all normal
  jets along Γ. (H) is the vanishing of the full Hessian at every axis point, not at one point and not of a
  transverse block only (the tangential part vanishes anyway since DΨ = 0 along Γ).
- (H) is a real restriction: in W1's second example Ψ = −s has Hessian of rank 2 on Γ. It does not force a ≡ 0 or
  Ψ constant: W3 has a(t) = 2εt and a nonzero 4-jet.
- **S1 as formalised implies S2 as formalised.** S1 gives n ∈ {e,−e} and an open N with Γ ⊆ N ⊆ U and
  K = n × (· − o) on N; (J) at order 0 forces n = e; take W = N. So (H) and the orders m ≥ 1 of (J) are logically
  unnecessary *if S1 is a theorem*. This is consistent with S2 being a step toward S1 (the flat, rank-0 case), but it
  is the first thing to check against the source: whether the source's version of S1 carries a hypothesis that is
  absent here, or whether the source itself presents S2 as a case of S1.

---

## 5. Witness statements

### 5.1 W1 — `CircleRotation_witness`

For every p₀ ∈ ℝ, with U, Γ, s, I as in §2.11:

1. `IsAxisCircle Γ 0 (−north) 1`: Γ is the unit circle about 0 with normal **−north**;
2. `IsAngularFilling U Γ resonant (const p₀) s I`;
3. `HasCoreData U Γ resonant (const p₀) s I Φ K Ψ A a F₀ A₀ Ψ₀` with Φ = rotation about the z-axis through 0
   (`rotatePoint 0 north`), K = 𝐊 (`cross north`), Ψ ≡ 0, A ≡ 1, a ≡ 0, F₀ = 1, A₀ = 1, Ψ₀ = 0;
4. `IsAngularFilling U Γ varying (pressure p₀) s I`;
5. `HasCoreData U Γ varying (pressure p₀) s I Φ K Ψ A a F₀ A₀ Ψ₀` with the same Φ, K and Ψ = −s, A ≡ 1, a ≡ −1,
   F₀ = 1, A₀ = 1, Ψ₀ = 0.

It instantiates all three hypotheses of S1 on common data, twice (once with a ≡ 0 and closed field lines, once with
a ≡ −1), and does not assert the conclusion. The conclusion holds in both with n = north = −e and any t₀ ∈ I, since
K = north × x everywhere; with e = −north the choice n = e fails on Γ, so the witness does exercise the sign
disjunction.

### 5.2 W2 — `ZeroHessianRotation_witness`

For all b, p₀, c ∈ ℝ with b > 0:

1. `IsAngularFilling U Γ (b·resonant) (const p₀) s I`;
2. `HasCoreData U Γ (b·resonant) (const p₀) s I Φ K Ψ A a F₀ A₀ Ψ₀` with Φ, K as in W1, Ψ ≡ c, A ≡ b, a ≡ 0,
   F₀ = b², A₀ = b, Ψ₀ = c;
3. `IsAxisCircle Γ 0 north 1`;
4. `MatchesRotationToAllOrders Γ (cross north) 0 north` (trivial: north × x − north × (x − 0) ≡ 0);
5. `primitiveRank (const c) x = 0` on Γ (trivial).

All five hypotheses of S2 on common data. The Ψ of clause 5 is the Ψ of clause 2. b > 0 is needed (A₀ = b > 0).

### 5.3 W3 — `ZeroHessianRotation_witness_quartic`

For every p₀ ∈ ℝ and ε ∈ {1,−1} there exist W ⊆ ℝ³, b ∈ ℝ, v : ℝ³→ℝ such that, with Ψ := ε v²,
B := `rankOneField Ψ` = (𝐊 × ∇Ψ + 𝐊)/q and p := p₀ − (32/3) v³:

1. b > 0; q > 0 on W; v ∈ C^∞(W);
2. `IsAngularFilling W Γ B p v (0,b)` — the label is v, with values (0,b) on W∖Γ;
3. `HasCoreData W Γ B p v (0,b) Φ K Ψ A a F₀ A₀ Ψ₀` with Φ, K as in W1, A ≡ 1, a(t) = 2εt, F₀ = 1, A₀ = 1, Ψ₀ = 0;
4. `IsAxisCircle Γ 0 north 1`; `MatchesRotationToAllOrders Γ (cross north) 0 north`; Hessian of Ψ of rank 0 on Γ;
5. for every x ∈ Γ there is w ∈ ℝ³ with D⁴Ψ(x)[w,w,w,w] = 24 ε.

All five hypotheses of S2, on data where a is nowhere zero on I and Ψ is not flat, for both signs of Ψ.

**[derived]**
- Clause 3 forces v = 0 on Γ (`value`), hence Dv = 0 on Γ (v > 0 off Γ, smooth). Then the Hessian of εv² vanishes
  on Γ and D⁴Ψ(x)[w⁴] = 6ε (D²v(x)[w,w])². So "rank 0" in clause 4 is automatic, and clause 5 is equivalent to
  D²v(x) ≠ 0 at every x ∈ Γ: the number 24 carries only the sign ε and nonvanishing, because w is existential and
  may be rescaled. (It is the value at a unit normal w when v ≈ dist(·,Γ)².)
- Force balance for B = ∇φ × ∇Ψ + ∇φ is Δ*Ψ = −q p′(Ψ), which with this p is Δ*(v²) = 16 q v (Δ* = 4q∂_q² + ∂_z²).
  To leading order at the axis this gives v = (R−1)² + z², consistent with 24 = 6·2². The simplest polynomial
  candidate v = (q−1)²/4 + q z² is not an exact solution (I computed the residual 8qz²(q − 1 + z²)); so the
  existential over (W, b, v) is a genuine existence claim for a degenerate nonlinear equation, not an explicit
  instance. Whether it is proved is for the mechanical phase.

### 5.4 Hand checks of the explicit witness data **[derived]**

Checked by direct computation:

- Geometry: s = 0 exactly on Γ within ℝ³; on U, q ∈ (1/2, 3/2), so no division by zero; ∇s = 0 only on Γ and on the
  z-axis (where s = 1, outside U); for t ∈ (0,1/4), {s = t} is a compact connected torus inside U∖Γ and
  s(U∖Γ) = (0,1/4); Γ ∪ {s ≤ t} = {s ≤ t} is compact with Γ in its interior, and these sets shrink to Γ.
- `resonant`: div = 0, curl = 0, so (curl B) × B = 0 = ∇(const). ⟨B,K⟩ = 1, B × K = 0, ‖B‖² = 1/q.
- `varying` = ∇φ × ∇(−s) + ∇φ: Δ*s = 10q, so (curl B) × B = ∇(p₀ − 10 s). ⟨B,K⟩ = 1, B × K = −∇s = ∇(−s),
  ‖B‖² = (‖∇s‖² + 1)/q, nonconstant on each leaf (values 16t + 1/q at z = 0, q = 1 ± √t).
- Axis: γ(t) = (cos t, sin t, 0), L = 2π, γ′ = B∘γ for `resonant` and `varying`; for b·`resonant`,
  γ(t) = (cos bt, sin bt, 0), L = 2π/b.
- `HasAxialStrength`: on Γ, ‖B‖² = 1 (resp. b²), κ = −(x₀,x₁,0), ∇‖B‖² = −2(x₀,x₁,0) (resp. ×b²) = 2F₀κ; ∇p = 0.
- `generator`, `pairing`, `value`, `critical`, and A₀ = r√F₀ hold with the stated constants in W1, W2, W3.
- `decomposition`, `speed`, `radial`: verified for all three fields (for `rankOneField Ψ` with axisymmetric Ψ:
  ‖B‖²K = B + ∇Ψ × B, and ∇Ψ = a(v)∇v with a(t) = 2εt).
- Rodrigues: d/dv `rotatePoint 0 north v x` = north × `rotatePoint 0 north v x`; least period 2π off the z-axis.

Not checked line by line, judged satisfiable for stated reasons:

- `IsOpenSolidTorus U`: {s < 1/4} in the (R,z) half-plane is a sublevel set with a single nondegenerate minimum and
  no other critical point, hence a disc.
- `angular`: an axisymmetric field has explicit Boozer angles on every flux surface, rational or not (quadratures in
  the poloidal angle only), with ‖B‖ a function of the Boozer poloidal angle: (M,N) = (±1,0).
- `orbit`, `orientation` (universal over charts): joint charts of a leaf are rigid up to an integer unimodular
  linear change plus a constant shift. Reason: the one-forms ⟨B,·⟩ and ⟨∇s, B × ·⟩/‖∇s‖² on the leaf are
  chart-independent, pointwise independent, and have constant coefficients in every joint chart; so the periodic
  part of a change of chart is constant. And (M,N) is determined up to a common sign by a nonconstant b. Hence in
  every admissible chart K = ±(N∂θ + M∂φ), as `HasAngularOrbit` demands. This holds even when all field lines are
  closed (`resonant`).

---

## 6. Junk values and where the hypotheses exclude them

| Place | Possible junk | Excluded? |
|---|---|---|
| `curl B`, `divergence B`, `gradient p` at x ∈ U | `fderiv` = 0 if not differentiable | Yes: B, p ∈ C^∞(U), U open |
| `gradient s`, `fderiv s` | 0 if not differentiable | Used only at points of U∖Γ (open, s smooth there). Never evaluated on Γ |
| `/ ‖gradient s x‖ ^ 2` in `HasBoozerCoefficients` | division by 0 gives 0 | Yes: evaluated on leaves ⊆ U∖Γ where ∇s ≠ 0 |
| `fderiv X u` for joint charts | 0 | Yes: X ∈ C¹(ℝ²) |
| `deriv γ` | 0 | Yes: γ ∈ C¹ |
| `fderiv (Φ v) x`, `divergence K`, `lieBracket K B`, `fderiv (strengthSq B)` at x ∈ U | 0 | Yes: Φ, K, B smooth on open U |
| `LinearMap.det` | 1 without a finite basis | Not triggered: ℝ³ |
| `fieldTangent` = ‖B‖⁻¹ B, `fieldCurvature` | ‖B‖⁻¹ = 0 if B = 0; `fderiv` 0 | Yes: B ≠ 0 and smooth on U ⊇ Γ |
| `A₀ / F₀` | division by 0 | Yes: F₀ > 0 |
| `gradient Ψ`, `fderiv Ψ`, `primitiveHessian Ψ x` = `fderiv (gradient Ψ) x`, x ∈ Γ | 0, which would give rank 0 for a non-smooth Ψ | Yes: Ψ ∈ C^∞(U) by `extended.primitive`, Γ ⊆ U open |
| `primitiveRank` (`Module.finrank`) | 0 for infinite rank | Not triggered: subspace of ℝ³ |
| `iteratedFDeriv ℝ m (K − rotationField o e) x`, x ∈ Γ | junk if K not smooth near x | Yes: K ∈ C^∞(U); depends only on the germ at x |
| `iteratedFDeriv ℝ 4 Ψ x` in W3 | same | Yes: v ∈ C^∞(W) is stated explicitly, Γ ⊆ W open |
| `x/q`, `(q x)⁻¹` in `resonant`, `varying`, `rankOneField` | 0 at q = 0 | Yes: q > 1/2 on U; W3 states q > 0 on W |
| `Nat.Coprime |M| |N|` | — | (0,0) excluded by definition; (±1,0), (0,±1) allowed |
| Values of B, p, K, Φ, Ψ off U; of s off U∖Γ; of A, a off I | arbitrary | Never used: every clause is restricted to U, U∖Γ, Γ or I, and the conclusions evaluate K only on Γ ∪ (U∖Γ) and s only on U∖Γ |

I found no place where a junk value can make a hypothesis easier or a conclusion weaker in S1 or S2.

---

## 7. Quantifiers

- S1: ∀ (U Γ B p s I), filling → ∀ (Φ K Ψ A a F₀ A₀ Ψ₀), core data → ∀ (o e r), circle → ∃ n, (n = e ∨ n = −e) ∧
  ∃ t₀ ∈ I, [four conjuncts]. n and t₀ may depend on everything. Nothing is quantified in the wrong order: K is
  arbitrary among generators admitted by `HasCoreData`, so S1 also asserts rigidity of K for a given filling.
- S2: same prefix, then circle → (J) → (H) → conclusion; the conclusion's W is existential. r occurs only in
  `IsAxisCircle` in both statements.
- `orbit` and `orientation` inside `HasCoreData` are universal over charts; they sit in hypothesis position, so they
  strengthen the hypotheses (they must be proved in the witnesses; see §5.4).
- `angular` is ∀ t ∈ I ∃ (X, M, N, b): helicity is not assumed constant in t.
- W3: ∀ p₀ ε, ∃ W b v: the triple may depend on p₀ and ε.
- In the witness files the names `U Γ s I q north` resolve to `QS.FillingExample.*`; no local binder shadows them
  (W3 binds its own W, b, v and uses `FillingExample.Γ`, `q`, `north`).

---

## 8. Consistency, nonvacuity, triviality

- **Hypotheses can be met.** Subject to W1–W3 being true: S1's hypotheses hold for two fillings (a ≡ 0 and a ≡ −1),
  S2's for a two-parameter family with Ψ constant and for a filling with quartic Ψ of either sign. My hand checks
  (§5.4) found no obstruction in W1 and W2. W3 rests on an existence claim I could not verify blind.
- **No hidden contradiction found.** Derived necessary relations — A₀ = r√F₀; ∇‖B‖² = 2F₀κ from force balance with
  ∇p = 0 and ‖B‖ constant on Γ; ∇Ψ = a∇s from `decomposition` and B·∇s = 0 — are mutually consistent and satisfied
  by the witness constants.
- **S1 is not trivially true.** Conclusions 1–2 are automatic and 3 is easy, but 4 asserts equality of K with a
  rigid rotation on an open set, which is a rigidity statement about the equilibrium, in the C^∞ class.
- **S2 is not trivially true.** Infinite-order contact along Γ does not by itself give equality nearby for C^∞
  data; the conclusion must use the equilibrium and symmetry structure.
- **Neither is refuted by the packet's examples.** All example fields have K = north × x on their whole domain.
  For an axisymmetric filling K is forced to be the rotation field by `decomposition`, `strength_deriv` and `free`
  (I checked this for `resonant` and `varying`), so axisymmetric examples cannot refute S1. I did not find a
  counterexample and did not prove either statement; their truth is outside a statement review.
- **Logical relation.** S1 ⇒ S2 as formalised (§4.3).

---

## 9. Points to carry into the comparison

1. S1 has no hypothesis on a or on the Hessian of Ψ, and implies S2. Check the source's hypotheses for S1 and the
   stated relation between the two results. The packet defines `DenseNonzeroSpeedNearCore`, `HasPrimitiveSignature`,
   `HasCoreProducts`, `HasIdentityTransverseReturn` and none of the targets uses them.
2. Conclusions speak of K only — not Φ, not rotation invariance of B, p, s, U (`IsRotationSymmetry` unused).
3. S1's neighbourhood is a label sublevel set; equivalent to "some neighbourhood". Conjuncts `IsBandInterval I D`
   and `IsOpen (…)` are automatic.
4. Orientation: S1 concludes for n = e or n = −e (existential); S2 fixes e through its order-0 hypothesis.
5. Normalisation: least period 2π, hence unit angular speed and A₀ = r√F₀.
6. Regularity: C^∞ (not analytic) for U's chart, B, p, s, Φ, K, Ψ, A, a; joint charts and the axis curve only C¹.
7. "All orders" = all Fréchet derivatives, all directions, every point of Γ, order 0 included.
8. "Zero Hessian" = full Hessian of Ψ zero at every point of Γ.
9. Strength of the standing hypotheses: a Boozer chart with nonconstant ‖B‖ = b(Mθ − Nφ) on every leaf, rational
   ones included; (M,N) allowed to vary with the leaf; B ≠ 0 on U; axis at the lower end of I with inf I free.
10. W3: existence of (W, b, v) is non-explicit; "24" encodes only sign and nonvanishing.
11. Other packet definitions unused by the targets: `ForceFreeProfileOn`, `HasJointCharts`, `HasAngularLeaves`,
    `HasJointAtlas`, `changeAngles`, `HasFixedPhaseLine`, `IsOrbitProduct`, `orbitDisk`, `verticalPrimitive`,
    `radialPrimitive`, `HasRankOneFilling`.
