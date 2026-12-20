# X318: blind back-translation (careful statement referee)

Time (`date`): 2026-12-20 12:21:19 EST

**Scope.** This is the blind phase only. I read `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, `swarm/X318/review/blind/FILES.txt`,
every file in the blind packet (all 19 `QS/Defs/*` and all 15 `QS/Statements/*` it contains) and Mathlib source under
`lean-pressure/.lake/packages/mathlib/`. Nothing else. That means no source text, no `result.md`, no
`lean/statements/*.md`, and also not `rules/COMMON.md` or `lean/README.md`, because the prompt limited reading to the files above.

**Targets.** There are 6 statements and 6 witnesses:
`FiniteOrderFrontier_of`, `IsodynamicJoinFixedModes`, `IsodynamicJoinInputs`, `IsodynamicJoinTests`,
`IsodynamicNonzeroPairingJoin`, `IsodynamicZeroPairingJoin`, each with its `_witness`.
I also translate the imported statements that the reduction refers to: `FiniteOrderFrontier`,
`FiniteOrderCommonLine` and `FiniteOrderCommonLine_witness`.

---

## 0. Mathlib notions used and how they behave off their domain

| Lean | Mathematics | Junk / off-domain behaviour (checked in source) |
|---|---|---|
| `E3 = EuclideanSpace ℝ (Fin 3)` | ℝ³ with Euclidean inner product ⟨·,·⟩ and norm \|·\| | none |
| `cross v w` | v × w (standard cross product, via `crossProduct`) | none |
| `fderiv ℝ f x` | Fréchet derivative Df(x) | 0 if f is not differentiable at x. Depends only on f near x |
| `gradient f x` | ∇f(x) = Riesz dual of Df(x) (`Gradient/Basic.lean:83`) | 0 if f is not differentiable at x |
| `partialDeriv F x j i` | ∂_j F_i(x) = (DF(x)e_j)_i | 0 if not differentiable |
| `curl F` | (∂₁F₂−∂₂F₁, ∂₂F₀−∂₀F₂, ∂₀F₁−∂₁F₀), the standard curl (indices checked) | inherits the junk above |
| `divergence F` | Σ_i ∂_iF_i | inherits the junk above |
| `iteratedFDeriv ℝ m f x` | D^m f(x), an m-linear map. m = 0 gives the value f(x) | defined by iterating `fderiv`, so local. Junk 0 where differentiability fails |
| `iteratedDeriv j f t` | f^{(j)}(t) (`IteratedDeriv/Defs.lean:55`) | as above |
| `ContDiffOn ℝ ∞ f S` | f is C^∞ on S. Under `open scoped ContDiff`, `∞ = ((⊤:ℕ∞) : WithTop ℕ∞)` (`FTaylorSeries.lean:120`), so smooth, **not** analytic | — |
| `VectorField.lieBracket ℝ V W x` | [V,W](x) = DW(x)V(x) − DV(x)W(x) (`VectorField.lean:58`) | inherits fderiv junk |
| `Metric.cthickening r S` | {x : infEdist(x,S) ≤ r}, the closed r-neighbourhood (`Thickening.lean:180`). Equal to ∅ if S = ∅ | — |
| `sSup` on ℝ | least upper bound if the set is nonempty and bounded above, **else 0** (`Archimedean/Real/Basic.lean:114`) | junk 0 when unbounded |
| `fourierCoeffOn Real.two_pi_pos f n` | (1/2π)∫₀^{2π} e^{−inφ} f(φ) dφ (`AddCircle.lean:351–357`, `fourier_coe_apply`, T = 2π) | Bochner integral, so 0 if not integrable. Endpoints of the period do not matter |
| `F ^ (q:ℝ)` | Real.rpow. 0^q = 0 for q ≠ 0, and 0^0 = 1 | — |
| `Nat.Coprime M.natAbs N.natAbs` | gcd(\|M\|,\|N\|) = 1. This excludes (0,0) and allows (±1,0), (0,±1) | — |
| `Set.OrdConnected I` + open + nonempty | I is a nonempty open interval (possibly unbounded) | — |
| `∀ᶠ ε in 𝓝[>] 0, P ε` | ∃ ε₁ > 0, ∀ ε ∈ (0,ε₁), P ε | — |
| `segment ℝ z x` | closed segment [z,x] | — |

---

## 1. Project definitions, unfolded

Below, ⟨·,·⟩ and |·| are Euclidean, D_W f := Df·W is the directional derivative, and 2πℤ-congruence is written ≡.

### 1.1 Leaves, charts and phases (`LeafAngles`, `Filling`, `RegularBand`)

- `SameAngle u v` means u − v ∈ 2πℤ.
- `leaf V s t` is {x ∈ V : s(x) = t}.
- `IsEquilibrium U B p` means: U is open; B and p are C^∞ on U; B ≠ 0 on U; div B = 0 on U; (curl B) × B = ∇p on U.
- `IsRegularLabel V B p s I` means: V is open; I is a nonempty open interval; s(V) = I; s is C^∞ on V; ∇s ≠ 0 on V; ⟨B,∇s⟩ = 0 on V;
  for every t ∈ I the leaf s⁻¹(t) ∩ V is compact and connected; p is constant on each such leaf.
- `IsRegularBand V B p s I` is `IsEquilibrium V B p` together with `IsRegularLabel V B p s I`.
- `HasBoozerCoefficients B s X w b c`: for all u ∈ ℝ², with x = X(u) and ξ = DX(u)w, we have ⟨B(x), ξ⟩ = b and
  ⟨∇s(x), B(x) × ξ⟩ / |∇s(x)|² = c. If ∇s(x) = 0 the quotient is junk 0, but every chart below lands in V, where ∇s ≠ 0.
- `IsJointChart S B s X` ("joint chart") means:
  - X : ℝ² → ℝ³ is C¹ with range X = S;
  - X(u) = X(u') iff u₁ ≡ u₁' and u₂ ≡ u₂'. So X descends to a bijection from the torus (ℝ/2πℤ)² onto S;
  - DX(u) is injective for every u;
  - there are constants b_θ, b_φ, c_θ, c_φ with Boozer coefficients (b_θ, c_θ) along ∂_θ = (1,0) and (b_φ, c_φ) along ∂_φ = (0,1).

  In words, the covariant components ⟨B, ∂_θX⟩ and ⟨B, ∂_φX⟩ are constant, and so are the normalised flux components
  ⟨∇s, B × ∂_iX⟩/|∇s|². These are Boozer-type straight-field-line coordinates.

  I checked that any two joint charts of the same leaf are related by u ↦ Lu + d with L ∈ GL₂(ℤ). The coefficient
  matrix has determinant J|B|²/|∇s| ≠ 0, where J = ⟨n, X_θ × X_φ⟩.
- `HasPrimitivePhase B X M N b` means: gcd(|M|,|N|) = 1; b is 2π-periodic and **nonconstant**; and |B(X(u))| = b(M u₁ − N u₂) for every u.
- `IsPrimitiveRepresentation S B s X M N b` is `IsJointChart` together with `HasPrimitivePhase`. Informally, S is a quasisymmetric
  leaf whose strength is nonconstant, with coprime helicity (M,N).

  Remark: no such representation exists on a leaf where |B| is constant. Since (M,N) ≠ (0,0), the quantity Mu₁ − Nu₂ takes every real value, so b would be constant.
- `IsQuasisymmetricOn S B s` means there exist a joint chart X, coprime (M,N) and a C^∞ 2π-periodic b (which **may be constant**) with
  |B∘X| = b(Mu₁ − Nu₂).
- `HasConstantStrength S B` means |B| is constant on S.
- `IsBandInterval I D` means D ⊆ I and D is a nonempty open interval.
- `IsJointFamily V B s D X` means: (t,u) ↦ X_t(u) is C^∞ on D × ℝ², and each X_t is a joint chart of leaf t.
- `HasFamilyPhase B D X M N` means: for every t ∈ D there is a b with `HasPrimitivePhase B X_t M N b`.

### 1.2 Circle action (`AngularAction`)

- `strengthSq B x` is |B(x)|². `angularPairing B K x` is ⟨B(x), K(x)⟩.
- `IsFreeCircleAction V Φ K` means:
  - (v,x) ↦ Φ_v(x) is C^∞ on ℝ × V, and K is C^∞ on V with K ≠ 0 on V;
  - Φ_v(V) = V for every v; Φ₀ = id on V; Φ_{v+w} = Φ_v∘Φ_w on V;
  - **freeness with exact period 2π**: Φ_v(x) = x iff v ∈ 2πℤ, for every x ∈ V;
  - ∂_wΦ_w(x)|_{w=v} = K(Φ_v(x)), so K generates Φ.
- `IsActionPrimitive V B K Ψ` means Ψ is C^∞ on V and ∇Ψ = B × K on V.
- `HasRadialPrimitive V s I Ψ a` means there is ψ, C^∞ on I with ψ' = a on I, such that Ψ = ψ∘s on V.
- `HasAngularOrbit Φ K X M N ε`: with k = ε(N, M), for every u, K(X(u)) = DX(u)k and Φ_v(X(u)) = X(u + v k) for every v.
  So the action translates the chart angles by ε(N,M), which is the direction that keeps the phase Mθ − Nφ fixed.
- `IsRegularAngularAction V B s I Φ K Ψ A a` consists of:
  1. a free circle action on V generated by K;
  2. **orbit**: for every t ∈ I and **every** primitive representation (X,M,N,b) of leaf t, there is ε = ±1 with `HasAngularOrbit Φ K X M N ε`;
  3. **orientation**: for every band subinterval D, joint family X on D and (M,N) with `HasFamilyPhase`, there is one ε = ±1 that works for every t ∈ D;
  4. s∘Φ_v = s, |B|²∘Φ_v = |B|², DΦ_v(x)B(x) = B(Φ_v x) and det DΦ_v(x) = 1 on V;
  5. D_K s = 0, D_K|B|² = 0, [K,B] = 0 and div K = 0 on V;
  6. A and a are C^∞ on I, and for every t ∈ I either A(t) ≠ 0 or a(t) ≠ 0;
  7. ∇Ψ = B × K, and Ψ = ψ∘s with ψ' = a;
  8. ⟨B,K⟩ = A(s), ∇Ψ = a(s)∇s, and |B|²K = A(s)B + a(s)∇s × B on V.

  I checked that 7–8 are mutually consistent: they give B × K = a∇s and ⟨B,K⟩ = A.

### 1.3 Averages and the current defect (`ActionAverage`, used only through `h`)

- `parallelCurrentCoeff B` is λ := ⟨curl B, B⟩/|B|². The division would give junk 0 where B = 0, but B ≠ 0 on V.
- `actionMean Φ f x` is ⟨f⟩_Φ(x) := (1/2π)∫₀^{2π} f(Φ_v x) dv.
- `currentDefect B Φ` is h := ⟨λ⟩_Φ − λ, the deviation of λ from its Φ-orbit average. On V it is continuous (indeed smooth), so no junk arises.

### 1.4 Rotation (`Rotation`, `RotationMatch`, `RotationJets`)

- `rotateVector e v y` is Rodrigues' formula cos v·y + sin v·(e × y) + (1−cos v)⟨y,e⟩e. For |e| = 1 this is rotation by angle v about e.
- `rotatePoint o e v x` is Rot_v(x) := o + rotateVector e v (x−o), the rigid rotation about the axis through o in direction e.
- `rotationField o e x` is R(x) := e × (x − o), the generator of Rot.
- `MatchesRotationOn V s D K o e` means K = R pointwise on every leaf s⁻¹(t) ∩ V with t ∈ D.
- `MatchesRotationToAllOrders S K o e` means D^m(K − R)(x) = 0 for all x ∈ S and all m ≥ 0. So K − R vanishes to infinite order on S.
  Everywhere it is used, K is C^∞ on an open V ⊇ S, so no junk.

### 1.5 Family translation and frontier (`FamilyTranslation`)

- `IsFamilyTranslation V B s I X M N Φ Z` means: X is a joint family on **all of I**; gcd(|M|,|N|) = 1; Φ is a free circle action on V
  generated by Z; and for every t ∈ I, `HasAngularOrbit Φ Z X_t M N 1` holds, i.e. Z(X_t u) = DX_t(u)(N,M) and Φ_v(X_t u) = X_t(u + v(N,M)).
- `HasFluxStrengthJet B X t₀ n` means: for every j ≤ n, the value d^j/dt^j|_{t₀} |B(X_t(u))|² does not depend on u ∈ ℝ².
  This is genuine, because t₀ ∈ I is open, X is smooth on I × ℝ², and B is smooth on V ∋ X_t(u).
  If the derivative were junk 0 it would make the jet *more* constant, so junk could only make "¬Jet" harder.
  Using |B|² instead of |B| is harmless, because |B| > 0.
- `FrontierSetting V B p s I X M N Φ Z o e t₀` means:
  - `IsRegularBand V B p s I`;
  - every leaf t ∈ I is quasisymmetric (`IsQuasisymmetricOn`, constant strength allowed);
  - `IsFamilyTranslation V B s I X M N Φ Z`;
  - |e| = 1 and t₀ ∈ I;
  - **known**: Z = R on every leaf with t ∈ I, t < t₀, **or** on every leaf with t ∈ I, t > t₀.
- `FrontierSetting.Continues V s I Z o e t₀` means there is an open interval E ⊆ I with t₀ ∈ E and Z = R on every leaf t ∈ E.

### 1.6 The isodynamic join package (`IsodynamicJoin`)

`IsoJoin` is a bare record (V, B, p, s, I, Φ, K, Ψ, A, a, o, e, t₀) with no constraints. Its definitions are:

- S := leaf V s t₀ = s⁻¹(t₀) ∩ V.
- `Core` means:
  - `IsRegularBand V B p s I` and `IsRegularAngularAction V B s I Φ K Ψ A a`;
  - |e| = 1 and t₀ ∈ I;
  - **K − R vanishes to infinite order on S**.
- `HasIsodynamicJoin V B s I t₀` means:
  - every leaf t ∈ I with t ≠ t₀ has a primitive representation (it is quasisymmetric with nonconstant strength);
  - S has a joint chart;
  - |B| is constant on S.
- `Valid` is `Core` together with `HasIsodynamicJoin`.
- `Collar D` means there is an open interval E ⊆ D with t₀ ∈ E such that K = R on every leaf t ∈ E. Since this is an equality on the open set
  s⁻¹(E) ∩ V, it holds there to all orders.
- `Vacuum m` means `Valid` together with: t₀ = 0, p ≡ 0, A ≡ m, a ≡ 1, Ψ = s, K = R **globally**, and |B|² = 1 on S.

Two facts that follow from these definitions and that I use below:

- **(F1) S is rotation-invariant under `Core`.** Φ preserves S (s∘Φ_v = s). Along S we have K = R, so t ↦ Φ_t(x) for x ∈ S is an
  integral curve of R, hence Φ_t = Rot_t on S. In particular S ≠ ∅ (because s(V) = I ∋ t₀), and S is compact and connected.
- **(F2) Under `Valid`, a(t₀) ≠ 0.** Suppose a(t₀) = 0. Then A(t₀) ≠ 0 by no_common_zero. The decomposition on S, with K = R there,
  gives |B|²R = A(t₀)B, so |B| = |A(t₀)|/ρ on S. Constant strength then forces ρ to be constant on S. But a compact connected surface
  cannot lie inside the cylinder {ρ = const}, since it would be open and closed in it. Hence a(t₀) ≠ 0, so ∇Ψ = a(s)∇s ≠ 0 near S.

### 1.7 Reference geometry (`IsodynamicReference`)

Here α : ℝ → ℝ is a profile.

- `Orbit` means S has a joint chart Y and integers (M,N) with `HasAngularOrbit Φ K Y M N 1`. Coprimality is not written, but it is
  forced: (0,0) would give K = 0, and a common factor would contradict freeness.
- `Center c` means Ψ ≡ c on S.
- v := K − R, the departure from rigid rotation, and h := currentDefect B Φ.
- m̄ := `mean` is (2π)⁻¹∫₀^{2π} Ψ(Rot_φ x) dφ, the average of Ψ over the **rigid** rotation (not over Φ).
  It is automatically rotation-invariant.
- `along W u x` is D_W u(x).
- ρ := |R| is the distance to the axis; E := ρ⁻¹R; b := |∇m̄|/ρ; ℓ := |∇m̄|⁻¹; N := ℓ∇m̄; T := E × N; X := ℓN = ∇m̄/|∇m̄|², so D_X m̄ = 1.
  Junk: ρ⁻¹ = 0 on the axis and ℓ = 0 where ∇m̄ = 0. Both are excluded on U by `Adapted.axis` and `Adapted.submersion`.
- `Adapted α U` means:
  - S ⊆ U ⊆ V, U is open, and U is invariant under every Rot_φ;
  - R ≠ 0 on U;
  - m̄ is C^∞ on U, and ∇m̄ ≠ 0 and ∇Ψ ≠ 0 on U;
  - α is C^∞ at m̄(x) and at Ψ(x) for every x ∈ U;
  - **α(Ψ(x)) = A(s(x))** on U.
- A* := α(m̄); L := A*/b; pitch := L/ρ²; η := L·pitch = L²/ρ²; P := T + pitch·R; B* := `star` = b·P.
  Unfolded, B* = ρ⁻²(R × ∇m̄ + α(m̄)R). I checked that B* × R = ∇m̄ and ⟨B*,R⟩ = A*, so B* is the axisymmetric field with flux function m̄
  and pairing α(m̄).
- `Jets α` means: at every x ∈ S and for every order i, D^iΨ(x) = D^i m̄(x) and D^iB(x) = D^iB*(x).
- Λ := b²(1+η), which equals |B*|² (because T ⊥ R and |T| = 1 on U).
- `ExactOrder α j` means: j > 0; (D_X)^i Λ is constant on S for every i < j (including i = 0); and (D_X)^j Λ is **not** constant on S.
- tangential := ⟨v,T⟩, normal := ⟨v,N⟩, u := ⟨v,E⟩/ρ, and y := tangential + L·u.
- `slab c r σ ε` is {x ∈ cthickening_r(S) : 0 ≤ σ(m̄(x) − c) ≤ ε}, a one-sided slab of m̄-thickness ε.
- `amplitude c r σ ε` is F(ε) := sup({0} ∪ {|v(x)| : x ∈ slab}).

  Junk: sSup is 0 if the set is unbounded. In both uses below, cthickening_r S ⊆ U ⊆ V with S compact, so the cthickening is compact
  and v is continuous on it. F is therefore a genuine maximum, and F ≥ 0.

### 1.8 Slab inputs (`IsodynamicSlabs`)

- `strain α x` is the covector w ↦ ⟨Dv(x)B*(x), w⟩ + ⟨B*(x), Dv(x)w⟩ + h(x)·Dm̄(x)w, i.e. ((∇v+∇vᵀ)B* + h∇m̄)♭.
- `transport α` is D_{B*}h.
- The error terms are:
  - errT := (strain(T) − pitch·strain(R))/(2b)
  - errU := strain(R)/(bρ²)
  - errX := ℓ·strain(N)/b
  - errD := −ℓ·errT
  - errY := errT + L·errU
  - errH := transport/b
- `Order D F k g` means: for every q ∈ (0,k) there is L ≥ 0 such that, for all small ε > 0 and all x ∈ D(ε), ‖g(x)‖ ≤ L·F(ε)^q.
  In other words g = O(F^{k−}) on the slabs, with "k−" meaning every exponent below k. When F(ε) = 0 this forces g = 0 on D(ε), since q > 0.
- `JetBounds D F k g` means `Order D F k (D^i g)` for **every** i ∈ ℕ (operator norms).
- `Controlled U D F k g` means g is C^∞ on U and `Order D F k g`.
- `Slabs S C U D` means:
  - C is compact and C ⊆ U;
  - D(ε) ⊆ C for every ε (a tautology here);
  - **reach**: there is M > 0 such that, for small ε, every x ∈ D(ε) has some z ∈ S with |x−z| ≤ Mε and [z,x] ⊆ C;
  - **cone**: there are M, δ > 0 such that, for small ε, every x ∈ D(ε) has some v with |v| ≤ M such that, for all |w| ≤ δ and t ∈ [0, ε/4],
    [x, x + t(v+w)] ⊆ D(ε).
- `Scalars α U D F` means:
  - errT, errU, errD, errX, errY and errH are each C^∞ on U and O(F^{2−});
  - tangential, normal, u, y, h, D_P(normal), D_X u and A*·D_X u are each C^∞ on U and O(F^{1−}).
- `Inputs α U c r σ`, with D(ε) = slab c r σ ε and F = amplitude c r σ, means:
  - `Slabs S (cthickening_r S) U D`;
  - v and h are C^∞ on U;
  - F ≥ 0 (a tautology for this sSup);
  - **rapid decay**: for every i ∈ ℕ, F(ε) ≤ εⁱ for small ε;
  - JetBounds with k = 1 for v, Ψ − m̄, B − B* and h;
  - div v = 0 on every slab;
  - JetBounds with k = 2 for strain and transport;
  - `Scalars`;
  - `Jets α`;
  - D^i h = 0 on S for every i.

  No junk on the slabs: every slab lies in the open set U, where all these fields are C^∞, given α smooth at m̄(U).

### 1.9 Modes (`IsodynamicModes`)

- `mode g x n` is ĝ_n(x) := (1/2π)∫₀^{2π} e^{−inφ} g(Rot_φ x) dφ, the n-th Fourier coefficient of g along the rigid rotation orbit of x.
  Junk 0 would arise if the integrand were not integrable, but below it is continuous because U is rotation-stable.
- `modeSize α x n` is |ŷ_n| + |normal̂_n| + |û_n| + |(D_P normal)^_n| + |ĥ_n| at x.

### 1.10 Tests (`IsodynamicTests`)

All operations are pointwise on functions ℝ³ → ℝ, and 𝒯 := D_T.

**Auxiliary quantities:**

- κ := ⟨(DT)T, N⟩ and q := ⟨(DT)N, N⟩
- t := 𝒯ρ/ρ, z := D_Nρ/ρ and g := 𝒯b/b
- m := D_X(pitch) − ℓκ·pitch
- A := A*, H := ρ(g − ηt) and β := κ − ηz
- c := −ℓ, ci := −bρ and B₀ := −ρ⁻²
- f := −ℓ(1+η), pd := −2·pitch·z and pu := 2ηt
- jd := ℓq and ju := D_X L + ℓκL
- γ := AHc, J := ci·β·f and M := ci(−m − ju·B₀)
- I' := (−ℓρ)B₀ and V₁ := B₀ju + pd·f − m
- C := B₀jd − 𝒯(cB₀) + pu·c·B₀
- Cy := −𝒯(fB₀) − (𝒯f + f·pu)B₀
- Ce := Mc − (f·pd + m) − m
- Δ := βJ − γ²B₀
- x̂ := JC + HAV₁cB₀ + Cy·β + Ce·γB₀ and v̂ := JV₁ + HACf + Cy·γ + Ce·J
- dd := γAH and du := −βAH
- â := C·dd + V₁·du + pu·Δ
- b̂ := A(V₁cB₀·dd + Cf·du + (V₁ − m)Δ)

**The four test functions:**

1. J
2. Δ
3. quad := J·x̂² − βB₀·v̂²
4. obs := observation(𝒯; J, H, Δ, â, b̂, I'Δ, pu·Δ, −A·m·Δ)

**`observation(𝒯; J,H,Δ,a,b,i,t,m)`.** Rows are 4-tuples (s,w,u,r) of functions.

- step(s,w,u,r) = (Δ𝒯s + as + bw, Δ𝒯w + tw, Δ𝒯u + is + mr, Δ𝒯r + iw)
- Start from (J,H,0,0) and set q = step(J,H,0,0), l = step(q), k = step(l).
- left(q,l) = q_u(J l_w − H l_s) − l_u(J q_w − H q_s)
- right(q,l) = J(q_u l_r − l_u q_r)
- obs = left(q,l)·right(q,k) − right(q,l)·left(q,k)

**`Visible x g`.** Some word W₁…W_k (k ≥ 0) with W_i ∈ {T, X} has (D_{W_k}⋯D_{W_1} g)(x) ≠ 0.
All of these functions are rotation-invariant, and T, X frame the meridional plane on U. So `Visible x g` is equivalent to
**g not vanishing to infinite order at x**.

**`Tests α x`.** All four functions J, Δ, quad and obs are visible at x.

**Junk:** none at points of S ⊆ U, because ρ, |∇m̄| and b are nonzero there and everything is C^∞ near x.

---

## 2. Statements

### 2.1 `IsodynamicZeroPairingJoin`

**Mathematics.** Let (V,B,p,s,I,Φ,K,Ψ,A,a,o,e,t₀) satisfy `Valid`:

- a regular band;
- a regular angular circle action generated by K;
- |e| = 1 and t₀ ∈ I;
- K − R flat to infinite order on S = s⁻¹(t₀);
- every leaf t ≠ t₀ quasisymmetric with nonconstant strength;
- S with a joint chart and constant |B|.

If **A(t₀) = 0**, i.e. ⟨B,K⟩ = 0 on S, then for every open interval D ⊆ I containing t₀ there is an open interval E ⊆ D containing t₀ such
that K = e × (x−o) on every leaf t ∈ E.

**Quantifiers.** "∀ D ∋ t₀ band subinterval, Collar D" is equivalent to "Collar I": given E for I, the set E ∩ D works for D. Harmless.

**Junk.** None. Every derivative in `Valid` is taken at points of the open V, where all data are C^∞, and the conclusion is pointwise equality.

**Satisfiable, and not trivial.** `Valid` together with A(t₀) = 0 is met by any `Vacuum 0` (see 3.1). The conclusion is not implied by the
hypotheses, which give K = R only to infinite order **on S**, not on any open set. So this is a genuine rigidity claim. It is not trivially
false: in a Vacuum it holds with E = D.

**Note for comparison.** This zero-pairing version has **no** finite-order hypothesis and no family translation. It is unconditional given
`Valid`. The compare phase should check that the source's zero-pairing join really is unconditional.

### 2.2 `IsodynamicNonzeroPairingJoin`

**Mathematics.** Take the same `Valid` data with **A(t₀) ≠ 0**. Let X be a smooth family of joint charts X_t of leaf t for all t ∈ I, with
coprime (M,N), such that the *given* action Φ, generated by K, acts on each leaf by X_t(u) ↦ X_t(u + v(N,M)) (ε = +1 throughout).
Suppose the transverse jet of |B|² along the family is **not** u-independent at some finite order n: some d^j/dt^j|_{t₀}|B(X_t u)|² with
j ≤ n depends on u. Then, for every open interval D ∋ t₀ in I, K = R on all leaves of some open E with t₀ ∈ E ⊆ D.

**Notes.**

- Order 0 is always u-independent under `Valid`, since |B| is constant on S and X_{t₀} parametrises S. So effectively n ≥ 1.
- `IsFamilyTranslation.action` repeats `Core.action.action`. Harmless.

**Junk.** None (see the note on `HasFluxStrengthJet` in 1.5).

**Satisfiable, and not trivial.** The witness (3.2) supplies all the hypotheses. As before, the conclusion is a rigidity claim on an open band,
which is not implied by flatness on S.

### 2.3 `IsodynamicJoinFixedModes`

**Mathematics.** Assume `Valid`, A(t₀) ≠ 0, Ψ ≡ c on S, and an adapted pair (α, U):

- U ⊇ S is open, rotation-invariant, inside V and away from the axis;
- m̄ is C^∞ on U with ∇m̄ ≠ 0 and ∇Ψ ≠ 0;
- α is smooth at the values of m̄ and Ψ, with α∘Ψ = A∘s on U.

Then there is r₀ > 0 such that for every r ∈ (0, r₀]:

1. the closed r-neighbourhood of S lies in U; and
2. for each side σ = ±1, each **nonzero** mode n ∈ ℤ and each τ > 0, there are C > 0 and ε₀ > 0 such that, for all ε ∈ (0, ε₀] and all x in the
   one-sided slab {x ∈ cthick_r S : 0 ≤ σ(m̄(x) − c) ≤ ε},

   |ŷ_n(x)| + |normal̂_n(x)| + |û_n(x)| + |(D_P normal)^_n(x)| + |ĥ_n(x)| ≤ { 0 if F(ε) = 0; C·F(ε)^{3/2−τ} otherwise },

   where F(ε) = max over the slab of |K − R|, and ĝ_n is the n-th Fourier coefficient along the rigid rotation orbit.

**Quantifier order.** C and ε₀ may depend on (r, σ, n, τ). r₀ may depend on U and α.

**Junk.**

- The slab lies in cthick_r S ⊆ U, and U is rotation-stable, so every evaluation is in U. There ρ ≠ 0 and ∇m̄ ≠ 0, the inverses are genuine,
  K is C^∞ (from V), h is continuous, and α∘m̄ is C^∞.
- The Fourier integrands are continuous, so none of the integrals is junk 0.
- F is a genuine maximum (see 1.7).
- The `if F = 0` guard prevents the Real.rpow artefact 0^0 = 1 at τ = 3/2. It is also already forced: for τ < 3/2, C·0^{3/2−τ} = 0.
  So the guard is harmless, and only consistent. (If F = 0, then K = R on the slab, everything there is exactly rotation-symmetric, and
  those modes vanish.)

**Satisfiable, and not trivial.**

- The hypotheses are met by the witness (3.3).
- The slab contains S, because m̄ = Ψ-average = c on the rotation-invariant S (F1), so the bound is not vacuous.
- F(ε) → 0, because v is flat on S. The naive size of ŷ_n, normal̂_n and û_n is O(F), and D_P normal involves Dv, which F does not control.
  So the claimed O(F^{3/2−τ}) is a genuine gain.

**Notes.**

- There is no `Jets`/`Inputs` hypothesis. A proof must obtain them, for example from `IsodynamicJoinInputs`.
- The statement is "for all adapted (α, U)" while `Inputs` gives "there exist". For x near S, m̄(y) ∈ Ψ(U ∩ U′) by the intermediate value
  theorem on rotation orbits. So any two adapted profiles agree, with all derivatives, near every point that matters, and the "∀" form is not
  stronger in substance.
- For real g, ĝ_{−n} is the complex conjugate of ĝ_n.

### 2.4 `IsodynamicJoinInputs`

**Mathematics.** Assume `Valid` (either pairing case) and Ψ ≡ c on S. Then there exist a profile α with α(c) = A(t₀) and a set U with
(α, U) adapted, and r₀ > 0, such that for every r ∈ (0, r₀] and σ = ±1, with slabs D(ε) and amplitude F as above, all of the following hold:

1. **Geometry.** cthick_r S is compact and lies in U. Slab points lie within Mε of S, joined to S by segments inside cthick_r S. Each slab
   contains a uniform cone of length about ε/4 at every point.
2. **Smoothness.** v = K − R and h are C^∞ on U.
3. **Rapid decay.** F(ε) = O(ε^∞), in the form F(ε) ≤ εⁱ for small ε, for each i.
4. **First-order bounds.** Every derivative of v, of Ψ − m̄, of B − B* and of h is O(F^{1−}) on the slabs, with a constant for each order
   and each q < 1.
5. **Solenoidality.** div v = 0 on the slabs.
6. **Second-order bounds.** Every derivative of the strain covector (∇v+∇vᵀ)B* + h∇m̄ and of D_{B*}h is O(F^{2−}).
7. **Scalars.** errT, errU, errD, errX, errY and errH are C^∞ on U and O(F^{2−}). The quantities ⟨v,T⟩, ⟨v,N⟩, ⟨v,E⟩/ρ, y, h, D_P⟨v,N⟩,
   D_X(⟨v,E⟩/ρ) and A*·D_X(⟨v,E⟩/ρ) are C^∞ on U and O(F^{1−}).
8. **Jets.** Ψ = m̄ and B = B* to infinite order on S, and h is flat to infinite order on S.

**Tautologies and redundancies (harmless).**

- `nonneg` (F ≥ 0) is always true for this sSup.
- `Slabs.subset` (D(ε) ⊆ cthick_r S) holds by definition.
- α(c) = A(t₀) follows from `Adapted.actual` at any point of S ≠ ∅.
- `solenoidal` holds for **every** ε, even large ones, but this is automatic: div K = 0 on V and div R = 0.

**Junk.** None on the slabs (see 1.8). The sSup is a genuine maximum.

**Satisfiable, and not trivial.**

- The hypotheses are met by the witness (3.4).
- An adapted (α, U) can exist: (F2) gives a(t₀) ≠ 0, so ∇Ψ ≠ 0 near S and ψ is invertible near t₀, and α = A∘ψ⁻¹ near c. Had `Valid`
  allowed a(t₀) = 0 with A(t₀) ≠ 0, `Adapted.nonzero` would be unmeetable and the statement false. (F2) rules this out.
- The reach condition needs {m̄ = c} ∩ cthick_r S = S for small r. This holds because S is a compact component of a regular level set of m̄,
  and that is why the statement says "∃ r₀".
- The conclusion is strong and quantitative: decay for every order i and every q < k. U cannot be shrunk to trivialise it, because the slabs
  always contain S.

### 2.5 `IsodynamicJoinTests`

**Mathematics.** Assume:

- `Core` (not `Valid`), with a joint chart Y of S on which Φ acts by Y(u) ↦ Y(u + v(N,M));
- a(t₀) ≠ 0;
- Ψ ≡ c on S;
- (α, U) adapted with α(c) ≠ 0 (equivalently A(t₀) ≠ 0);
- Ψ = m̄ and B = B* to infinite order on S;
- some j ≥ 1 that is the first order at which (D_X)^j |B*|² fails to be constant on S.

Then at every x ∈ S, each of the four reference test functions J, Δ, quad and obs (1.10) has a nonzero iterated T/X-derivative at x, i.e.
none of them vanishes to infinite order at x.

**Notes.**

- The test functions depend only on m̄, α, o and e (the reference axisymmetric geometry), not on v, h or K.
- ∀ j is equivalent to ∃ j, because j does not appear in the conclusion.
- `ExactOrder` together with `Jets` gives constant |B| on S.

**Junk.** None at points of S (see 1.10).

**Satisfiable, and not trivial.** The witness (3.5) supplies every hypothesis. Non-flatness is not automatic. For example, J = ci·β·f with ci and
f nonvanishing, so `Visible J` amounts to β = κ − ηz not being flat at x.

### 2.6 `FiniteOrderFrontier_of` (reduction)

**Mathematics.** *If* `FiniteOrderCommonLine`, `IsodynamicZeroPairingJoin` and `IsodynamicNonzeroPairingJoin` all hold, *then*
`FiniteOrderFrontier` holds. Precedence: (P₁ ∧ (P₂ ∧ P₃)) → Q.

**`FiniteOrderFrontier`.** Assume:

- a regular band V, B, p, s over I in which every leaf is quasisymmetric (constant strength allowed);
- a smooth family X of joint charts on I with coprime (M,N), on which a free 2π-periodic circle action Φ, generated by Z, acts by
  X_t(u) ↦ X_t(u + v(N,M));
- |e| = 1 and t₀ ∈ I;
- Z = e × (x−o) on all leaves on one side of t₀ in I (left **or** right);
- at t₀ the strength |B|² is constant on the leaf (jet 0), but its transverse jet along X is u-dependent at some finite order.

Then Z = R on all leaves of some open interval E ∋ t₀ in I. The proposition is (setting) → (Jet0 ∧ ∃n ¬Jet n) → Continues.

**`FiniteOrderCommonLine`.** In the same setting, with the *left* side known (Z = R for t < t₀) and the same jet hypothesis, there is δ > 0
such that:

- (t₀−δ, t₀+δ) ⊆ I;
- no leaf with 0 < |t−t₀| < δ has constant strength;
- |B|² is Φ-invariant on {x ∈ V : |s(x) − t₀| < δ};
- Z − R vanishes to infinite order on the leaf t₀.

**Junk.** None (as in 1.5 and 2.2).

**Satisfiable, and not trivial.**

- The antecedent is the conjunction of three closed target theorems. It can be "met" only by proving them.
- The implication is trivially true if any of the three is false, or if the frontier theorem is true outright. Otherwise it is a genuine
  reduction.
- `FiniteOrderFrontier`'s own hypotheses are satisfiable, as the CommonLine witness shows (3.6).

**Notes for comparison.**

- CommonLine treats only the left side (`Iio`), while the frontier allows either side. The reduction must reflect s ↦ −s, X_t ↦ X_{−t},
  I ↦ −I. I checked that every definition used is invariant under this reflection:
  - the c-coefficients change sign but stay constant;
  - jets change by (−1)^j, so u-independence is preserved;
  - regular label, band, family translation, MatchesRotationOn and Continues all transfer.
- `FrontierSetting` supplies no Ψ, A, a, orbit/orientation conditions, field or volume invariance, and so on. The reduction must build an
  `IsoJoin` and prove `Valid` from the setting plus CommonLine's output. I sketched that the needed invariances follow (√g ∝ 1/|B|² is
  invariant under the phase-preserving translation, and all joint charts are GL₂(ℤ)-affinely related), so this looks feasible, but it is
  real proof work.

---

## 3. Witnesses

### Background: whether a `Vacuum m` exists

A `Vacuum m` must be an axisymmetric, curl-free (p = 0) field B with:

- K = R the rigid rotation and Φ = Rot, which is free on a shell V that avoids the axis;
- s = Ψ, with ∇s = B × R and ⟨B,R⟩ ≡ m;
- an isodynamic flux torus S = {s = 0} with |B| = 1, while every other leaf has nonconstant |B|.

I checked the consistency of the decomposition: |B|²R = mB + (B × R) × B. Joint charts are Boozer coordinates, which exist here, and
the orbit and orientation conditions hold because joint charts are GL₂(ℤ)-affinely related.

- **m = 0.** B is poloidal: B = ∇ψ × ∇ϕ with Δ*ψ = 0, like the field of a toroidal current filament, with closed poloidal field lines.
- **m = 1.** B = ∇ϕ + B_pol.
- In both cases the isodynamic leaf is a Cauchy problem for Δ*ψ = 0 with ψ = const and ∂_nψ prescribed (ρ, respectively √(ρ²−1)) on an
  analytic curve. Cauchy–Kovalevskaya solves it locally, and generic data make the nearby leaves non-isodynamic, give order-1 non-constancy,
  and give ¬Jet 1.

So the witnesses look **satisfiable**. However, a Lean proof needs an explicit or constructed example, which is not elementary. Whether they
are proved is for the mechanical phase.

### 3.1 `IsodynamicZeroPairingJoin_witness`

The statement is: ∃ d, `Vacuum 0`, I is a band interval of itself, and t₀ ∈ I.

- `Vacuum 0` gives `Valid` and A(t₀) = 0. D = I is a valid choice of D.
- Every hypothesis of 2.1 is exercised. The last two conjuncts are redundant given `Valid` (harmless).

### 3.2 `IsodynamicNonzeroPairingJoin_witness`

The statement is: ∃ d, X such that:

- `Vacuum 1` (so A(t₀) = 1 ≠ 0);
- I is a band interval and t₀ ∈ I;
- `IsFamilyTranslation` holds with (M,N) = (1,0), i.e. K = ∂_φX_t;
- Jet 0 holds and ¬Jet 1.

Every hypothesis of 2.2 is exercised: ¬Jet 1 gives "∃ n, ¬Jet n". Jet 0 is extra and redundant.

### 3.3 `IsodynamicJoinFixedModes_witness`

The statement is: ∃ d, U such that `Vacuum 1`, Ψ ≡ 0 on S, and (α ≡ 1, U) is adapted.

This exercises `Valid`, A(t₀) ≠ 0, `Center` and `Adapted`, which are all the hypotheses of 2.3. With α ≡ 1, `actual` reads 1 = A = 1.

### 3.4 `IsodynamicJoinInputs_witness`

The statement is: for m ∈ {0, 1}, ∃ d with `Vacuum m` and Ψ ≡ 0 on S. Since Ψ = s and t₀ = 0, the `Center` part is automatic.

This exercises `Valid` and `Center` in **both** pairing cases.

### 3.5 `IsodynamicJoinTests_witness`

The statement is: ∃ d, U, Y such that:

- `Vacuum 1`, Ψ ≡ 0 on S, and (α ≡ 1, U) is adapted;
- Y is a joint chart of S with `HasAngularOrbit Φ K Y 1 0 1` (K = ∂_φY);
- `Jets 1` holds;
- `ExactOrder 1 1` holds.

This exercises every hypothesis of 2.5:

- `Core` comes from `Vacuum`, and `Orbit` from Y.
- a(t₀) = 1, and α(c) = 1 ≠ 0.
- `Jets` holds in the Vacuum, where m̄ = s and B = B* exactly.
- `ExactOrder 1` requires the normal derivative of |B|² to be nonconstant on S.

### 3.6 `FiniteOrderFrontier_of_witness`, together with the imported `FiniteOrderCommonLine_witness`

**`FiniteOrderCommonLine_witness`.** ∃ data with:

- `FrontierSetting` with p ≡ 0 and t₀ = 0;
- Z = R on the left leaves;
- ⟨B,Z⟩ = 0 on V and |B|² = 1 on leaf 0;
- Jet 0 holds and ¬Jet 1.

This exercises every hypothesis of CommonLine, and hence of the frontier through its left branch of `known`.

**`FiniteOrderFrontier_of_witness`.** This is (CommonLine ∧ ZeroPairingJoin ∧ NonzeroPairingJoin) ∧ CommonLine_witness.

**Flag.** This "witness" *contains the three target theorems as a conjunct*. It shows the antecedent of the reduction is satisfiable only by
asserting it, so it is at least as hard as those three theorems and cannot be proved independently of them. The second conjunct is the
meaningful part: it shows the frontier's hypotheses are satisfiable. The compare phase should check whether this design is intended or
allowed for reductions.

---

## 4. Points to carry into the compare phase

1. The zero-pairing join (2.1) is unconditional given `Valid`: it has no finite-order or family-translation hypothesis. The nonzero join (2.2)
   requires both. Check against the source.
2. FixedModes (2.3):
   - exponent 3/2 − τ for every τ > 0;
   - one-sided slabs measured in m̄;
   - amplitude = sup |K−R| on the slab;
   - five specific quantities: y, ⟨v,N⟩, ⟨v,E⟩/ρ, D_P⟨v,N⟩ and h;
   - every fixed n ≠ 0, with constants depending on n;
   - rigid rotation orbits, not Φ orbits;
   - "∀ adapted (α, U)".

   Check each of these.
3. Inputs (2.4):
   - k = 1 versus k = 2 classes;
   - JetBounds for **all** derivative orders;
   - rapid decay ε^∞;
   - the exact error formulas (errT with the factor 1/(2b), errD = −ℓ·errT, and so on);
   - the strain formula, whose h·dm̄ term is not symmetrised;
   - cone length ε/4;
   - three tautological clauses.
4. Tests (2.5):
   - the transcription of every coefficient in 1.10 against the source's formulas. Signs: B₀ = −ρ⁻², c = −ℓ, ci = −bρ, the doubled "− m" in Ce;
   - the observation recursion;
   - "Visible" (non-flat along the T/X frame) as the reading of "the tests do not vanish identically";
   - the hypotheses `Core` + `Orbit` rather than `Valid`.
5. The reduction (2.6):
   - CommonLine is left-sided only;
   - the reflection is needed;
   - the reduction must construct an `IsoJoin`;
   - the witness contains the main theorems.
6. Smoothness is C^∞, not analytic, everywhere. The fibre condition makes every joint chart exactly 2π×2π-periodic and injective on the torus.
7. Every witness depends on the existence of `Vacuum 0` and `Vacuum 1` examples: axisymmetric vacuum fields with an exactly isodynamic flux
   torus. They are plausible but not elementary. Check in the mechanical phase whether the witnesses are proved or only stated, and what the
   brief allowed.
