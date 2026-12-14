# X182 statement referee: blind back-translation

Time: 2026-12-14 11:34:54 EST (the time given in the referee prompt; this turn had no shell, so `date` was not run).

Read for this phase: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, the packet `swarm/X182/review/blind/` (`FILES.txt` and
its 14 Lean files), and Mathlib source under `lean-pressure/.lake/packages/mathlib/`
(`Analysis/Calculus/FDeriv/Defs.lean`, `Gradient/Basic.lean`, `VectorField.lean`, `ContDiff/FTaylorSeries.lean`,
`LinearAlgebra/CrossProduct.lean`, `LinearAlgebra/Determinant.lean`, `Algebra/Ring/Periodic.lean`,
`Order/Interval/Set/Defs.lean`, `Topology/Connected/Basic.lean`, `Analysis/InnerProductSpace/PiL2.lean`).
Not read: the source, `result.md`, `lean/statements/*.md`, the un-stripped Lean files, `rules/COMMON.md`,
`lean/README.md`.

Targets: `NonzeroPairingJoin`, `NonzeroPairingJoin_witness`, `ResonantAzimuthal`, `ResonantAzimuthal_witness`.
All four are `def … : Prop`. The packet contains no proof of any of them.

## 1. Mathlib notions and their conventions

- `E3 = EuclideanSpace ℝ (Fin 3)`: ℝ³ with coordinates `x 0, x 1, x 2`, the Euclidean norm, `inner ℝ x y = Σ xᵢ yᵢ`.
  `!₂[a, b, c]` is the vector with those coordinates.
- `cross v w = v × w`, right-handed: `(v₁w₂ − v₂w₁, v₂w₀ − v₀w₂, v₀w₁ − v₁w₀)`.
- `fderiv ℝ f x`: the Fréchet derivative; **0 when `f` is not differentiable at `x`**. `gradient f x` is its Riesz
  representative, so it is also 0 off the differentiability set.
- `ContDiffOn ℝ ∞ f S` with `open scoped ContDiff`: `∞` is `((⊤ : ℕ∞) : WithTop ℕ∞)`, i.e. C^∞, **not** analytic
  (that would be `ω`). On an open `S` it is ordinary smoothness and makes `fderiv`/`gradient` the true derivative
  at every point of `S`. `ContDiff ℝ 1 X` is C¹ on the whole space.
- `HasDerivAt f f' t`: genuine two-sided derivative at `t`.
- `VectorField.lieBracket ℝ K B x = fderiv B x (K x) − fderiv K x (B x) = (K·∇)B − (B·∇)K`.
- `LinearMap.det`: determinant of an endomorphism; junk value 1 only when the module has no finite basis, which is
  not the case for `E3`.
- `Function.Periodic b c`: `b (x + c) = b x` for all `x`.
- `Set.OrdConnected`: order-convex. Open + order-convex + nonempty in ℝ is a nonempty open interval, possibly
  unbounded.
- `IsConnected = Nonempty ∧ IsPreconnected`.
- `Nat.Coprime m n`: `gcd m n = 1`; `Nat.Coprime 0 0` is false.
- Real division by 0 is 0.

## 2. Project definitions, unfolded

Only definitions reachable from the four targets are unfolded. Present in the packet but **not used** by any target:
`IsClosedCurve`, `IsMagneticAxis`, `ForceFreeProfileOn`, `solidCover`, `IsOpenSolidTorus`, `inside`,
`IsAngularFilling`, `HasJointCharts`, `changeAngles`, `HasJointAtlas`, `HasFixedPhaseLine`, `IsAxisCircle`,
`IsRotationSymmetry`, `IsExtendedAngularAction`.

### 2.1 Vector calculus (`Space.lean`)

- `partialDeriv F x j i = (DF(x) eⱼ)ᵢ = ∂ⱼFᵢ(x)`.
- `curl F = (∂₁F₂ − ∂₂F₁, ∂₂F₀ − ∂₀F₂, ∂₀F₁ − ∂₁F₀)`: the usual curl.
- `divergence F = Σᵢ ∂ᵢFᵢ`.

### 2.2 Regular band (`Equilibrium.lean`, `Filling.lean`, `RegularBand.lean`)

`leaf V s t = {x ∈ V : s(x) = t}`. Write `V_D = {x ∈ V : s(x) ∈ D}`.

`IsEquilibrium V B p`:
- E1 `V` open; E2 `B` is C^∞ on `V`; E3 `p` is C^∞ on `V`; E4 `B ≠ 0` on `V`; E5 `div B = 0` on `V`;
- E6 `(curl B) × B = ∇p` on `V`.

`IsRegularLabel V B p s I`:
- L1 `V` open; L2 `I ⊆ ℝ` open, order-convex, nonempty; L3 `s(V) = I`; L4 `s` is C^∞ on `V`;
- L5 `∇s ≠ 0` on `V`; L6 `B·∇s = 0` on `V`;
- L7 every leaf (`t ∈ I`) is compact; L8 every leaf is connected, in particular nonempty;
- L9 `p` is constant on every leaf.

`IsRegularBand V B p s I` = `IsEquilibrium V B p` and `IsRegularLabel V B p s I`.

`IsBandInterval I D`: `D ⊆ I`, `D` open, order-convex, nonempty. So `D` is a nonempty open subinterval of `I`.

### 2.3 Angular leaves (`LeafAngles.lean`, `RegularBand.lean`)

`SameAngle u v`: `u − v ∈ 2πℤ`.

`IsJointChart S B s X`, for `X : ℝ² → ℝ³` with coordinates `u = (θ, φ)`:
- C1 `X` is C¹ on ℝ²; C2 `X(ℝ²) = S`; C3 `X(u) = X(v) ⟺ u − v ∈ (2πℤ)²`; C4 `DX(u)` is injective for every `u`;
- C5 there are four real constants `bθ, bφ, cθ, cφ` such that for every `u`, with `x = X(u)`:
  `B(x)·∂θX(u) = bθ`, `B(x)·∂φX(u) = bφ`,
  `∇s(x)·(B(x) × ∂θX(u)) / |∇s(x)|² = cθ`, `∇s(x)·(B(x) × ∂φX(u)) / |∇s(x)|² = cφ`.

So `X` descends to a C¹ embedding of the torus ℝ²/(2πℤ)² onto `S`. When `S` lies in a level set of `s` with
`∇s ≠ 0` and `B` is tangent, the last two conditions say `B × ∂θX = cθ ∇s` and `B × ∂φX = cφ ∇s`. The four numbers
are constant over the whole leaf. The chart does not say which angle is poloidal.

`HasPrimitivePhase B X M N b`: `gcd(|M|, |N|) = 1` (hence `(M, N) ≠ (0, 0)`); `b : ℝ → ℝ` is 2π-periodic; `b` is not
constant; `|B(X(θ, φ))| = b(Mθ − Nφ)` for all `(θ, φ)`. Because `Mθ − Nφ` is onto ℝ, `b` is determined by `|B|∘X`,
and "`b` not constant" is exactly "`|B|` is not constant on `X(ℝ²)`".

`IsPrimitiveRepresentation S B s X M N b` = `IsJointChart S B s X` and `HasPrimitivePhase B X M N b`.

`HasAngularLeaves V B s I`: for every `t ∈ I` there are `X, M, N, b` forming a primitive representation of
`leaf V s t`. In particular `|B|` is non-constant on **every** leaf of the band.

`IsJointFamily V B s D X`, for `X : ℝ → ℝ² → ℝ³`: `(t, u) ↦ X_t(u)` is C^∞ on `D × ℝ²`, and for every `t ∈ D`,
`X_t` is a joint chart of `leaf V s t`.

`HasFamilyPhase B D X M N`: for every `t ∈ D` there is `b_t` with `HasPrimitivePhase B X_t M N b_t` (same `M, N` for
all `t`).

### 2.4 Angular action (`AngularAction.lean`)

`strengthSq B x = |B(x)|²`; `angularPairing B K x = B(x)·K(x)`.

`IsFreeCircleAction V Φ K`, for `Φ : ℝ → ℝ³ → ℝ³`, `K : ℝ³ → ℝ³`:
- F1 `(v, x) ↦ Φ_v(x)` is C^∞ on `ℝ × V`; F2 `K` is C^∞ on `V`; F3 `K ≠ 0` on `V`;
- F4 `Φ_v(V) = V` for every `v`; F5 `Φ_0 = id` on `V`; F6 `Φ_{v+w}(x) = Φ_v(Φ_w(x))` for `x ∈ V`;
- F7 for `x ∈ V`: `Φ_v(x) = x ⟺ v ∈ 2πℤ` (every orbit has least period exactly 2π);
- F8 for `x ∈ V` and every `v`: `d/dw Φ_w(x)` at `w = v` equals `K(Φ_v(x))`.

`IsActionPrimitive V B K Ψ`: `Ψ` is C^∞ on `V` and `∇Ψ = B × K` on `V`.

`HasRadialPrimitive V s I Ψ a`: there is `ψ : ℝ → ℝ`, C^∞ on `I`, with `ψ'(t) = a(t)` for `t ∈ I` and `Ψ = ψ∘s` on `V`.

`HasAngularOrbit Φ K X M N ε`: for every `u ∈ ℝ²`, `K(X(u)) = ε (N ∂θX(u) + M ∂φX(u))`, and for every `v`,
`Φ_v(X(u)) = X(u + vε(N, M))`. The direction `(N, M)` is the one along which the phase `Mθ − Nφ` is constant.

`IsRegularAngularAction V B s I Φ K Ψ A a`:
- R1 `IsFreeCircleAction V Φ K`.
- R2 (`orbit`) for every `t ∈ I` and **every** primitive representation `(X, M, N, b)` of `leaf V s t` there is
  `ε ∈ {1, −1}` with `HasAngularOrbit Φ K X M N ε`. (`ε` may depend on `t, X, M, N, b`.)
- R3 (`orientation`) for every band interval `D ⊆ I`, every joint family `X` over `D`, and every `M, N` with
  `HasFamilyPhase B D X M N`, there is one `ε ∈ {1, −1}` with `HasAngularOrbit Φ K X_t M N ε` for all `t ∈ D`.
- R4 `s(Φ_v x) = s(x)`; R5 `|B(Φ_v x)|² = |B(x)|²`; R6 `DΦ_v(x)[B(x)] = B(Φ_v x)`; R7 `det DΦ_v(x) = 1`
  (all for `x ∈ V`, all `v`).
- R8 `Ds(x)[K(x)] = 0`; R9 `D(|B|²)(x)[K(x)] = 0`; R10 `[K, B](x) = 0`; R11 `div K(x) = 0` (all for `x ∈ V`).
- R12 `A` is C^∞ on `I`; R13 `a` is C^∞ on `I`; R14 for every `t ∈ I`, `A(t) ≠ 0` or `a(t) ≠ 0`.
- R15 `IsActionPrimitive V B K Ψ`; R16 `HasRadialPrimitive V s I Ψ a`.
- R17 `B(x)·K(x) = A(s(x))` on `V`; R18 `∇Ψ(x) = a(s(x)) ∇s(x)` on `V`.
- R19 `|B|² K = A(s) B + a(s) ∇s × B` on `V`.

Consequences used below: `B × K = a(s) ∇s`, so `a(t) = 0` exactly when `K ∥ B` on the leaf `t`, and then
`K = (A(t)/|B|²) B`. R14 follows from R19 and F3. R7, R8, R9 follow from R11, R4, R5. R2 is compatible with F7:
`X(u + vε(N, M)) = X(u)` iff `v ∈ 2πℤ` because `gcd = 1`. The sign conventions of R15, R18, R19 agree with each other
(`B × (∇s × B) = |B|² ∇s`).

### 2.5 Rotations (`Rotation.lean`, `RotationMatch.lean`)

- `rotationField o e x = e × (x − o)`.
- `rotateVector e v y = cos v · y + sin v · (e × y) + (1 − cos v)(y·e) e` (Rodrigues). For `|e| = 1` this is the
  right-handed rotation of `y` by angle `v` about ℝe. For `|e| ≠ 1` it is not a rotation.
- `rotatePoint o e v x = o + rotateVector e v (x − o)`. For `|e| = 1`, `v ↦ rotatePoint o e v x` is the flow of
  `rotationField o e` (checked: `d/dv` of the formula equals `e × (rotated point − o)`).
- `MatchesRotationOn V s D K o e`: `K(x) = e × (x − o)` for every `x ∈ V` with `s(x) ∈ D`.

## 3. `NonzeroPairingJoin`

Quantifier order: `∀ V B p s I`, band, angular leaves, `∀ Φ K Ψ A a`, action, `∀ o e`, `|e| = 1`, `∀ D`, band
interval, `∀ t₀ ∈ D`, `A t₀ ≠ 0`, one-sided match, `⊢ ∃ E`.

In plain mathematics:

> Let `V ⊆ ℝ³`, `B`, `p`, `s`, `I` satisfy E1–E6 and L1–L9, with every leaf carrying a primitive representation.
> Let `(Φ, K, Ψ, A, a)` satisfy R1–R19. Let `o ∈ ℝ³`, `e` a unit vector, `D ⊆ I` a nonempty open interval and
> `t₀ ∈ D` with `A(t₀) ≠ 0`. Suppose that
> `K(x) = e × (x − o)` for all `x ∈ V` with `s(x) ∈ D`, `s(x) < t₀`,
> **or** `K(x) = e × (x − o)` for all `x ∈ V` with `s(x) ∈ D`, `s(x) > t₀`.
> Then there is an open interval `E` with `t₀ ∈ E ⊆ D` such that `K(x) = e × (x − o)` for all `x ∈ V` with
> `s(x) ∈ E`.

Remarks.
- `D` is open and contains `t₀`, so both `D ∩ (−∞, t₀)` and `D ∩ (t₀, ∞)` are nonempty. The one-sided hypothesis is
  never vacuous.
- The hypothesis asks for the match on the whole of `D` on one side. Since `D` is any subinterval, this is the same as
  a match on a one-sided neighbourhood of `t₀`.
- The conclusion is local: some `E ⊆ D` around `t₀`, not all of `D`. It uses the same `o` and `e` as the hypothesis.
- By continuity the hypothesis already gives the match on the leaf `t₀` itself (`∇s ≠ 0`, `D` open). The content of
  the conclusion is the extension to the other side.
- The conclusion says nothing about `B`, `p` or `Φ`.
- `p` enters only through E3, E6, L9. `Ψ` enters only through R15, R16, R18.
- "Nonzero pairing" is `A(t₀) = B·K ≠ 0` on the leaf `t₀`; nothing is assumed about `a(t₀)`.

## 4. `ResonantAzimuthal`

Quantifier order: `∀ V B p s I`, band, angular leaves, `∀ Φ K Ψ A a`, action, `∀ D`, band interval,
`∀ t ∈ D, a t = 0`, `⊢ ∃ o e c`, with `o, e, c` uniform over `D`. The binder `∀ t ∈ D` in the conclusion scopes to
the end of the statement.

In plain mathematics:

> Same standing hypotheses. Let `D ⊆ I` be a nonempty open interval on which `a ≡ 0` (equivalently `K ∥ B` on
> `V_D`). Then there are a point `o`, a unit vector `e` and a real `c ≠ 0` such that
> 1. `K(x) = e × (x − o)` for all `x ∈ V_D`;
> 2. `A(t) = c` for all `t ∈ D`;
> 3. for all `t ∈ D`, the leaf `{x ∈ V : s(x) = t}` is mapped onto itself by every rotation about the line `o + ℝe`;
> 4. for all `x ∈ V_D`, with `R = e × (x − o)`: `R ≠ 0`, `B(x) = (c/|R|²) R`, `curl B(x) = 0`, `Dp(x) = 0`.

So `B = c ∇φ` on the band, `φ` the azimuth about the oriented axis `(o, e)`: the vacuum field of a straight line
current, `|B| = |c| / dist(x, axis)`, and `K` is the rotation field about that axis.

Remarks.
- `K = e × (x − o)` holds exactly, so the orientation of `e` is fixed by `K`. The sign of `B` relative to `K` is
  carried by `c = A`. There is no normalisation such as `c > 0`.
- Independent content is item 1 together with `B = (c/|R|²) R`. Given these and the hypotheses, the rest follows:
  `c ≠ 0` and `R ≠ 0` from E4; item 2 from R17; item 3 from F8, R4, F4; `curl B = 0` because `V_D` is open;
  `Dp = 0` from E6. These extra conjuncts are redundant, not stronger.
- The resonant hypothesis is `a ≡ 0` on an open interval. A single leaf with `a(t₀) = 0` is not covered.
- `c / ‖R‖²` sits in the same conjunction as `R ≠ 0`, so the division is genuine.

## 5. The example data (`FillingExamples.lean`)

Write `ρ² = q = x₀² + x₁²`, `z = x₂`, `φ` the azimuth about the `x₂`-axis.
- `s = (ρ² − 1)² + ρ² z²`. `s ≥ 0`, and `s = 0` exactly on `Γ = {ρ = 1, z = 0}`.
- `U = {s < 1/4}`, `I = (0, 1/4)`, so `U \ Γ = {0 < s < 1/4}`. On `U`: `1/2 < ρ² < 3/2`, so no division by zero.
- `∇s = 2ρ(2(ρ² − 1) + z²) e_ρ + 2ρ² z e_z`, zero in `U` only on `Γ`.
- `north = e_z`.
- `resonant = (−x₁/q, x₀/q, 0) = e_φ/ρ = ∇φ`.
- `varying = ∇φ + ∇s × ∇φ = −2ρz e_ρ + (1/ρ) e_φ + (4(ρ² − 1) + 2z²) e_z`.
- `pressure p₀ = p₀ − 10 s`.

Hand computations (Cartesian, done in full):
- `curl resonant = 0`, `div resonant = 0` for `ρ > 0`.
- `div varying = 0`; `curl varying = (10x₁, −10x₀, 0)`; `(curl varying) × varying = −10 ∇s = ∇(p₀ − 10 s)`.
- `varying · ∇s = 0`, `resonant · ∇s = 0`.
- Leaves: for `t ∈ (0, 1/4)`, `{s = t}` is the surface of revolution of the closed curve
  `z² = (t − (w − 1)²)/w`, `w = ρ² ∈ [1 − √t, 1 + √t]`: compact, connected, a torus about the `x₂`-axis.
  `s(U \ Γ) = (0, 1/4)`.

## 6. `ResonantAzimuthal_witness`

For every real `p₀`, the conjunction of:
1. `IsRegularBand (U \ Γ) resonant (const p₀) s I`;
2. `HasAngularLeaves (U \ Γ) resonant s I`;
3. `IsRegularAngularAction (U \ Γ) resonant s I Φ K Ψ A a` with `Φ_v` = rotation by `−v` about the `x₂`-axis,
   `K(x) = −(e_z × x) = (x₁, −x₀, 0) = −ρ e_φ`, `Ψ ≡ 0`, `A ≡ −1`, `a ≡ 0`;
4. `IsBandInterval I I`.

This is an instance of every hypothesis of `ResonantAzimuthal` with `D = I`. The remaining hypothesis
`∀ t ∈ D, a t = 0` is not a conjunct but is immediate from `a = fun _ => 0`.

Hand check.
- 1: E1–E6 with `curl B = 0`, `∇p = 0`; L1–L9 from §5. Holds.
- 2: chart `X(θ, φ) = (ρ(θ) cos φ, ρ(θ) sin φ, z(θ))`, where `(ρ, z)(θ)` runs once round the section curve with
  `(ρ′, z′) = κρ(−∂_z s, ∂_ρ s)` and `κ` chosen to make the period 2π. Then `bθ = 0`, `bφ = 1`, `cθ = κ`, `cφ = 0`;
  `|B∘X| = 1/ρ(θ)`, `(M, N) = (1, 0)`, and `b = 1/ρ(·)` is non-constant since `ρ²` ranges over
  `[1 − √t, 1 + √t]`. Holds.
- 3: F1–F8 hold for the rotation group off the axis. R4–R11 hold by axisymmetry. `B·K = −1 = A`, `B × K = 0 = ∇Ψ`,
  `|B|² K = −e_φ/ρ = A·B`. R14: `A = −1`. Direct.
  R2 needs an argument because it quantifies over all charts: `|B| = 1/ρ` has finite level sets on the section, so a
  line `Mθ − Nφ = const` maps onto one circle about the axis; `B·(ρ e_φ) = 1` with constant `bθ, bφ` forces constant
  angular speed `N bθ + M bφ`, and one turn in parameter length 2π forces it to be ±1. That gives `ε`. R3 follows
  from R2 by continuity in `t` on the connected `D`. I believe 3 holds; R2 and R3 are the parts a proof must work
  for.
- 4: holds.

The conclusion of `ResonantAzimuthal` is true on this instance with `o = 0`, `e = −e_z`, `c = −1`:
`(−e_z) × x = K`, `A = −1 = c`, `B = (−1/ρ²)(−ρ e_φ) = e_φ/ρ`. So the instance is not a counterexample, and it
exercises the orientation convention (`e` flipped, `c` negative).

## 7. `NonzeroPairingJoin_witness`

For every real `p₀`, the conjunction of two instances on the same `V = U \ Γ`, `s`, `I`.

Instance A (left disjunct):
1. `IsBandInterval I I`;
2. `IsRegularBand (U \ Γ) resonant (const p₀) s I`;
3. `HasAngularLeaves (U \ Γ) resonant s I`;
4. the action of §6 item 3 (`A ≡ −1`, `a ≡ 0`);
5. `‖−e_z‖ = 1`;
6. for every `t₀ ∈ I`: `K(x) = (−e_z) × x` for all `x ∈ U \ Γ` with `s(x) ∈ I`, `s(x) < t₀`.

Instance B (right disjunct):
7. `IsRegularBand (U \ Γ) varying (p₀ − 10 s) s I`;
8. `HasAngularLeaves (U \ Γ) varying s I`;
9. `IsRegularAngularAction (U \ Γ) varying s I Φ K Ψ A a` with `Φ_v` = rotation by `v` about the `x₂`-axis,
   `K(x) = e_z × x = ρ e_φ`, `Ψ = −s`, `A ≡ 1`, `a ≡ −1`;
10. `∇(p₀ − 10 s) ≠ 0` on `U \ Γ`;
11. `‖e_z‖ = 1`;
12. for every `t₀ ∈ I`: `K(x) = e_z × x` for all `x ∈ U \ Γ` with `s(x) ∈ I`, `s(x) > t₀`.

Each instance supplies every hypothesis of `NonzeroPairingJoin` with `D = I`, `o = 0`. `A t₀ ≠ 0` and `t₀ ∈ D` are
not conjuncts but are immediate (`A` is the constant ∓1; `I` is nonempty by item 1).

Hand check of instance B.
- 7: §5 computations give E5, E6, L6; `B ≠ 0` because its `e_φ` component is `1/ρ`; `p` is a function of `s`. Holds.
- 8: chart `X(θ, φ) = Rot_z(φ + ν(θ)) (ρ(θ), 0, z(θ))` with `(ρ′, z′) = λ(−∂_z s, ∂_ρ s)`,
  `λ = Cρ/(1 + |∇s|²)`, `ν′ = bθ − C|∇s|²/(1 + |∇s|²)`; `C` fixed by the 2π period of the curve, `bθ` by
  periodicity of `ν`. Then `bφ = 1`, `cφ = −1`, `cθ = C − bθ`. `|B∘X|² = (1 + |∇s|²)/ρ²` depends on `θ` only,
  `(M, N) = (1, 0)`. Non-constant: at the two points with `z = 0` it equals `1/(1 ± √t) + 16t`. Holds.
- 9: `B·K = 1 = A`; `B × K = −∇s = ∇Ψ = a ∇s`; `ψ(t) = −t`;
  `|B|² K = (1 + |∇s|²)∇φ = B − ∇s × B = A·B + a ∇s × B`. Direct. R2, R3 by the argument of §6 (`B·(ρ e_φ) = 1`
  again; `|B|` is real-analytic and non-constant on the section, so its level sets there are finite).
- 10, 11, 12: hold (`∇p = −10∇s`; 12 is true on all of `U \ Γ`).

Instance A: items 2–4 are §6; 5 holds; 6 holds on all of `U \ Γ`.

What the witness shows: the hypotheses are jointly satisfiable for each disjunct, once with `a ≡ 0` and constant
pressure, once with `a ≠ 0`, `A ≠ 0` and `∇p ≠ 0`, and with both orientations of `e`. In both instances `K` is the
rotation field on the whole band, so the conclusion holds there for trivial reasons. The witness cannot show that a
strictly one-sided match ever occurs.

## 8. Where junk values could enter

| Source | Where | Excluded? |
|---|---|---|
| `fderiv`/`gradient` = 0 off differentiability | `curl B`, `div B`, `∇p`, `∇s`, `∇Ψ`, `div K`, `[K, B]`, `D(‖B‖²)`, `DΦ_v`, `Dp` in the conclusion | Yes. Every evaluation is at `x ∈ V`, `V` is open (E1/L1), and `B, p, s, K, Ψ, Φ_v` are C^∞ on `V` (E2, E3, L4, F2, R15, F1). |
| `fderiv X` = 0 | C4, C5, `HasAngularOrbit` | Yes. `X` is C¹ on all of ℝ² (C1). |
| `/ ‖∇s‖²` | C5 | Yes. Charts are always of `leaf V s t` with `t ∈ I` (or `t ∈ D ⊆ I`), so `X(u) ∈ V` and L5 applies. |
| `c / ‖R‖²` | `ResonantAzimuthal` conclusion | Yes. `R ≠ 0` is asserted alongside; with the junk value the equation would force `B = 0`, against E4. |
| `x / q x` | `resonant`, `varying` | Yes. `q > 1/2` on `U`. On the `x₂`-axis both fields take junk values, outside `U`. |
| `LinearMap.det` = 1 without a finite basis | R7 | Yes. `E3` is finite-dimensional. |
| Rodrigues formula with `‖e‖ ≠ 1` | `rotatePoint` | Yes. `‖e‖ = 1` is a conjunct of the `ResonantAzimuthal` conclusion; `rotatePoint` does not occur in the join. `‖north‖ = 1`. |
| Values off the domain | `B, p, s, K, Ψ, Φ_v` off `V`; `A, a` off `I`; `ψ` off `I` | Unconstrained and never read: all conclusions are at `x ∈ leaf ⊆ V`, `t ∈ D ⊆ I`, and `Φ_v` keeps `V` (F4), so `K(Φ_v x)`, `Φ_v(Φ_w x)` stay in `V`. |
| `b` off the range of the phase | `HasPrimitivePhase` | None: `(M, N) ≠ (0, 0)` makes the phase onto ℝ. |
| `Nat.Coprime` on `natAbs` | `HasPrimitivePhase` | Excludes `(0, 0)`; sign-blind, as intended. |
| Empty sets | `V`, leaves, `D`, `E` | Excluded by L2, L3, L8 and `Nonempty` in `IsBandInterval`. |

No junk value reaches either target or either witness.

## 9. Can the hypotheses be met? Trivially true or false?

- Hypotheses: yes for both targets, by the witness instances, which I verified by hand apart from R2/R3 and the chart
  existence, where I give the argument (§6, §7). The witnesses are stated as `Prop`s; the packet does not show them
  proved.
- Internal consistency of `IsRegularAngularAction`: the 2π normalisation of F7 agrees with R2; the signs in R15, R18,
  R19 agree; no clause contradicts another on the examples.
- `ResonantAzimuthal`: not trivially true (the conclusion is a rigidity statement) and I found no cheap
  counterexample. Checked: for `B = c∇φ` with any admissible label the conclusion holds (compact leaves tangent to
  `B` are unions of full circles; F7 forces `K = ±ρ e_φ`, `A = ±c`). For axisymmetric `B` with `K ∥ B` the
  equilibrium equation forces `B = c∇φ`, `∇p = 0`. From the hypotheses alone I could derive `∇p = 0` on the band;
  I did not attempt `curl B = 0` or the rotation claim. Truth in general is not established here.
- `NonzeroPairingJoin`: not trivially true. It is a unique-continuation claim across the leaf `t₀` in the C^∞ class
  (no analyticity is assumed anywhere). I found no cheap counterexample; a counterexample would need a
  quasisymmetric equilibrium that is axisymmetric on one side of a leaf and not on the other. Truth is not
  established here.

## 10. Points to settle in the comparison

1. Neither target assumes `HasJointAtlas`, `HasFixedPhaseLine` or `HasJointCharts`. Without a joint family R3 is
   vacuous. If the source argues through smooth families of charts, the Lean statements claim more.
2. `(Φ, K, Ψ, A, a)` is universally quantified: the statements hold for any data satisfying R1–R19, not for one
   constructed action.
3. `HasAngularLeaves` requires `|B|` non-constant on every leaf of the whole band `I`, not only over `D`.
4. R2 quantifies over charts that are only C¹.
5. `ResonantAzimuthal` covers `a ≡ 0` on an open interval only, with one axis and one `c` for all of `D`.
6. `NonzeroPairingJoin` concludes on some `E ⊆ D` around `t₀`, with the hypothesis' own `(o, e)`; it needs a match
   on all of `D` on one side.
7. Orientation: `K = e × (x − o)` exactly, `c = A` signed, no sign normalisation.
8. Smoothness is C^∞ throughout, not analytic.
9. In the `ResonantAzimuthal` conclusion, `c ≠ 0`, `R ≠ 0`, `A = c`, leaf invariance, `curl B = 0`, `Dp = 0` are
   redundant given item 1 and the formula for `B`.
10. The witnesses omit as explicit conjuncts `∀ t ∈ D, a t = 0` (resonant) and `A t₀ ≠ 0` (join); both are immediate
    from the constant functions chosen.
