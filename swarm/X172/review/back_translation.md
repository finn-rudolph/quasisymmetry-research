# X172 blind back-translation

Time: 2026-12-14 01:47:05 EST (supplied in the referee prompt; this session has no shell, so `date` was not run).

Read before writing this: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, `swarm/X172/review/blind/FILES.txt`, the 16
Lean files of the blind packet, and Mathlib source for the notions listed in §0. Nothing else: not the source, not
`result.md`, not `lean/statements/*.md`, not `rules/COMMON.md` or `lean/README.md` (the prompt said to read nothing
else yet). Lean was not run in this phase. Everything below about truth or plausibility is hand reasoning.

Targets: `AngularDefect`, `JointBoozerAtlas`, `RegularAngularAction` and their three `_witness` propositions.
All six are `def … : Prop`, i.e. stated, not proved.

---

## 0. Mathlib notions, as read in the source

| Notion | Meaning | Off-domain / junk |
|---|---|---|
| `E3 = EuclideanSpace ℝ (Fin 3)` | ℝ³ with the L² norm and dot product; `x 0, x 1, x 2` are coordinates | none |
| `∞` under `open scoped ContDiff` | `((⊤ : ℕ∞) : WithTop ℕ∞)`: C^∞, **not** analytic (`ω` is the analytic one). Every file using `∞` opens the scope | none |
| `ContDiffOn ℝ ∞ f S` | `ContDiffWithinAt` at each point of `S`; on an open `S` this is ordinary smoothness on `S` | says nothing off `S` |
| `ContDiff ℝ 1 X` | globally C¹ | none |
| `fderiv ℝ f x` | Fréchet derivative | `0` if `f` is not differentiable at `x` |
| `deriv γ t` | `fderiv` applied to `1` | `0` if not differentiable |
| `gradient f x` | `(toDual).symm (fderiv ℝ f x)` | `0` if not differentiable |
| `HasDerivAt` | genuine derivative, no junk | none |
| `crossProduct a b` | `![a1 b2 − a2 b1, a2 b0 − a0 b2, a0 b1 − a1 b0]`, the usual right-handed cross product | none |
| `VectorField.lieBracket ℝ V W x` | `DW(x)(V x) − DV(x)(W x)` | built on `fderiv`, so junk `0` terms if not differentiable |
| `LinearMap.det` | basis-independent determinant | `1` if no finite basis; E3 has one, so not triggered |
| `∫ v in a..b, f v` | `∫_{(a,b]} − ∫_{(b,a]}`, Bochner, Lebesgue | `0` if not integrable |
| `Function.Periodic f c` | `∀ x, f (x + c) = f x` | none |
| `IsConnected` | nonempty and preconnected | none |
| `Set.OrdConnected I` | `x, y ∈ I ⇒ [x, y] ⊆ I` | none |
| `Nat.Coprime M.natAbs N.natAbs` | `gcd(|M|, |N|) = 1`; allows `(±1, 0)`, `(0, ±1)`, forbids `(0, 0)` | none |
| `IsUnit L.det`, `L : Matrix (Fin 2) (Fin 2) ℤ` | `det L = ±1` | none |
| `x / y` in ℝ | | `x / 0 = 0` |
| `!₂[a, b, c]` | `WithLp.toLp 2 ![a, b, c]`, the vector `(a, b, c) ∈ E3` | none |
| `EuclideanSpace.single j 1` | the `j`-th standard basis vector | none |

---

## 1. Project definitions, unfolded

Notation used below: `β` is the 1-form `w ↦ B·w`; `J = curl B`; `μ = J·B/|B|²`; on a leaf, `σ(v, w) =
∇s·(v × w)/|∇s|²` is the leaf area form with `dx³ = ds ∧ σ`; `α = σ(B, ·)`.

### Space
- `cross v w` = `v × w`.
- `partialDeriv F x j i` = `(DF(x) e_j)_i = ∂_j F_i (x)`.
- `curl F x` = `(∂₁F₂ − ∂₂F₁, ∂₂F₀ − ∂₀F₂, ∂₀F₁ − ∂₁F₀)`, the standard curl. `divergence F x` = `Σ_i ∂_i F_i`.

### Curves
- `IsClosedCurve γ L`: `L > 0`; `γ : ℝ → ℝ³` is `L`-periodic, C¹, injective on `[0, L)`, `γ' ≠ 0` everywhere.
  So `L` is the minimal period and the range is a C¹ embedded circle.
- `IsMagneticAxis U Γ B`: `Γ ⊆ U` and `Γ` is the range of a closed curve with `γ'(t) = B(γ(t))` for all `t`. A
  closed field line, parametrised by flow time. Forces `B ≠ 0` on `Γ`.

### Equilibrium
- `IsEquilibrium U B p`: `U` open; `B`, `p` C^∞ on `U`; `B ≠ 0` on `U`; `div B = 0` on `U`;
  `(curl B) × B = ∇p` on `U`. That is `J × B = ∇p`, `J = curl B`, `μ₀ = 1`.
- `ForceFreeProfileOn`: not used by any target.

### LeafAngles
- `SameAngle u v`: `u − v ∈ 2πℤ`.
- `HasBoozerCoefficients B s X v b c`: for every `u ∈ ℝ²`, with `x = X(u)`, `w = DX(u)v`:
  `B(x)·w = b` and `∇s(x)·(B(x) × w)/|∇s(x)|² = c`. So `β(∂_v X) = b` and `α(∂_v X) = c`, both constant over the
  whole chart.
- `IsJointChart S B s X`, `X : ℝ² → ℝ³`:
  1. `X` globally C¹ (only C¹);
  2. `range X = S`;
  3. `X(u) = X(v) ⇔ u₁ − v₁ ∈ 2πℤ ∧ u₂ − v₂ ∈ 2πℤ`, so `X` descends to a bijection `(ℝ/2πℤ)² → S`;
  4. `DX(u)` injective for every `u`;
  5. there are four reals `bθ, bφ, cθ, cφ` with `β(∂₁X) = bθ`, `α(∂₁X) = cθ`, `β(∂₂X) = bφ`, `α(∂₂X) = cφ`
     everywhere.

  In words: `S` is a C¹ embedded torus with angles `(θ, φ) = (u₁, u₂)` in which both `β|_S` and `α` have constant
  coefficients. In standard Boozer notation `B = ∇ψ × ∇θ + ι ∇φ × ∇ψ = G∇φ + I∇θ + …` this gives `bθ = I`,
  `bφ = G`, `cθ = −ψ'(s)`, `cφ = ι ψ'(s)`: exactly Boozer angles on the leaf. No orientation convention and no
  poloidal/toroidal distinction is imposed.
- `HasPrimitivePhase B X M N b`: `gcd(|M|, |N|) = 1`; `b : ℝ → ℝ` is 2π-periodic; `b` is not constant
  (`∃ u v, b u ≠ b v`); `|B(X(u))| = b(M u₁ − N u₂)` for all `u`. No regularity is asked of `b`; it is determined
  by `|B|∘X` anyway.
- `IsPrimitiveRepresentation S B s X M N b` = `IsJointChart S B s X ∧ HasPrimitivePhase B X M N b`.

### Filling
- `solidCover` = `{(u₁, u₂, u₃) : u₂² + u₃² < 1}` = `ℝ × (open unit disc)`.
- `IsOpenSolidTorus U`: there is `F : ℝ³ → ℝ³`, C^∞ on `solidCover`, `F(solidCover) = U`, `DF` bijective at every
  point of `solidCover`, and for `u, v ∈ solidCover`: `F u = F v ⇔ (u₂, u₃) = (v₂, v₃) ∧ u₁ − v₁ ∈ 2πℤ`. So `U`
  is diffeomorphic to `S¹ × D²`.
- `leaf V s t` = `{x ∈ V : s(x) = t}`. `inside U Γ s t` = `Γ ∪ {x ∈ U∖Γ : s(x) ≤ t}`.
- `IsRegularLabel V B p s I`: `V` open; `I ⊆ ℝ` open, order-connected, nonempty (an open interval, possibly
  unbounded); `s(V) = I` exactly; `s` C^∞ on `V`; `∇s ≠ 0` on `V`; `B·∇s = 0` on `V`; for each `t ∈ I` the leaf
  is compact and connected (hence nonempty); `p` is constant on each leaf.
- `IsAngularFilling U Γ B p s I`: `U` an open solid torus; `(B, p)` an equilibrium on `U` (so `B ≠ 0` on all of
  `U`, axis included); `Γ` a magnetic axis in `U`; `s` a regular label on `U∖Γ` with values `I`; for every
  `t ∈ I`, `inside(t)` is compact and `Γ ⊆ interior(inside(t))`; for every open `W ⊇ Γ` some `t ∈ I` has
  `inside(t) ⊆ W`; every leaf of `U∖Γ` has a primitive representation. `s` is never evaluated on `Γ`. The last two
  set conditions say `s` is small near the axis and sublevel sets shrink onto it; nothing says `inf I` is finite.

### RegularBand
- `IsRegularBand V B p s I` = `IsEquilibrium V B p ∧ IsRegularLabel V B p s I`.
- `HasJointCharts V B s I`: every leaf `t ∈ I` has some joint chart.
- `HasAngularLeaves V B s I`: every leaf `t ∈ I` has some primitive representation `(X, M, N, b)`; all four may
  depend on `t`.
- `IsBandInterval I D`: `D ⊆ I`, `D` open, order-connected, nonempty.
- `IsJointFamily V B s D X`, `X : ℝ → ℝ² → ℝ³`: `(t, u) ↦ X_t(u)` is C^∞ on `D × ℝ²`, and for each `t ∈ D`,
  `X_t` is a joint chart of leaf `t`. `X_t` for `t ∉ D` is unconstrained.
- `changeAngles L d u` = `L u + d` with `L ∈ M₂(ℤ)` acting by `(L₀₀u₁ + L₀₁u₂, L₁₀u₁ + L₁₁u₂)`.
- `HasJointAtlas V B s I`, three clauses:
  - `local_family`: every `t ∈ I` lies in a sub-interval `D` of `I` carrying a joint family;
  - `leaf_change`: for `t ∈ I`, any two joint charts `X, Y` of leaf `t` satisfy `Y(u) = X(L u + d)` for some
    `L ∈ GL₂(ℤ)` and `d ∈ ℝ²`;
  - `family_change`: for every sub-interval `D` and any two joint families `X, Y` on `D` there is one
    `L ∈ GL₂(ℤ)` for all of `D`, and every `t ∈ D` has a sub-interval `W ∋ t` of `D` and a C^∞ `d : W → ℝ²` with
    `Y_r(u) = X_r(L u + d(r))` for `r ∈ W`.
- `HasFamilyPhase B D X M N`: for each `t ∈ D` some `b_t` with `HasPrimitivePhase B X_t M N b_t`. `M, N` are
  fixed along `D`; `b` may depend on `t`.
- `HasFixedPhaseLine V B s I`: for every sub-interval `D` and joint family `X` on `D` there are integers `M, N`
  with `HasFamilyPhase B D X M N`, and for every `t ∈ D` any primitive phase `(m, n, b)` of `X_t` has
  `(m, n) = (M, N)` or `(m, n) = (−M, −N)`.

### AngularAction
- `strengthSq B x` = `|B(x)|²`. `angularPairing B K x` = `B(x)·K(x)`.
- `IsFreeCircleAction V Φ K`, `Φ : ℝ → ℝ³ → ℝ³`: `(v, x) ↦ Φ_v(x)` C^∞ on `ℝ × V`; `K` C^∞ on `V`; `K ≠ 0` on
  `V`; `Φ_v(V) = V`; `Φ_0 = id` on `V`; `Φ_{v+w}(x) = Φ_v(Φ_w(x))` on `V`; for `x ∈ V`,
  `Φ_v(x) = x ⇔ v ∈ 2πℤ`; `d/dw Φ_w(x)|_{w=v} = K(Φ_v(x))`. A free action of `ℝ/2πℤ` on `V` with generator `K`.
- `IsActionPrimitive V B K Ψ`: `Ψ` C^∞ on `V`, `∇Ψ = B × K` on `V`.
- `HasRadialPrimitive V s I Ψ a`: some `ψ : ℝ → ℝ`, C^∞ on `I`, `ψ'(t) = a(t)` on `I`, `Ψ = ψ∘s` on `V`.
- `HasAngularOrbit Φ K X M N ε`: with `k = ε·(N, M) ∈ ℝ²`, for all `u`: `K(X(u)) = DX(u)k` and
  `Φ_v(X(u)) = X(u + v k)` for all `v`. The action is the translation `θ ↦ θ + εNv`, `φ ↦ φ + εMv`, which fixes
  the phase `Mθ − Nφ`.
- `IsRegularAngularAction V B s I Φ K Ψ A a`, 20 fields:
  - `action`: free circle action on `V` with generator `K`;
  - `orbit`: for every `t ∈ I` and **every** primitive representation `(X, M, N, b)` of leaf `t` there is
    `ε = ±1` with `HasAngularOrbit Φ K X M N ε`;
  - `orientation`: for every sub-interval `D`, joint family `X` on `D` and `(M, N)` with
    `HasFamilyPhase B D X M N`, one `ε = ±1` works for all `t ∈ D`;
  - on `V`, for all `v`: `s∘Φ_v = s`; `|B|²∘Φ_v = |B|²`; `DΦ_v(x)B(x) = B(Φ_v x)`; `det DΦ_v(x) = 1`;
  - on `V`: `ds(K) = 0`; `d|B|²(K) = 0`; `[K, B] = 0`; `div K = 0`;
  - `A`, `a` C^∞ on `I`; for every `t ∈ I`, `A(t) ≠ 0` or `a(t) ≠ 0`;
  - `Ψ` C^∞ on `V` with `∇Ψ = B × K`; `Ψ = ψ∘s` with `ψ' = a`;
  - on `V`: `B·K = A(s)`; `∇Ψ = a(s)∇s`; `|B|² K = A(s) B + a(s) ∇s × B`.

  In Boozer notation `A = ε(N I + M G)` and `a = ε ψ'(Mι − N)`; `a(t) = 0` is the resonance `ι = N/M`, where
  `B ∥ K` on the leaf.
- `IsExtendedAngularAction U Γ B s I Φ K Ψ A a`: regular angular action on `U∖Γ`; **and** `Φ, K` a free circle
  action on all of `U` (so `K ≠ 0` on `Γ`, and `Γ` is one orbit of exact period 2π); **and** `Ψ` C^∞ on `U` with
  `∇Ψ = B × K` on `U`.

### ActionAverage
- `parallelCurrentCoeff B x` = `μ(x) = (curl B·B)/|B|²`.
- `actionMean Φ f x` = `⟨f⟩(x) = (1/2π) ∫₀^{2π} f(Φ_v x) dv`.
- `meanMagneticForm B Φ x w` = `(1/2π) ∫₀^{2π} B(Φ_v x)·DΦ_v(x)w dv` = the action average of `(Φ_v^*β)_x(w)`.
- `lieMagneticForm B K x w` = `(DB(x)K(x))·w + B(x)·(DK(x)w)` = `(L_K β)_x(w)`.
- `currentDefect B Φ x` = `δ(x) = ⟨μ⟩(x) − μ(x)`. Sign: mean minus pointwise.
- `defectPotential B Φ x` = `Λ(x) = −(1/2π) ∫₀^{2π} v δ(Φ_v x) dv`. (`-(∫…)/(2π)`; either parse of the unary
  minus gives the same number.)
- `labelDefect B s Φ a x` = `a(s(x)) δ(x)`.
- `HasAngularIdentities V B p Φ K Ψ`:
  - `⟨μ⟩`, `δ`, `Λ` are C^∞ on `V`, and for each fixed `w`, `x ↦ ⟨Φ^*β⟩_x(w)` is C^∞ on `V`;
  - `averaged`: `d(B·K) + (B·K/|B|²) dp + ⟨μ⟩ dΨ = 0` on `V` (as 1-forms, tested on every `w`);
  - `lie_eq`: `L_K β = −δ dΨ` on `V`;
  - `defect_transport`: `dδ(B) = 0`; `defect_mean`: `⟨δ⟩ = 0`;
  - `potential_deriv`: `dΛ(K) = −δ`; `potential_transport`: `dΛ(B) = 0`; `potential_mean`: `⟨Λ⟩ = 0`;
  - `fluctuation`: `β − ⟨Φ^*β⟩ = Λ dΨ` on `V`.
- `HasRegularDefect V B p s Φ K Ψ a`: `HasAngularIdentities V B p Φ K Ψ`; `a(s)δ` C^∞ on `V`;
  `L_K β = −a(s) δ ds`; `d(a(s)δ)(B) = 0`; and `zero_speed`: at any `x ∈ V` with `a(s(x)) = 0`:
  `d(B·K)_x = 0`, `dp_x = 0`, `δ(x) = 0`.

### Rotation, FillingExamples (used by witnesses only)
- `rotateVector e v y` = `cos v·y + sin v·(e × y) + (1 − cos v)(y·e)e`, Rodrigues' rotation by angle `v` about
  the unit vector `e`. `rotatePoint o e v x` = `o + rotateVector e v (x − o)`. `IsAxisCircle`,
  `IsRotationSymmetry`: not used by any target.
- With `q = x₀² + x₁² = R²`, `z = x₂`: `s = (q − 1)² + q z²`; `U = {s < 1/4}`; `Γ = {q = 1, z = 0}` (unit circle);
  `I = (0, 1/4)`; `north = e_z`.
- `resonant` = `(−x₁/q, x₀/q, 0)` = `∇φ` = `e_φ/R` (toroidal vacuum field).
- `varying` = `∇φ + ∇s × ∇φ`. I checked the components: `∇s × ∇φ = (−2x₀z, −2x₁z, 4(q − 1) + 2z²)`.
- `pressure p₀` = `p₀ − 10 s`.
- `rotatePoint 0 north v` = rotation by `v` about the z-axis; `cross north` = `x ↦ e_z × x = (−x₁, x₀, 0) = R e_φ`.

---

## 2. The statements

### 2.1 `JointBoozerAtlas`

> For all `V ⊆ ℝ³`, `B`, `p`, `s`, `I`: if `(B, p)` is a smooth nonvanishing MHD equilibrium on the open set `V`,
> `s` is a smooth label on `V` with `∇s ≠ 0`, `B·∇s = 0`, `s(V) = I` an open interval, compact connected leaves
> and `p` constant on leaves, and every leaf has a joint Boozer chart, then:
>
> (a) joint charts come in smooth local families around every leaf; two joint charts of one leaf differ by
> `u ↦ Lu + d`, `L ∈ GL₂(ℤ)`, `d ∈ ℝ²`; two joint families over a sub-interval `D` differ by one fixed
> `L ∈ GL₂(ℤ)` and a locally smooth shift `d(t)`;
>
> (b) if moreover every leaf has a chart in which `|B| = b(Mθ − Nφ)` with coprime `(M, N)` and nonconstant
> 2π-periodic `b`, then along every smooth joint family over every sub-interval `D` one pair `(M, N)` serves all
> `t ∈ D`, and for each `t ∈ D` it is the only possible pair for the chart `X_t` up to overall sign.

Shape: `IsRegularBand → HasJointCharts → (HasJointAtlas ∧ (HasAngularLeaves → HasFixedPhaseLine))`. `p` enters
only through `IsRegularBand`.

### 2.2 `JointBoozerAtlas_witness`

> For every `p₀`: on `V = U∖Γ = {0 < s < 1/4}`, the field `∇φ` with constant pressure `p₀`, label `s` and
> `I = (0, 1/4)` is a regular band, has joint charts and angular leaves; and there is a smooth joint family `X`
> over all of `I` such that for every `t ∈ I` there is one `b` with: for **every** integer `m`, the sheared chart
> `(θ, φ) ↦ X_t(θ − mφ, φ)` is a primitive representation with `(M, N) = (1, m)` and that same `b`.

So it also records that on one leaf every pair `(1, m)` is realised by some chart: `(M, N)` is chart-relative.

### 2.3 `RegularAngularAction`

> For all `V, B, p, s, I`: if `(V, B, p, s, I)` is a regular band and every leaf has a primitive representation,
> then there exist `Φ, K, Ψ, A, a` with `IsRegularAngularAction V B s I Φ K Ψ A a`, and for every real `C` the
> reversed data `(v ↦ Φ_{−v}, −K, C − Ψ, −A, −a)` is again a regular angular action.

Existence only. No uniqueness is asserted.

### 2.4 `RegularAngularAction_witness`

> For every `p₀`: on `V = U∖Γ`, the purely poloidal field `P = varying − resonant = ∇s × ∇φ` with pressure
> `p₀ − 10s` is a regular band with angular leaves, `∇p ≠ 0` everywhere on `V`, and
> `(Φ, K, Ψ, A, a) = (rotation about the z-axis, e_z × x, −s, 0, −1)` is a regular angular action.

This is the `A ≡ 0` case (`B ⊥ K`). `P` vanishes on `Γ`, so only the punctured band is claimed.

### 2.5 `AngularDefect`

Conjunction of two universally quantified claims.

> **Part 1 (regular band).** For all `V, B, p, s, I`: regular band, angular leaves; for all `Φ, K, Ψ, A, a` with
> `IsRegularAngularAction V B s I Φ K Ψ A a`: `HasRegularDefect V B p s Φ K Ψ a`. That is, on `V`: `⟨μ⟩`,
> `⟨Φ^*β⟩(w)`, `δ`, `Λ`, `a(s)δ` are smooth;
> `d(B·K) + (B·K/|B|²)dp + ⟨μ⟩dΨ = 0`; `L_Kβ = −δ dΨ = −a(s)δ ds`; `B·∇δ = 0`, `⟨δ⟩ = 0`; `K·∇Λ = −δ`,
> `B·∇Λ = 0`, `⟨Λ⟩ = 0`; `β − ⟨Φ^*β⟩ = Λ dΨ`; `B·∇(a(s)δ) = 0`; and wherever `a(s(x)) = 0`: `d(B·K) = 0`,
> `dp = 0`, `δ = 0` at `x`.
>
> **Part 2 (filling).** For all `U, Γ, B, p, s, I` with `IsAngularFilling`, and all `Φ, K, Ψ, A, a` with
> `IsExtendedAngularAction U Γ B s I Φ K Ψ A a`: `HasAngularIdentities U B p Φ K Ψ` on all of `U`, axis included,
> and `δ = 0`, `Λ = 0` at every point of `Γ`.

`A` is quantified but does not occur in either conclusion; it enters only through the hypothesis. Part 2 has no
`a(s)δ` clauses, since `s` is not used on `Γ`.

### 2.6 `AngularDefect_witness`

> For every `p₀`:
> 1. `(U, Γ, ∇φ, p ≡ p₀, s, I)` is an angular filling, with extended angular action
>    `(rotation, e_z × x, Ψ ≡ 0, A ≡ 1, a ≡ 0)`;
> 2. `(U, Γ, ∇φ + ∇s × ∇φ, p₀ − 10s, s, I)` is an angular filling, with extended angular action
>    `(rotation, e_z × x, Ψ = −s, A ≡ 1, a ≡ −1)`;
> 3. `∇(p₀ − 10s) ≠ 0` on `U∖Γ`;
> 4. on every leaf `t ∈ I` of the second field, `μ` takes two different values.

Case 1 is `a ≡ 0` (zero phase speed everywhere). Case 2 has `a ≠ 0`, `∇p ≠ 0`, `μ` not a leaf function.

---

## 3. Junk values

| Where | Junk that could enter | Excluded? |
|---|---|---|
| `curl B`, `divergence B`, `∇p` in `IsEquilibrium` | `fderiv = 0` at non-differentiable points | Yes: evaluated at `x ∈ U`, `U` open, `B, p` smooth on `U` |
| `∇s` in `regular`, `tangent`, Boozer coefficients, `speed`, `decomposition` | `gradient = 0` | Yes: `x ∈ V` open, `s` smooth on `V`; chart points lie in the leaf `⊆ V` by `range_eq` |
| `/ ‖∇s‖²` in `HasBoozerCoefficients` | division by zero gives `0` | Yes wherever a target uses it: the leaf is always a leaf of a regular label with `t ∈ I`, so `∇s ≠ 0`. `IsJointChart` alone does not exclude it |
| `/ strengthSq` in `μ` and in `averaged` | division by zero | Yes: `B ≠ 0` on `V` (resp. `U`); `Φ_v x ∈ V` by `image_eq` |
| `DX(u)` in charts | `fderiv = 0` | Yes: `X` is C¹ |
| `fderiv ℝ (Φ v) x`, `lieBracket`, `divergence K`, `fderiv Ψ`, `fderiv (B·K)`, `fderiv δ`, `fderiv Λ` | `fderiv = 0` | Yes: all at `x ∈ V` (or `U`) open, the functions smooth there. Openness of `V` comes from `IsRegularBand`; `IsFreeCircleAction` alone does not ask for it |
| interval integrals in `⟨·⟩`, `⟨Φ^*β⟩`, `Λ` | `0` if not integrable | Yes: for `x ∈ V` the integrands are continuous in `v` on `[0, 2π]` (joint smoothness of `Φ` on `ℝ × V`, `Φ_v x ∈ V`) |
| `LinearMap.det` | `1` without a finite basis | Not triggered on E3 |
| `resonant` at `q = 0` | `x/0 = 0` | `U` has `q ≥ 1/2`. In `varying − resonant` the junk terms cancel identically, so the difference is `∇s × ∇φ` everywhere |
| `Φ, K, Ψ, A, a, X_t, s` off their sets (`V`, `I`, `D`) | arbitrary | Never constrained and never used off the set. In `RegularAngularAction` the existential is therefore free off `V` and `I`; harmless |
| `b` in `HasPrimitivePhase` | no regularity required | Harmless: `b` is determined by `|B|∘X` when `(M, N) ≠ (0, 0)` |
| `leaf V s t` for `t ∉ I` | empty or arbitrary | Only `t ∈ I` is ever used |

I found no place where a junk value can make a hypothesis or conclusion silently true.

---

## 4. Quantifiers and parsing

- `IsOpenSolidTorus`: `F u = F v ↔ (u.2 = v.2 ∧ SameAngle u.1 v.1)`, quantified over `u, v ∈ solidCover`. Correct.
- `HasBoozerCoefficients`: `inner … / ‖∇s‖ ^ 2` is `(∇s·(B × w)) / (‖∇s‖²)`. One pair `(b, c)` for all `u`.
- `IsJointChart.coefficients`: the four constants are existential per chart, so per leaf.
- `HasAngularLeaves`: `∀ t ∈ I, ∃ X M N b`. `(M, N)` is not assumed constant in `t`; that is the conclusion of
  `HasFixedPhaseLine`.
- `HasJointAtlas.family_change`: `∃ L` is outside `∀ t ∈ D`; `∃ W, ∃ d` inside. One `L` per pair of families.
- `HasFixedPhaseLine`: `∀ D, ∀ X, ∃ M N, (HasFamilyPhase …) ∧ ∀ t ∈ D, ∀ m n b, … → ±`. Scope correct.
- `IsRegularAngularAction.orbit`: universal over all primitive representations; `ε` existential per
  representation. `orientation`: `ε` chosen before `t`.
- `no_common_zero`: pointwise in `t ∈ I`.
- `RegularAngularAction`: `∃ Φ K Ψ A a, (…) ∧ ∀ C, (…)`. `-K`, `-A`, `-a` are pointwise negation.
- `AngularDefect` part 2: `HasAngularIdentities U … ∧ ∀ x ∈ Γ, (δ x = 0 ∧ Λ x = 0)`.
- Witnesses: one outer `∀ p₀`, then a plain conjunction. In `JointBoozerAtlas_witness`, `∃ b` is outside `∀ m`.

---

## 5. Consistency, nonvacuity, triviality (hand checks)

### Hypotheses can be met
The three witnesses, if true, instantiate every hypothesis. I checked the following by hand.

- `U` is an open solid torus: in the `(q, z)` half-plane `s` has the single critical point `(1, 0)`, a
  nondegenerate minimum with `s = 0`; `s → 1` as `q → 0`; so `{s < 1/4}` is a disc, away from the z-axis
  (`q ∈ (1/2, 3/2)`). `∇s ≠ 0` on `U∖Γ`. Leaves `{s = t}`, `0 < t < 1/4`, are compact tori. `inside(t) = {s ≤ t}`.
- `∇φ`: curl-free, divergence-free, nonvanishing on `U`, tangent to leaves, equals `γ'` on the unit circle
  `γ(t) = (cos t, sin t, 0)`. `B·K = 1`, `B × K = 0`. On a leaf, with `φ` the toroidal angle and `θ` a suitably
  normalised poloidal parameter: `bθ = 0`, `bφ = 1`, `cφ = 0`, `cθ` constant; `|B| = 1/R` is a nonconstant
  function of `θ`, so `(M, N) = (1, 0)`. Shearing by `[[1, −m], [0, 1]] ∈ SL₂(ℤ)` gives `(1, m)` with the same
  `b`, as `JointBoozerAtlas_witness` says; `gcd(1, |m|) = 1` always.
- `∇φ + ∇s × ∇φ`: Grad–Shafranov with `F = 1`, `ψ = s`: `Δ*s = 10R²`, `J = −10R²∇φ`, `J × B = −10∇s =
  ∇(p₀ − 10s)`. So `pressure` matches. On `Γ` the field is `(−x₁, x₀, 0)`. `B·K = 1`, `B × K = −∇s`,
  `|B|² K = B − ∇s × B` (checked: both equal `(1 + |∇s|²)∇φ`). `μ = −10/|B|²`, `|B|² = (1 + |∇s|²)/q`, which
  takes the values `1/q + 16t` at the two points `z = 0`, `q = 1 ± √t` of leaf `t`: nonconstant, so clause 4 of
  the witness and the nonconstancy of `b` both hold.
- `∇s × ∇φ` on `U∖Γ`: nonvanishing there (`|P| = |∇s|/R`), zero on `Γ`; `J × P = −10∇s`; `P·K = 0`,
  `P × K = −∇s`, `|P|²K = −∇s × P`. `|P|²` on leaf `t` is `16t` at `z = 0` and `4t² + 4t` at `q = 1`; these differ
  for `t ∈ (0, 1/4)`, so `b` is nonconstant.
- Sign check of `averaged` on the second field: `0 + (1/|B|²)(−10 ds) + (−10/|B|²)(−ds) = 0`. Correct.

I did not find any clause of the three witnesses that looks false.

### Internal consistency of the structures
- `decomposition` is equivalent to `pairing` plus `B × K = a(s)∇s`, given `B·∇s = 0` and `B ≠ 0`. `speed` follows
  from `radial`. `tangent`, `strength_deriv`, `commute`, `solenoidal` are the infinitesimal forms of
  `label_invariant`, `strength_invariant`, `field_invariant`, `volume_invariant`. `K ≠ 0` follows from freeness.
  `orientation` follows from `action` + `orbit` by continuity of `K` on a connected `D`. So
  `IsRegularAngularAction` is redundant but not contradictory. As a hypothesis (in `AngularDefect`) the redundancy
  costs nothing; as a conclusion (in `RegularAngularAction`) it only makes the claim explicit.
- `HasAngularOrbit` with primitive `(N, M)` has exact period 2π, matching `free`. The translation direction
  preserves `Mθ − Nφ`, matching `strength_invariant`.
- Every clause of `HasAngularIdentities` and `HasRegularDefect` is mutually consistent, signs included. I derived
  them formally from the hypotheses:
  `L_Kβ = d(B·K) + (J × K)♭`, `J × K = μ dΨ + (B·K/|B|²) dp` (using `K·∇p = 0`); averaging
  `d/dv Φ_v^*β = Φ_v^* L_Kβ` over a period gives `averaged`, hence `lie_eq`; integrating gives `fluctuation`
  with exactly the stated `Λ`; `potential_deriv` and `potential_mean` hold for exactly that normalisation of
  `Λ`; `defect_transport` follows from `div J = 0` (`μ + p'A/(a|B|²)` is constant along `B` where `a ≠ 0`).
- `zero_speed` is a real consequence and uses two hypotheses: on a leaf with `a = 0`, `averaged` gives
  `A' + A p'/|B|² = 0` on the leaf; `A ≠ 0` there (`no_common_zero`) and `|B|` is nonconstant on the leaf
  (`HasPrimitivePhase`), so `p' = 0` and `A' = 0`; then `J ∥ B ∥ K` on the leaf gives `K·∇μ = 0`, so `δ = 0`.
  Without the nonconstancy of `b` this clause would be false.
- Part 2 on the axis: `Γ` is `Φ`-invariant and is a single orbit; `∇p = 0` on `Γ`; so `μ` is constant on `Γ`
  and `δ = Λ = 0` there. The identities extend from `U∖Γ` to `U` by continuity.

### Not trivially true, not trivially false
- No hypothesis set is contradictory (witnesses). No conclusion is a restatement of a hypothesis, with one
  exception below.
- `JointBoozerAtlas`: `leaf_change` and `family_change` are true by the standard rigidity argument (two closed,
  pointwise independent, constant-coefficient 1-forms `α`, `β`); `HasFixedPhaseLine` is true by nonconstancy of
  `b` plus continuity in `t`. Plausibly a true theorem with real content.
- `RegularAngularAction`: the first conjunct has real content (global smooth `K` and `Φ`, consistent sign over
  the interval). **The second conjunct is a formal consequence of the first**: every field of
  `IsRegularAngularAction` is visibly invariant under `(Φ_v, K, Ψ, A, a) ↦ (Φ_{−v}, −K, C − Ψ, −A, −a)` with
  `ε ↦ −ε`. It adds no mathematical strength; in particular it is not a uniqueness statement.
- `AngularDefect`: a true-looking computation theorem; nothing vacuous.

### Points that are not errors by themselves but must be compared with the source

1. **`HasJointCharts` looks redundant.** Under `IsRegularBand`, `α` and `β|_leaf` are closed (from `div B = 0`,
   `B·∇s = 0`, and `J·∇s = 0`, which follows from `J × B = ∇p` and `p` constant on leaves) and pointwise
   independent, so the dual frame commutes and every compact connected leaf already carries a joint chart. If the
   source proves existence of Boozer charts, the Lean statement assumes it instead.
2. **No uniqueness in `RegularAngularAction`.** Only existence, plus the trivial reversal closure. If the source
   says "unique up to orientation and an additive constant in `Ψ`", that is not stated here.
3. **`|B|` nonconstant on every leaf** is built into `HasPrimitivePhase`, hence into `HasAngularLeaves` and
   `IsAngularFilling`. Leaves with constant `|B|` are excluded by hypothesis. `zero_speed` needs it.
4. **`(M, N)` is chart-relative.** Joint charts carry no poloidal/toroidal or orientation convention; `(M, N)` is
   fixed only up to `GL₂(ℤ)` (the witness shows `(1, m)` for all `m`). `HasFixedPhaseLine` is per family.
5. **Phase convention** `Mθ − Nφ` with `θ = u₁`, `φ = u₂`; symmetry direction `ε(N, M)`.
6. **Sign and normalisation conventions:** `J × B = ∇p`; `∇Ψ = B × K`; `a = dΨ/ds`; `A = B·K`;
   `|B|²K = A B + a ∇s × B`; `δ = ⟨μ⟩ − μ`; `Λ = −(1/2π)∫₀^{2π} v δ∘Φ_v dv`; means over `[0, 2π]` divided by `2π`;
   `c = ∇s·(B × ∂X)/|∇s|²`.
7. **Regularity:** everything C^∞ (not analytic); a single joint chart is only C¹; families are C^∞ jointly;
   `b` has no regularity.
8. **Label:** `I` is any nonempty open interval, possibly unbounded; `s(V) = I` exactly; leaves compact and
   connected; `V` itself is not assumed connected or of any topology (it follows). In a filling, `s` is used only
   on `U∖Γ` and increases away from the axis.
9. **`B ≠ 0` on the whole solid torus** in a filling, and on the axis via `IsMagneticAxis`. Purely poloidal fields
   cannot be fillings; the third witness is accordingly a band only.
10. **`IsExtendedAngularAction` is a hypothesis, not a conclusion.** Freeness on `Γ` forces the orbits to wind
    exactly once along the axis and `K ∥ B` on `Γ`. `AngularDefect` does not claim that a regular action extends.
11. **Part 2 concludes only `HasAngularIdentities` on `U`**, not the `a(s)δ` clauses, plus `δ = Λ = 0` on `Γ`.
12. **Both `AngularDefect` witness cases have `δ ≡ 0` and `Λ ≡ 0`** (first: `μ ≡ 0`; second: `μ` axisymmetric and
    `Φ` the rotations). They test the hypotheses, the `a ≡ 0` and `a ≠ 0`, `∇p ≠ 0` regimes, and that `μ` is not a
    leaf function, but no stated instance has a nonzero defect. Likewise all three witnesses are axisymmetric
    with `(M, N) = (1, 0)` in the natural chart.
13. **Pressure may be constant.** `IsRegularLabel.pressure` allows `p' = 0`; the first witness uses it.
14. **Unused project definitions:** `ForceFreeProfileOn`, `IsAxisCircle`, `IsRotationSymmetry` appear in the
    packet only because their files are imported.
