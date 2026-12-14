# X184 — blind back-translation (careful statement referee)

Time: 2026-12-14 13:26:59 EST (as supplied in the referee prompt; this session has no shell, so `date` was not run).

Targets: `QS/Statements/{FormalRotation, BinormalKernelRotation, BinormalTraceRotation}.lean` and their `_witness` files.

Read for this phase: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, `swarm/X184/review/blind/FILES.txt`, all 23 project
files in the blind packet, and Mathlib source. Nothing else: no source, no `result.md`, no `lean/statements/*.md`, no
unstripped Lean. `rules/COMMON.md` and `lean/README.md` (named by the rule) were also left unread, because the prompt
said to read nothing else yet. No Lean was run.

Notation below: ℝ³ = `E3` with Euclidean norm and dot product, coordinates x = (x₀, x₁, x₂). "Smooth" always means
C^∞ (`ContDiffOn ℝ ∞`), never analytic. "Hand-checked" means I did the computation myself on paper in this phase.

---

## 1. Mathlib notions, as confirmed in source

| Lean | Meaning | Off-domain / junk |
|---|---|---|
| `EuclideanSpace ℝ (Fin 3)` | `PiLp 2`, ℝ³ with ‖x‖ = √Σxᵢ², `inner ℝ x y` = Σ xᵢyᵢ | — |
| `!₂[a,b,c]` | `WithLp.toLp 2 ![a,b,c]`, the vector (a,b,c) | — |
| `crossProduct a b` | (a₁b₂−a₂b₁, a₂b₀−a₀b₂, a₀b₁−a₁b₀), the usual right-handed cross product | — |
| `fderiv ℝ f x` | Fréchet derivative on the whole space (`fderivWithin … univ`) | **0** if f is not differentiable at x |
| `deriv γ t` | `fderiv ℝ γ t 1` | 0 if not differentiable |
| `gradient f x` | Riesz dual of `fderiv ℝ f x` | 0 if not differentiable |
| `iteratedFDeriv ℝ m f x` | m = 0: the value f x (as a 0-linear map); m+1: `fderiv` of the m-th one, uncurried | **0** from the first order at which the previous iterate fails to be differentiable at x. Depends only on the germ of f at x. |
| `ContDiffOn ℝ ∞ f S` | C^∞ within S; `∞` = `((⊤ : ℕ∞) : WithTop ℕ∞)`, distinct from `ω` (analytic) | every such S in the targets is open, so this is ordinary C^∞ on S |
| `∫ v in a..b, f v` | `∫ Ioc a b − ∫ Ioc b a`, Lebesgue/Bochner | 0 if not integrable |
| `VectorField.lieBracket ℝ V W x` | `fderiv W x (V x) − fderiv V x (W x)` | inherits `fderiv` junk |
| `LinearMap.det` | determinant (on ℝ³: the true one) | 1 without a finite basis; not relevant |
| `Module.finrank` | dimension (finite here) | 0 if infinite; not relevant |
| `IsConnected S` | nonempty and preconnected | — |
| `Set.OrdConnected D` | x, y ∈ D ⇒ [x,y] ⊆ D | — |
| `Function.Periodic f c` | f(x+c) = f(x) for all x | — |
| `x / y`, `y⁻¹`, `Real.sqrt`, `Real.log` | — | x/0 = 0, 0⁻¹ = 0, √(negative) = 0, log(nonpositive): junk |

Norms on `ℝ × ℝ` and `ℝ × ℝ × ℝ` are sup norms; they enter only through the topology and `fderiv`, so the choice is
immaterial.

---

## 2. Project definitions used by the targets, unfolded

Only definitions reachable from the six target files are unfolded. Defined in the packet but **not used** by any
target, hence not hypotheses of anything here: `ForceFreeProfileOn`, `resonant`, `IsRegularBand`, `HasJointCharts`,
`HasAngularLeaves`, `changeAngles`, `HasJointAtlas`, `HasFixedPhaseLine`, `MatchesRotationOn`, `IsRotationSymmetry`,
`HasPrimitiveSignature`, `HasIdentityTransverseReturn`, `IsOrbitProduct`, `HasCoreProducts`, `orbitDisk`,
`meanMagneticForm`, `lieMagneticForm`, `defectPotential`, `labelDefect`, `HasAngularIdentities`, `HasRegularDefect`.

### 2.1 Vector calculus (`Space`)
- `cross v w` = v × w.
- `partialDeriv F x j i` = ∂ⱼFᵢ(x) = (DF(x)eⱼ)ᵢ.
- `curl F` = (∂₁F₂−∂₂F₁, ∂₂F₀−∂₀F₂, ∂₀F₁−∂₁F₀): the standard curl. `divergence F` = Σᵢ ∂ᵢFᵢ.

### 2.2 Curves and axis (`Curves`)
- `IsClosedCurve γ L`: L > 0; γ : ℝ → ℝ³ is C¹, L-periodic, injective on [0, L), γ′(t) ≠ 0 for all t. (So L is the
  minimal period and the image is a C¹ embedded circle.)
- `IsMagneticAxis U Γ B`: Γ ⊆ U and Γ is the image of a closed curve γ with γ′(t) = B(γ(t)) for all t, i.e. Γ is a
  closed integral curve of B.

### 2.3 Equilibrium (`Equilibrium`)
`IsEquilibrium U B p`: U open; B, p smooth on U; B ≠ 0 on U; div B = 0 on U; (curl B) × B = ∇p on U.
(Magnetohydrostatics with J = curl B, J × B = ∇p, and a nowhere-vanishing field.)

### 2.4 Leaf angles (`LeafAngles`)
- `SameAngle u v`: u − v ∈ 2πℤ.
- `HasBoozerCoefficients B s X v b c`: for every u ∈ ℝ², with x = X(u), w = DX(u)[v]:
  B(x)·w = b and ∇s(x)·(B(x) × w)/‖∇s(x)‖² = c.
- `IsJointChart S B s X`: X : ℝ² → ℝ³ is C¹; range X = S; X(u) = X(v) ⇔ u₁−v₁ ∈ 2πℤ and u₂−v₂ ∈ 2πℤ; DX(u)
  injective for all u; and there are **constants** b_θ, b_φ, c_θ, c_φ with the Boozer-coefficient property for
  v = (1,0) and v = (0,1).
  In words: S is a C¹ embedded 2-torus with angle coordinates (θ, φ) in which the covariant components B·∂_θX,
  B·∂_φX are constant on S and the two numbers ∇s·(B×∂_θX)/|∇s|², ∇s·(B×∂_φX)/|∇s|² are constant on S. Writing a
  tangent vector as w = αB + β ∇s×B, these two functionals are |B|²α and |B|²|∇s|²β·(1/|∇s|²), so the four constants
  determine the coordinate vector fields; this is a (Boozer-type) straight-field-line chart with constant covariant
  components.
- `HasPrimitivePhase B X M N b`: gcd(|M|, |N|) = 1; b is 2π-periodic; b is not constant; ‖B(X(u))‖ = b(M u₁ − N u₂)
  for all u. (Field strength depends on one helical angle Mθ − Nφ only, and genuinely varies.)
- `IsPrimitiveRepresentation S B s X M N b` = joint chart + primitive phase.

### 2.5 Filling (`Filling`)
- `solidCover` = ℝ × {(y,z) : y² + z² < 1}.
- `IsOpenSolidTorus U`: there is F smooth on `solidCover` with image U, DF(u) bijective at every u ∈ `solidCover`,
  and F(u) = F(v) ⇔ (disc coordinates equal and first coordinates differ by a multiple of 2π). So U is the
  diffeomorphic image of S¹ × open disc.
- `leaf V s t` = {x ∈ V : s(x) = t}. `inside U Γ s t` = Γ ∪ {x ∈ U∖Γ : s(x) ≤ t}.
- `IsRegularLabel V B p s I`: V open; I ⊆ ℝ open, order-connected, nonempty (a nonempty open interval, possibly
  unbounded); s(V) = I; s smooth on V; ∇s ≠ 0 on V; B·∇s = 0 on V; for every t ∈ I the leaf is compact and
  connected (in particular nonempty); p is constant on each leaf.
- **`IsAngularFilling U Γ B p s I`**:
  - (F1) U is an open solid torus;
  - (F2) (B, p) is an equilibrium on U;
  - (F3) Γ ⊆ U is a closed integral curve of B;
  - (F4) s is a regular label on U∖Γ with value interval I;
  - (F5) for every t ∈ I, `inside t` is compact and Γ ⊆ interior(`inside t`);
  - (F6) for every open W ⊇ Γ there is t ∈ I with `inside t` ⊆ W;
  - (F7) for every t ∈ I the leaf {x ∈ U∖Γ : s = t} has a primitive representation (X, M, N, b); M, N, b may depend
    on t.

  Consequences I use later: by (F5), s(x) → inf I as x → Γ (x ∉ Γ), so **the core is the lower end of I**, and by
  (F6) the sets `inside t` are a neighbourhood basis of Γ. The value of s on Γ itself is never used.

### 2.6 Angular action (`AngularAction`, `RegularBand`)
- `strengthSq B` = ‖B‖². `angularPairing B K` = B·K.
- `IsFreeCircleAction V Φ K`: (v,x) ↦ Φ_v(x) smooth on ℝ × V; K smooth on V; K ≠ 0 on V; Φ_v(V) = V for all v;
  Φ₀ = id on V; Φ_{v+w} = Φ_v∘Φ_w on V; for x ∈ V, Φ_v(x) = x ⇔ v ∈ 2πℤ; d/dw Φ_w(x) at w = v equals K(Φ_v(x)).
  (A free smooth action of ℝ/2πℤ on V with generator K.)
- `IsActionPrimitive V B K Ψ`: Ψ smooth on V and ∇Ψ = B × K on V.
- `HasRadialPrimitive V s I Ψ a`: there is ψ smooth on I with ψ′ = a on I and Ψ = ψ∘s on V.
- `HasAngularOrbit Φ K X M N ε`: with k = ε·(N, M) ∈ ℝ²: for all u, K(X(u)) = DX(u)[k] and Φ_v(X(u)) = X(u + v k)
  for all v. (In the chart the action is translation along the direction in which Mθ − Nφ is constant.)
- `IsBandInterval I D`: D is a nonempty open order-connected subset of I.
- `IsJointFamily V B s D X`: (t,u) ↦ X_t(u) smooth on D × ℝ² and each X_t is a joint chart of the leaf s = t.
- `HasFamilyPhase B D X M N`: for each t ∈ D some b_t with `HasPrimitivePhase B X_t M N b_t`.
- `IsRegularAngularAction V B s I Φ K Ψ A a`:
  - free circle action (Φ, K) on V;
  - *orbit*: for every t ∈ I and **every** primitive representation (X, M, N, b) of the leaf, there is ε = ±1 with
    `HasAngularOrbit Φ K X M N ε`;
  - *orientation*: for every band interval D ⊆ I, every joint family X over D and every M, N with family phase, one
    sign ε = ±1 works for all t ∈ D;
  - on V: s∘Φ_v = s; ‖B‖²∘Φ_v = ‖B‖²; DΦ_v(x)[B(x)] = B(Φ_v(x)); det DΦ_v(x) = 1; ds(K) = 0; d‖B‖²(K) = 0;
    [K, B] = 0; div K = 0;
  - A, a smooth on I; for t ∈ I, A(t) ≠ 0 or a(t) ≠ 0;
  - Ψ smooth on V with ∇Ψ = B × K; Ψ = ψ∘s with ψ′ = a;
  - on V: B·K = A(s); ∇Ψ = a(s)∇s; ‖B‖²K = A(s)B + a(s) ∇s × B.
- `IsExtendedAngularAction U Γ B s I Φ K Ψ A a`: the above on V = U∖Γ, **and** (Φ, K) is a free circle action on all
  of U (so K is smooth and nonzero on Γ too, and every orbit in U, including Γ, has minimal period 2π), **and** Ψ is
  smooth on U with ∇Ψ = B × K on U.

### 2.7 Axial and core data (`AxialData`, `CoreAction`)
- `fieldTangent B` = B/‖B‖. `fieldCurvature B x` = D(B/‖B‖)(x)[B(x)/‖B(x)‖] = κ, the curvature vector of the field
  line through x.
- `HasAxialStrength Γ B p F₀`: F₀ > 0; ‖B‖² = F₀ on Γ; p constant on Γ; dp = 0 on Γ; ∇‖B‖² = 2F₀κ on Γ; κ ≠ 0
  somewhere on Γ.
- **`HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀`**:
  - (C1) extended angular action (2.6);
  - (C2) on all of U: ‖B‖²∘Φ_v = ‖B‖²; DΦ_v(x)[B(x)] = B(Φ_v(x)); det DΦ_v(x) = 1; [K,B] = 0; div K = 0;
  - (C3) axial strength with constant F₀;
  - (C4) κ ≠ 0 at **every** point of Γ;
  - (C5) for x ∈ Γ the Φ-orbit of x is exactly Γ;
  - (C6) A₀ > 0 and B·K = A₀ on Γ;
  - (C7) K = (A₀/F₀)B on Γ;
  - (C8) Ψ = Ψ₀ on Γ and dΨ = 0 on Γ.

### 2.8 Rotation (`Rotation`, `RotationMatch`, `RotationJets`, `CoreRotation`)
- `IsAxisCircle Γ o e r`: ‖e‖ = 1, r > 0, Γ = {x : (x−o)·e = 0, ‖x−o‖ = r}: Γ is the round circle of centre o and
  radius r in the plane through o normal to the unit vector e. o and r are determined by Γ; e only up to sign.
- `rotateVector e v y` = cos v·y + sin v·(e × y) + (1 − cos v)(y·e)e (Rodrigues; right-handed rotation by v about e).
  `rotatePoint o e v x` = o + rotateVector e v (x − o).
- `rotationField o e x` = e × (x − o), the generator of that rotation.
- `MatchesRotationToAllOrders S K o e`: for every x ∈ S and every m ∈ ℕ, D^m(K − e×(·−o))(x) = 0. Full ambient
  Fréchet derivatives in all directions of ℝ³, **including m = 0** (K = e×(x−o) on S). I.e. the ∞-jet of K along S
  is that of the rigid rotation field.
- `MatchesRotationNearCore U Γ K o e`: there is an open W with Γ ⊆ W ⊆ U and K = e×(x−o) on W.
- `DenseNonzeroSpeedNearCore I a`: there is t₀ ∈ I such that every nonempty open subinterval D of I ∩ (−∞, t₀)
  contains a t with a(t) ≠ 0. Equivalently {a ≠ 0} is dense in (inf I, t₀). Since I is open, (inf I, t₀) is
  nonempty, so this is never vacuous. By 2.5 the lower end of I is the core.

### 2.9 Hessian (`NormalJets`)
- `primitiveHessian Ψ x` = D(∇Ψ)(x) : ℝ³ → ℝ³, the Hessian as an operator. `primitiveRank Ψ x` = rank of it.

### 2.10 Current defect (`ActionAverage`)
- `parallelCurrentCoeff B x` = μ(x) := (curl B·B)/‖B‖².
- `actionMean Φ f x` = (1/2π)∫₀^{2π} f(Φ_v(x)) dv.
- `currentDefect B Φ x` = δ(x) := (1/2π)∫₀^{2π} μ(Φ_v(x)) dv − μ(x): the orbit average of μ minus μ.

---

## 3. The three statements in plain mathematics

**Common setting (S).** U, Γ ⊆ ℝ³; B : ℝ³→ℝ³; p, s : ℝ³→ℝ; I ⊆ ℝ; Φ : ℝ→ℝ³→ℝ³; K : ℝ³→ℝ³; Ψ : ℝ³→ℝ;
A, a : ℝ→ℝ; F₀, A₀, Ψ₀ ∈ ℝ; o, e ∈ ℝ³; r ∈ ℝ, all universally quantified, subject to
(F) `IsAngularFilling U Γ B p s I`, (C) `HasCoreData …`, (X) `IsAxisCircle Γ o e r`.

In words: a smooth magnetohydrostatic equilibrium with nowhere-zero field on an open solid torus U, foliated off its
magnetic axis Γ by compact connected tori s = const shrinking to Γ, each carrying Boozer-type angles in which |B| is
a non-constant function of a single primitive helical angle (quasisymmetry leaf by leaf); a free 2π-periodic flow Φ
with generator K realising the symmetry on every leaf and extending smoothly and freely across the axis, preserving
B, |B|² and volume, with ∇Ψ = B×K on U, K = (A₀/F₀)B and B·K = A₀ > 0 on the axis, |B|² = F₀ and ∇|B|² = 2F₀κ on
the axis, κ ≠ 0 everywhere on the axis; and the axis is a round circle with centre o, radius r, unit normal e.

### 3.1 `FormalRotation`
> Assume (S) and that a ≠ 0 on a dense subset of (inf I, t₀) for some t₀ ∈ I. Then
> 1. there is n ∈ {e, −e} such that every derivative of every order m ≥ 0 of K(x) − n×(x−o) vanishes at every
>    point of Γ; and
> 2. every derivative of every order m ≥ 0 of δ = ⟨μ⟩_Φ − μ vanishes at every point of Γ, where μ = (curl B·B)/|B|².

The sign n is one vector for the whole circle (∃n is outside ∀x∈Γ). Item 2 is outside the scope of ∃n.

### 3.2 `BinormalKernelRotation`
> Assume (S), that K agrees with x ↦ e×(x−o) to infinite order at every point of Γ (with this same e), and that at
> **every** x ∈ Γ the Hessian of Ψ has rank exactly 1 and annihilates e. Then K(x) = e×(x−o) on an open
> neighbourhood W of Γ contained in U.

### 3.3 `BinormalTraceRotation`
> Assume (S), that K agrees with x ↦ e×(x−o) to infinite order at every point of Γ, and that at **some** x ∈ Γ,
> e·(Hess Ψ(x) e) ≠ 0. Then K(x) = e×(x−o) on an open neighbourhood W of Γ contained in U.

Neither 3.2 nor 3.3 assumes `DenseNonzeroSpeedNearCore`; neither concludes anything about B, p, s or Φ directly
(only K). 3.1 concludes nothing about B directly either.

---

## 4. The three witnesses in plain mathematics

All are `def … : Prop` in the packet (stated; whether proved is for the mechanical phase).

**Shared example data (`FillingExamples`).** q = x₀²+x₁² (= R²), z = x₂; s = (q−1)² + q z²; U = {s < 1/4};
Γ = {q = 1, z = 0} (unit circle in z = 0); I = (0, 1/4); north = e_z;
`varying` = (−2x₀z − x₁/q, −2x₁z + x₀/q, 4(q−1) + 2z²); `pressure p₀` = p₀ − 10 s.

Hand-checked: in cylindrical components `varying` = (B_R, B_φ, B_z) = (−2zR, 1/R, 4(R²−1)+2z²) = ∇s×∇φ + ∇φ;
div B = 0; curl B = −10R e_φ; (curl B)×B = −10∇s = ∇(p₀ − 10s). On U, q ∈ (1/2, 3/2), so the divisions by q are
safe. s has the single critical point (R,z) = (1,0) in q > 0, so U is a solid torus with nested tori s = t.
With K = e_z × x: B·K = 1, B×K = −∇s, B = K on Γ, |B|² = 16t + 1/q on the leaf s = t at z = 0 (not constant on a
leaf), |B|² = 1 on Γ, ∇|B|² = −2e_R = 2κ on Γ, μ = −10/|B|² is rotation invariant.
Not hand-checked in detail: existence of the Boozer chart on each leaf (standard for axisymmetric nested tori), and
the universally quantified *orbit*/*orientation* clauses (I sketched why they hold: the four Boozer constants fix
the coordinate vector fields, so rotation acts as a translation in any chart, and non-constant b forces its
direction to be ±(N, M)).

### 4.1 `FormalRotation_witness`
> For all p₀, C ∈ ℝ, with label s₂ = s², interval I₂ = (0, 1/16), a(t) = −1/(2√t):
> `IsAngularFilling U Γ varying (p₀−10s) s₂ I₂`, and
> `HasCoreData` for Φ_v = rotation by v about the z-axis, K = e_z × x, Ψ = −s − C, A ≡ 1, a, F₀ = 1, A₀ = 1,
> Ψ₀ = −C, and Γ is the axis circle with o = 0, **e = −north**, r = 1, and `DenseNonzeroSpeedNearCore I₂ a`, and
> a is unbounded below on I₂.

Consistent with the hand check: Ψ = −√s₂ − C, ψ′(t) = −1/(2√t) = a(t), a(s₂)∇s₂ = −∇s = B×K. This instantiates
all four hypotheses of `FormalRotation` simultaneously, with the same data. Two deliberate stresses: (i) e = −north
while K = north × x, so the conclusion holds only with n = −e: the disjunction n = e ∨ n = −e is needed;
(ii) the label s² makes a blow up at the core, showing the hypotheses do not bound a near the axis. C shows Ψ₀ is
free.

### 4.2 `BinormalKernelRotation_witness`
`RankExamples`: `rankOneField Ψ` = q⁻¹((e_z×x)×∇Ψ + e_z×x) = ∇φ×∇Ψ + ∇φ.
`HasRankOneFilling Ψ n p₀`: with B = `rankOneField Ψ`, p = p₀ − Ψ, there are W ⊆ ℝ³ and b > 0 with q > 0 on W,
`IsAngularFilling W Γ B p Ψ (0,b)` (the label is Ψ itself), `HasCoreData W Γ B p Ψ (0,b)` (rotation about z,
K = e_z×x, Ψ, A ≡ 1, a ≡ 1, F₀ = A₀ = 1, Ψ₀ = 0), dΨ ≠ 0 on W∖Γ, and on Γ: rank Hess Ψ = 1 and
Hess Ψ(x)v = (v·n(x)) n(x).

> For all p₀: Γ is the axis circle (0, north, 1); K = north × x matches the rotation field (0, north) to all orders
> on Γ (trivially: the difference is identically 0); `HasRankOneFilling radialPrimitive id p₀`; and on Γ,
> rank Hess = 1 and Hess·north = 0.

`radialPrimitive` = (t−1)²/8 + (3/2)((t²/2+t)log t − 5t²/4 + t + 1/4) − 3(t log t − t + 1)z² + z⁴, t = q.
Hand-checked: 4tΨ_tt + Ψ_zz = t (i.e. Δ*Ψ = R², which is the Grad–Shafranov equation for flux −Ψ, F = 1,
p = p₀ − Ψ); Ψ = 0, ∇Ψ = 0 on Γ; at (1,0,0) Hess Ψ = diag(1,0,0) = e_R⊗e_R, so n = id (x is the unit radial vector
on Γ), rank 1, kernel ∋ e_z. Near Γ, Ψ ≈ τ²/8 − (3/2)τ²z² + z⁴ (τ = t−1), positive off Γ. Not hand-checked: that a
suitable (W, b) exists with all filling clauses (compact connected leaves, Boozer charts, non-constant |B|).
This instantiates every hypothesis of `BinormalKernelRotation`; the conclusion holds in it trivially (K is the
rotation field everywhere).

### 4.3 `BinormalTraceRotation_witness`
> For all p₀: the same axis circle and all-orders match; `IsAngularFilling U Γ varying (p₀−10s) s I` and
> `HasCoreData` with Ψ = −s, A ≡ 1, a ≡ −1, F₀ = A₀ = 1, Ψ₀ = 0; `HasRankOneFilling verticalPrimitive (·↦north) p₀`;
> and on Γ: rank Hess(−s) = 2, north·Hess(−s)north = −2, north·Hess(verticalPrimitive)north = 1.

Hand-checked: Hess s at (1,0,0) is diag(8,0,2), so Hess(−s) = diag(−8,0,−2): rank 2, binormal entry −2.
`verticalPrimitive` = (t−1)⁴ + (t/2 − 24t(t−1)²)z² + (48t²−32t)z⁴ − 64tz⁶/5 satisfies 4tΨ_tt + Ψ_zz = t, vanishes
with its gradient on Γ, and has Hess = diag(0,0,1) = e_z⊗e_z at (1,0,0): rank 1, binormal entry 1.
So the hypothesis ∃x, e·He ≠ 0 is exercised twice: rank 2 with negative sign, rank 1 with positive sign.

---

## 5. Junk values: where they can enter, and whether excluded

| # | Place | Risk | Excluded? |
|---|---|---|---|
| J1 | `iteratedFDeriv ℝ m (K − rotationField o e) x`, x ∈ Γ (hypothesis in 3.2/3.3, conclusion in 3.1) | junk 0 at orders where the previous iterate is not differentiable; in conclusion position that would make 3.1(1) *weaker* than stated | Yes. (C1) gives K smooth on the open set U ⊇ Γ, the rotation field is affine, and `iteratedFDeriv` depends only on the germ. These are true jets. |
| J2 | `iteratedFDeriv ℝ m (currentDefect B Φ) x`, x ∈ Γ (conclusion 3.1(2)) | smoothness of δ near Γ is **not a stated hypothesis** (`HasAngularIdentities.defect_smooth` is not assumed) | Yes, but only by an argument: μ is smooth on U (B smooth, nonzero, U open), (v,x) ↦ Φ_v(x) is smooth on ℝ×U with values in U, so x ↦ ∫₀^{2π} μ(Φ_v x)dv is smooth on U by differentiation under the integral. A proof must supply this; if it failed, the Lean conclusion would be weaker, never stronger. |
| J3 | interval integral in `actionMean` | 0 if integrand not integrable | Yes for x ∈ U: integrand continuous on [0,2π]. Values at x ∉ U are junk but irrelevant (germ at Γ ⊆ U open). |
| J4 | `parallelCurrentCoeff`: division by ‖B‖² | x/0 = 0 | Yes on U (B ≠ 0). |
| J5 | `curl`, `divergence`, `lieBracket`, `fieldCurvature`, `gradient (strengthSq B)`, `fderiv p`, `fderiv (Φ v)` | `fderiv` junk 0 | Yes: all evaluated at points of U (or U∖Γ), open, where B, p, K, Φ_v, B/‖B‖ are smooth. |
| J6 | `primitiveHessian Ψ x` = `fderiv (gradient Ψ) x`, x ∈ Γ | two nested junk-prone derivatives | Yes: Ψ smooth on open U ⊇ Γ (C1). It is the true, symmetric Hessian. |
| J7 | `gradient s`, `fderiv s` | junk on Γ, where s is unconstrained | Yes: only ever evaluated on U∖Γ (open; s smooth there). s on Γ is never used: `inside` adds Γ by hand. |
| J8 | `HasBoozerCoefficients`: division by ‖∇s‖² | x/0 = 0 | Yes: evaluated on leaves ⊆ U∖Γ where ∇s ≠ 0. |
| J9 | `fieldTangent`: ‖B‖⁻¹ | 0⁻¹ = 0 | Yes on U. |
| J10 | `A₀ / F₀` in (C7) | division by 0 | Yes: F₀ > 0. |
| J11 | `deriv γ` | junk 0 | Yes: γ is C¹ on ℝ. |
| J12 | A, a outside I; B, p, K, Ψ, Φ outside U | unconstrained | Harmless: every clause is relativised to I, U or U∖Γ, and the conclusions use germs at Γ and a set W ⊆ U. |
| J13 | witnesses: `x/q`, `(q x)⁻¹`, `Real.log (q x)`, `Real.sqrt t` | junk at q ≤ 0, t ≤ 0 | Yes: on U, q > 1/2; `HasRankOneFilling` carries `∀ x ∈ W, 0 < q x`; a is used only on I₂ = (0,1/16). |
| J14 | I may be unbounded (e.g. (−∞, c)) | none | Allowed by `IsRegularLabel`; `DenseNonzeroSpeedNearCore` still makes sense. |

No junk value is left unexcluded by the hypotheses. J2 is the only one not excluded *syntactically*.

---

## 6. Quantifiers and scoping

- Q1. All data (U, Γ, B, p, s, I, Φ, K, Ψ, A, a, F₀, A₀, Ψ₀, o, e, r) are universally quantified in all three
  statements, in the same order and with the same three structural hypotheses (F), (C), (X).
- Q2. `FormalRotation` parses as F → C → X → Dense → ((∃n, (n=e ∨ n=−e) ∧ Match n) ∧ (∀x∈Γ, ∀m, …)). One sign for
  all of Γ. n is in fact unique: order 0 gives K = n×(x−o) on Γ and K ≠ 0 there.
- Q3. In 3.2/3.3 the all-orders match is assumed for the **same** e that appears in `IsAxisCircle`. No loss:
  `IsAxisCircle Γ o e r ⇔ IsAxisCircle Γ o (−e) r`, and both Hessian conditions are invariant under e ↦ −e. So the
  output of 3.1 (with n) feeds 3.2/3.3 after renaming e := n.
- Q4. 3.2: ∀x ∈ Γ (rank 1 ∧ He = 0). 3.3: ∃x ∈ Γ (e·He ≠ 0). Asymmetric on purpose or not: to be compared.
- Q5. Conclusion of 3.2/3.3: ∃ open W, Γ ⊆ W ⊆ U, K = rotation field on W. A neighbourhood of the axis, not all
  of U, and not a statement about a specified `inside t`.
- Q6. `DenseNonzeroSpeedNearCore`: ∃t₀ ∈ I, ∀D. Only the part of I below t₀ matters.
- Q7. (F7) is ∀t ∃(X, M, N, b): the helicity (M, N) may a priori vary with the leaf. The *orbit* clause in (C1) is
  ∀ over all representations of every leaf.
- Q8. Redundancies inside the hypotheses (harmless): `HasAxialStrength.curved` (∃) follows from (C4) (∀);
  `orientation` follows from `orbit` plus continuity; (C2) repeats on U what (C1) has on U∖Γ; `decomposition`
  follows from `pairing` and `speed`; dΨ = 0 on Γ follows from ∇Ψ = B×K and (C7).
- Q9. Constants are pinned by the data rather than free: F₀ = |B|² on Γ, A₀ = B·K on Γ, Ψ₀ = Ψ on Γ, A and a on I,
  Ψ up to an additive constant; and with (X): speed of K on Γ is A₀/√F₀ and the period is 2π, so A₀ = r√F₀ and
  K = ±e×(x−o) on Γ. So order m = 0 of 3.1(1) is already forced by the hypotheses; the content is m ≥ 1.

---

## 7. Consistency, nonvacuity, triviality

**Can the hypotheses be met?** Yes, by my hand check of the examples in §4, up to the items listed there as not
checked in detail (Boozer charts and the universally quantified chart clauses for the axisymmetric examples; the
existence of (W, b) for the two rank-one examples).
- `FormalRotation`: all four hypotheses hold for the Solov'ev-type field `varying` with label s².
- `BinormalKernelRotation`: all hypotheses hold for `rankOneField radialPrimitive` (Hess = e_R⊗e_R on Γ).
- `BinormalTraceRotation`: all hypotheses hold for `varying` with Ψ = −s (rank 2) and for
  `rankOneField verticalPrimitive` (rank 1, Hess = e_z⊗e_z).
I found no pair of clauses in (F), (C), (X) that contradict each other. Compatibility checks done: free 2π-period
on Γ versus (C7) forces A₀ = r√F₀ (true in the examples: 1 = 1·1); |B|² constant on Γ versus non-constant |B| on
every leaf is reconciled by ∇|B|² = 2F₀κ ≠ 0; (C8) is consistent with Ψ = ψ∘s only as a limit at inf I.

**Trivially true?** No. None of the conclusions follows by unfolding. In every witness the conclusion does hold
(K is exactly the rotation field, δ ≡ 0), as it must.
- 3.1(2) is not independent of 3.1(1): given (1), invariance of Γ under Φ, [K,B] = 0 and the flow equation, the jet
  of Φ_v along Γ is that of the rotation and the jet of μ along Γ is rotation invariant, which gives (2). So (2) is
  a corollary-level addition, not an extra theorem.
- 3.2/3.3 are "formal ⇒ exact" statements for merely C^∞ (not analytic) data. That is not automatic: for general
  smooth fields infinite-order agreement on Γ implies nothing nearby. The content is that the equilibrium and
  symmetry equations make it so under the Hessian condition.

**Trivially false?** I found no counterexample and none that is cheap. K is pinned by (B, s) (chart direction on
each leaf, sign by A₀ > 0), so each statement is a statement about the equilibrium itself; a counterexample would be
an exactly quasisymmetric, non-axisymmetric equilibrium around a round circular axis. I did not prove the
statements.

**`DenseNonzeroSpeedNearCore` in 3.2/3.3.** It is absent there but implied: in both cases Hess Ψ(x) ≠ 0 for some
x ∈ Γ, so (Hessian symmetric, by J6) there is a direction w with w·Hw ≠ 0, Ψ is strictly monotone along the short
ray x + ρw, and every shell {t₁ < s < t₂} near the core meets that ray in an interval, so ψ cannot be constant on
any interval near inf I. Hence a = ψ′ is not identically zero on any subinterval near the core.

**Coverage of the two binormal statements** (not a statement in the packet; my own bookkeeping). Ψ∘Φ_v = Ψ on U
(since dΨ(K) = (B×K)·K = 0), so rank Hess Ψ is a constant d along Γ, and Hess Ψ kills the tangent, so d ∈ {0,1,2}.
- d = 1: pointwise H = λν⊗ν, so e·He = λ(ν·e)², zero iff He = 0. Either some e·He ≠ 0 (3.3) or He ≡ 0 (3.2).
  Fully covered.
- d = 2: covered by 3.3 unless e·H(x)e = 0 for every x ∈ Γ, which needs an indefinite Hessian. No semidefiniteness
  is assumed in the targets (`HasPrimitiveSignature` is unused), so this sub-case is **not covered**.
- d = 0 (Hess Ψ ≡ 0 on Γ): **not covered** by either statement.

---

## 8. Points to carry into the comparison

Each is something a natural-language source could say differently; none is judged here.

1. **What is assumed versus derived.** (C) is a long list of "core" facts taken as hypotheses: the action extends
   smoothly and freely across the axis, K = (A₀/F₀)B and B·K = A₀ > 0 on Γ, ∇|B|² = 2F₀κ, κ ≠ 0 on all of Γ, the
   orbit of Φ on Γ is Γ, invariances on all of U. If the source derives these from the filling alone, the Lean
   statements are conditional on them.
2. **Sign of the axis.** 3.1 concludes a match with e or −e; 3.2/3.3 assume the match with e. Check the source's
   orientation convention.
3. **"To all orders"** is encoded as vanishing of all ambient Fréchet derivatives of K − e×(x−o) at points of Γ,
   order 0 included. Check against "formal power series in the distance to the axis" or similar.
4. **Second conclusion of 3.1.** The current defect is ⟨μ⟩_Φ − μ with μ = (curl B·B)/|B|², mean over v ∈ [0,2π],
   normalised by 2π. Check the source's definition (sign, normalisation, J·B/B² versus J·B/B).
5. **Conclusions speak of K only.** Nothing in the targets says B, p, s are rotation invariant or that
   Φ_v = `rotatePoint` near Γ (`IsRotationSymmetry` exists but is unused). If the source claims axisymmetry of the
   field, that is a further (if short) step.
6. **"Near the core"** is an unspecified open W with Γ ⊆ W ⊆ U.
7. **Rank and kernel conditions.** 3.2: rank exactly 1 and He = 0 at every point; 3.3: e·He ≠ 0 at one point, no
   rank assumption. e is the circle's normal (the binormal of Γ up to sign). The names say "kernel" and "trace";
   the Lean condition in 3.3 is the single entry e·He, not a trace of the Hessian.
8. **Uncovered cases** d = 0 and indefinite d = 2 (§7). Check whether the source claims an exhaustive case split.
9. **Nonresonance hypothesis** `DenseNonzeroSpeedNearCore` (a ≠ 0 densely below some t₀) is present in 3.1 only.
   Check the source's wording (e.g. "a ≢ 0 near the axis", "a ≠ 0 near the axis", "non-resonant") against "dense".
10. **Regularity class**: everything C^∞, charts X only C¹, γ only C¹. No analyticity anywhere.
11. **Filling conventions**: label regular only off the axis; s unconstrained on Γ; I any open interval with the
    core at its lower end; (M, N) allowed to depend on the leaf; |B| required non-constant on every leaf.
12. **J2**: smoothness of the current defect near Γ is implied, not assumed.
