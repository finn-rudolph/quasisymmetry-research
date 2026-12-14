# X174 — blind back-translation (statement referee, careful)

Time: 2026-12-14 02:55:01 EST (as supplied in the referee prompt; this session has no shell, so `date` was not run).

Phase: BLIND only. Read so far: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, the packet
`swarm/X174/review/blind/` (FILES.txt and all 25 Lean files in it, comments already stripped), and Mathlib source.
Not read: the natural-language source, `result.md`, `lean/statements/*.md`, the un-stripped Lean files, and also
`rules/COMMON.md` and `lean/README.md` (the prompt restricted this turn to the rule, the packet and Mathlib).

Targets: `AxialStrength`, `CoreActionExtension`, `PrimitiveRanks`, `SingularDefectBounds` and their four
`_witness` files. All eight are `def … : Prop`. Nothing in the packet is a theorem or carries a proof: the four
statements are propositions to be proved later, and the four witnesses are stated, not proved.

Hand checks below marked "(checked)" are my own pen-and-paper computations, not Lean runs.

---

## 0. Conventions and the Mathlib notions used

- `E3 = EuclideanSpace ℝ (Fin 3)`: ℝ³ with the Euclidean norm and inner product. `ℝ × ℝ`, `ℝ × ℝ × ℝ = ℝ × (ℝ × ℝ)`
  carry the sup norm; this only affects constants, never `fderiv` or `ContDiffOn`.
- `cross v w`: the usual v × w (Mathlib `crossProduct`, `![a₁b₂−a₂b₁, a₂b₀−a₀b₂, a₀b₁−a₁b₀]`).
- `partialDeriv F x j i = (DF(x) e_j)_i = ∂_j F_i(x)`; `curl F = (∂₁F₂−∂₂F₁, ∂₂F₀−∂₀F₂, ∂₀F₁−∂₁F₀)` (standard curl);
  `divergence F = Σ_i ∂_i F_i`.
- `fderiv ℝ f x`: Fréchet derivative, **0 if f is not differentiable at x**. `gradient f x` = Riesz vector of
  `fderiv` (so also 0 off the differentiability set). `deriv` likewise. `HasDerivAt` is a proposition and has no junk.
- `ContDiffOn ℝ ∞ f S`: `∞ = ((⊤ : ℕ∞) : WithTop ℕ∞)`, i.e. C^∞ (not analytic `ω`), within S. Every S used is open
  except `Set.Ico 0 δ` in `HasSignedLabel` (one-sided derivatives at 0). `ContDiff ℝ 1` is C¹.
- `iteratedFDeriv ℝ m f y`: defined by recursion through `fderiv`, so a level at which differentiability fails
  contributes 0; `‖·‖` is the operator norm of the multilinear map. `m = 0` is the value.
- `VectorField.lieBracket ℝ V W x = DW(x)[V x] − DV(x)[W x]`.
- `∫ v in 0..2π, g v`: interval integral for Lebesgue measure; 0 if g is not integrable.
- `Metric.infDist x Γ`: inf distance; equals 0 for `Γ = ∅`.
- `LinearMap.det`: the determinant of an endomorphism of a finite-dimensional space (junk 1 only without a finite
  basis; not the case for E3).
- `Function.Periodic f c`: ∀x, f(x+c) = f(x). `Set.OrdConnected`: order-convex (an interval).
  `IsConnected` includes non-emptiness.
- Lean `x / 0 = 0`, `0⁻¹ = 0`, `r ^ 0 = 1` (also `0 ^ 0 = 1`), `Real.log t = log|t|` for t < 0 and `log 0 = 0`,
  `Real.sqrt t = 0` for t ≤ 0.

Notation in this note: D = open unit disk in ℝ² (`orbitDisk`); ℝ × D = `solidCover`; `u ≡ v` means u − v ∈ 2πℤ
(`SameAngle`); |B|² = `strengthSq B`; B·K = `angularPairing B K`; S_t = `leaf (U\Γ) s t` = {x ∈ U\Γ : s(x) = t};
N_t = `inside U Γ s t` = Γ ∪ {x ∈ U\Γ : s(x) ≤ t}.

---

## 1. Project definitions, unfolded

### 1.1 Curves and equilibrium

**IsClosedCurve γ L**: L > 0; γ : ℝ → ℝ³ is L-periodic, C¹, injective on [0, L), γ′(t) ≠ 0 for all t.
(So L is the minimal period and γ(ℝ) is a C¹ embedded circle.)

**IsMagneticAxis U Γ B**: Γ ⊆ U and there are γ, L with IsClosedCurve γ L, γ(ℝ) = Γ, γ′(t) = B(γ(t)) for all t.
I.e. Γ is a closed field line of B inside U, parametrised by the flow of B. Nothing "axis-like" is in this
definition; that comes from [F5], [F6] below.

**IsEquilibrium U B p**: [E1] U open; [E2] B ∈ C^∞(U); [E3] p ∈ C^∞(U); [E4] B ≠ 0 on U; [E5] div B = 0 on U;
[E6] (curl B) × B = ∇p on U. Non-vanishing of B is part of "equilibrium".

### 1.2 Boozer charts on a leaf (LeafAngles)

**HasBoozerCoefficients B s X v b c** (v ∈ ℝ² a fixed direction): for every u ∈ ℝ², with x = X(u), w = DX(u)[v]:
B(x)·w = b and ∇s(x)·(B(x) × w)/|∇s(x)|² = c. Both are constants independent of u.

**IsJointChart S B s X** (X : ℝ² → ℝ³): [J1] X is C¹ (only C¹); [J2] X(ℝ²) = S; [J3] X(u) = X(v) ⇔ u₁ ≡ v₁ and u₂ ≡ v₂;
[J4] DX(u) injective for all u; [J5] there are constants bθ, bφ, cθ, cφ with the coefficient condition for
v = (1,0) and for v = (0,1). So S is a C¹ embedded 2-torus with angles (θ, φ) = (u₁, u₂) in which the covariant
components B·∂_θX, B·∂_φX are constant and the two numbers ∇s·(B × ∂_θX)/|∇s|², ∇s·(B × ∂_φX)/|∇s|² are
constant. My reading: with √g := ∇s·(∂_θX × ∂_φX)/|∇s|², these say B^φ√g and B^θ√g are constant (up to sign), so
field lines are straight and √g ∝ 1/|B|²: Boozer angles on the leaf. θ and φ are not labelled poloidal/toroidal;
no orientation is fixed.

**HasPrimitivePhase B X M N b**: [P1] gcd(|M|, |N|) = 1 (so (M,N) ≠ (0,0); (1,0) and (0,1) allowed);
[P2] b : ℝ → ℝ is 2π-periodic; [P3] b is not constant; [P4] |B(X(u))| = b(M u₁ − N u₂) for all u.
(2π need not be the minimal period of b.)

**IsPrimitiveRepresentation S B s X M N b** = IsJointChart ∧ HasPrimitivePhase: on the torus S, |B| depends only on
Mθ − Nφ in Boozer angles and is not constant on S.

### 1.3 The filling (Filling)

**IsOpenSolidTorus U**: there is F : ℝ × ℝ² → ℝ³, C^∞ on ℝ × D, F(ℝ × D) = U, DF(u) bijective on ℝ × D, and for
u, v ∈ ℝ × D: F(u) = F(v) ⇔ same disk point and u₁ ≡ v₁. So U is open and diffeomorphic to S¹ × D.

**IsRegularLabel V B p s I**: [L1] V open; [L2] I ⊆ ℝ open, [L3] order-convex, [L4] non-empty (an open interval,
possibly unbounded); [L5] s(V) = I; [L6] s ∈ C^∞(V); [L7] ∇s ≠ 0 on V; [L8] B·∇s = 0 on V; [L9] each
{x ∈ V : s = t}, t ∈ I, compact; [L10] and connected (in particular non-empty); [L11] p constant on each such leaf.

**IsAngularFilling U Γ B p s I** — hypothesis package **F**:
- [F1] IsOpenSolidTorus U.
- [F2] IsEquilibrium U B p.
- [F3] IsMagneticAxis U Γ B.
- [F4] IsRegularLabel (U\Γ) B p s I.
- [F5] for every t ∈ I: N_t is compact and Γ ⊆ interior(N_t).
- [F6] for every open W ⊇ Γ there is t ∈ I with N_t ⊆ W.
- [F7] for every t ∈ I there are X, M, N, b with IsPrimitiveRepresentation S_t B s X M N b.

Reading: U\Γ is smoothly foliated by compact connected tori S_t = {s = t}; the sublevel sets N_t are compact
neighbourhoods of Γ that shrink to Γ, so **the axis sits at the lower end of I and s increases outward**; every
leaf carries Boozer angles in which |B| = b_t(M_tθ − N_tφ) with b_t non-constant. Points to note:
- s is not constrained on Γ at all (not continuous, not defined in any useful sense); inf I may be −∞.
- X, M, N, b may depend on t with no regularity in t. No rotational transform appears anywhere.
- p may be constant (p′ ≡ 0 is allowed). |B| constant on a leaf is excluded on every leaf.
- B is C^∞ and non-zero on all of U, including on Γ.

### 1.4 Families of charts (RegularBand; only what the targets use)

**IsBandInterval I D**: D ⊆ I, D open, order-convex, non-empty.
**IsJointFamily V B s D X** (X : ℝ → ℝ² → ℝ³): (t,u) ↦ X_t(u) is C^∞ on D × ℝ², and for each t ∈ D, X_t is a joint
chart of {x ∈ V : s = t}.
**HasFamilyPhase B D X M N**: for each t ∈ D there is b with HasPrimitivePhase B (X_t) M N b (M, N fixed on D).

### 1.5 The angular action (AngularAction)

**IsFreeCircleAction V Φ K** (Φ : ℝ → ℝ³ → ℝ³): [C1] (v,x) ↦ Φ_v(x) is C^∞ on ℝ × V; [C2] K ∈ C^∞(V);
[C3] K ≠ 0 on V; [C4] Φ_v(V) = V for all v; [C5] Φ₀ = id on V; [C6] Φ_{v+w}(x) = Φ_v(Φ_w(x)) on V;
[C7] for x ∈ V: Φ_v(x) = x ⇔ v ∈ 2πℤ; [C8] d/dw Φ_w(x) |_{w=v} = K(Φ_v(x)) for x ∈ V, all v.
So an ℝ-action on V factoring through ℝ/2πℤ, **free, every orbit of minimal period exactly 2π**, with generator K.

**IsActionPrimitive V B K Ψ**: Ψ ∈ C^∞(V) and ∇Ψ = B × K on V.

**HasRadialPrimitive V s I Ψ a**: there is ψ ∈ C^∞(I) with ψ′ = a on I and Ψ = ψ∘s on V.

**HasAngularOrbit Φ K X M N ε**: with k = ε·(N, M) ∈ ℝ²: for all u, K(X(u)) = DX(u)[k] and Φ_v(X(u)) = X(u + v k) for
all v. (In the chart the action is translation along ε(N, M), the direction along which Mθ − Nφ is constant.)

**IsRegularAngularAction V B s I Φ K Ψ A a** — hypothesis package **R** (V = U\Γ in every use):
- [R1] IsFreeCircleAction V Φ K.
- [R2] for every t ∈ I and **every** primitive representation (X, M, N, b) of {x ∈ V : s = t} there is ε ∈ {1, −1}
  with HasAngularOrbit Φ K X M N ε.
- [R3] for every band interval D ⊆ I, every joint family X over D and all M, N with HasFamilyPhase B D X M N:
  one ε ∈ {1, −1} works for all t ∈ D.
- [R4] s∘Φ_v = s on V. [R5] |B|²∘Φ_v = |B|² on V. [R6] DΦ_v(x)[B(x)] = B(Φ_v(x)) on V.
- [R7] det DΦ_v(x) = 1 on V. [R8] ds(K) = 0. [R9] d(|B|²)(K) = 0. [R10] [K, B] = 0. [R11] div K = 0 (all on V).
- [R12] A ∈ C^∞(I). [R13] a ∈ C^∞(I). [R14] for every t ∈ I: A(t) ≠ 0 or a(t) ≠ 0.
- [R15] IsActionPrimitive V B K Ψ. [R16] HasRadialPrimitive V s I Ψ a.
- [R17] B·K = A(s) on V. [R18] ∇Ψ = a(s)∇s on V. [R19] |B|² K = A(s) B + a(s) ∇s × B on V.

Sign check (checked): B × ([R19]) gives |B|² B×K = a |B|² ∇s, consistent with [R15], [R18]. Many fields are
consequences of others ([R8]⇐[R4], [R9]⇐[R5], [R10]⇐[R6], [R7]⇔[R11], [R17],[R18]⇐[R19]+[R15]); redundancy in a
hypothesis is harmless. A and a are only ever evaluated on I.

**IsExtendedAngularAction U Γ B s I Φ K Ψ A a** — package **X**: [X1] R on U\Γ; [X2] IsFreeCircleAction U Φ K;
[X3] IsActionPrimitive U B K Ψ. So the action is free with period 2π **on Γ too**, K ≠ 0 on Γ, Ψ is C^∞ across Γ and
∇Ψ = B × K on all of U. (Consequences, mine: Φ_v(Γ) = Γ, Γ is one orbit, K ∥ B on Γ, dΨ = 0 on Γ.)

### 1.6 Axial data (AxialData)

`fieldTangent B = B/|B|` (0 where B = 0), `fieldCurvature B x = D(B/|B|)(x)[B(x)/|B(x)|]` = κ, the curvature vector
of the field line through x.

**HasAxialStrength Γ B p F₀**: [A1] F₀ > 0; [A2] |B|² = F₀ on Γ; [A3] there is p₀ with p = p₀ on Γ; [A4] dp = 0 on Γ;
[A5] ∇(|B|²) = 2F₀ κ on Γ; [A6] there is **some** x ∈ Γ with κ(x) ≠ 0.

### 1.7 Core data and core products (CoreAction)

**IsOrbitProduct U Φ x X** (X : ℝ × ℝ² → ℝ³): [T1] X ∈ C^∞(ℝ × D); [T2] W := X(ℝ × D) open; [T3] W ⊆ U;
[T4] X(0,0,0) = x; [T5] DX bijective on ℝ × D; [T6] X(u) = X(w) ⇔ same disk point and u₁ ≡ w₁;
[T7] X(v + t, z) = Φ_t(X(v, z)) for z ∈ D and all v, t. An equivariant tube chart S¹ × D → W around the orbit of x.

**HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀** — package **D**:
- [D1] X = IsExtendedAngularAction U Γ B s I Φ K Ψ A a.
- [D2] |B|²∘Φ_v = |B|², [D3] DΦ_v(x)[B(x)] = B(Φ_v x), [D4] det DΦ_v = 1, [D5] [K,B] = 0, [D6] div K = 0 — all on U.
- [D7] HasAxialStrength Γ B p F₀. [D8] κ(x) ≠ 0 for **every** x ∈ Γ.
- [D9] for every x ∈ Γ: {Φ_v(x) : v ∈ ℝ} = Γ.
- [D10] A₀ > 0. [D11] B·K = A₀ on Γ. [D12] K = (A₀/F₀) B on Γ. [D13] Ψ = Ψ₀ on Γ. [D14] dΨ = 0 on Γ.

**HasCoreProducts U Γ B Φ K Ψ**: for every x ∈ Γ there are X and ρ : ℝ³ → ℝ with IsOrbitProduct U Φ x X and, writing
W = X(ℝ × D), 𝒜 = B·K, V = K/𝒜:
(i) Γ ⊆ W; (ii) 𝒜 > 0 on W; (iii) ρ ∈ C^∞(W); (iv) ρ = 0 and dρ = 0 on Γ; (v) dΨ = 𝒜 dρ on W; (vi) V ∈ C^∞(W);
(vii) for every y ∈ W, with γ(t) := Φ_{t/𝒜(y)}(y): γ(t) ∈ W and γ′(t) = V(γ(t)) for all t; γ(2π𝒜(y)) = y; and every
t > 0 with γ(t) = y satisfies t ≥ 2π𝒜(y). I.e. the flow of V through y is periodic with minimal period 2π(B·K)(y).
Remark (mine): given D, clause (vii) only says that B·K is constant on orbits and repeats [C7]; the content is the
tube around Γ with B·K > 0 and the smooth ρ with dΨ = (B·K) dρ vanishing to first order on Γ.

### 1.8 Projection to the orbit disk (OrbitDisk)

`boozerField B = B/|B|²`. `diskPrimitive X Ψ z = Ψ(X(0,z))`.
`quotientDensity B K X u = |B(X u)|² · K(X u)·(∂_{z₁}X(u) × ∂_{z₂}X(u))`.

**HasHamiltonianProjection B K Ψ X q j Z** (q, j : ℝ² → ℝ, Z : ℝ² → ℝ²): [H1–H3] q, j, Z ∈ C^∞(D); [H4] Z(0,0) = 0;
[H5] j ≠ 0 on D; [H6] for z ∈ D, all v: B/|B|² at X(v,z) equals DX(v,z)[(q(z), Z(z))] = q ∂_vX + Z₁∂_{z₁}X + Z₂∂_{z₂}X;
[H7] Ψ(X(v,z)) = Ψ(X(0,z)); [H8] j(z) = quotientDensity at (v,z) for all v;
[H9] j(z)(Z₁(z)w₂ − Z₂(z)w₁) = −dH(z)[w] for all w ∈ ℝ², H = diskPrimitive.
Reading: in the tube chart B/|B|² = q(z)∂_v + Z(z)·∂_z with v-independent coefficients, and Z is the Hamiltonian
vector field of H = Ψ|disk for the area form j dz₁∧dz₂ (ι_Z ω = −dH). Sign check (checked): with K = ∂_vX and
dΨ(w) = det(B, K, w), one gets dH(w) = −|B|² det(∂_v,∂₁,∂₂)(Z₁w₂ − Z₂w₁), which is [H9] with [H8]. Consistent.

### 1.9 Averages and the current defect (ActionAverage)

λ := `parallelCurrentCoeff B` = (curl B · B)/|B|². `actionMean Φ f x` = ⟨f⟩(x) = (1/2π)∫₀^{2π} f(Φ_v x) dv.
δ := `currentDefect B Φ` = ⟨λ⟩ − λ. π := `defectPotential B Φ`, π(x) = −(1/2π)∫₀^{2π} v·δ(Φ_v x) dv.

### 1.10 Hessian of Ψ and return map (NormalJets)

`primitiveHessian Ψ x = D(∇Ψ)(x)` (an operator ℝ³ → ℝ³); `primitiveRank Ψ x` = its rank.

**HasPrimitiveSignature Γ K Ψ d σ**: [S1] d ∈ {0,1,2}; [S2] σ ∈ {1,−1}; [S3] rank Hess Ψ(x) = d for every x ∈ Γ;
[S4] Hess Ψ(x) symmetric on Γ; [S5] Hess Ψ(x) K(x) = 0 on Γ; [S6] σ⟨v, Hess Ψ(x) v⟩ ≥ 0 for x ∈ Γ, all v;
[S7] if d = 2: σ⟨v, Hess Ψ(x) v⟩ > 0 for x ∈ Γ and v ≠ 0 with v ⊥ K(x). (For d = 0, σ is free.)

**HasIdentityTransverseReturn Γ B**: for every parametrisation (γ, L) of Γ as in IsMagneticAxis and every w ∈ ℝ³
there is ξ : ℝ → ℝ³ with ξ(0) = w, ξ′(t) = DB(γ(t)) ξ(t) for all t, and ξ(L) − w ∈ ℝ·B(γ(0)).
I.e. the linearised first-return map of the B-flow along Γ is the identity modulo the field direction.

### 1.11 Estimates near the axis (RankEstimates)

`magneticDerivative B f x = df(x)[B(x)]` = B·∇f.

**HasCoreEstimates U Γ B p s I Φ K Ψ a**: there are t₀ ∈ I and C > 0 with
- (a) for every x ∈ N_{t₀} (this includes Γ): |dp(x)| + |d(B·K)(x)| ≤ C |dΨ(x)| and |B·∇λ(x)| ≤ C |B·∇|B|²(x)|;
- (b) for every t ∈ I with t ≤ t₀ and a(t) ≠ 0, and all x, y ∈ S_t: |⟨λ⟩(x) − ⟨λ⟩(y)| ≤ C | |B(x)|⁻² − |B(y)|⁻² |.

**HasZeroRankData U Γ B p K Ψ**: [Z1] D³Ψ(x) = 0 for x ∈ Γ; [Z2] there are an open W, Γ ⊆ W ⊆ U, and C > 0 such that
for every x ∈ W: (B·K)(x) > 0 and
|dΨ| + |dp| + |d(B·K)| + |B·∇|B|²| + |B·∇λ| + |B/|B|² − K/(B·K)| ≤ C·dist(x, Γ)³; [Z3] HasIdentityTransverseReturn Γ B.

**HasSignedLabel U Γ B p s I K Ψ a Ψ₀ σ**: with u := σ(Ψ − Ψ₀): there are t₁ ∈ I, functions g, AP, P : ℝ → ℝ and δ > 0
with: g strictly increasing on I ∩ (−∞, t₁]; σ·a(t) > 0 for t ∈ I, t ≤ t₁; for x ∈ N_{t₁}\Γ: u(x) > 0, du(x) ≠ 0,
u(x) = g(s(x)); AP, P ∈ C^∞([0, δ)) (one-sided at 0); for x ∈ N_{t₁}: u(x) ∈ [0, δ), (B·K)(x) = AP(u(x)),
p(x) = P(u(x)).

### 1.12 Singular orbits (SingularOrbit)

**HasRelativeDefectBounds U B Φ Ψ x**: for all m, n ∈ ℕ there are an open W with {Φ_v x} ⊆ W ⊆ U and C > 0
(both may depend on m, n) with ‖D^mδ(y)‖ + ‖D^mπ(y)‖ ≤ C |dΨ(y)|^n for every y ∈ W.
(n = 0 is local boundedness. For n ≥ 1 it forces all derivatives of δ and π to vanish wherever dΨ = 0 in W.)

**HasNilpotentProjection U B Φ K Ψ x**: there are X, q, j, Z with IsOrbitProduct U Φ x X,
HasHamiltonianProjection B K Ψ X q j Z, q ≠ 0 on D, and, for 𝔇 := D(Z/q)(0,0) : ℝ² → ℝ², 𝔇∘𝔇 = 0.

### 1.13 In the packet but not reachable from any target

`ForceFreeProfileOn`, `IsRegularBand`, `HasJointCharts`, `HasAngularLeaves`, `changeAngles`, `HasJointAtlas`,
`HasFixedPhaseLine`, `IsAxisCircle`, `IsRotationSymmetry`, `meanMagneticForm`, `lieMagneticForm`, `labelDefect`,
`HasAngularIdentities`, `HasRegularDefect`. Not translated further.

---

## 2. The four statements

All four share the outer shape: for all U, Γ ⊆ ℝ³, B : ℝ³ → ℝ³, p, s : ℝ³ → ℝ, I ⊆ ℝ with **F** (§1.3), for all
Φ, K, Ψ, A, a (and for PrimitiveRanks also F₀, A₀, Ψ₀) with a second hypothesis, a conclusion. The action data
(Φ, K, Ψ, A, a) are universally quantified inputs; none of the four statements asserts that such data exist.

### 2.1 `AxialStrength`

**Hypotheses.** F, and R on U\Γ.

**Conclusion.**
1. There is F₀ > 0 such that on Γ: |B|² = F₀; p is constant; dp = 0; ∇(|B|²) = 2F₀κ; and κ ≠ 0 at at least one
   point of Γ.
2. There is t₀ ∈ I such that A(t) ≠ 0 for every t ∈ I with t < t₀ (B·K ≠ 0 on all leaves close enough to the axis;
   no sign is claimed).

**Remarks.**
- Content: |B| is constant along the axis ([A2]). Given [A2], [A4] and force balance, [A5] is the identity
  ∇(|B|²/2) = (B·∇)B on Γ (checked, sign included). [A6] holds for any closed C² curve, so it adds nothing; note it
  says "somewhere", whereas [D8] in the next statement says "everywhere".
- The conclusion mentions only Γ, B, p, A; nothing about Φ, K, Ψ, a.
- "Near the axis" is correctly the lower end of I, and {t ∈ I : t < t₀} is non-empty because I is open.

### 2.2 `CoreActionExtension`

**Hypotheses.** F, and R on U\Γ (identical to 2.1).

**Conclusion.** There are ε ∈ {1, −1}, Φ′, K′, Ψ′ and reals F₀, A₀, Ψ₀ such that
1. on U\Γ: Φ′_v = Φ_{εv} for every v, K′ = εK, Ψ′ = εΨ (no additive constant is allowed in Ψ′);
2. **D** holds for (U, Γ, B, p, s, I, Φ′, K′, Ψ′, εA, εa, F₀, A₀, Ψ₀): the reversed-or-not action is again regular on
   U\Γ with label functions εA, εa; it is a free 2π-periodic circle action on all of U with generator K′ ≠ 0 on U,
   C^∞ on ℝ × U; Ψ′ ∈ C^∞(U) with ∇Ψ′ = B × K′ on U; the invariances [D2]–[D6] hold on U; the axial identities
   [A1]–[A6] hold with F₀; κ ≠ 0 at every point of Γ; Γ is a single orbit; B·K′ = A₀ > 0 on Γ; K′ = (A₀/F₀)B on Γ;
   Ψ′ = Ψ₀ and dΨ′ = 0 on Γ;
3. HasCoreProducts U Γ B Φ′ K′ Ψ′ (§1.7): around Γ an equivariant tube W ⊇ Γ on which B·K′ > 0, a ρ ∈ C^∞(W) with
   ρ = 0, dρ = 0 on Γ and dΨ′ = (B·K′)dρ, and V = K′/(B·K′) smooth on W with 2π(B·K′)(y)-periodic flow.

**Remarks.**
- ε is forced by A₀ > 0 (orientation normalisation). Φ′, K′, Ψ′ are pinned on U\Γ, hence on U by continuity; their
  values outside U are free and irrelevant.
- The conclusion contains [A1]–[A6], so it implies conclusion 1 of `AxialStrength` (and, by continuity of B·K′,
  conclusion 2).
- Strong points of the conclusion, all of which are assertions about the mathematics and not artefacts:
  (a) freeness with period exactly 2π **on Γ**, i.e. the symmetry orbits near the axis close after one circuit
  along the axis (no purely "poloidal" symmetry, no multiply-covered axis); (b) K′, Ψ′, Φ′ are C^∞ across Γ;
  (c) ρ is C^∞ across Γ.
- Nothing is claimed about the limits of A, a at the axis end of I (the witness has a unbounded there).

### 2.3 `PrimitiveRanks`

**Hypotheses.** F, and D for given (Φ, K, Ψ, A, a, F₀, A₀, Ψ₀). HasCoreProducts is not assumed.

**Conclusion.**
1. For every x ∈ Γ and **every** equivariant tube chart X at x (IsOrbitProduct U Φ x X) there are q, j, Z with
   HasHamiltonianProjection B K Ψ X q j Z and q(0,0) = 1/A₀. (B/|B|² = q∂_v + Z·∂_z with Z Hamiltonian for Ψ|disk,
   Z(0) = 0, and the ∂_v-coefficient on the axis is 1/A₀, consistent with [D12].)
2. HasCoreEstimates U Γ B p s I Φ K Ψ a (§1.11): near the axis |dp| + |d(B·K)| ≤ C|dΨ|, |B·∇λ| ≤ C|B·∇|B|²|, and on
   leaves with a(t) ≠ 0 the oscillation of ⟨λ⟩ is at most C times that of 1/|B|².
3. There are d ∈ {0,1,2} and σ = ±1 with HasPrimitiveSignature Γ K Ψ d σ (Hess Ψ has constant rank d on Γ, is
   symmetric, kills K, is σ-semidefinite, and for d = 2 is σ-definite on K^⊥), and
   - if d = 0: HasZeroRankData (D³Ψ = 0 on Γ; the six quantities in [Z2] are O(dist(·,Γ)³) on a neighbourhood where
     B·K > 0; the transverse linearised return map of B on Γ is the identity);
   - if d ≠ 0: HasSignedLabel with this σ and Ψ₀: u = σ(Ψ − Ψ₀) is positive with du ≠ 0 on N_{t₁}\Γ, is a strictly
     increasing function of s there, σa > 0 on I ∩ (−∞, t₁], and B·K, p are C^∞ functions of u on [0, δ).

**Remarks.**
- d and σ are existential and d is determined ([S3], Γ ≠ ∅); σ is determined when d ≠ 0.
- 3 with d ≠ 0 implies a ≠ 0 near the axis; 3 with d = 0 does not constrain a (the rank-0 witness has a ≡ 0).
- Conclusion 2(a) on Γ itself reads dp = 0, d(B·K) = 0, B·∇λ = 0 there (since dΨ = 0 and B·∇|B|² = 0 on Γ).

### 2.4 `SingularDefectBounds`

**Hypotheses.** F, and **X** = IsExtendedAngularAction U Γ B s I Φ K Ψ A a (weaker than D: no orientation
normalisation, no axial data).

**Conclusion.**
1. For every x ∈ U\Γ with a(s(x)) = 0: dΨ(x) = 0 and rank Hess Ψ(x) ≤ 1.
2. For every x ∈ U (on or off Γ) with dΨ(x) = 0 and rank Hess Ψ(x) ≤ 1:
   HasRelativeDefectBounds U B Φ Ψ x (all derivatives of δ = ⟨λ⟩ − λ and of its potential π are O(|dΨ|^n) for
   every n near the orbit of x) and HasNilpotentProjection U B Φ K Ψ x (a tube chart at x in which
   B/|B|² = q∂_v + Z·∂_z, q ≠ 0, Z Hamiltonian for Ψ|disk, and the linearisation of Z/q at the centre squares to 0).

**Remarks.**
- Part 1 is immediate from [R18]: ∇Ψ = a(s)∇s on the open set U\Γ gives Hess Ψ = a′(s)∇s⊗∇s + a(s)Hess s. It is
  true but carries no content beyond the definitions.
- In part 2 the nilpotency is elementary once the chart exists (traceless 2×2 linearisation with determinant
  det Hess(Ψ|disk)/j² = 0). The substance is HasRelativeDefectBounds.
- Off Γ, the hypothesis of part 2 is equivalent to a(s(x)) = 0 (by [L7] and part 1). On Γ, dΨ = 0 is automatic and
  rank ≤ 1 is the cases d ∈ {0,1} of 2.3. For d = 2 nothing is claimed on Γ.
- The bound does not assert that δ, π are smooth; under X they are (smooth Φ, smooth λ on U), see §4.

---

## 3. The four witnesses

Common example data (`FillingExample`), in cylindrical coordinates (R, ϕ, z) with q = R² = x₀² + x₁²:
s = (q−1)² + q z²; U = {s < 1/4}; Γ = {q = 1, z = 0} (unit circle); I = (0, 1/4); north = e_z;
`resonant` = (−x₁/q, x₀/q, 0) = ∇ϕ; `varying` = ∇ϕ + ∇s × ∇ϕ (checked against the three components);
`pressure p₀` = p₀ − 10 s. Action: `rotatePoint 0 north v` = rotation by angle v about the z-axis (Rodrigues
formula), generator `cross north` = e_z × x = R e_ϕ.

Hand checks (checked): on q > 0 the only critical point of s in the (q,z) half-plane is (1,0), s = 1 on the z-axis,
so U is a solid torus of revolution with q ∈ (1/2, 3/2) and s(U\Γ) = (0,1/4). `resonant` is curl- and
divergence-free with |B|² = 1/q. For `varying`: Δ*s = 10R², curl B = −10 R e_ϕ, (curl B) × B = −10∇s = ∇(p₀ − 10s);
B × (e_z × x) = −∇s; B·(e_z × x) = 1; |B|² = (1 + |∇s|²)/q. On Γ both fields equal e_ϕ, |B|² = 1,
∇|B|² = −2x = 2κ with κ = −x. For an axisymmetric field of this type a Boozer chart exists on every leaf with
(M,N) = (1,0), and any other primitive representation differs from it by an affine map in GL(2,ℤ) ⋉ ℝ² (two
independent constant-coefficient 1-forms), so [R2] holds for all representations, as it must.

**`AxialStrength_witness`** — for every p₀:
(a) F for (U, Γ, resonant, const p₀, s, I); (b) R on U\Γ for resonant with (rotation, e_z×, Ψ = 0, A = 1, a = 0);
(c) HasAxialStrength Γ resonant (const p₀) 1; (d) F for (U, Γ, varying, p₀ − 10s, s, I);
(e) R on U\Γ for varying with (rotation, e_z×, Ψ = −s, A = 1, a = −1); (f) HasAxialStrength Γ varying (p₀−10s) 1;
(g) d(p₀ − 10s) ≠ 0 on U\Γ; (h) κ = −x on Γ for both fields.
It states hypotheses F, R twice (a ≡ 0 with constant pressure; a ≡ −1 with non-constant pressure) and conclusion 1
with F₀ = 1. Conclusion 2 is not stated but A ≡ 1.

**`CoreActionExtension_witness`** — for every p₀, C, with s₂ = s², I₂ = (0, 1/16), a(t) = 1/(2√t):
(a) F for (U, Γ, varying, p₀−10s, s₂, I₂); (b) R on U\Γ with (v ↦ rotation by −v, −(e_z×), Ψ = s + C, A = −1, a);
(c) a is unbounded on I₂; (d) D for (rotation, e_z×, Ψ′ = −s − C, A = 1, −a, F₀ = 1, A₀ = 1, Ψ₀ = −C);
(e) HasCoreProducts for (rotation, e_z×, −s − C).
This is the conclusion with ε = −1 (Φ′_v = Φ_{−v}, K′ = −K, Ψ′ = −Ψ, εA = 1, εa = −a; the three `EqOn` are not
stated but hold by inspection). It exercises: orientation reversal, an additive constant in Ψ, a label whose a blows
up at the axis end. (checked: ψ(t) = √t + C, ∇Ψ = a(s₂)∇s₂ = ∇s = B × K.)

**`PrimitiveRanks_witness`** — for every p₀:
(a) F and D for resonant with (rotation, e_z×, Ψ = 0, A = 1, a = 0, 1, 1, 0), and rank Hess(0) = 0 on Γ;
(b) F and D for varying with (rotation, e_z×, Ψ = −s, A = 1, a = −1, 1, 1, 0), and rank Hess(−s) = 2 on Γ
(checked: Hess s = 8 e_R⊗e_R + 2 e_z⊗e_z on Γ);
(c) `HasRankOneFilling verticalPrimitive (const north) p₀` and (d) `HasRankOneFilling radialPrimitive id p₀`, where
`HasRankOneFilling Ψ n p₀` says: with B = ∇ϕ + ∇ϕ × ∇Ψ (= `rankOneField Ψ`) and p = p₀ − Ψ there are an open W and
b > 0 with q > 0 on W, F for (W, Γ, B, p, label Ψ, (0,b)), D for (rotation, e_z×, Ψ, A = 1, a = 1, 1, 1, 0),
dΨ ≠ 0 on W\Γ, and on Γ: rank Hess Ψ = 1 with Hess Ψ(x)v = ⟨v, n(x)⟩n(x).
(checked: both polynomials/log expressions satisfy 4tΨ_tt + Ψ_zz = t, i.e. Δ*Ψ = R², which is force balance for
p = p₀ − Ψ; both vanish with their gradient on Γ; Hess = e_z⊗e_z for the vertical one and e_R⊗e_R = x⊗x for the
radial one; Γ is an isolated minimum in the poloidal plane in both. `Real.log` is only used where q > 0.)
It states the hypotheses of 2.3 in four examples covering d = 0, 2, 1, 1. It does not state any conclusion of 2.3.

**`SingularDefectBounds_witness`** — for every p₀:
(a) F and X for resonant with (rotation, e_z×, Ψ = 0, A = 1, a = 0); (b) for every x ∈ U: d(0) = 0, Hess(0) = 0,
rank 0; (c) `HasRankOneFilling radialPrimitive id p₀`.
It states the hypotheses of 2.4 and shows that the antecedents of parts 1 and 2 are met (everywhere in U for
resonant; on Γ with rank exactly 1 for the radial example).

**Common limitation of all witnesses.** Every example is axisymmetric about the z-axis with Γ the unit circle and
the action by rigid rotations. Hence K is a Killing field, λ is rotation-invariant and δ ≡ 0, π ≡ 0 in every
example. The witnesses show the hypothesis packages are consistent, but the substantive conclusion of 2.4
(HasRelativeDefectBounds) is 0 ≤ C|dΨ|^n in all of them, and no example has a critical leaf off the axis with
a ≢ 0 nearby.

---

## 4. Junk values: where they can enter and whether the hypotheses exclude them

| Place | Junk | Excluded? |
|---|---|---|
| curl B, div B, ∇p, dp, ∇(|B|²), DB, λ, κ at points of U | `fderiv` = 0 if not differentiable | Yes: U open, B, p ∈ C^∞(U) ([E1]–[E3]). |
| B/|B|, B/|B|², λ = (curl B·B)/|B|², 1/|B|² | division by 0 gives 0 | Yes on U: [E4]. Orbit averages stay in U by [C4]. |
| ∇s, ds, `/‖∇s‖²` in the Boozer coefficients | 0 if s not differentiable; x/0 = 0 | Yes: only evaluated on U\Γ (open), s ∈ C^∞ there with ∇s ≠ 0 ([L6],[L7]); charts have range in a leaf ⊆ U\Γ. |
| s on Γ | arbitrary values | Never used: N_t adjoins Γ by hand; `u = g(s)` only on N_{t₁}\Γ; `a(s x)` only for x ∈ U\Γ. |
| A, a outside I | arbitrary | Never used: arguments are t ∈ I or s(x), x ∈ U\Γ, and s(U\Γ) = I. |
| DΦ_v(x), det DΦ_v(x), DK, div K, [K,B] | `fderiv` junk | Yes: joint C^∞ on ℝ × V, K ∈ C^∞(V), V = U\Γ or U open. |
| ∇Ψ, dΨ, Hess Ψ = D(∇Ψ), D³Ψ, rank | 0 if not (twice, thrice) differentiable | In 2.3, 2.4: yes, Ψ ∈ C^∞(U) by [X3]; in R alone only on U\Γ, and R only uses it there. |
| `(A y)⁻¹`, `t / A y` in HasCoreProducts and [Z2] | 0⁻¹ = 0 | Yes: B·K > 0 is asserted on the same set in the same clause. |
| `(q z)⁻¹` in HasNilpotentProjection; `A₀⁻¹` | 0⁻¹ = 0 | Yes: q ≠ 0 on D is asserted; A₀ > 0 by [D10]. |
| DX in tube and leaf charts | `fderiv` junk | Yes: X ∈ C^∞(ℝ × D) evaluated in ℝ × D; leaf charts C¹ on ℝ². |
| `fderiv (fun z => (q z)⁻¹ • Z z) (0,0)`, dH | junk if not differentiable | Yes: q, Z ∈ C^∞(D), q ≠ 0, Ψ∘X smooth. |
| ∫₀^{2π} f(Φ_v x)dv in ⟨λ⟩, δ, π | 0 if not integrable | Yes for x ∈ U: integrand continuous in v. |
| `iteratedFDeriv m δ`, `iteratedFDeriv m π` in HasRelativeDefectBounds | 0 at a level where differentiability fails, which would make the bound easier | Not asserted by the statement, but δ, π are C^∞ on U under X (parameter-dependent integral of smooth data), so no junk. Worth knowing: the Lean conclusion does not itself say "δ, π smooth". |
| `Metric.infDist x Γ` | 0 if Γ = ∅ | Γ ≠ ∅ and compact by [F3]; it is the true distance. |
| `deriv γ` | 0 if not differentiable | γ is C¹. |
| `LinearMap.det`, `finrank` | junk without finite basis | E3 is finite-dimensional. |
| ℕ subtraction, integer division | — | None occurs. Exponents `^ n`, `^ 3` are ℕ powers; `0^0 = 1` only matters for n = 0, where it is intended. |
| `Real.log (q x)` in `radialPrimitive`; `(q x)⁻¹` in the example fields | log of ≤ 0; 1/0 = 0 | Yes: `HasRankOneFilling` demands q > 0 on W, and q > 1/2 on U. |
| `Real.sqrt t` in the witness a(t) = 1/(2√t) | 0 for t ≤ 0 | Yes: only t ∈ (0, 1/16) is used. |
| `Nat.Coprime |M| |N|` | — | gcd(0,0) = 0 excluded; (1,0), (0,1) allowed, as intended. |

No junk value makes a hypothesis vacuous or a conclusion automatically true.

---

## 5. Can the hypotheses be met? Trivially true or false?

- **F ∧ R (2.1, 2.2)**: met, according to the witnesses, by `resonant` (a ≡ 0, p constant), `varying` (a ≡ −1,
  p = p₀ − 10s) and the reversed/relabelled `varying`. My hand checks of the algebra agree. Not vacuous.
- **F ∧ D (2.3)**: met by four examples with d = 0, 2, 1, 1. Not vacuous.
- **F ∧ X (2.4)**: met by `resonant` and the radial rank-one example; antecedents of both parts are met.
- **Trivially true?** 2.1: no ([A2] is real content; [A3], [A4], [A6] are near-automatic, [A5] follows from [A2]).
  2.2: no. 2.3: no. 2.4: part 1 is immediate from the definitions; part 2 is not (its nilpotency half is easy).
- **Trivially false?** I found no admissible data contradicting any conclusion. The examples satisfy all four
  conclusions by direct computation where I checked: F₀ = 1; B/|B|² = q∂_v + Z with q(0) = 1 = 1/A₀; for `varying`
  |dp| = 10|dΨ|, |B·∇λ| = 10|B·∇|B|²|/|B|⁴, ⟨λ⟩ = λ = −10/|B|²; for `resonant` all six terms of [Z2] vanish and the
  return map is a shear along B. Internal sign conventions ([R19] vs [R15]; [H9] vs [H8]; [A5]) are mutually
  consistent, so no conclusion is false merely by a sign slip.
- The four statements are propositions about every admissible configuration; whether non-axisymmetric admissible
  configurations exist is not addressed and not needed.

---

## 6. Points to carry into the comparison (blind observations, not verdicts)

1. `AxialStrength` claims κ ≠ 0 **somewhere** on Γ ([A6]); `CoreActionExtension` claims it **everywhere** ([D8]).
   Check which the source states where.
2. `AxialStrength` conclusion 2 is "A(t) ≠ 0 for t ∈ I below some t₀ ∈ I": no sign, no limit, no statement about a.
3. The circle action is normalised to period exactly 2π and is required free; in the conclusion of
   `CoreActionExtension` this holds on Γ as well. Compare with how the source phrases the extension.
4. `CoreActionExtension`: Ψ′ = εΨ exactly on U\Γ; ε fixed by B·K′ = A₀ > 0 on Γ; label functions become εA, εa; no
   claim on limits of A, a at the axis.
5. HasCoreProducts: ρ and the tube are chosen per base point x ∈ Γ; clause (vii) is redundant given D; minimal
   period of K′/(B·K′) is 2π(B·K′)(y).
6. `PrimitiveRanks` 1 is for **every** equivariant tube chart at every x ∈ Γ, and fixes q(0,0) = 1/A₀. Density
   convention: j = |B|² K·(∂_{z₁}X × ∂_{z₂}X); Hamiltonian convention: j(Z₁w₂ − Z₂w₁) = −dH(w); B/|B|² is the
   projected field.
7. HasCoreEstimates: one t₀ and one C; (a) holds on all of N_{t₀} including Γ; (b) only on leaves with a(t) ≠ 0
   and compares ⟨λ⟩ with 1/|B|².
8. Rank trichotomy: d ∈ {0,1,2} constant on Γ, σ-semidefinite; d = 0 ⇒ third derivative zero, exponent 3 in [Z2],
   six listed quantities, identity transverse return; d ≠ 0 ⇒ B·K and p are C^∞ functions of σ(Ψ − Ψ₀) on a
   half-open interval [0, δ), and σa > 0 near the axis.
9. `SingularDefectBounds` assumes only X (not D), applies to every x ∈ U, and the neighbourhood W and constant C
   in the defect bound depend on (m, n). Part 1 is definitional.
10. Regularity classes: C^∞ throughout (never analytic); leaf charts and the axis parametrisation only C¹;
    families of charts C^∞ jointly.
11. F requires |B| non-constant on every leaf, B ≠ 0 on U, and places no condition on s at Γ or on the dependence of
    (X, M, N, b) on t. Helicity convention: |B| = b(Mθ − Nφ), orbit direction ε(N, M) in (θ, φ).
12. R is a 19-field hypothesis with much redundancy, including the strong field [R2] (every primitive
    representation). The statements apply only to data satisfying all of it; whether the source's notion of the
    action supplies every field is a comparison question.
13. Witnesses are stated, not proved, and are all axisymmetric with δ ≡ 0 (§3, last paragraph).

## 7. Not decided blind

- Whether the conclusions are true mathematics (in particular HasRelativeDefectBounds and the C^∞ extension across
  Γ) — out of scope for the referee; only non-vacuity and absence of trivial falsity were checked.
- Existence details in the witnesses that need real work in Lean (the solid-torus chart for U, Boozer charts on
  every leaf, the neighbourhood W in `HasRankOneFilling`) were judged plausible, not verified.
