# X181 statement referee: blind back-translation

Time: 2026-12-14 10:14:50 EST (the time supplied with the task; this turn has no shell, so it is not from `date`).

Targets: `QS/Statements/DefiniteCircle.lean`, `DefiniteCircle_witness.lean`, `PressureP6Rigidity.lean`,
`PressureP6Rigidity_witness.lean`.

Read for this document: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, `swarm/X181/review/blind/FILES.txt`, the 25 Lean
files of the blind packet, and Mathlib source for the notions listed in section 0. Not read: the source, `result.md`,
`lean/statements/*.md`, the Lean files with their comments, `rules/COMMON.md`, `lean/README.md` (the task said to read
nothing else yet). No Lean was run.

All four targets are `def … : Prop`. They are statements only: the packet contains no `theorem`, no proof, no `axiom`
and no `sorry`. In particular the two witnesses are stated, not proved.

Marking used below: **[literal]** is what the Lean says; **[gloss]** is my interpretation; **[checked]** is something
I verified by hand; **[not checked]** is something I could not verify without computation.

---

## 0. Mathlib notions used, and what they do off their domain

| Lean | Meaning | Junk / off-domain behaviour |
|---|---|---|
| `E3 = EuclideanSpace ℝ (Fin 3)` | ℝ³ with the Euclidean norm and the standard inner product | none |
| `!₂[a,b,c]` | the vector (a,b,c) (`WithLp.toLp 2 ![a,b,c]`) | none |
| `cross` | Mathlib `crossProduct` on coordinates: (a₁b₂−a₂b₁, a₂b₀−a₀b₂, a₀b₁−a₁b₀) | none |
| `fderiv ℝ f x` | Fréchet derivative | 0 if `f` is not differentiable at `x` |
| `deriv f x` | `fderiv ℝ f x 1` | 0 if not differentiable |
| `gradient f x` | Riesz dual of `fderiv ℝ f x` | 0 if not differentiable |
| `HasDerivAt f f' x` | genuine derivative | none |
| `ContDiffOn ℝ ∞ f S` | C^∞ on `S`; `∞` is `((⊤ : ℕ∞) : WithTop ℕ∞)`, i.e. smooth, not analytic (`ω`) | says nothing about `f` off `S`; for open `S` it is ordinary smoothness at each point of `S` |
| `ContDiff ℝ n γ` | globally Cⁿ | none |
| `Function.Periodic f c` | ∀x, f(x+c) = f(x) | none |
| `VectorField.lieBracket ℝ V W x` | DW(x)(V x) − DV(x)(W x) | built from `fderiv` |
| `LinearMap.det` | basis-free determinant of an endomorphism | 1 if no finite basis; E3 has one, so honest |
| `Module.finrank ℝ (LinearMap.range A)` | rank of A | none here |
| `x⁻¹`, `x / y` on ℝ | field inverse, division | 0⁻¹ = 0, x/0 = 0 |
| `Real.sqrt` | square root | 0 on negative reals |
| `-` and `/` on ℕ | truncated | m − n = 0 if n > m |
| `MvPolynomial (Fin 2) (ℝ → ℝ)` | polynomials in two variables over the ring of **all** functions ℝ → ℝ (pointwise operations) | coefficients are arbitrary functions, no regularity |
| `homogeneousComponent m`, `pderiv i`, `coeff`, `monomial`, `support` | degree-m part, formal ∂/∂Xᵢ, coefficient, monomial, set of exponents with coefficient ≠ the zero function | none |
| `IsPreconnected` / `IsConnected` | connected, allowing / excluding ∅ | none |
| `Set.OrdConnected` | order-convex (an interval) | none |
| `Nat.Coprime a b` | gcd(a,b) = 1; so (0,0) is excluded, (0,1) and (1,0) are allowed | none |
| `Set.InjOn`, `Set.range`, `''`, `interior`, `IsCompact`, `IsOpen` | usual | none |

Project conventions that follow from these:

- `partialDeriv F x j i` = ∂ⱼFᵢ(x). `curl F` = (∂₁F₂−∂₂F₁, ∂₂F₀−∂₀F₂, ∂₀F₁−∂₁F₀), the standard curl.
  `divergence F` = Σᵢ ∂ᵢFᵢ.
- `SameAngle u v` ⟺ u − v ∈ 2πℤ.
- `strengthSq B x` = ‖B(x)‖². `angularPairing B K x` = ⟨B(x), K(x)⟩.
- `fieldTangent B x` = B(x)/‖B(x)‖ =: b̂(x). `fieldCurvature B x` = Db̂(x)(b̂(x)) = (b̂·∇)b̂ =: κ_B(x).
- `leaf V s t` = {x ∈ V : s(x) = t}. `inside U Γ s t` = Γ ∪ {x ∈ U∖Γ : s(x) ≤ t}.
- `solidCover` = {(φ,y,z) ∈ ℝ×ℝ×ℝ : y²+z² < 1}.

---

## 1. `DefiniteCircle`

### 1.1 Statement in plain mathematics

For all sets U, Γ ⊂ ℝ³, maps B : ℝ³→ℝ³, p, s : ℝ³→ℝ, I ⊂ ℝ, and all Φ : ℝ→ℝ³→ℝ³, K : ℝ³→ℝ³, Ψ : ℝ³→ℝ,
A, a : ℝ→ℝ, reals F₀, A₀, Ψ₀, ε:

if (H1) `IsAngularFilling U Γ B p s I`, (H2) `HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀` and
(H3) `HasPrimitiveSignature Γ K Ψ 2 ε` hold, then there are o, e ∈ ℝ³, κ ∈ ℝ, η : ℝ→ℝ³, P ∈ ℝ with

1. ‖e‖ = 1, 0 < κ⁻¹, and Γ = {x : ⟨x−o, e⟩ = 0 and ‖x−o‖ = κ⁻¹};
2. P > 0, η is P-periodic, C¹, injective on [0,P), η′ ≠ 0 everywhere;
3. η(ℝ) = Γ;
4. η′(l) = B(η(l))/‖B(η(l))‖ for all l;
5. η is C³, ‖η′‖ ≡ 1, κ > 0, ‖η″‖ ≡ κ, and the Frenet torsion ⟨N′, η′×N⟩ ≡ 0 where N = η″/‖η″‖.

**[gloss]** In words: in a quasisymmetric magnetohydrostatic solid torus whose symmetry extends across the magnetic
axis as a free circle action with the stated axis data, and whose flux-like primitive Ψ has a rank-2 definite
transverse Hessian on the axis, the magnetic axis is a round circle of radius 1/κ, traversed at unit speed along B.

Items 2–5 follow from item 1 together with the hypotheses (unit-speed reparametrisation of the axis along B; a
unit-speed circle of radius 1/κ has curvature κ, torsion 0, period 2π/κ). So the content of the conclusion is exactly
"Γ is a round circle". It says nothing about B being axisymmetric (`IsRotationSymmetry` exists in the packet and is
not used).

### 1.2 (H1) `IsAngularFilling U Γ B p s I`, unfolded **[literal]**

- **solid.** There is F : ℝ×ℝ×ℝ → ℝ³, C^∞ on `solidCover`, with F(solidCover) = U, DF(u) bijective for every
  u ∈ solidCover, and for u, v ∈ solidCover: F(u) = F(v) ⟺ (u₂,u₃) = (v₂,v₃) and u₁ − v₁ ∈ 2πℤ.
  So U is the diffeomorphic image of (ℝ/2πℤ) × open unit disc. No condition on ∂U, none on knottedness.
- **equilibrium.** U open; B and p C^∞ on U; B ≠ 0 on U; div B = 0 on U; (curl B) × B = ∇p on U.
- **axis.** Γ ⊂ U and there are γ : ℝ→ℝ³, L > 0 with γ L-periodic, C¹, injective on [0,L), γ′ ≠ 0, γ(ℝ) = Γ and
  γ′(t) = B(γ(t)) for all t. So Γ is a simple closed B-orbit of minimal period L.
- **label** (on V = U∖Γ). V open; I open, order-convex, nonempty; s(V) = I; s is C^∞ on V; ∇s ≠ 0 on V;
  ⟨B, ∇s⟩ = 0 on V; for each t ∈ I the leaf {x ∈ V : s = t} is compact and connected (hence nonempty); p is constant
  on each leaf.
- **enclosed.** For each t ∈ I, Γ ∪ {x ∈ V : s ≤ t} is compact and contains Γ in its interior.
- **shrinking.** For each open W ⊃ Γ there is t ∈ I with Γ ∪ {x ∈ V : s ≤ t} ⊂ W.
- **angular.** For each t ∈ I there are X : ℝ²→ℝ³, integers M, N and b : ℝ→ℝ such that, with S the leaf at t:
  - *joint chart:* X is C¹ on ℝ²; X(ℝ²) = S; X(u) = X(v) ⟺ both coordinates of u − v lie in 2πℤ; DX(u) injective
    for all u; and there are constants b_θ, b_φ, c_θ, c_φ with, for all u and w = ∂_θX(u) resp. ∂_φX(u),
    ⟨B, w⟩ = b_θ resp. b_φ and ⟨∇s, B × w⟩/‖∇s‖² = c_θ resp. c_φ (everything evaluated at X(u));
  - *primitive phase:* gcd(|M|,|N|) = 1; b is 2π-periodic; b is not constant; ‖B(X(u))‖ = b(M u₁ − N u₂) for all u.

**[gloss]** The chart is a Boozer-type pair of angles on the leaf: the tangential 1-form of B and the 1-form
ι_B(dA/‖∇s‖) both have constant coefficients. The phase says |B| on the leaf is a non-constant function of the single
helical angle Mθ − Nφ. Which coordinate is "poloidal" is not fixed by the definition. Consequences I derived:
s(x) → inf I as x → Γ (inf I may be −∞), and the value of s on Γ is never constrained or used.

### 1.3 (H2) `HasCoreData …`, unfolded **[literal]**

Write V = U∖Γ. "Free circle action on W" (`IsFreeCircleAction W Φ K`) means: (v,x) ↦ Φ_v(x) is C^∞ on ℝ×W; K is
C^∞ on W; K ≠ 0 on W; Φ_v(W) = W for all v; Φ₀ = id on W; Φ_{v+w}(x) = Φ_v(Φ_w(x)) for x ∈ W; for x ∈ W,
Φ_v(x) = x ⟺ v ∈ 2πℤ; and d/dw Φ_w(x) at w = v equals K(Φ_v(x)) for x ∈ W. "Primitive on W"
(`IsActionPrimitive W B K Ψ`) means Ψ is C^∞ on W and ∇Ψ = B × K on W.

`HasCoreData` is the conjunction of:

- **extended.regular** = `IsRegularAngularAction V B s I Φ K Ψ A a`:
  - free circle action on V; primitive on V;
  - *orbit:* for every t ∈ I and **every** (X, M, N, b) that is a joint chart with primitive phase for the leaf at t,
    there is ε′ ∈ {1, −1} such that, with k = ε′·(N, M): K(X(u)) = DX(u)k and Φ_v(X(u)) = X(u + vk) for all u, v;
  - *orientation:* for every nonempty open interval D ⊂ I, every family X_t (t ∈ D) that is jointly C^∞ in (t,u)
    on D×ℝ² with each X_t a joint chart of the leaf at t, and all M, N such that each X_t has a primitive phase with
    these M, N: one sign ε′ works for all t ∈ D;
  - on V, for all v: s∘Φ_v = s; ‖B‖²∘Φ_v = ‖B‖²; DΦ_v(x)B(x) = B(Φ_v(x)); det DΦ_v(x) = 1;
  - on V: Ds(K) = 0; D(‖B‖²)(K) = 0; [K,B] = DB(K) − DK(B) = 0; div K = 0;
  - A, a are C^∞ on I, and for each t ∈ I, A(t) ≠ 0 or a(t) ≠ 0;
  - there is ψ : ℝ→ℝ, C^∞ on I, with ψ′ = a on I and Ψ = ψ∘s on V;
  - on V: ⟨B,K⟩ = A(s); ∇Ψ = a(s)∇s; ‖B‖²K = A(s)B + a(s)∇s × B.
- **extended.action, extended.primitive:** free circle action on U; primitive on U (so Ψ is C^∞ on all of U, K ≠ 0
  on Γ, and the Γ-orbits also have minimal period exactly 2π).
- on U, for all v: ‖B‖²∘Φ_v = ‖B‖²; DΦ_v(x)B(x) = B(Φ_v(x)); det DΦ_v(x) = 1; and on U: [K,B] = 0, div K = 0.
- **axial** (`HasAxialStrength Γ B p F₀`): F₀ > 0; ‖B‖² = F₀ on Γ; p is constant on Γ; Dp = 0 on Γ;
  ∇(‖B‖²) = 2F₀·κ_B on Γ; κ_B ≠ 0 at some point of Γ.
- **curvature_pos:** κ_B ≠ 0 at every point of Γ.
- **orbit:** for each x ∈ Γ, {Φ_v(x) : v ∈ ℝ} = Γ.
- A₀ > 0; ⟨B,K⟩ = A₀ on Γ; K = (A₀/F₀)B on Γ; Ψ = Ψ₀ on Γ; DΨ = 0 on Γ.

**[gloss]** K is the quasisymmetry vector field (div K = 0, [K,B] = 0, K·∇|B| = 0, B × K = ∇Ψ), here assumed to
integrate to a free circle action on the whole solid torus including the axis.

### 1.4 (H3) `HasPrimitiveSignature Γ K Ψ 2 ε`, unfolded **[literal]**

With H(x) := D(∇Ψ)(x) (`fderiv` of `gradient Ψ`): ε ∈ {1, −1}; for every x ∈ Γ: rank H(x) = 2; H(x) is symmetric;
H(x)K(x) = 0; ε⟨v, H(x)v⟩ ≥ 0 for all v; and ε⟨v, H(x)v⟩ > 0 for all v ≠ 0 with ⟨v, K(x)⟩ = 0. (The clause
`d = 0 ∨ d = 1 ∨ d = 2` is true for d = 2; the `definite` clause is active because d = 2.)

### 1.5 Junk values

| Place | Risk | Excluded by |
|---|---|---|
| γ′ = B∘γ (axis) | `deriv` = 0 if γ not differentiable | γ is C¹ |
| curl B, div B, ∇p on U | `fderiv`/`gradient` junk | U open, B and p smooth on U |
| ∇s in the label and in the chart coefficients; division by ‖∇s‖² | `gradient` junk; division by 0 | U∖Γ open, s smooth there, ∇s ≠ 0 there; leaves lie in U∖Γ |
| s on Γ and off U; B, p, K, Ψ, Φ off U; A, a off I | unconstrained | no clause evaluates them there (`inside` handles Γ separately; A, a are only evaluated at s(x), x ∈ U∖Γ) |
| DΦ_v(x), det DΦ_v(x) | `fderiv` junk | Φ jointly smooth on ℝ×U, U open |
| [K,B], div K | `fderiv` junk | K, B smooth on open U |
| b̂ = B/‖B‖, κ_B, ∇(‖B‖²) on Γ | ‖B‖⁻¹ at a zero of B | B ≠ 0 on U and smooth there; Γ ⊂ U |
| Hessian `fderiv (gradient Ψ)` on Γ | `gradient Ψ` is junk wherever Ψ is not differentiable | Ψ is smooth on the open set U ⊃ Γ by H2, so this is the true Hessian. H3 alone would not give this; it relies on H2 being assumed alongside |
| κ⁻¹ in the circle | κ = 0 gives κ⁻¹ = 0 | 0 < κ⁻¹ in item 1 and 0 < κ in item 5 |
| Frenet normal (‖η″‖)⁻¹η″ | zero curvature | ‖η″‖ = κ > 0 everywhere |
| η′, η″, N′ | `deriv` junk | η is C³ and η″ ≠ 0, so N is C¹ |
| b̂(η(l)) in item 4 | B = 0 | η(l) ∈ Γ ⊂ U |

I found no place where a junk value can satisfy or falsify a clause.

### 1.6 Quantifiers

Everything in the hypotheses is universally quantified at the top; the conclusion is one existential block, and the
same κ is used for the radius (κ⁻¹) and for the Frenet curvature, the same P for items 2 and 5. ε is universally
quantified and restricted to ±1 only through H3; it is not tied to the sign of a or A. The rank parameter is the
literal 2. Ψ₀ appears only in "Ψ = Ψ₀ on Γ" and plays no role. The `orbit` clause of H2 quantifies over all charts
and all phases of each leaf; this is a hypothesis, so it makes the statement weaker, not stronger.

### 1.7 Consistency, redundancy

Redundant but harmless: `curved` (implied by `curvature_pos`, Γ ≠ ∅); the invariance clauses on U∖Γ (implied by
those on U); `decomposition` (follows from ∇Ψ = B×K, ⟨B,K⟩ = A, ∇Ψ = a∇s, ⟨B,∇s⟩ = 0 **[checked]**); in H3,
`symmetric` and `tangent` (automatic for smooth Ψ with ∇Ψ = 0 along Γ and K tangent to Γ) and `definite` (follows
from rank 2, the kernel containing K ≠ 0, and semidefiniteness).

Derived relations **[checked]**: on Γ the Φ-flow is the B-flow at rate A₀/F₀, so L = 2πA₀/F₀ and the length of Γ is
2πA₀/√F₀. Hence in the conclusion necessarily κ = √F₀/A₀ and P = 2π/κ. `gradient_eq` is what force balance gives on
the axis when ∇p = 0 and ‖B‖ is constant there, so it is consistent with the equilibrium clause.

### 1.8 Can the hypotheses be met? Is the statement trivial?

- **Nonvacuous**, on the evidence of the witness (section 2), which I checked by hand: an axisymmetric force-free
  equilibrium satisfies H1–H3 for both signs of ε, and there the conclusion holds with o = 0, e = (0,0,1), κ = 1/2,
  η(l) = (2cos(l/2), 2sin(l/2), 0), P = 4π.
- **Not trivially true** as far as I can see: the hypotheses do not make Φ_v an isometry, and I found no short
  argument from them to a circle. **Not trivially false** either: translation- and helix-symmetric equilibria are
  excluded because their axes are not closed curves inside a solid torus, and in an axisymmetric field the axis is a
  circle; any counterexample would be an exact non-axisymmetric quasisymmetric equilibrium, none of which is available
  for a quick test.
- Whether the statement is **true** is the lane's mathematical claim. The blind phase cannot certify it.

---

## 2. `DefiniteCircle_witness`

### 2.1 Statement **[literal]**

For all p₀ ∈ ℝ and ε ∈ {1, −1}: with q(x) = x₀²+x₁², s(x) = (q−4)² + (24−4q)x₂²,
U = {q < 5 and s < 1/4}, Γ = {q = 4 and x₂ = 0}, I = (0, 1/4), north = (0,0,1), K(x) = north × x,
pairing(h) = √(64 − 96h), B(x) = `field ε x` = q⁻¹·(K × ∇(εs) + pairing(s(x))·K), p ≡ p₀, and Φ_v = rotation by
angle v about the x₂-axis through 0 (Rodrigues formula), all three of

- `IsAngularFilling U Γ B p s I`,
- `HasCoreData U Γ B p s I Φ K (εs) pairing (const ε) 16 8 0`,
- `HasPrimitiveSignature Γ K (εs) 2 ε`

hold. The three clauses are exactly H1, H2, H3 of `DefiniteCircle` with matching argument order, so the witness does
test the hypotheses of the statement (for constant pressure, axisymmetric data, both signs).

### 2.2 Hand check **[checked]** unless marked

In cylindrical coordinates (R, φ, z): K = Rφ̂, K/q = ∇φ, so B = ∇φ × ∇Ψ + F(s)∇φ with Ψ = εs, F = √(64 − 96s).

- On U: q ∈ (3.5, 4.5), so 24 − 4q > 0, s ≥ 0 with s = 0 exactly on Γ, and 64 − 96s > 40: the square root and q⁻¹
  are smooth on U, no junk. On q = 5, s ≥ 1, so {q<5, s ≤ t} is closed for t < 1/4; it is bounded; hence compact.
- The only critical point of s in the region is the nondegenerate minimum on Γ; the meridional region is the set
  between two graphs over q ∈ (3.5, 4.5), a disc; leaves are tori. So: U is an open solid torus, s(U∖Γ) = (0,1/4),
  ∇s ≠ 0 on U∖Γ, leaves compact and connected, `enclosed` and `shrinking` hold.
- Δ*s = R∂_R(R⁻¹∂_R s) + ∂_z²s = 8R² + 48 − 8R² = 48, and FF′(Ψ) = −48ε, so Δ*Ψ = −FF′: the field is force-free,
  (curl B)×B = 0 = ∇p. div B = 0, ⟨B,∇s⟩ = 0, ⟨B,K⟩ = F(s) > 0 so B ≠ 0.
- Axis: on Γ, ∇s = 0, B = 2K, γ(t) = (2cos 2t, 2sin 2t, 0), L = π.
- ∇Ψ = B × K, ⟨B,K⟩ = pairing(s), ∇Ψ = ε∇s, ψ(t) = εt; rotation invariance gives all invariance, commutation and
  divergence clauses; the action is free on U because q > 0 there.
- Axis data: ‖B‖² = 16 = F₀; ⟨B,K⟩ = 8 = A₀; K = (8/16)·2K; κ_B = −R̂/2 ≠ 0; ∇(‖B‖²) = −16R̂ = 2·16·κ_B;
  Ψ = 0, DΨ = 0.
- Hessian of s on Γ is diag(32, 0, 16) in (R̂, φ̂, ẑ): rank 2, kernel spanned by K, positive on K^⊥; with Ψ = εs and
  sign ε the products ε·ε⟨v,Hv⟩ are ≥ 0 and > 0 on K^⊥.
- `angular`, `orbit`, `orientation`: I argued these in general rather than by formula. On a compact invariant torus
  of a nonvanishing divergence-free field with (curl B)·∇s = 0, the two closed, pointwise independent 1-forms give a
  joint chart; ‖B‖² = 16t + (64−96t)/q at z = 0 takes different values at q = 4 ± √t, so the phase function is not
  constant; K has constant components in any joint chart and generates a free 2π-periodic flow, so it is a primitive
  lattice vector, and since ‖B‖ is non-constant it must be ±(N, M); the sign is locally constant in a smooth family.
  This is a proof sketch, not a line-by-line verification.

I believe the witness is true. It does not exercise a non-zero pressure gradient.

---

## 3. `PressureP6Rigidity`

### 3.1 Statement in plain mathematics

For every pressure datum d and every J ⊂ ℝ: if J is nonempty and connected, `d.RegularOn J`, `d.CompatibleOn J` and
`Pressure.P6 d J` hold, then there are constants k₀, τ₀, σ₀ with k = k₀, τ = τ₀, σ = σ₀ on J.

`RegularOn` makes J open, so J is a nonempty open interval. There is no periodicity or closure hypothesis: this is a
local statement on an arc, and the conclusion allows τ₀ ≠ 0.

### 3.2 The datum **[literal]**

d consists of real constants b_{ij} (i,j ∈ ℕ), g, n, I₂, I₄, I₆, j₂, j₄, pp, pp2, pp4; functions k, τ, σ : ℝ→ℝ; and
mode functions a_{jm}, b_{jm} : ℝ→ℝ (j, m ∈ ℕ). A *slot* is a pair (j,m) with 1 ≤ m ≤ j and m ≡ j (mod 2).

- **RegularOn J:** J open; n ≠ 0; k > 0 on J; k, τ, σ are C^∞ on J; for every slot with j ≤ 4, a_{jm} and b_{jm} are
  C^∞ on J and satisfy a′ = −m n b, b′ = m n a on J.
- **CompatibleOn J:** g > 0; b_{03} = 0; and either (i) every slot mode with j ≤ 4 vanishes on J, or (ii) j₂ = 0,
  j₄ = 0, and there are p ∈ ℤ∖{0}, h ∈ ℕ, h > 0, gcd(|p|,h) = 1, with g·n = p/h, and every slot mode with j ≤ 4 and
  h ∤ m vanishes on J.
- **ConstantOn J:** as in 3.1.

g occurs nowhere else: only in g > 0 and in the rationality of g·n.

### 3.3 The polynomial machinery **[literal]**

Let 𝔄 be the ring of all functions ℝ→ℝ of the variable l, and Poly = 𝔄[u,v]; real constants are constant functions.
For f ∈ Poly: f_{ij} is the coefficient of uⁱvʲ; [f]_m the homogeneous part of degree m; [f]_{≤m} the truncation.
∂_u, ∂_v are formal; R = u∂_v − v∂_u; D differentiates each coefficient in l with `deriv`;
∫dv sends uⁱvʲ to uⁱvʲ⁺¹/(j+1); q = u²+v².

- S = 1 + u + Σ_{2 ≤ i+j ≤ 5} b_{ij}uⁱvʲ (`strength`; constant coefficients).
- E = [Σ_{a=0}^{5} (−1)ᵃ(a+1)(S−1)ᵃ]_{≤5}, the Taylor polynomial of S⁻² through degree 5 (`invStrengthSq`).
- I(q) = I₂ + I₄q + I₆q² (`angular`); ω(q) = n + j₂q + j₄q² (`speed`); π(q) = pp + pp2·q + pp4·q² (`pressureSlope`).
- mean₂(f) = ½(f₂₀ + f₀₂); mean₄(f) = ⅛(3f₄₀ + f₂₂ + 3f₀₄) (the means over the unit circle of [f]₂ and [f]₄).
- h₂ = 1 − (pp/2)q; μ₂ = mean₂(E·h₂); h₄ = h₂ + ¼(2j₂I₂ − pp2 − pp·μ₂)q²; μ₄ = mean₄(E·h₄);
  h = h₄ + ⅙(2j₂I₄ + 4j₄I₂ − pp4 − pp·μ₄ − pp2·μ₂)q³ (`combined`).
- Λ = [h − ω·q·I]_{≤6} (`longitudinal`); ρ = [E·h]_{≤5} (`density`).
- R⁻¹f := −R[f]₁ − ¼R[f]₂ − (1/9)(10R + R³)[f]₃ − (1/64)(20R + R³)[f]₄ (`angularInverse`).
  **[checked]** On the m-th angular harmonic R² = −m², and the formula equals −R/m² for (degree, m) =
  (1,1), (2,2), (3,1), (3,3), (4,2), (4,4) and 0 for m = 0: it inverts R on the mean-free part in degrees 1–4.
- G_p = [(n⁻¹ − (j₂/n²)q)·R⁻¹(π·(ρ − 1 − mean₂(ρ)q − mean₄(ρ)q²))]_{≤4} (`particular`).
- T_j = Σ_{slots (j,m)} q^{(j−m)/2}·(a_{jm}·Re(u+iv)ᵐ + b_{jm}·Im(u+iv)ᵐ) (`transported`).
- G = G_p + T₁ + T₂ + T₃ + T₄ (`radial`).

A triple X = (N, L, T) ∈ Poly³, with the usual dot product and with det(a,b,c) = (a×b)·c for (N,L,T) positively
oriented. X_u, X_v are componentwise. With k, τ as constant polynomials,

- X_l = (DN + kT − τL, DL + τN, 1 + DT − kN). **[gloss]** This is ∂_l of the point r₀(l) + N·n + L·b + T·t for a
  unit-speed curve r₀ with Frenet frame t′ = kn, n′ = −kt + τb, b′ = −τn; the torsion sign matches `Frenet.torsion`.
- W = X_l + ω·RX (componentwise).
- P_u = W·X_u − ρ(uG − vI); P_v = W·X_v − ρ(vG + uI).
- euler = uP_u + vP_v; longRes = W·X_l − ρΛ; jacRes = det(X_u, X_v, X_l) − ρ.
- terminal_m(X) = (m+1)⁻¹·[∂_uP_v − ∂_vP_u]_{m−1}; column_{m,i}(X) = coefficient of u^{m−1−i}vⁱ in terminal_m(X).

Shape recursion: X⁽⁰⁾ = 0; X⁽¹⁾ = (u/k, k(σu + v), 0); for m ≥ 2, starting from X = X⁽ᵐ⁻¹⁾:

1. T ← T − m⁻¹[euler(X)]_m, giving Y;
2. N ← N + (2k)⁻¹[longRes(Y)]_m, giving Z;
3. L ← L − k·∫dv [jacRes(Z)]_{m−1}, giving Y′ (`beforeFree`);
4. L ← L + f_m·uᵐ with f_m = (m+1)·column_{m,1}(Y′)/(m(m−1)·n·k), giving X⁽ᵐ⁾ (`advance`).

C_{m,i} := column_{m,i}(X⁽ᵐ⁾) and Q_m := (m−1)·n·C_{m,0}, both functions of l.

- **RiccatiOn J:** 2τ + k²σ′ + n(k⁻² + k²(1+σ²)) = 2I₂ on J.
- **P4:** Riccati, and on J: Q₂ = 0, C_{3,2} = 0, Q₃ = 0.
- **P5:** P4, and on J: C_{4,2} = 0, C_{4,3} = 0, Q₄ = 0.
- **P6:** P5, and on J: C_{5,2} = 0, C_{5,3} = 0, C_{5,4} = 0, Q₅ = 0.

Since n ≠ 0, Q_m = 0 ⟺ C_{m,0} = 0. So P6 is: Riccati and C_{m,i} = 0 on J for m = 2,…,5 and all
i ∈ {0,…,m−1}∖{1}: eleven scalar equations on J.

**[checked]**
- The Riccati equation is exactly "the degree-0 part of ∂_uP_v − ∂_vP_u vanishes for X⁽¹⁾" (the T₂ contribution is a
  gradient and drops out). So it is the m = 1 member of the same family, written out by hand. It is also equivalent,
  for k > 0 and n ≠ 0, to the second equation of the unused `RatesOn`.
- Adding f·uᵐ to L changes the u^{m−2}v coefficient of ∂_uP_v − ∂_vP_u by −m(m−1)·n·k·f and that coefficient is
  affine in f, so step 4 makes C_{m,1} = 0 identically. That is why the column i = 1 is absent from P4–P6.
- Every truncated subtraction that occurs is exact: m−1−i for the pairs (m,i) used, m−1 for m ≥ 2, m−j in S,
  (j−m)/2 on slots.

**[gloss]** (u,v,l) are coordinates around an axis with curvature k and torsion τ; W/ρ is the field, with Jacobian ρ
and covariant components built from G, I, Λ; S is the field strength, independent of l (quasisymmetry) and normalised
to 1 + u + …; ω is the field-line rotation rate; π is the pressure slope; the T_j are the solutions of the transport
equation along field lines; the conditions say the transverse 1-form (P_u, P_v) is closed order by order, which is
what allows T to absorb it. (ii) of `CompatibleOn` reads as: modes can be present only without shear and with
g·n rational, and then only those with h | m, as periodicity along a closed axis of length 2πg would require.
None of this gloss is needed for the literal statement.

### 3.4 Junk values

| Place | Risk | Excluded by |
|---|---|---|
| D (coefficientwise `deriv`) | 0 where a coefficient is not differentiable | J is open and every coefficient that occurs is built from k, τ, σ and the slot modes with j ≤ 4 by ring operations, division by k and n, and D; all are smooth on J, and `deriv` at l ∈ J only sees the germ at l |
| k⁻¹ in X⁽¹⁾, (2k)⁻¹, division by m(m−1)nk in f_m | k = 0, n = 0 | k > 0 on J, n ≠ 0, m ≥ 2 |
| n⁻¹ and j₂/n² in G_p | n = 0 | n ≠ 0 |
| (k²)⁻¹ and σ′ in Riccati | k = 0; σ not differentiable | k > 0 on J; σ smooth on open J |
| values of all functions off J | arbitrary | every condition and the conclusion are pointwise on J |
| modes off the slots or with j ≥ 5; b_{ij} with i+j ∉ [2,5] | arbitrary | never used |

I found no place where a junk value can satisfy or falsify a clause on J. `RegularOn` is what excludes them all, and
it is a hypothesis of the statement.

### 3.5 Quantifiers

d (all profile constants, all functions) and J are universally quantified. The conclusion's constants are
existential, one triple for all of J. `J.Nonempty` is not needed for truth (the conclusion is trivial for J = ∅);
connectedness is needed. The conclusion includes σ as well as k and τ.

### 3.6 Can the hypotheses be met? Is the statement trivial?

- Satisfiability rests on the first conjunct of the witness (section 4), which is stated and not proved. I checked
  only its Riccati row. It is plausible: constant (k, τ, σ) with no modes is the l-independent (helically symmetric)
  situation, where all D-terms vanish.
- The statement is not trivially true if the second conjunct of the witness holds (P5 with non-constant k).
- I cannot decide truth or falsity by hand: it is an elimination problem in eleven polynomial-differential equations.
  **[not checked]**

---

## 4. `PressureP6Rigidity_witness`

**[literal]** The conjunction of:

1. There is d with `RegularOn ℝ`, `CompatibleOn ℝ`, `P6 d ℝ`, g = 1, n = 1, I₂ = 2, pp = 1, j₂·j₄ ≠ 0, and
   k ≡ 1, τ ≡ 1, σ ≡ 0.
2. There is d with `RegularOn ℝ`, `CompatibleOn ℝ`, `P5 d ℝ`, k not constant on ℝ, n > 0, g·n = 1/2, pp = 0,
   pp2 ≠ 0, and for all l: a₂₂² + b₂₂² > 0, a₄₂² + b₄₂² = 1, a₄₄² + b₄₄² = 1.

Remarks:

- (1) instantiates exactly the hypotheses of `PressureP6Rigidity` with J = ℝ (open, nonempty, connected), and its
  datum satisfies the conclusion. Because j₂·j₄ ≠ 0, alternative (ii) of `CompatibleOn` is impossible, so all slot
  modes with j ≤ 4 vanish. Riccati: 2·1 + 0 + 1·(1 + 1) = 4 = 2·2 **[checked]**. The remaining ten rows
  **[not checked]**. Since τ ≡ 1, it also shows the conclusion cannot be sharpened to τ = 0.
- (2) is a sharpness example: P6 cannot be replaced by P5. Its modes are non-zero, so alternative (i) fails and (ii)
  must hold: j₂ = j₄ = 0, and g·n = 1/2 forces (p,h) = (1,2), so the odd-m modes (1,1), (3,1), (3,3) vanish and the
  even ones listed are allowed. Constant amplitudes are consistent with a′ = −mnb, b′ = mna. **[not checked]** beyond
  this logic.
- Not covered by either conjunct: P6 with non-zero modes; failure of P5-rigidity without modes or with pp ≠ 0.

---

## 5. Definitions in the packet that the four targets do not use

`ForceFreeProfileOn`, `IsConstantSpeedOrbit`, `IsRotationSymmetry`, `HasCoreProducts`, `IsOrbitProduct`, `orbitDisk`,
`HasIdentityTransverseReturn`, `IsRegularBand`, `HasJointCharts`, `HasAngularLeaves`, `HasJointAtlas`, `changeAngles`,
`HasFixedPhaseLine`, `FillingExample.{s, U, Γ, resonant, varying, pressure}`, `TransportPairs.{without,
IsPeriodicFamily}`, `PressureData.{x, pD, Yc, Gc, RatesOn, without, ParticularThrough, HasConicOn}`,
`Pressure.{initialTerminal, deltaQ, deltaC, HasIncrementsOn}`. (`FillingExample.{q, I, north}`,
`PressureData.MovesOn` and `IsReducedSpeed` are used.)

---

## 6. Points to carry into the comparison

Each is something the Lean fixes in a particular way and that the source must be checked against.

`DefiniteCircle`
1. The conclusion is only that the axis is a round circle (plus its unit-speed data). It does not assert that B or
   the leaves are axisymmetric.
2. All of `HasCoreData` is assumed, not derived: in particular the action is a free circle action on all of U
   (the axis orbit has the same period 2π as the others), κ_B ≠ 0 everywhere on Γ, A₀ > 0, K = (A₀/F₀)B on Γ.
3. "Definite" is: Hessian of Ψ of rank exactly 2 on Γ, either sign ε, with ε not tied to the sign of a.
4. Each leaf must carry a **non-constant** |B| depending on one primitive helical angle; (M,N) = (0,±1), (±1,0) are
   allowed and the chart does not say which angle is poloidal.
5. Regularity: B, p, s, Φ, K, Ψ are C^∞; leaf charts are only C¹; the axis curve C¹; the conclusion gives C³.
6. The radius is κ⁻¹ with the same κ as the Frenet curvature; torsion is 0; orientation of η is along +B.

`DefiniteCircle_witness`
7. Tests only constant pressure and an axisymmetric field (both signs of ε).

`PressureP6Rigidity`
8. Local statement on an open interval, no closure; conclusion is constancy of k, τ and σ, not τ = 0.
9. `CompatibleOn`: g > 0 and g enters only through g·n ∈ ℚ; b_{03} = 0; modes either all absent, or no shear
   (j₂ = j₄ = 0) with the h | m rule. Only modes with j ≤ 4 exist in the equations.
10. Normalisations built into the definitions: field strength 1 + u + Σ b_{ij}uⁱvʲ with constant b_{ij} through
    degree 5; first-order shape (u/k, k(σu+v), 0); truncation degrees 5 (E, ρ), 6 (Λ), 4 (G_p, modes); profiles
    I, ω, π quadratic in q; the specific formula for `combined`.
11. Which rows are in P6: Riccati and the columns i ≠ 1 for m = 2,…,5; the column i = 1 is solved by the free
    coefficient. Q_m carries the factor (m−1)n, immaterial since n ≠ 0.

`PressureP6Rigidity_witness`
12. Both conjuncts are unproved existence claims that need computation to confirm; the specific numbers
    (g, n, I₂, pp) = (1, 1, 2, 1), (k, τ, σ) = (1, 1, 0), g·n = 1/2, and the amplitude conditions are to be compared
    with what the lane reports.
