# X171 — blind back-translation (careful statement referee, phase 1)

Time: 2026-12-13 23:55:58 EST (the time supplied in the referee prompt; this session has no shell, so I did not
run `date` myself).

Targets: `AngularRigidity`, `AngularRigidity_witness_resonant`, `AngularRigidity_witness_varying`,
`ForceFreeProfile`, `ForceFreeProfile_witness`, `PreferredHelicity`, `PressureRigidity` (all under
`QS/Statements/`).

Read: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, `swarm/X171/review/blind/FILES.txt`, the 15 comment-stripped files
of the packet, and these Mathlib sources: `LinearAlgebra/CrossProduct`, `Analysis/Calculus/FDeriv/Defs`,
`Analysis/Calculus/Deriv/Basic`, `Analysis/Calculus/Gradient/Basic`, `Analysis/Calculus/ContDiff/Defs`,
`Analysis/Calculus/ContDiff/FTaylorSeries`, `Analysis/InnerProductSpace/PiL2`, `Analysis/Normed/Lp/PiLp`,
`Algebra/Ring/Periodic`, `Topology/Connected/Basic`, `Order/Interval/Set/Defs`.

Not read: the natural-language source, `result.md`, `lean/statements/*.md`, the commented Lean files,
`rules/COMMON.md`, `lean/README.md` (the prompt restricted this turn to the rule, the packet and Mathlib).

Not done: no Lean was run. Parsing and precedence below are read by hand. All "hand check" paragraphs are my own
pen-and-paper mathematics, not Lean.

Coordinates: Lean indexes `Fin 3` as 0, 1, 2; I write x = x 0, y = x 1, z = x 2, R² = x² + y², and (R, φ, z) for
the right-handed cylindrical coordinates about the z-axis.

---

## 0. Overview

All seven targets are `def Name : Prop := …`. None is a `theorem`; nothing is asserted or proved in these files,
there is no `sorry`, and the witnesses are likewise only stated.

| Target | Plain meaning |
|---|---|
| `AngularRigidity` | Every "angular filling" (smooth MHS equilibrium on an open solid torus, foliated down to a closed field line by compact tori, each carrying Boozer angles in which the field strength is a non-constant function of one primitive angle combination) has a round circle as axis and is invariant under all rotations about that circle's axis. |
| `PreferredHelicity` | For an angular filling that is rotation-symmetric about its round axis, on every leaf the symmetry angle of the field strength is the poloidal one: in suitably marked Boozer angles (M, N) = (±1, 0), and in any Boozer angles the phase class is ± the poloidal winding class. |
| `ForceFreeProfile` | For an angular filling, any proportionality factor μ with curl B = μB on U is a smooth function of the label on U∖Γ. |
| `PressureRigidity` | The three above, joined: one (o, e, r) giving round axis, rotation symmetry, preferred helicity on every leaf, and the force-free profile. |
| `AngularRigidity_witness_resonant` | For every constant pressure p₀, the vacuum field ∇φ on an explicit solid torus is an angular filling, curl-free, with unit-circle axis, rotation-symmetric, and has on each leaf a (1, 0) representation in preferred marking whose φ-lines are the rotation orbits. |
| `AngularRigidity_witness_varying` | For every p₀, an explicit Solov'ev-type field with pressure p₀ − 10 s on the same solid torus is an angular filling, with a stated curl and with ∇p ≠ 0 off the axis. |
| `ForceFreeProfile_witness` | There exists an angular filling with p ≡ 0 and curl B = μB where μ vanishes nowhere on U and is not constant on U∖Γ. |

---

## 1. Mathlib notions used (checked in source)

- `EuclideanSpace ℝ (Fin 3)` = `PiLp 2 (fun _ : Fin 3 => ℝ)`: ℝ³ with ‖x‖ = √(Σ xᵢ²) and
  `inner ℝ x y = Σᵢ inner (x i) (y i)` = the dot product. `!₂[a, b, c]` = `WithLp.toLp 2 ![a, b, c]`.
  `EuclideanSpace.single j 1` = the j-th standard basis vector.
- `crossProduct a b = ![a 1 * b 2 - a 2 * b 1, a 2 * b 0 - a 0 * b 2, a 0 * b 1 - a 1 * b 0]`: the usual a × b.
- `fderiv ℝ f x`: the Fréchet derivative on the whole space (`fderivWithin … univ`). It is `0` when f is not
  differentiable at x. `deriv f t = fderiv ℝ f t 1`; `gradient f x = (toDual ℝ F).symm (fderiv ℝ f x)`; both
  inherit the junk value 0.
- `ContDiffOn ℝ ∞ f S` with `open scoped ContDiff`: `∞` is `((⊤ : ℕ∞) : WithTop ℕ∞)`, i.e. C^∞, **not** analytic
  (`ω` is the separate top element). `ContDiffOn` is "within S at each point of S"; on an open S this is ordinary
  smoothness and implies differentiability at each point of S. `ContDiff ℝ 1 f` is global C¹.
- `Function.Periodic f c`: ∀ x, f (x + c) = f x.
- `IsConnected S`: S nonempty and preconnected. `Set.OrdConnected I`: x, y ∈ I ⇒ [x, y] ⊆ I.
- `Nat.Coprime a b`: gcd a b = 1 (so (0, 0) is not coprime; (1, 0) and (0, 1) are).
- Products `ℝ × ℝ`, `ℝ × ℝ × ℝ = ℝ × (ℝ × ℝ)` carry the sup norm; only the topology and the linear structure
  matter here (smoothness, `fderiv`), so the choice of norm is immaterial.

---

## 2. Project definitions, unfolded

### 2.1 `Space`

- `E3` = ℝ³ (Euclidean).
- `cross v w` = v × w.
- `partialDeriv F x j i` = (DF(x) e_j)_i = ∂_j F_i(x): **first index is the direction, second the component**.
  Zero if F is not Fréchet differentiable at x.
- `curl F x` = (∂₁F₂ − ∂₂F₁, ∂₂F₀ − ∂₀F₂, ∂₀F₁ − ∂₁F₀) = the standard curl.
- `divergence F x` = Σᵢ ∂ᵢFᵢ(x).

### 2.2 `Curves`

- `IsClosedCurve γ L`: L > 0; γ : ℝ → ℝ³ is L-periodic, globally C¹, injective on [0, L), and γ′(t) ≠ 0 for all t.
  So γ parametrizes a C¹ embedded closed curve and L is its least period.
- `IsMagneticAxis U Γ B`: Γ ⊆ U and Γ = range γ for some closed curve γ with γ′(t) = B(γ(t)) for all t. That is: Γ
  is a closed field line of B lying in U, parametrized by the flow of B. Nothing here makes it a centre of nested
  surfaces; that comes from `IsAngularFilling`.

### 2.3 `Equilibrium`

- `IsEquilibrium U B p`: U open; B ∈ C^∞(U; ℝ³); p ∈ C^∞(U); B(x) ≠ 0 for all x ∈ U (**including on the axis**);
  div B = 0 on U; (curl B) × B = ∇p on U. Convention: J = curl B, J × B = ∇p, no μ₀.
- `ForceFreeProfileOn U Γ B s I`: for every function μ : ℝ³ → ℝ with curl B(x) = μ(x) B(x) for all x ∈ U, there
  is L : ℝ → ℝ, C^∞ on I, with μ(x) = L(s(x)) for all x ∈ U∖Γ.
  - Conditional on such a μ existing; vacuous for a field that is not Beltrami on U.
  - No regularity is assumed of μ; with B ≠ 0 smooth on U one has μ = (curl B · B)/|B|² on U, so μ is
    automatically smooth and unique on U. Its values off U are unconstrained and unused.
  - Nothing is claimed on Γ, at the endpoints of I, or about L outside I.

### 2.4 `LeafAngles`

- `SameAngle u v`: u − v ∈ 2πℤ.
- `HasBoozerCoefficients B s X v b c` (X : ℝ² → ℝ³, v ∈ ℝ², b, c ∈ ℝ): for **every** u ∈ ℝ², with x = X(u) and
  w = DX(u)[v],
  B(x)·w = b and ∇s(x)·(B(x) × w) / |∇s(x)|² = c.
- `IsJointChart S B s X`:
  1. X is globally C¹ (only C¹);
  2. range X = S;
  3. X(u) = X(v) ⇔ u₁ − v₁ ∈ 2πℤ and u₂ − v₂ ∈ 2πℤ;
  4. DX(u) is injective for every u;
  5. there are constants bθ, bφ, cθ, cφ with `HasBoozerCoefficients` for v = (1, 0) (pair bθ, cθ) and v = (0, 1)
     (pair bφ, cφ).

  Meaning. By 1–4, X descends to a C¹ embedding of the torus (ℝ/2πℤ)² onto S; write (θ, φ) = (u₁, u₂). Item 5:
  the covariant components B_θ = B·∂_θX = bθ and B_φ = B·∂_φX = bφ are constant on S. For the other pair put
  𝒥 := (∂_θX × ∂_φX)·∇s/|∇s|² (the Jacobian of (s, θ, φ), computable on the leaf alone) and write
  B = B^θ ∂_θX + B^φ ∂_φX (B is tangent to S in every use). Then B × ∂_θX = −B^φ 𝒥 ∇s and B × ∂_φX = B^θ 𝒥 ∇s,
  so cθ = −𝒥B^φ and cφ = 𝒥B^θ are constant on S. So X is a **leafwise Boozer chart**: field lines are straight
  (B^θ/B^φ = −cφ/cθ constant), 𝒥B^θ and 𝒥B^φ are constant (flux derivatives with respect to s, up to 2π and sign),
  and B_θ, B_φ are constant; hence 𝒥|B|² = cφ bθ − cθ bφ is constant.

  Not required: any orientation or marking of (θ, φ), any sign or non-vanishing of individual coefficients, any
  relation between charts on different leaves.

  Hand remark (uniqueness). With β := B♭ restricted to S and α(w) := ∇s·(B × w)/|∇s|², item 5 says
  β = bθ dθ + bφ dφ and α = cθ dθ + cφ dφ. α, β are pointwise independent (α(B) = 0, β(B) = |B|² > 0, α ≠ 0), so
  dθ, dφ are fixed constant combinations of α, β. Two joint charts of the same leaf therefore differ by an affine
  map of ℝ² with linear part in GL(2, ℤ). So (θ, φ) are determined up to integer relabelling and shifts.
- `HasPrimitivePhase B X M N b` (M, N ∈ ℤ, b : ℝ → ℝ): gcd(|M|, |N|) = 1; b is 2π-periodic; b is not constant;
  and |B(X(u))| = b(M u₁ − N u₂) for all u ∈ ℝ². I.e. |B| on the leaf is a non-constant function of the single
  angle Mθ − Nφ. No regularity is assumed of b (it is determined by |B|∘X, hence C¹ automatically; its
  2π-periodicity also follows from the rest). For a fixed X, (M, N) is determined up to overall sign
  ((−M, −N) with b(−·) also works).
- `IsPrimitiveRepresentation S B s X M N b` := `IsJointChart S B s X` ∧ `HasPrimitivePhase B X M N b`.

### 2.5 `Filling`

- `solidCover` = {(a, (ξ, η)) ∈ ℝ × ℝ² : ξ² + η² < 1} = ℝ × (open unit disc).
- `IsOpenSolidTorus U`: there is F : ℝ × ℝ² → ℝ³, C^∞ on ℝ × D, with F(ℝ × D) = U, DF(u) bijective at every
  u ∈ ℝ × D, and for u, v ∈ ℝ × D: F(u) = F(v) ⇔ (same disc point and first coordinates differ by 2πℤ). So U is
  the diffeomorphic image of (ℝ/2πℤ) × D: an open solid torus, open and connected. Nothing about its closure or
  boundary; it may be knotted.
- `leaf V s t` = {x ∈ V : s(x) = t}.
- `inside U Γ s t` = Γ ∪ {x ∈ U∖Γ : s(x) ≤ t}.
- `IsRegularLabel V B p s I` (used with V = U∖Γ): V open; I ⊆ ℝ open, order-connected, nonempty (a nonempty open
  interval, possibly unbounded); s(V) = I; s ∈ C^∞(V); ∇s ≠ 0 on V; B·∇s = 0 on V; for every t ∈ I the leaf
  {x ∈ V : s = t} is compact and connected; p is constant on every leaf.
- `IsAngularFilling U Γ B p s I`:
  1. `solid`: U is an open solid torus;
  2. `equilibrium`: `IsEquilibrium U B p`;
  3. `axis`: Γ ⊆ U is a closed field line of B;
  4. `label`: `IsRegularLabel (U∖Γ) B p s I`;
  5. `enclosed`: for every t ∈ I, Γ ∪ {x ∈ U∖Γ : s ≤ t} is compact and contains Γ in its interior;
  6. `shrinking`: for every open W ⊇ Γ there is t ∈ I with Γ ∪ {s ≤ t} ⊆ W;
  7. `angular`: for every t ∈ I there exist X, M, N, b (all depending on t, no continuity in t) with
     `IsPrimitiveRepresentation (leaf (U∖Γ) s t) B s X M N b`.

  In words: a smooth MHS equilibrium with nowhere-vanishing field on an open solid torus U; a closed field line Γ;
  a smooth regular label s on U∖Γ whose level sets are exactly the leaves, each compact, connected, tangent to B
  and isobaric; s **increases outward** (sublevel sets together with Γ are compact neighbourhoods of Γ, shrinking
  to Γ; U is their union); the axis value and the outer value of s are excluded (I is open; s is not required to
  extend to Γ and its values on Γ are never used); and every leaf carries Boozer angles in which |B| is a
  non-constant function of one primitive angle combination (leafwise quasisymmetry, helicity allowed to depend on
  the leaf).

  Consequences worth noting: p may be constant (vacuum and force-free fields are included); a leaf with constant
  |B| violates item 7, so such fillings are outside the hypothesis.

  Hand remark. The chart half of item 7 looks automatic: on each leaf α and β above are closed (div B = 0 with
  B·∇s = 0; and curl B·∇s = 0, which follows from the force balance with p constant on leaves) and
  ∫_leaf α∧β = ∫ |B|²/|∇s| dA ≠ 0, so the period matrix is non-degenerate and Boozer angles exist. If so, the
  real content of `angular` is the phase condition (dependence on one angle, non-constancy).

### 2.6 `Rotation`

- `IsAxisCircle Γ o e r`: |e| = 1, r > 0, Γ = {x : (x − o)·e = 0, |x − o| = r}. The round circle of radius r,
  centre o, in the plane through o normal to e.
- `rotateVector e v y` = cos v · y + sin v · (e × y) + (1 − cos v)(y·e) e: Rodrigues' rotation by angle v about e,
  right-handed, **a rotation only when |e| = 1**.
- `rotatePoint o e v x` = o + rotateVector e v (x − o).
- `IsRotationSymmetry U Γ B s I o e`: for every v ∈ ℝ, with ρ_v := rotatePoint o e v: ρ_v(U) = U;
  B(ρ_v x) = rotateVector e v (B x) for all x ∈ U (B is invariant as a vector field); and ρ_v maps each leaf
  {x ∈ U∖Γ : s = t}, t ∈ I, onto itself.
  Not stated directly but implied inside a filling: s∘ρ_v = s on U∖Γ (leaves partition U∖Γ), ρ_v(Γ) = Γ, and
  p∘ρ_v = p (p is leafwise constant and continuous). Γ enters only through the leaves.

### 2.7 `Marking`

- `HasWinding h k` (h : ℝ → ℝ², k ∈ ℤ): h is continuous on [0, 2π], h(2π) = h(0), and there is a continuous
  a : [0, 2π] → ℝ with a(2π) − a(0) = 2πk and h(u) = ρ(u)(cos a(u), sin a(u)) with ρ(u) > 0. I.e. h restricted to
  [0, 2π] is a closed loop avoiding the origin with winding number k (counter-clockwise from the first axis to the
  second). k is unique. If the loop meets the origin the predicate is false (no junk).
- `HasWindingPair w X m n`: the θ-loop u ↦ w(X(u, 0)) has winding number m and the φ-loop u ↦ w(X(0, u)) has
  winding number n.
- `coreProjection o f r x` = (|y − (y·f) f| − r, y·f), y = x − o. For unit f this is (R_f − r, Z_f): distance from
  the line o + ℝf minus r, and height along f. It is (0, 0) exactly on the circle of `IsAxisCircle Γ o f r`. The
  winding number of a loop's image is its poloidal winding about that circle, counted positive from the outward
  radial direction towards +f. Replacing f by −f negates it.
- `azimuthProjection o f d x` = ((x − o)·d, (x − o)·(f × d)): for orthonormal d ⟂ f, projection to the plane
  normal to f; winding number = toroidal winding about the line o + ℝf, right-handed about f.
- `IsPreferredMarking B o e r X`: there are f, d with f = ±e, |d| = 1, d·f = 0,
  B(o + r d)·(f × d) > 0, and
  - poloidal windings (about the circle, with respect to f): θ-loop −1, φ-loop 0;
  - toroidal windings (about f): θ-loop 0, φ-loop +1.

  So: f is the orientation of the symmetry axis for which B on the axis circle points in the right-handed
  toroidal direction; the φ-loop goes once the long way round in the direction of B on the axis without linking
  the axis circle; the θ-loop is a meridian, traversed **clockwise** in the (R_f, Z_f) half-plane (winding −1).
  This makes (outward, θ, φ) right-handed. d is otherwise free and immaterial (it only picks the base direction
  and the point of Γ where the sign of B is tested).
- `HasPreferredHelicity S B s o e r` is the conjunction of
  1. there exist X, M, N, b with `IsPrimitiveRepresentation S B s X M N b` and `IsPreferredMarking B o e r X`;
  2. for **all** X, M, N, b with `IsPrimitiveRepresentation S B s X M N b`:
     - (a) the poloidal windings of (θ-loop, φ-loop) with respect to **e** are (M, −N) or (−M, N);
     - (b) if X is a preferred marking then M ∈ {1, −1} and N = 0.

  Reading of (a): the integer class of the phase Mθ − Nφ takes values (M, −N) on the θ- and φ-loops, so (a) says
  this class equals ± the poloidal winding class. A chart-independent way of saying "the field strength depends
  only on a poloidal-type angle" (quasi-axisymmetric type). The overall sign is left free, as it must be.
  (b) follows from (a), uniqueness of winding numbers and f = ±e; it is a restatement, not extra content.
  The predicate is invariant under e ↦ −e.

### 2.8 `FillingExamples` (namespace `QS.FillingExample`)

- `q x` = x² + y² = R².
- `s x` = (R² − 1)² + R² z².
- `U` = {s < 1/4}; `Γ` = {R² = 1, z = 0} (unit circle in the plane z = 0); `I` = (0, 1/4); `north` = (0, 0, 1).
- `resonant x` = (−y/R², x/R², 0) = ∇φ (the field of a line current on the z-axis). Lean's `/` gives 0 where
  R = 0.
- `varying x` = (−2xz − y/R², −2yz + x/R², 4(R² − 1) + 2z²) = ∇s × ∇φ + ∇φ.
- `pressure p₀ x` = p₀ − 10 s(x).

---

## 3. The statements

### 3.1 `AngularRigidity`

> For all U, Γ ⊆ ℝ³, B : ℝ³ → ℝ³, p, s : ℝ³ → ℝ, I ⊆ ℝ: if (U, Γ, B, p, s, I) is an angular filling (2.5), then
> there exist o, e ∈ ℝ³ and r ∈ ℝ such that
> (i) |e| = 1, r > 0 and Γ is the round circle {(x − o)·e = 0, |x − o| = r}, and
> (ii) for every angle v, the rotation by v about the line o + ℝe maps U onto U, maps each leaf onto itself, and
> leaves B invariant as a vector field on U.

The conclusion does not mention p; its invariance is implied. The same e serves both conjuncts, so the rotation
is a genuine one.

### 3.2 `PreferredHelicity`

> For every angular filling (U, Γ, B, p, s, I) and all o, e, r such that Γ is the round circle (o, e, r) and the
> filling is rotation-symmetric about (o, e): for every t ∈ I the leaf {x ∈ U∖Γ : s = t} satisfies
> `HasPreferredHelicity` (2.7), i.e.
> (1) it has a Boozer chart with primitive phase that is a preferred marking;
> (2) for every Boozer chart with primitive phase (X, M, N, b) of that leaf, the poloidal windings of the θ- and
> φ-loops about Γ are ±(M, −N); and if the chart is a preferred marking then M = ±1 and N = 0.

### 3.3 `ForceFreeProfile`

> For every angular filling (U, Γ, B, p, s, I) and every μ : ℝ³ → ℝ with curl B = μB on U, there is L : ℝ → ℝ,
> smooth on I, with μ = L∘s on U∖Γ.

Force-freeness is not concluded; it is the inner hypothesis. If it holds then ∇p = 0 on U and p is constant.

### 3.4 `PressureRigidity`

> For every angular filling there exist o, e, r such that: Γ is the round circle (o, e, r); the filling is
> rotation-symmetric about (o, e); every leaf has preferred helicity with respect to (o, e, r); and
> `ForceFreeProfileOn U Γ B s I` holds.

Hand check: this is equivalent to `AngularRigidity ∧ PreferredHelicity ∧ ForceFreeProfile`. (⇐) is immediate.
(⇒) for `PreferredHelicity` uses that a round circle determines o, r and e up to sign, and that
`HasPreferredHelicity` is invariant under e ↦ −e.

**The conclusion contains nothing specific to pressure**: no statement about p, ∇p or a pressure profile. The
only pressure content is in the hypothesis. The name is the only link to pressure; to be checked against the
source in phase 2.

### 3.5 `AngularRigidity_witness_resonant`

> For every p₀ ∈ ℝ, with U = {(R²−1)² + R²z² < 1/4}, Γ the unit circle in z = 0, B = ∇φ, p ≡ p₀,
> s = (R²−1)² + R²z², I = (0, 1/4):
> (a) (U, Γ, B, p₀, s, I) is an angular filling;
> (b) curl B = 0 on U;
> (c) Γ is the round circle with centre 0, axis (0, 0, 1), radius 1;
> (d) the filling is rotation-symmetric about the z-axis;
> (e) for every t ∈ I there are X and b with: X is a Boozer chart of the leaf {s = t} with |B|∘X(θ, φ) = b(θ)
> ((M, N) = (1, 0), b non-constant, 2π-periodic); X is a preferred marking with respect to (0, north, 1); and
> ∂_φX(u) = R²·∇φ at X(u) = (−y, x, 0), i.e. the φ-lines are the rotation orbits at unit angular speed.

It asserts the hypothesis and the conclusion of `AngularRigidity`, all three hypotheses of `PreferredHelicity`,
and part (1) of its conclusion with (M, N) = (1, 0). It does not assert part (2) (the "for all charts" half).
Every field line is a closed circle (rotational transform 0 on every leaf).

### 3.6 `AngularRigidity_witness_varying`

> For every p₀ ∈ ℝ, with the same U, Γ, s, I, B = ∇s × ∇φ + ∇φ and p = p₀ − 10 s:
> (a) (U, Γ, B, p, s, I) is an angular filling;
> (b) curl B = (10y, −10x, 0) on U;
> (c) ∇p ≠ 0 on U∖Γ.

It asserts only the hypothesis of `AngularRigidity` plus two computed facts; it does not state the axis circle
or the symmetry. It shows the hypothesis is compatible with a non-zero pressure gradient and a field that is not
force-free off the axis.

### 3.7 `ForceFreeProfile_witness`

> There exist U, Γ, B, s, I and μ : ℝ³ → ℝ such that (U, Γ, B, 0, s, I) is an angular filling with p ≡ 0,
> curl B = μB and μ ≠ 0 at every point of U, and μ takes two different values on U∖Γ.

Purely existential; no explicit data in the Lean statement. It shows the inner hypothesis of `ForceFreeProfile`
can hold with a non-constant profile.

---

## 4. Junk values: where they can enter, and whether they are excluded

| Source of junk | Where used | Excluded? |
|---|---|---|
| `fderiv` = 0 off differentiability (`partialDeriv`, `curl`, `divergence`) | `IsEquilibrium.solenoidal`, `.balance`; `ForceFreeProfileOn`; witness clauses `curl … x = …` | Yes. Always evaluated at x ∈ U with U open and B C^∞ on U (same structure), or for explicit fields smooth near U. |
| `gradient p x` | `IsEquilibrium.balance`; `gradient (pressure p₀) x ≠ 0` | Yes. p smooth on open U; `pressure p₀` is a polynomial. In the witness a junk 0 would falsify the clause, not satisfy it. |
| `gradient s x` | `IsRegularLabel.regular`, `.tangent`; `HasBoozerCoefficients` | Yes. Evaluated on U∖Γ, which is open (`label.isOpen`) and where s is C^∞; chart points lie on a leaf ⊆ U∖Γ. |
| `deriv γ t` | `IsClosedCurve`, `IsMagneticAxis` | Yes. γ is globally C¹. |
| `fderiv ℝ X u` | `IsJointChart.immersion`, `HasBoozerCoefficients`, last clause of the resonant witness | Yes. X is globally C¹ in every occurrence (`IsJointChart.contDiff` sits in the same conjunction). |
| `fderiv ℝ F u` | `IsOpenSolidTorus` | Yes. F smooth on the open set ℝ × D; moreover the zero map is not bijective. |
| Division by ‖∇s‖² (x/0 = 0) | `HasBoozerCoefficients` | Yes. ∇s ≠ 0 on U∖Γ and range X is a leaf of U∖Γ in every use. |
| Division by q = R² | `resonant`, `varying` | Yes. R = 0 gives s = 1 ≥ 1/4, outside U; on U, R² ∈ (1/2, 3/2). |
| `rotateVector e v` not a rotation unless \|e\| = 1 | `IsRotationSymmetry` | Yes. \|e\| = 1 comes from `IsAxisCircle` with the same e (conjunct in 3.1 and 3.4, hypothesis in 3.2, explicit `north` in 3.5). |
| `coreProjection`, `azimuthProjection` meaningful only for unit f, orthonormal d | `IsPreferredMarking`, `HasPreferredHelicity` | Yes. f = ±e with \|e\| = 1 from `IsAxisCircle`; \|d\| = 1 and d·f = 0 are required. |
| Winding number of a loop through the origin | `HasWinding` | No junk: the predicate is false. Poloidal loops avoid the origin because leaves ⊆ U∖Γ. |
| Values of B, p off U; of s on Γ and off U; of μ off U; of L off I; of b, X as total functions | everywhere | Never read. `inside` adds Γ explicitly and reads s only on U∖Γ; B is read at points of U, Γ ⊆ U or leaves; symmetry reads B(ρ_v x) with ρ_v x ∈ U. |
| `Nat.Coprime` on `natAbs` | `HasPrimitivePhase` | (M, N) = (0, 0) is excluded, as it should be. |

I found no place where a junk value can satisfy a hypothesis or a conclusion.

---

## 5. Quantifiers and structure

- 3.1–3.4 quantify universally over **all** sets and total functions on ℝ³; the structure predicates restrict
  them only on U (and U∖Γ for s). Good: no hidden global regularity.
- Charts, helicities and profiles b are existential **per leaf**, with no continuity in t.
- In `ForceFreeProfileOn` the order is ∀ μ … ∃ L: L may depend on μ (it must; μ is unique on U anyway).
- In `HasPreferredHelicity` part (2) is universal over all primitive representations of the leaf, part (1)
  existential. Part (2a) uses `e`; parts (1), (2b) use f = ±e.
- `PreferredHelicity` quantifies over all (o, e, r) satisfying the two symmetry hypotheses; `PressureRigidity`
  asserts one such triple.
- Precedence read by hand: `F u = F v ↔ u.2 = v.2 ∧ SameAngle u.1 v.1` is (F u = F v) ↔ (… ∧ …);
  `inner … / ‖∇s‖ ^ 2 = c` is (inner …)/(‖∇s‖²) = c; in `HasPreferredHelicity`,
  `P → (A ∨ B) ∧ (Q → (M = 1 ∨ M = -1) ∧ N = 0)` is P → ((A ∨ B) ∧ (Q → ((M = 1 ∨ M = −1) ∧ N = 0))).
  `-x 1 / q x` is (−(x 1))/(q x).

---

## 6. Consistency, nonvacuity, triviality (hand checks)

### 6.1 The explicit examples satisfy what the witnesses claim

Domain. s ≥ 0 with s = 0 exactly on Γ. On U: R² ∈ (1/2, 3/2), z² < 1/2. ∇s = (x k, y k, 2R²z) with
k = 4(R²−1) + 2z²; for R > 0 it vanishes only on Γ, so ∇s ≠ 0 on U∖Γ. For t ∈ (0, 1/4), {s = t} is the surface
of revolution of the closed curve z² = (t − (R²−1)²)/R², R² ∈ [1−√t, 1+√t]: a compact connected torus, equal to
the leaf. s(U∖Γ) = (0, 1/4). `inside` = {s ≤ t}, compact, with Γ ⊆ {s < t} open; {s ≤ t} shrink to Γ.
Solid torus: F(a, (ξ, η)) = (√(1+ξ/2) cos a, √(1+ξ/2) sin a, η/(2√(1+ξ/2))) is smooth on ℝ × D, has
s∘F = (ξ² + η²)/4, invertible derivative, image U, and the required fibres.

Axis. γ(t) = (cos t, sin t, 0), L = 2π: γ′ = (−sin t, cos t, 0) equals both `resonant` and `varying` on Γ.

`resonant`. Smooth and non-zero on U, div = 0, curl = 0, so (curl B) × B = 0 = ∇p₀. B·∇s = 0. p constant.
Circle: {z = 0, |x| = 1} = Γ with |north| = 1. Symmetry: s and U depend on (R², z) only, B = ∇φ is equivariant.
Chart on a leaf: X(θ, φ) = (rotation by φ about z) applied to C(θ), with C a clockwise parametrization of the
cross-section curve in the half-plane φ = 0 with speed |C′| = c·R|∇s| (c fixed by total parameter 2π). Then
∂_φX = (−y, x, 0) = q·resonant; bφ = 1, cφ = 0, bθ = 0, cθ = −c (constant); |B| = 1/R = b(θ), non-constant
since R varies on the leaf; (M, N) = (1, 0). Marking: f = north (B on Γ equals north × d), θ-loop poloidal
winding −1 and toroidal 0, φ-loop poloidal 0 and toroidal +1. All clauses of 3.5 hold.

`varying`. Direct Cartesian computation: curl = (10y, −10x, 0) (matches the Lean literal);
(curl B) × B = (−10x k, −10y k, −20R²z) = −10∇s = ∇(p₀ − 10 s). div B = 0, B·∇s = 0, B ≠ 0 on U (toroidal
component 1/R). ∇p = −10∇s ≠ 0 on U∖Γ. Leaf condition: B, s are axisymmetric, so Boozer angles exist (2.5
remark) and rotations act on them by translations, whence |B| depends on one primitive combination;
non-constancy: at the two points z = 0 of the leaf, |B|² = 16t + 1/(1 ± √t), two different values. All clauses
of 3.6 hold.

`ForceFreeProfile_witness`. A candidate: ψ = z²(1 − R²/2) + (R²−1)²/8 (Grad–Shafranov operator Δ*ψ = 2,
non-degenerate minimum on the unit circle), F = √(F₀² − 4ψ), B = ∇ψ × ∇φ + F∇φ on {ψ < t₀} near the circle,
s = ψ, I = (0, t₀), p = 0. Then curl B = μB with μ = F′(ψ) = −2/F, nowhere zero and non-constant; |B| is
non-constant on every leaf (values 2t + F²/(1 ± √(8t)) at the two z = 0 points). So the statement is satisfiable.

### 6.2 Hypotheses can be met; no statement is vacuous

- `IsAngularFilling` is satisfiable (three independent examples above: vacuum, pressure-driven, force-free).
- `PreferredHelicity`'s three hypotheses hold jointly for `resonant` (and for the other two).
- `ForceFreeProfile`'s inner hypothesis holds with non-constant μ in the 6.1 candidate, with μ = 0 for
  `resonant`, and fails (vacuous case) for `varying`.

### 6.3 Trivially true or trivially false?

- `AngularRigidity`: neither, as far as I can see. Not vacuous (6.2). I looked for cheap counterexamples created
  by the formalization and found none: purely toroidal fields force axisymmetric leaves (leaves are unions of
  circular field lines); an axisymmetric field with a non-axisymmetric label fails the phase condition in
  general; per-leaf freedom of charts is only GL(2, ℤ) and shifts; the label enters the coefficients only up
  to a leafwise constant. Read as mathematics the statement is very strong: every exactly quasisymmetric MHS
  equilibrium (non-constant |B| on each surface) filling a solid torus down to its axis, **including vacuum and
  force-free fields and any helicity**, is axisymmetric about a round axis. To my knowledge that is not an
  established theorem in this generality. Whether the source claims exactly this is the phase 2 question.
- `PreferredHelicity`: looks true under its hypotheses, and not trivially so. Sketch: rotations preserve B, s and
  the leaf, hence α and β, hence act by translations (aθ, cφ-shifts with (a, c) primitive) in any joint chart;
  invariance of |B| with b non-constant forces Ma − Nc = 0; rotation orbits have poloidal winding 0 and the
  poloidal winding functional is primitive (the cross-section curve encloses the axis point by `enclosed`); so
  the windings are ±(M, −N). Part (1): the leaf avoids the symmetry axis, (poloidal, toroidal) windings give an
  isomorphism H₁(leaf) → ℤ², and a GL(2, ℤ) change of angles reaches the preferred marking; exactly one sign
  f = ±e has B along f × d on Γ.
- `ForceFreeProfile`: not trivial by itself (μ is constant along field lines, but leaves with closed field lines
  need more). Given `AngularRigidity` it is elementary: μ is then rotation-invariant and B-invariant;
  B_pol = Ψ′(s)∇s × ∇φ vanishes on a whole leaf or nowhere on it; where it does not vanish μ is leafwise
  constant, where B is purely toroidal on an open set μ = 0, the rest by continuity; smoothness of L follows
  from s being a submersion with connected fibres. So in `PressureRigidity` the last conjunct is cheap once the
  second holds.
- `PressureRigidity`: exactly as strong as the conjunction (3.4); dominated by `AngularRigidity`.
- Witnesses: each is a non-trivial true-looking statement (6.1); none is trivially true or false.

---

## 7. Points to hold against the source in phase 2

These are features of the Lean text that a natural-language statement could easily state differently. No verdict
yet.

1. All seven targets are `def … : Prop`; nothing is asserted.
2. `PressureRigidity`'s conclusion says nothing about pressure (3.4).
3. `AngularRigidity` covers p constant (vacuum, force-free) and every helicity (M, N); the conclusion is full
   continuous rotation symmetry about a **round** axis, of U, B and the leaves.
4. Hypothesis "non-constant |B| on **every** leaf" (through `b`), and gcd(|M|, |N|) = 1.
5. Quasisymmetry is stated leafwise in Boozer angles via four constant coefficients (B_θ, B_φ, 𝒥B^θ, 𝒥B^φ);
   (X, M, N, b) may vary with the leaf with no continuity.
6. Regularity: B, p, s, U smooth (C^∞, not analytic); leaf charts and the axis curve only C¹. In
   `HasPreferredHelicity` part (1) the produced chart is therefore also only C¹.
7. B ≠ 0 on all of U including Γ; the axis is parametrized by the flow (γ′ = B∘γ).
8. I is an open interval; s increases outward; s is not defined or constrained on Γ; U is exactly the union of Γ
   and the leaves; nothing about ∂U; U may be knotted.
9. p constant on leaves is a hypothesis (not derived), and no monotonicity or non-vanishing of ∇p is assumed.
10. Sign and unit conventions: (curl B) × B = ∇p, no μ₀.
11. Marking conventions: f = ±e chosen so that B on the axis is right-handed about f; φ-loop toroidal winding +1,
    poloidal 0; θ-loop poloidal winding −1 (clockwise in the (R, Z_f) half-plane), toroidal 0; phase Mθ − Nφ;
    conclusion M = ±1 (sign free), N = 0; the chart-free form ±(M, −N) uses `e`.
12. `ForceFreeProfile`: conditional on a Beltrami factor μ existing; profile claimed on U∖Γ only; L smooth on the
    open interval I only; no claim that L is non-constant or that p is constant (the latter is automatic).
13. `ForceFreeProfile_witness` is purely existential with p ≡ 0 and μ nowhere zero; the two `AngularRigidity`
    witnesses are for all p₀; `witness_varying` does not state the symmetry conclusion; `witness_resonant` does
    not state part (2) of the preferred helicity.
14. The witnesses all have helicity (1, 0) and a round axis. They test satisfiability of the hypotheses and
    non-triviality of profiles; none probes a hypothesis by showing the conclusion fails without it.
