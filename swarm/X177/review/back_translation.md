# X177 — blind back-translation (careful statement referee, phase 1)

Time: 2026-12-14 05:59:37 EST (as supplied in the referee prompt; this session has no shell, so `date` was not run by me).

Read for this document: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, `swarm/X177/review/blind/FILES.txt`, every file in
`swarm/X177/review/blind/QS/`, and Mathlib source under `lean-pressure/.lake/packages/mathlib/`.
Not read: the natural-language source, the lane's `result.md`, `lean/statements/*.md`, the unstripped Lean files,
and also `rules/COMMON.md` / `lean/README.md` (the prompt for this turn said to read nothing else). No Lean was run.

Targets: `RankOneCircle`, `RankOneDisk`, `TransverseKernelRigidity`, `BinormalMixedRigidity`, `BinormalSliceRigidity`
and their five `_witness` companions. All ten are `def … : Prop` (statements, no proofs in the packet).

Everything marked **[hand check]** is my own pencil computation, not a Lean fact.

---

## 0. Mathlib conventions relied on (source consulted where noted)

- `E3 = EuclideanSpace ℝ (Fin 3)`: ℝ³ with the Euclidean norm and inner product; coordinates `x 0, x 1, x 2`.
- `cross` = Mathlib `crossProduct` (`LinearAlgebra/CrossProduct.lean:47`):
  `(a₁b₂−a₂b₁, a₂b₀−a₀b₂, a₀b₁−a₁b₀)`, the usual right-handed product.
- `fderiv`, `deriv`: Fréchet / ordinary derivative, **0 where the function is not differentiable**.
  `gradient f x` = Riesz vector of `fderiv ℝ f x` (`Gradient/Basic.lean:83`), so also 0 off differentiability.
- `∞` under `open scoped ContDiff` is `((⊤ : ℕ∞) : WithTop ℕ∞)` (`ContDiff/FTaylorSeries.lean:120`): C^∞, not
  analytic (`ω` is the analytic level). `ContDiffOn … S` on a non-open `S` (here `[0, δ)`) is smoothness within `S`.
- `derivWithin f (Ici 0)`, `iteratedDerivWithin 2 f (Ici 0) 0`: one-sided (right) derivatives at 0; at interior points
  they equal ordinary derivatives when `f` is differentiable there (`IteratedDeriv/Defs.lean:113,186`).
- `iteratedDeriv n f x`: n-th ordinary derivative (junk 0 if the lower derivatives are not differentiable).
- `VectorField.lieBracket ℝ V W x = DW(x)·V(x) − DV(x)·W(x)` (`Calculus/VectorField.lean:58`). Only used as `= 0`.
- `MvPolynomial (Fin 2) (ℝ → ℝ)`: polynomials in two indeterminates with coefficients in the pointwise ring of
  functions of one real variable `l`. `homogeneousComponent m` = total-degree-`m` part
  (`RingTheory/MvPolynomial/Homogeneous.lean:535`). `pderiv i` = formal partial derivative.
- `∫ x in a..b, f x` (interval integral): 0 if `f` is not interval-integrable.
- `Function.Periodic f c`: `f (x + c) = f x` for all `x` (no minimality).
- Field junk: `0⁻¹ = 0`, `x / 0 = 0`; `Real.log 0 = 0`, `Real.log (−x) = Real.log x`
  (`SpecialFunctions/Log/Basic.lean:102,120`). ℕ-subtraction is truncated.
- `IsPreconnected J` for `J ⊆ ℝ`: `J` is an interval (possibly empty). `Set.OrdConnected` likewise.
- `Nat.Coprime 0 1` holds, `Nat.Coprime 0 0` does not: `(M, N)` coprime means a primitive integer vector.

---

## 1. Physical hypotheses (shared by `RankOneCircle`, `RankOneDisk` part 1, `BinormalSliceRigidity` part 2)

Notation: `x ∈ ℝ³`, `B : ℝ³ → ℝ³` field, `p` pressure, `s` label, `Γ` axis, `U` domain, `I ⊆ ℝ` label range.

### 1.1 Differential operators (`Space`)
`partialDeriv F x j i = ∂_j F_i(x)`; `curl F = (∂₁F₂−∂₂F₁, ∂₂F₀−∂₀F₂, ∂₀F₁−∂₁F₀)`; `divergence F = Σ_i ∂_iF_i`.
All built from `fderiv` (full, not within-set).

### 1.2 `IsClosedCurve γ L`
`L > 0`; `γ` is `L`-periodic, C¹, injective on `[0, L)`, and `γ′(t) ≠ 0` for all `t`. (So `L` is the least period.)

### 1.3 `IsMagneticAxis U Γ B`
`Γ ⊆ U` and there is a closed curve `γ` with `range γ = Γ` and `γ′(t) = B(γ(t))` for all `t`.

### 1.4 `IsEquilibrium U B p`
`U` open; `B`, `p` C^∞ on `U`; `B ≠ 0` on `U`; `div B = 0` on `U`; `(curl B) × B = ∇p` on `U`.

### 1.5 `IsOpenSolidTorus U`
There is `F : ℝ×ℝ×ℝ → ℝ³`, C^∞ on `ℝ × D` (`D` = open unit disc), with `F(ℝ×D) = U`, `DF` bijective at every point
of `ℝ×D`, and `F(θ,z) = F(θ′,z′) ⟺ z = z′ ∧ θ−θ′ ∈ 2πℤ`. (An injectively immersed copy of `S¹ × D`; nothing about
closure or embedding at the boundary.)

### 1.6 Leaves and the label
`leaf V s t = {x ∈ V : s x = t}`; `inside U Γ s t = Γ ∪ {x ∈ U∖Γ : s x ≤ t}`.

`IsRegularLabel V B p s I`: `V` open; `I` open, order-connected, non-empty (an open interval); `s(V) = I`; `s` C^∞ on
`V`; `∇s ≠ 0` on `V`; `B·∇s = 0` on `V`; every leaf `leaf V s t`, `t ∈ I`, is compact and connected (hence non-empty);
`p` is constant on each leaf.

### 1.7 Leafwise angles (`LeafAngles`)
`SameAngle u v`: `u − v ∈ 2πℤ`.

`IsJointChart S B s X` (`X : ℝ² → ℝ³`): `X` is C¹; `range X = S`; `X u = X v ⟺` both coordinates agree mod 2π;
`DX(u)` injective for all `u`; and there are **constants** `bθ, bφ, cθ, cφ` such that for all `u ∈ ℝ²`, with
`w = ∂_θX(u)` resp. `∂_φX(u)`: `B(X u)·w = bθ` resp. `bφ`, and `∇s·(B × w)/|∇s|² = cθ` resp. `cφ` (evaluated at
`X u`). (Constant covariant components and constant "Jacobian × contravariant" components: Boozer-type angles.)

`HasPrimitivePhase B X M N b`: `gcd(|M|,|N|) = 1`; `b : ℝ → ℝ` is 2π-periodic and **not constant**; and
`|B(X u)| = b(M u₁ − N u₂)` for all `u`.

`IsPrimitiveRepresentation S B s X M N b` = joint chart ∧ primitive phase.

### 1.8 `IsAngularFilling U Γ B p s I`
1. `U` is an open solid torus (1.5); 2. `(U, B, p)` is an equilibrium (1.4); 3. `Γ` is a magnetic axis in `U` (1.3);
4. `s` is a regular label on `U∖Γ` with range `I` (1.6);
5. for all `t ∈ I`: `inside U Γ s t` is compact and `Γ ⊆ interior (inside U Γ s t)`;
6. for every open `W ⊇ Γ` there is `t ∈ I` with `inside U Γ s t ⊆ W`;
7. for every `t ∈ I` the leaf `{x ∈ U∖Γ : s x = t}` has a primitive representation `(X, M, N, b)` (1.7): on each
   leaf `|B|` is a non-constant function of one helical angle `Mθ − Nφ` of a Boozer-type chart.

### 1.9 Circle action (`AngularAction`)
`strengthSq B x = |B(x)|²`; `angularPairing B K x = B(x)·K(x)`.

`IsFreeCircleAction V Φ K` (`Φ : ℝ → ℝ³ → ℝ³`): `(v,x) ↦ Φ_v x` is C^∞ on `ℝ × V`; `K` is C^∞ and nowhere zero on
`V`; `Φ_v(V) = V`; `Φ₀ = id` on `V`; `Φ_{v+w} x = Φ_v(Φ_w x)` on `V`; `Φ_v x = x ⟺ v ∈ 2πℤ` (for `x ∈ V`);
`d/dw Φ_w x |_{w=v} = K(Φ_v x)`.

`IsActionPrimitive V B K Ψ`: `Ψ` C^∞ on `V` and `∇Ψ = B × K` on `V`.

`HasRadialPrimitive V s I Ψ a`: there is `ψ`, C^∞ on `I`, with `ψ′ = a` on `I` and `Ψ = ψ∘s` on `V`.

`HasAngularOrbit Φ K X M N ε`: with `k = ε·(N, M) ∈ ℝ²`, for all `u`: `K(X u) = DX(u)·k` and
`Φ_v(X u) = X(u + v k)` for all `v`. (`k` is the direction along which the phase `Mu₁ − Nu₂` is constant.)

`IsRegularAngularAction V B s I Φ K Ψ A a`:
- free circle action on `V`;
- for each `t ∈ I` and each primitive representation `(X,M,N,b)` of the leaf, some `ε = ±1` gives
  `HasAngularOrbit Φ K X M N ε`;
- for each open sub-interval `D ⊆ I`, each family `X_t` (jointly C^∞ on `D × ℝ²`, each `X_t` a joint chart of the
  leaf `t`) and each `(M,N)` such that every `X_t` has a primitive phase with `(M,N)`: one `ε = ±1` works for all
  `t ∈ D`;
- on `V`, for all `v`: `s∘Φ_v = s`; `|B|²∘Φ_v = |B|²`; `DΦ_v(x)·B(x) = B(Φ_v x)`; `det DΦ_v(x) = 1`;
- on `V`: `ds(K) = 0`; `d|B|²(K) = 0`; `[K, B] = 0`; `div K = 0`;
- `A`, `a` are C^∞ on `I` and have no common zero on `I`;
- `Ψ` is an action primitive on `V`; `Ψ = ψ∘s` with `ψ′ = a`;
- on `V`: `B·K = A(s)`; `∇Ψ = a(s)∇s`; `|B|² K = A(s) B + a(s) ∇s × B`.

`IsExtendedAngularAction U Γ B s I Φ K Ψ A a`: the above on `V = U∖Γ`, plus `IsFreeCircleAction U Φ K` and
`IsActionPrimitive U B K Ψ` on all of `U` (so `Φ` is a free 2π-periodic action on `U` including `Γ`, and `Ψ` is C^∞ on
`U` with `∇Ψ = B × K` there).

### 1.10 Axis data (`AxialData`, `CoreAction`)
`fieldTangent B x = B(x)/|B(x)|`; `fieldCurvature B x = D(fieldTangent B)(x)·fieldTangent B x` (the field-line
curvature vector `(b·∇)b`).

`HasAxialStrength Γ B p F₀`: `F₀ > 0`; `|B|² = F₀` on `Γ`; `p` constant on `Γ`; `dp = 0` on `Γ`;
`∇|B|² = 2F₀·fieldCurvature` on `Γ`; the curvature vector is non-zero at some point of `Γ`.

`HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀`:
- extended angular action (1.9);
- on all of `U`, for all `v`: `|B|²∘Φ_v = |B|²`, `DΦ_v·B = B∘Φ_v`, `det DΦ_v = 1`; on `U`: `[K,B] = 0`, `div K = 0`;
- axial strength (above); curvature vector non-zero at **every** point of `Γ`;
- for every `x ∈ Γ`: `{Φ_v x : v ∈ ℝ} = Γ`;
- `A₀ > 0`; on `Γ`: `B·K = A₀`, `K = (A₀/F₀) B`, `Ψ = Ψ₀`, `dΨ = 0`.

### 1.11 Hessian signature (`NormalJets`)
`primitiveHessian Ψ x = D(∇Ψ)(x)` (a continuous linear map ℝ³ → ℝ³); `primitiveRank Ψ x` = dimension of its range.

`HasPrimitiveSignature Γ K Ψ d σ`: `d ∈ {0,1,2}`; `σ = ±1`; on `Γ`: rank of the Hessian is `d`; the Hessian is
symmetric; `Hess Ψ·K = 0`; `σ·⟨v, Hess Ψ v⟩ ≥ 0` for all `v`; and if `d = 2`, strict positivity on `v ⊥ K`, `v ≠ 0`.

The targets use `d = 1`, `σ = ε`: **along the axis the Hessian of `Ψ` has rank exactly one, is ε-semidefinite, and
annihilates `K`.**

---

## 2. The rank-one disk (`DiskScaling`, `RankOneDisk`, `ActionAverage`)

### 2.1 Rescaling
`DiskScale c = (b₀, λ)` (Lean fields `b₀`, `d`; I write `λ` for `c.d` to avoid a clash with the disk `d`).
With a sign `ε`:
- `spatial c ε x = ε λ x`, `original c ε u = λ⁻¹ ε u` (mutually inverse when `ε = ±1`, `λ ≠ 0`);
- `field c ε B (u) = ε b₀⁻¹ B(original u)`; `pressure c ε p (u) = p(original u)/b₀²`.

So the new space variable is `u = ελx` (a dilation, composed with the point reflection when `ε = −1`), the new field
is `ε B/b₀`, the new pressure `p/b₀²`. **[hand check]** this transformation preserves `div B = 0` and
`(curl B) × B = ∇p` also for `ε = −1`.

### 2.2 `RankOne.Disk`
Data: reals `radius, δ, g`; `X : ℝ×ℝ×ℝ → ℝ³` (argument `(l, x, y)`); `H, q, Λ : ℝ² → ℝ`; `a, p : ℝ → ℝ`;
`ρ : ℝ×ℝ×ℝ → ℝ`.
Derived: `base = {z : z₁²+z₂² < radius²}`; `domain = ℝ × base`; `period = 2πg`; `axis l = X(l,0,0)`;
`X_l, X_x, X_y` the three partial derivatives of `X`; `H_x, H_y`; `Y(z) = (q(z), −H_y(z), H_x(z))`.

`RelativeBounds`: for all `i, n ∈ ℕ` there are `0 < r ≤ radius`, `C > 0` with
`‖D^iρ(l,z)‖ ≤ C(|H_x(z)| + |H_y(z)|)^n` for all `l` and `|z| < r`. (In particular `ρ` is flat to infinite order on
the axis, since `∇H(0) = 0`.)

### 2.3 `IsStrengthDisk U B p d`
- `(U,B,p)` is an equilibrium; `radius, δ, g > 0`;
- `X` is C^∞ on `domain`, maps it into `U`, and `X(l,z) = X(l′,z′) ⟺ z = z′ ∧ l − l′ ∈ 2πg·ℤ`;
- `axis` is a closed curve of period `2πg`, C^∞, unit speed, with `|axis″| > 0` everywhere;
- `1 + x > 0` on `base` (so `radius ≤ 1`); **`|B(X(l,x,y))| = 1 + x`**;
  `(1+x)²·⟨X_x, X_y × X_l⟩ = 1` (Jacobian `det(X_x,X_y,X_l) = 1/|B|²`);
- `H` C^∞ on `base`, `H(0) = 0`, `DH(0) = 0`, and for `z ≠ 0` in `base`: `H(z) > 0`, `DH(z) ≠ 0`; `H(base) ⊆ [0,δ)`;
- `a`, `p` C^∞ on `[0,δ)`; `a(H(z)) > 0`; `a(0) = 1`; `p_phys(X(l,z)) = p(H(z))`;
- `q` C^∞ and `> 0` on `base`; **`B(X u) = (1+x)²·(q X_l − H_y X_x + H_x X_y)`**;
- `Λ` C^∞ on `base`; `a(H) q = 1 − Λ·(x H_x + y H_y)`;
  `2Λ + xΛ_x + yΛ_y = −p′(H)/(1+x)² − q a′(H)` (derivatives of `a`, `p` are `derivWithin · (Ici 0)`);
- covariant components: `B·X_l = a(H)`, `B·X_x = −yΛ + ρH_x`, `B·X_y = xΛ + ρH_y`;
- `ρ` C^∞ on `domain`, `2πg`-periodic in `l`, `∫₀^{2πg} ρ(l,z) dl = 0`, `Dρ·Y = 0`
  (`qρ_l − H_yρ_x + H_xρ_y = 0`), and `RelativeBounds`.

### 2.4 `defectPotential B Φ`
`parallelCurrentCoeff B = (curl B · B)/|B|²`; `actionMean Φ f x = (1/2π)∫₀^{2π} f(Φ_v x) dv`;
`currentDefect B Φ = actionMean Φ (parallelCurrentCoeff B) − parallelCurrentCoeff B`;
`defectPotential B Φ x = −(1/2π)∫₀^{2π} v·currentDefect B Φ (Φ_v x) dv`.

### 2.5 `RankOne.Covers U Γ B p Φ K Ψ F₀ A₀ Ψ₀ ε c d`
- `b₀ > 0`, `λ > 0`, `b₀² = F₀`, `g = λA₀/b₀`;
- `d` is a strength disk (2.3) for the rescaled triple `(spatial(U), field c ε B, pressure c ε p)`;
- `range axis = spatial(Γ)`;
- for `z ∈ base`, all `l, v`: `X(l + g v, z) = spatial(Φ_v(original(X(l,z))))`;
- on `domain`: `g·X_l(u) = ελ·K(original(X u))` (push-forward of `K`);
- on `domain`: `g·H(z) = ελ²(Ψ(original(X u)) − Ψ₀)/b₀`;
- on `domain`: `ρ(u) = (εA₀/b₀)·defectPotential B Φ (original(X u))`.

The `ε` here is the same `ε` as the Hessian sign in 1.11. **[hand check]** the conventions are mutually consistent:
`∇H = B̃ × X_l` follows both from 2.3 and from `∇Ψ = B × K` after rescaling; on the axis `gX_l = ελK` agrees with
`K = (A₀/F₀)B`; the period `2πg` equals the length of `λΓ`; and for the "doubled" example of §7 the same disk as
for the undoubled example satisfies `Covers` with `c = (2, 1/2)`, `ε = −1` (including the `ρ` clause).

---

## 3. Formal data and the polynomial recursion (`RankOneSources`, `DiskPolynomial`, `PressureShape`, `RankOneRows`)

### 3.1 `Profile` and `Data`
`Profile c`: reals `h, b, a₃, d₃, e, j, I, P, P₁, A₁` and a table `c_{ij} := higher i j` (`i,j ∈ ℕ`).

- `InV`: `h = 0`, `b = 1`, `a₃ = 0`, `d₃ = 0`, `c₃₁ = 0`, `c₄₀ ≥ 0`, and (`c₄₀ = 0 → c₅₀ = 0`).
- `InL`: `h = 1`, `b = 0`, `j = 0`, `e²/8 ≤ c₀₄`, and (`e ≠ 0 → d₃ = 0`).

`Data d`: a profile `c` and functions `k, τ, s : ℝ → ℝ`, `f : ℕ → ℝ → ℝ` (write `f_m`).
Derived functions of `l` (Lean names in brackets):
`K = k²` [`K`]; `L₀ = k′/k` [`L₀`]; `X̃ = −b s` [`X`]; `pD = L₀ + X̃`; `T̃ = τ − I + b/K` [`T`];
`G = pD² + T̃²` [`G`]; `energy = L₀² + (τ−I)² + K/4`; `y = τ − I` [`y`, in `BinormalMoments`].

- `RegularOn d J`: `J` open; `k > 0` on `J`; `k, τ, s` C^∞ on `J`; and **if `b = 0`**, `f₂, f₃, f₄` C^∞ on `J`.
- `HasPeriod d L`: `L > 0`; `k, τ, s` are `L`-periodic; and **if `b = 0`**, `f₂, f₃, f₄` are `L`-periodic.
- `RiccatiOn d J`: for `l ∈ J`, `s′ = −h − b(s² + K⁻²) − 2(τ − I)/K`.
- `ConstantOn d J`: there are `κ > 0`, `τ₀` with `k ≡ κ` and `τ ≡ τ₀` on `J`. (Nothing about `s` or `f`.)

### 3.2 Polynomial conventions
Ring `𝒫 = (ℝ→ℝ)[u, v]` (`u = X 0`, `v = X 1`; coefficients are functions of `l`).
`axial φ` = constant polynomial `φ`; `scalar r` = constant polynomial with constant coefficient `r`;
`coeff F i j` = coefficient of `uⁱvʲ` (a function of `l`); `[F]_m` (`degreePart`) = homogeneous part of degree `m`;
`∂_u, ∂_v` formal partials; `D F` = coefficientwise `d/dl` (via `deriv`);
`integralV F = Σ_e F_e·uⁱv^{j+1}/(j+1)` (the `v`-antiderivative with no `v⁰` term).
`Triple = (N, L, T) ∈ 𝒫³`; `∂_uU`, `∂_vU` componentwise [`Pressure.Xu`, `Pressure.Xv`];
`det(a,b,c) = (a×b)·c` in the ordered basis `(N, L, T)`.

### 3.3 Potential, `q̂`, `Λ̂`
With `ŷ := v − s(l)·u`:

`H := potential d = (h/2)u² + (b/2)ŷ² + (a₃/6)u³ + (d₃/2)u²ŷ + (e/2)uŷ² + (j/6)ŷ³ + Σ_{m=4}^{5} Σ_{i=0}^{m} c_{m−i,i} u^{m−i} ŷⁱ`.

So `h, b, a₃, d₃, e, j` are **derivatives** (`∂_x²H, ∂_y²H, ∂_x³H, ∂_x²∂_yH, ∂_x∂_y²H, ∂_y³H` at 0) whereas `c_{ij}`
(`i+j ∈ {4,5}`) are **Taylor coefficients** (no factorials). There is no `uŷ` term. Only `c_{ij}` with
`i + j ∈ {4, 5}` enter.

`F⁻² := invF = 1 − 2u + 3u² − 4u³ + 5u⁴` (Taylor polynomial of `(1+u)⁻²` through degree 4).

`sources`: `(q₀, Λ₀) = (1, I)` and, with `α := −2I − P`, for `i ≥ 0`
- `q_{i+1} = q_i + [ −(αH + (A₁/2)H²)·q_i − Λ_i·(uH_u + vH_v) ]_{i+1}`,
- `Λ_{i+1} = Λ_i + (1/(i+3))·[ −F⁻²·(P + P₁H) − q_{i+1}·(α + A₁H) ]_{i+1}`.

`q̂ := longitudinal d = q₃ + [ −(αH + (A₁/2)H²)q₃ − Λ₃(uH_u + vH_v) ]₄` (degree ≤ 4); `Λ̂ := lambda d = Λ₃`
(degree ≤ 3). These are the order-by-order solutions of the two scalar identities of 2.3
(`a(H)q = 1 − Λ z·∇H`, `2Λ + z·∇Λ = −p′(H)/(1+x)² − q a′(H)`) with `a(H) = 1 + αH + (A₁/2)H² + …`,
`p′(H) = P + P₁H + …`, written in the sheared variables `(u, v) = (x, y + s x)`.

### 3.4 Velocity and residuals, for a triple `U = (N, L, T)`
- `metric(a, b) = K⁻¹a_N b_N + K a_L b_L + a_T b_T`.
- `advect(F) = q̂·D F − H_v·∂_uF + (H_u + q̂ s′ u)·∂_vF`.
- `velocity U = V = (V_N, V_L, V_T)` with
  `V_N = advect(N) + q̂(−L₀N − KτL + KT)`,
  `V_L = advect(L) + q̂(L₀L + (τ/K)N)`,
  `V_T = advect(T) + q̂(1 − N)`.
- `E₁ = metric(V, ∂_uU) + Λ̂F⁻²v`; `E₂ = metric(V, ∂_vU) − Λ̂F⁻²u`.
- `normResidual = metric(V, V) − F⁻²`; `areaResidual = det(∂_uU, ∂_vU, V) − q̂F⁻²`.
- `residual U m = [∂_uE₂ − ∂_vE₁]_{m−1}`.

Reading (mine): position `= axis + (N/κ)·n + (κL)·b + T·t` in the Frenet frame; `V` is `B/|B|²` (the image of
`Y = (q, −H_y, H_x)`), `E₁ = E₂ = 0` are the covariant `x`/`y` components with the flat term `ρ` dropped,
`normResidual = 0` is `|B| = 1 + x`, `areaResidual = 0` is the Jacobian. **[hand check]** the Frenet terms, the
shear terms in `advect`, and the `±Λ̂F⁻²` terms have the signs these identities require.

### 3.5 The recursion
- `triangular m U`: `w = (1/m)[uE₁(U) + vE₂(U)]_m`; `U′ = U` with `T ↦ T − w`;
  `n = ½[normResidual U′]_m`; `U″ = U′` with `N ↦ N + n`;
  result `= U″` with `L ↦ L − integralV([areaResidual U″]_{m−1})`.
- `addFree m U φ`: `L ↦ L + φ·u^m`.
- `selectFree d m U`: if `b = 0` the given function `f_m`; otherwise
  `coeff(residual U m)(m−2, 1) / (m(m−1) b K)`.
- `shape 0 = 0`, `shape 1 = (u, v, 0)`,
  `shape (m) = addFree m (before m) (selectFree m (before m))` for `m ≥ 2`, where
  `before m = triangular m (shape (m−1))`.
- `initial m i = coeff(residual (before m) m)(m−1−i, i)`; **`row m i = coeff(residual (shape m) m)(m−1−i, i)`**
  — the coefficient of `u^{m−1−i}vⁱ` in the degree-`(m−1)` part of `∂_uE₂ − ∂_vE₁`.
- `increment m φ = mK(φ′ − (m+1)X̃φ)·u^{m−1} − m(m−1) b K φ·u^{m−2}v` (recall `X̃ = −bs`).

`FreeIdentitiesOn d J`:
- (`change`) for `m ∈ {2,3,4}`, every `φ` that is C^∞ on `J`, every `i < m`, `l ∈ J`:
  `coeff(residual(addFree m (before m) φ) m)(m−1−i, i) = initial m i + coeff(increment m φ)(m−1−i, i)`;
- (`recentered`) if `b = 0`, for `l ∈ J`:
  `row 2 1 = 4·energy′ + K(d₃ − 2se + s²j) + j/K`.

Row sets:
- `TransverseRowsOn J`: rows `(2,0), (3,2), (3,0), (4,3), (4,2), (4,0)` vanish on `J`.
- `LowerRowsOn J`: rows `(2,0), (2,1), (3,0), (3,1), (3,2)` vanish on `J` (all rows with `m ≤ 3`).
- `MixedRowsOn J`: `LowerRowsOn J` and rows `(4,2), (4,3)` vanish on `J`.

**[hand checks]**
1. The degree-0 row (`m = 1`, shape `(u,v,0)`) is `K(s′ + h + bs²) + b/K + 2(τ−I)`, so `RiccatiOn` is exactly
   "row `(1,0)` vanishes", for general `h, b`.
2. `change`: adding `φu^m` to `L` changes the degree-`(m−1)` residual by exactly `increment m φ` (leading-order
   computation, general `h, b`). Consequences: when `b ≠ 0`, `row m 1 = 0` automatically (that is what
   `selectFree` does), so `TransverseRowsOn` = "all rows `m ≤ 4`" minus the automatically vanishing pivots
   `(m,1)`; when `b = 0`, `f_m` enters only `row m 0` (as `mK f_m′`), so `f₄` is irrelevant to `MixedRowsOn`.
3. `recentered`: I computed `before 2` for `b = 0` under Riccati
   (`t₂ = (L₀/2K)u² + y uv − (KL₀/2)v²`; `n₂ = αu² + βuv + γv²` with `β = 2L₀τ + τ′`,
   `γ = K(τ² − L₀² − L₀′)/2`, `2α = (−L₀² + τ² − 4τy + L₀′)/K − 2 + Ph`; `ℓ₂ = −(1+2α)uv − (β/2)v²`) and the
   `v`-coefficient of the degree-1 residual; it equals `4·energy′ + K(d₃ − 2se + s²j) + j/K` for arbitrary
   `h, a₃, I, P`. So the identity as stated is true to my computation, not merely type-correct.

---

## 4. Physical data of a disk (`PhysicalPressureRows`, `PhysicalRankOneRows`)

`jet φ i j = ∂_uⁱ[∂_vʲφ(u, v)|_{v=0}]|_{u=0} / (i! j!)` (nested two-sided `iteratedDeriv`): the Taylor coefficient of
`uⁱvʲ` at the origin. `Matches A φ m`: for all `i + j ≤ m` and all `l`, `coeff A i j (l) = jet(φ(l,·)) i j`.

For a `RankOne.Disk d`:
- `profile`: `h = 2·jet H 2 0`, `b = 2·jet H 0 2`, `a₃ = 6·jet H 3 0`, `d₃ = 2·jet H 2 1`, `e = 2·jet H 1 2`,
  `j = 6·jet H 0 3`, `c_{ij} = jet H i j`, `I = Λ(0)`, `P = p′(0⁺)`, `P₁ = p″(0⁺)`, `A₁ = a″(0⁺)`
  (`P₁`, `A₁` are second derivatives, not divided by 2).
- `tilt(l) = ⟨X_x(l,0,0), binormal(l)⟩ / κ(l)` with the Frenet data of `axis`:
  `κ = |axis″|`, `normal = axis″/κ`, `binormal = axis′ × normal`, `torsion = ⟨normal′, binormal⟩` (standard sign:
  `N′ = −κT + τB`).
- `unshear(l, x, y) = (x, y − tilt(l)·x)`; `displacement(l,z) = X(l, unshear(l,z)) − axis(l)`;
  `normal(l,z) = κ(l)⟨displacement, normal(l)⟩`; `binormal(l,z) = ⟨displacement, binormal(l)⟩/κ(l)`;
  `tangent(l,z) = ⟨displacement, axis′(l)⟩`.
- `data`: profile as above, `k = κ`, `τ` = Frenet torsion, `s = tilt`, `f_m(l) = jet(binormal(l,·)) m 0`.

`Reconstructed d`: `q̂` matches `q∘unshear` through order 4; `Λ̂` matches `Λ∘unshear` through order 3;
`(shape 4).N, .L, .T` match `normal, binormal, tangent` through order 4.

`HasRows d`:
1. `jet H 1 1 = 0` (no `xy` term);
2. the profile is `InV` or `InL`;
3. `a′(0⁺) = −2I − P`;
4. `data.RegularOn ℝ`; 5. `data.HasPeriod (2πg)`;
6. for `m = 2,3,4`: `f_m` is C^∞ on ℝ and `2πg`-periodic (unconditionally, both branches);
7. `data.RiccatiOn ℝ`; 8. `Reconstructed`;
9. if `InV`: `f_m = selectFree m (before m)` for `m = 2,3,4`;
10. if `InL`: `f_m′ = −initial m 0/(mK)` on ℝ for `m = 2,3,4`;
11. `row m i ≡ 0` on ℝ for all `2 ≤ m ≤ 4`, `i < m`.

---

## 5. Moment conclusions (`Moments`, `BinormalMoments`)

For functions `x, y, w, m` and constants `E, g, lam, C`:
`r = x² + y²`; `S = x y′ − y x′ + (E + r) y`;
`𝔾 = g + w²/16 − (x′ − 2y²)² − (y′ + 2xy)² − lam·S`; `𝕋 = 𝔾/w − C y − m·S′`.

`HasDriftingMoments d E` — with `w = K = k²`, `x = L₀ = k′/k`, `y = τ − I`, `m = −s`, `g = 2E² − 2I²E`, `lam = 2I`,
`C = 2I − P`, `p₀ = 3c₃₁/4`, `p₁ = c₂₂/2`, `p₂ = 3c₁₃/4`, `p₃ = 3c₀₄`:
- `E > 0` and `d₃ = 0`;
- for all `l ∈ ℝ`: `L₀² + (τ−I)² + K/4 = E`; `w′ = 2wx`; `m′ = 1 + 2y/w`;
- for all `l` **with `r(l) > 0`**:
  `S″ = w(p₁ + 2p₂m + p₃(m² + w⁻²))` and `𝕋′ = w(p₀ + 2p₁m + p₂(m² + w⁻²)) − S′`.

(`w′ = 2wx` is an identity for smooth `k > 0`; `m′ = 1 + 2y/w` is the Riccati equation when `h = 1`, `b = 0`.)

`TravellingWave d`: there are constants `v, c` such that for all `l ∈ ℝ`:
`L₀′ = c y/K − K/4`, `y′ = −c L₀/K`, `2y = v + c/K`.

---

## 6. The five statements in plain mathematics

### 6.1 `RankOneCircle`
For every angular filling `(U, Γ, B, p, s, I)` (1.8), every core data `(Φ, K, Ψ, A, a, F₀, A₀, Ψ₀)` for it (1.10)
and every sign `ε` such that the Hessian of `Ψ` along `Γ` has rank one with sign `ε` (1.11, `d = 1`):
there exist `o, e ∈ ℝ³`, `κ ∈ ℝ`, `η : ℝ → ℝ³`, `P ∈ ℝ` with
- `|e| = 1`, `κ⁻¹ > 0`, `Γ = {x : ⟨x − o, e⟩ = 0, |x − o| = κ⁻¹}` — **`Γ` is the round circle of radius `1/κ`**;
- `η` is a closed curve of least period `P` (1.2) with `range η = Γ` and `η′ = B/|B|` along `η`;
- `P > 0`, `η` is `P`-periodic, C³, unit speed, `κ > 0`, `|η″| ≡ κ`, Frenet torsion of `η` `≡ 0`.

Only the axis is concluded to be a circle; no symmetry of `U`, `B` or the leaves is asserted.

### 6.2 `RankOneDisk`
(1) Under the same hypotheses as 6.1, there exist a scale `c = (b₀, λ)` and a disk `d` with
`Covers U Γ B p Φ K Ψ F₀ A₀ Ψ₀ ε c d` (2.5) and `d.HasRows` (§4). I.e. after rescaling `B` to unit strength on the
axis, dilating by `λ` and reflecting if `ε = −1`, there are coordinates `(l, x, y)` near the axis in which
`|B| = 1 + x`, `Ψ` becomes a function `H(x,y)` with the structure of 2.3, whose 2-jet is `x²/2` or `y²/2`
(branch `InL` / `InV`, no `xy` term, plus the normalisations of those branches), the axis curvature, torsion and
tilt are smooth periodic and satisfy the Riccati equation, the formal recursion of §3 reproduces the Taylor jets of
`q`, `Λ` and of the embedding through the stated orders, and all rows `(m,i)`, `2 ≤ m ≤ 4`, `i < m`, vanish.
Existence only; no uniqueness.

(2) For every `Data d` and every `J ⊆ ℝ`: `RegularOn d J ∧ RiccatiOn d J ⟹ FreeIdentitiesOn d J` (3.5). No branch
assumption; arbitrary profile numbers.

### 6.3 `TransverseKernelRigidity`
For every `Data d` and `L ∈ ℝ`: if the profile is `InV` (`h = 0`, `b = 1`, `a₃ = d₃ = c₃₁ = 0`, `c₄₀ ≥ 0`,
`c₄₀ = 0 → c₅₀ = 0`), `k > 0` and `k, τ, s` are C^∞ on ℝ and `L`-periodic with `L > 0`, the Riccati equation
`s′ = −(s² + k⁻⁴) − 2(τ − I)/k²` holds on ℝ, and rows `(2,0), (3,0), (3,2), (4,0), (4,2), (4,3)` vanish on ℝ, then
`k` and `τ` are constant (`k ≡ κ > 0`).
(`f` plays no role: with `b = 1` the free coefficients are the pivots. `e, j, I, P, P₁, A₁` and the other `c_{ij}`
are unrestricted.)

### 6.4 `BinormalMixedRigidity`
For every `Data d` and every non-empty interval `J` (preconnected; open because of `RegularOn`): if the profile is
`InL` with `e ≠ 0` (so `h = 1`, `b = 0`, `j = 0`, `e²/8 ≤ c₀₄`, `d₃ = 0`), `k > 0` and `k, τ, s, f₂, f₃, f₄` are
C^∞ on `J`, `s′ = −1 − 2(τ − I)/k²` on `J`, and rows `(2,0), (2,1), (3,0), (3,1), (3,2), (4,2), (4,3)` vanish on `J`,
then `k` and `τ` are constant on `J`.
**Local**: no periodicity, any interval. Rows `(4,0)` and `(4,1)` are not assumed.

### 6.5 `BinormalSliceRigidity`
(1) For every `Data d` and `L`: if the profile is `InL` with `e = 0` (so `h = 1`, `b = 0`, `j = 0`, `c₀₄ ≥ 0`),
`k > 0`, `k, τ, s, f₂, f₃, f₄` are C^∞ on ℝ and `L`-periodic (`L > 0`), `s′ = −1 − 2(τ−I)/k²` on ℝ, and all rows
with `m ≤ 3` vanish on ℝ, then
 (a) there is `E` with `HasDriftingMoments d E` (§5): `E > 0`, `d₃ = 0`, energy `≡ E`, and the two second-order
 moment laws at every `l` where `(k′/k)² + (τ−I)² > 0`;
 (b) if `k` is not constant, then `TravellingWave d` (§5).
Remark: if `k` is constant, (a) alone gives `(τ−I)² = E − K/4` constant, hence `τ` constant; so (1) says
"constant, or travelling wave".

(2) For every angular filling, core data and sign `ε` as in 6.1, and **every** scale `c` and disk `d` with
`Covers …` and `d.HasRows`: if `d.data.c` is `InL` with `e = 0`, then the curvature and torsion of `d.axis` are
constant. (`d.axis` is the rescaled, possibly reflected axis; constancy is equivalent for `Γ`.)

### 6.6 Logical relations between the five (consistency)
- `RankOneDisk`(1) + {`TransverseKernelRigidity` (branch `InV`, `L = 2πg`), `BinormalMixedRigidity`
  (`InL`, `e ≠ 0`, `J = ℝ`), `BinormalSliceRigidity`(2) (`InL`, `e = 0`)} give constant curvature and torsion of a
  closed curve, hence a circle: this is the shape of `RankOneCircle`. The row sets required by the three rigidity
  statements are all subsets of `HasRows.rows`; periodicity and regularity are in `HasRows`.
- Conversely `BinormalSliceRigidity`(2) is implied by `RankOneCircle`. No circularity problem for a statement
  file; noted only as a consistency check.
- I found no contradiction between hypotheses and conclusions in any of the witnesses' explicit data (§7, §9).

---

## 7. The witnesses in plain mathematics

Example objects (`FillingExamples`, `RankExamples`, `RankOneExamples`), with `t = x₀² + x₁²` (`= R²`), `z = x₂`,
`u = t − 1`:
- `Γ` = unit circle `{t = 1, z = 0}`; `north = (0,0,1)`; `K = north × x` (rotation generator);
  `Φ_v` = rotation by angle `v` about the `z`-axis (`rotatePoint 0 north`, Rodrigues formula).
- `verticalPrimitive = u⁴ + (t/2 − 24tu²)z² + (48t² − 32t)z⁴ − 64tz⁶/5`.
- `radialPrimitive = u²/8 + (3/2)((t²/2 + t)log t − 5t²/4 + t + 1/4) − 3(t log t − t + 1)z² + z⁴`.
- `mixedPrimitive = ½(radialPrimitive + u²/8 + uz² − u²/4 + (t log t − t + 1)/2) + 4(tz⁶ − 15u²z⁴/4 + C₂(t)z² + C₀(t))`
  with `C₂(t) = ∫₁ᵗ (t−a)·45(a−1)²/(4a) da`, `C₀(t) = −∫₁ᵗ (t−a)·C₂(a)/(2a) da`.
- `rankOneField Ψ = t⁻¹(K × ∇Ψ + K)`; pressure `p₀ − Ψ`.

**[hand check]** each of the three `Ψ` satisfies `4tΨ_tt + Ψ_zz = t` exactly for `t > 0` (Grad–Shafranov with
`RB_φ = 1`, `p = p₀ − Ψ`), `B × K = ∇Ψ`, `B·K = 1`; `Ψ = 0`, `∇Ψ = 0` on `Γ`; the Hessian on `Γ` is
`north ⊗ north` (vertical) resp. `x ⊗ x` (radial, mixed) — rank one. For `mixedPrimitive` the 4-jet is
`((R−1) + z²)²/2`, degenerate along a curve, with positivity restored at order `z⁶` (coefficient `4/3 > 0`).

`UnitControl Ψ n p₀ d`: there are `W ⊆ ℝ³`, `b > 0` with `t > 0` on `W`, such that `(W, Γ, B, p, Ψ, (0,b))` is an
angular filling **with label `s = Ψ`**; `HasCoreData` holds with `Φ`, `K` as above, `A ≡ 1`, `a ≡ 1`,
`F₀ = A₀ = 1`, `Ψ₀ = 0`; `HasPrimitiveSignature Γ K Ψ 1 1`; `dΨ ≠ 0` on `W∖Γ`; `Hess Ψ(x)v = ⟨v, n(x)⟩n(x)` on `Γ`;
`Covers` holds with `ε = 1`, `c = (1,1)` (no rescaling) and disk `d`; `d.HasRows`; `d.data`: `I = 1/2`, `P = −1`,
`k ≡ 1`, `τ ≡ 0`, `s ≡ 0`.
- `VerticalControl p₀ d` = `UnitControl verticalPrimitive (north) p₀ d` ∧ profile `InV` ∧ `c₄₀ = 16`.
- `RadialControl p₀ d` = `UnitControl radialPrimitive (id) p₀ d` ∧ profile `InL` ∧ `e = 0` ∧ `c₀₄ = 1`.
- `DoubledControl Ψ p₀`: the same example transported by `x ↦ −2x` with field `−2·B(−u/2)`, pressure
  `4(p₀ − Ψ(−u/2))`, label `s = Ψ(−u/2)`, primitive `Ψ′ = −8s`, axis = circle of radius 2: there are `W`, `b > 0`,
  `t > 0` on `W`, with `IsAngularFilling`, `HasCoreData` (`A ≡ 4`, `a ≡ −8`, `F₀ = A₀ = 4`, `Ψ₀ = 0`) and
  `HasPrimitiveSignature … 1 (−1)`. **No `Covers`/`HasRows` clause.** **[hand check]** the constants
  `4, −8, 4, 4` and the sign `−1` are the right ones.

Witness statements:
- `RankOneCircle_witness`: for all `p₀`: `∃ d, VerticalControl p₀ d`; `∃ d, RadialControl p₀ d`;
  `DoubledControl verticalPrimitive p₀`; `DoubledControl radialPrimitive p₀`.
  (Hypotheses of 6.1 are met in both branches with `ε = +1`, and with `ε = −1`, `F₀, A₀ ≠ 1`.)
- `RankOneDisk_witness`: (i) for all `p₀`: `∃ d, VerticalControl p₀ d` and `∃ d, RadialControl p₀ d` (hypotheses
  *and* conclusion of 6.2(1) in both branches, unscaled, `ε = 1`);
  (ii) there is a `Data` with `RegularOn ℝ`, `RiccatiOn ℝ`, `b = 0`, `h = 1`, `I = 1/2`, `d₃ = 0`, `e = 0`, `j = 1`,
  `f₂ = f₃ = f₄ = 0`, `k ≡ 1`, `τ ≡ 0`, `s ≡ 1`, and `row 2 1 ≡ 2`.
  (Riccati: `0 = −1 − 2(−1/2)` ✓. `recentered` predicts `0 + 1·(0 − 0 + 1) + 1 = 2` ✓. It is outside `InL`
  because `j ≠ 0`; it exercises the `s²j` and `j/K` terms, with `K = 1`.)
- `TransverseKernelRigidity_witness`: (i) for all `p₀` there is `d` with `VerticalControl p₀ d`,
  `d.data.TransverseRowsOn ℝ` and `d.data.G ≡ 1/4` (`pD = 0`, `T̃ = 0 − 1/2 + 1`) — all hypotheses of 6.3 hold
  (`L = 2πg`), conclusion visibly true;
  (ii) there is a `Data` with `InV`, `RegularOn ℝ`, `RiccatiOn ℝ`, `I = P = P₁ = A₁ = 0`, `e = 2`, `j = 0`,
  `c₂₂ = 1/2` and all other `c_{ij}` (`4 ≤ i+j ≤ 5`) zero, `k = √(1+l²)`, `s = l/(1+l²)`, `τ = −1/(1+l²)`, `G ≡ 0`,
  `k′ > 0` for `l > 0`, `row 2 0 ≡ 0`, `row 3 2 ≡ 0`, `row 3 0 = 2/K`. A non-periodic, non-constant solution of
  the first two transverse rows on which row `(3,0)` fails. (**[hand check]** Riccati, `G = 0`, and `InV` hold for
  these formulas; `H = ((1+x)y)²/2` through degree 5.)
- `BinormalMixedRigidity_witness`: for all `p₀` there is `d` with `UnitControl mixedPrimitive id p₀ d`, profile
  `InL`, `e = −2`, `c₀₄ = 1/2`, `MixedRowsOn ℝ`. (All hypotheses of 6.4 with `J = ℝ`, at the boundary case
  `e²/8 = c₀₄`.)
- `BinormalSliceRigidity_witness`: (i) for all `p₀` there is `d` with `RadialControl p₀ d`, `LowerRowsOn ℝ`, and
  for all `l`: `2y/K = −1` and `L₀² + y² > 0` (hypotheses of 6.5(1),(2) hold, and the conditional moment laws are
  active everywhere);
  (ii) there are a `Data` and an interval `J ∋ 0` with `InL`, `e = d₃ = a₃ = 0`, `c_{ij} = 0` (`4 ≤ i+j ≤ 5`),
  `I = 0`, `P = −9`, `k(0) = 1`, `L₀(0) = 1`, `s(0) = 0`, `RegularOn J`, `RiccatiOn J`, `LowerRowsOn J`, and on `J`:
  `k′ > 0`, `y = 1/(2K)`, `L₀′ = y/K − K/4`, `y′ = −L₀/K` — a local, non-constant travelling wave (`c = 1`,
  `v = 0`) solving all rows `m ≤ 3`; shows the lower rows alone do not give local rigidity. (Energy is conserved
  along these ODEs ✓; `2y = v + c/K` ✓.)

---

## 8. Junk values: where they could enter and whether the hypotheses exclude them

| Source of junk | Where | Excluded? |
|---|---|---|
| `fderiv`/`gradient`/`curl`/`div` of a non-differentiable map | `IsEquilibrium`, labels, actions, `HasAxialStrength`, `HasCoreData.critical` | Yes: all evaluated on open sets (`U`, `U∖Γ`) where the maps are assumed C^∞. |
| Hessian `D(∇Ψ)` | `HasPrimitiveSignature` | Yes: `Ψ` is C^∞ on open `U ⊇ Γ` by `HasCoreData`; also rank `= 1` is incompatible with the junk value 0. |
| `|B|⁻¹` | `fieldTangent`, `parallelCurrentCoeff` | Yes: `B ≠ 0` on `U`. |
| `1/|∇s|²` | `HasBoozerCoefficients` | Yes on leaves (`∇s ≠ 0` on `U∖Γ`). |
| `κ⁻¹` in Frenet normal, in `tilt`, `normal`, `binormal` | `Frenet`, `PhysicalRankOneRows` | Yes: `curvature_pos` in `IsStrengthDisk`; `κ > 0` and `|η″| = κ` in `HasConstantFrenetData`. |
| `deriv (normal γ)` | Frenet torsion | Yes: axis C^∞ (disk), `η` C³ with positive curvature (circle statement). |
| radius `κ⁻¹` with `κ = 0` | `IsAxisCircle` | Yes: `0 < κ⁻¹` is part of the definition. |
| `b₀⁻¹`, `λ⁻¹` | `DiskScale`, `RankOne.original/field` | Yes: `b₀, λ > 0` in `Covers`. |
| one-sided derivatives at 0 | `P, P₁, A₁`, `slope` | Well-defined: `a, p` C^∞ on `[0,δ)`, `δ > 0`; `derivWithin · (Ici 0)` is the right derivative at 0 and the ordinary derivative on `(0,δ)`. |
| two-sided `iteratedDeriv` at the origin | `jet` (profile, `f_m`, `Matches`) | Yes: `H, q, Λ, X` are C^∞ on the open disk/domain (`radius > 0`); `unshear` preserves a neighbourhood of the axis. |
| `k′/k`, `K⁻¹`, `τ/K`, division by `m(m−1)bK` | `Data.L₀`, `metric`, `velocity`, `selectFree`, moments | Yes on `J`: `k > 0` and smoothness on open `J`; `selectFree` divides only when `b ≠ 0`, `m ≥ 2`. |
| `deriv` of polynomial coefficient functions (`D`) | recursion | Yes on `J`: `J` is open and all coefficients are algebraic/differential expressions in `k, τ, s, f_m`, so values on `J` depend only on germs in `J`; behaviour off `J` cannot leak in. |
| truncated ℕ-subtraction | `m−1−i`, `m−2`, `m−1`, `c.higher (m−i) i` | Not triggered: every use has `2 ≤ m ≤ 4`, `i < m` (rows named explicitly are in range). `before`, `initial`, `row` at `m ≤ 1` are junk but never quantified over. |
| non-integrable interval integrals | `defectPotential`, `multiplier_mean`, `mixedC₂/C₀` | Integrands continuous where used (`t > 0` on `W` is assumed in the examples). |
| `Real.log` at `t ≤ 0`, `t⁻¹` at `t = 0` | example primitives / field | Excluded by `∀ x ∈ W, 0 < q x` in the controls. |
| empty `J` | `RankOneDisk`(2), `BinormalMixedRigidity` | (2) is vacuous on `∅`, harmless; Mixed assumes `J.Nonempty` (not actually needed: `ConstantOn ∅` is true). |
| unconstrained fields | `Data.f` when `b ≠ 0`; `higher i j` for `i+j ∉ {4,5}` | Not junk, but **irrelevant inputs**: they never enter the recursion; `HasDriftingMoments` reads only `c₃₁, c₂₂, c₁₃, c₀₄`. |

I found no place where a junk value makes a target hypothesis easier to satisfy or a conclusion easier to prove.

---

## 9. Can the hypotheses be met? Trivially true / trivially false?

- **Physical hypotheses (6.1, 6.2(1), 6.5(2))**: the witnesses assert explicit axisymmetric examples; by my hand
  checks the three primitives are exact Grad–Shafranov solutions with rank-one Hessian on the unit circle, and the
  stated constants (`A, a, F₀, A₀, Ψ₀, I = 1/2, P = −1, k = 1, τ = 0`) are mutually consistent
  (e.g. `2Λ(0) = −P − a′(0)` gives `I = 1/2`; Riccati holds with `s ≡ 0` in both branches). So the hypothesis
  bundle is not contradictory, in both branches and for both signs `ε`. Whether every clause of
  `IsAngularFilling`/`HasCoreData` holds for them is the content of the witnesses and must come from Lean.
- **`RankOneCircle`**: not vacuous; conclusion true in the examples (unit circle / radius 2); not trivially true
  (it asserts roundness of the axis from local Hessian data plus quasisymmetry).
- **`RankOneDisk`(1)**: not vacuous; existential conclusion, consistent in the examples. Not trivial: it packs
  gauge normalisations, the branch dichotomy, reconstruction and vanishing rows.
- **`RankOneDisk`(2)**: a universally quantified identity; hand-verified for `recentered` and (leading order) for
  `change`; neither trivially true nor false.
- **`TransverseKernelRigidity`**: hypotheses met by the vertical example (constant data). Conclusion non-trivial.
  Witness (ii) shows that dropping periodicity and row `(3,0)` admits non-constant solutions.
- **`BinormalMixedRigidity`**: hypotheses met by the mixed example. Eight scalar ODE constraints (Riccati + 7
  rows) on `k, τ, s, f₂, f₃`; no trivial reason for truth or falsity seen.
- **`BinormalSliceRigidity`(1)**: hypotheses met by the radial example. Conclusion (a) is partly forced by
  `recentered` (`row 2 1 = 4·energy′ + K d₃` when `e = j = 0`, so periodicity gives `d₃ = 0` and conserved energy,
  and `E ≥ K/4 > 0`) — consistent. **[hand check]** in the radial example `c₂₂ = −6`, `c₀₄ = 1`, so
  `p₁ + p₃ = 0`, matching `S″ = 0` for constant data; and `m′ = 1 + 2y/w = 0` ✓. Periodicity forces
  `∫ y/K = −L/2`, so `r` cannot vanish identically: the `r > 0` guard does not empty the conclusion.
  In the travelling-wave branch periodicity forces `c = −(1/2L)∫K < 0`, so (b) is not self-contradictory and (1)
  does **not** by itself assert constancy.
- **`BinormalSliceRigidity`(2)**: hypotheses met by the radial example; conclusion true there.

---

## 10. Points to settle in the comparison phase (noted blind, no verdict yet)

1. **Conventions**: `h, b, a₃, d₃, e, j` are derivatives of `H` while `higher i j` are Taylor coefficients;
   `P₁ = p″(0)`, `A₁ = a″(0)` (undivided); `I = Λ(0)`; tilt `s = ⟨X_x, b⟩/κ`; scaled frame components
   `N = κ⟨·,n⟩`, `L = ⟨·,b⟩/κ`; torsion sign `⟨n′, b⟩`; sheared variable `v = y + s x`.
2. **Branch definitions**: `InV` includes `c₃₁ = 0`, `c₄₀ ≥ 0`, (`c₄₀ = 0 → c₅₀ = 0`); `InL` includes `j = 0`,
   `e²/8 ≤ c₀₄`, (`e ≠ 0 → d₃ = 0`). Which of these are gauge choices, which positivity consequences, and does the
   source state each? (For `InL` the constant shift `s ↦ s + const` with `d₃ ↦ d₃ + 2e·const` looks like the gauge
   behind the last clause; `d₃ − 2se` is the invariant that appears in `recentered`.)
3. **Row sets**: Transverse = `(2,0),(3,0),(3,2),(4,0),(4,2),(4,3)`; Lower = all `m ≤ 3`; Mixed = Lower +
   `(4,2),(4,3)`. Row indexing `(m,i)` ↔ coefficient of `u^{m−1−i}vⁱ` at degree `m−1`.
4. **Global vs local**: Transverse and Slice(1) need a period on all of ℝ; Mixed is local on any interval.
5. **Slice(1) conclusion**: moment laws only where `(k′/k)² + (τ−I)² > 0`; constants
   `g = 2E² − 2I²E`, `lam = 2I`, `C = 2I − P`, `p₀ = 3c₃₁/4`, `p₁ = c₂₂/2`, `p₂ = 3c₁₃/4`, `p₃ = 3c₀₄`;
   the drift terms (`m′ = 1 + 2y/w`, `−S′` in the second law, no additive constants); travelling wave only when
   `k` is non-constant; (1) stops short of constancy while (2) asserts it only for physical disks.
6. **`ConstantOn`** concerns `k` and `τ` only.
7. **`RankOneCircle`** concludes a circular axis only (no rotational symmetry of the configuration); `κ` and `P`
   refer to the unscaled axis.
8. **`RankOneDisk`(1)**: orders of reconstruction (`q` to 4, `Λ` to 3, shape to 4), rows up to `m = 4`, the
   `ρ`-clauses (`multiplier`, mean zero, transport, relative bounds), and that the sign `ε` in `Covers` is the
   Hessian sign.
9. **`RankOneDisk`(2)** holds for every profile and needs only `RegularOn` and `RiccatiOn`.
10. **Witness coverage** (for the mechanical phase): `Covers`/`HasRows` are witnessed only with `ε = 1`,
    `c = (1,1)`; the doubled controls exercise only the hypotheses with `ε = −1`, `F₀ = A₀ = 4`. All physical
    witnesses have constant `k, τ, s`; non-constant data appear only in the two formal `Data` witnesses. The
    `Data` witness in `RankOneDisk_witness` has `K = 1`, so it cannot distinguish powers of `K` in `recentered`.
11. **Redundancies** (harmless, mention only if the source differs): `IsStrengthDisk.strength_pos`;
    `HasRows.free` vs. the `b = 0` clauses of `regular`/`periodic`; `HasRows.transverse` (follows from
    `Reconstructed.binormal`); `J.Nonempty` in Mixed.
12. Definitions in the import closure that no target uses (not reviewed further): `ForceFreeProfileOn`,
    `IsRegularBand`, `HasJointCharts`, `HasAngularLeaves`, `HasJointAtlas`, `HasFixedPhaseLine`,
    `IsOrbitProduct`, `HasCoreProducts`, `IsConstantSpeedOrbit`, `IsRotationSymmetry`,
    `HasIdentityTransverseReturn`, `HasAngularIdentities`, `HasRegularDefect`, the whole `BoozerDisk`/`Pressure*`/
    `TransportPairs`/`DiskTransport` family except `BoozerDisk.slope`, `BoozerDisk.jet`, `BoozerDisk.Matches`,
    `Pressure.Triple/det/Xu/Xv` and the `DiskPolynomial` operators, `IsPeriodicMomentSolution`,
    `HasRankOneFilling`, `FillingExample.{s, U, I, resonant, varying, pressure}`.
