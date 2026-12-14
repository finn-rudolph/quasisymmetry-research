# X183 statement referee: blind back-translation

Time: 2026-12-14 12:21:19 EST (supplied with the task; this session has no shell, so it is not from `date`).

Targets: `QS/Statements/ZeroPairingJoin.lean`, `QS/Statements/ZeroPairingJoin_witness.lean`,
`QS/Statements/PropagateRotation.lean`, `QS/Statements/PropagateRotation_witness.lean`.

Read for this document: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, `swarm/X183/review/blind/FILES.txt`, the 15 packet
files under `swarm/X183/review/blind/QS/`, and Mathlib source. Not read: the source, `result.md`, `lean/statements/*.md`,
`rules/COMMON.md`, `lean/README.md` (the task said to read nothing else yet). Lean was not run. Every "checked by hand"
below is my own pen-and-paper check, not a machine check.

## 0. Summary

Both targets are `def … : Prop` (propositions, no proofs in the packet). In one sentence each:

- **ZeroPairingJoin.** On a smooth MHD equilibrium band foliated by compact tori, with Boozer-type angles on every
  torus in which |B| depends on one primitive angle combination, and with a free 2π-periodic circle action generated
  by a field K that satisfies the listed symmetry identities: if on one torus s = t₀ the pairing A(t₀) = B·K vanishes
  and K agrees with the rigid rotation field e×(x−o) to infinite order (all ambient derivatives, at every point of
  that torus), then K equals e×(x−o) on all tori s = t for t in some open interval around t₀.
- **PropagateRotation.** Same setting: if K equals e×(x−o) on all tori s = t for t in some nonempty open
  sub-interval D of the label interval I, then K equals e×(x−o) on the whole band V, and V, B and every torus are
  invariant under all rotations about the axis (o, e).

Blind findings:

1. No junk value reaches either statement: every `fderiv`, `gradient`, `iteratedFDeriv`, division and determinant is
   evaluated where the hypotheses make it genuine (section 6).
2. The hypotheses can be met: the two witness examples are explicit axisymmetric equilibria and I checked their
   differential identities by hand (section 5). The witnesses are only stated in the packet.
3. Neither statement is trivially true or trivially false as far as I can see. Both assert unique continuation in the
   C^∞ class (not analytic), which is a strong claim; the comparison must confirm the source claims exactly that
   (section 8).
4. Things I will compare against the source are listed in section 9. The main ones: no pressure-gradient hypothesis
   in either statement although the ZeroPairingJoin witness asserts ∇p ≠ 0; the sub-interval D in ZeroPairingJoin is
   redundant; the second conclusion of PropagateRotation follows from the first; the witnesses cover only the two
   degenerate cases A ≡ 0 and a ≡ 0.

## 1. Mathlib notions, as read in source

| Notion | Meaning | Where checked |
|---|---|---|
| `E3 = EuclideanSpace ℝ (Fin 3)` | ℝ³ with the Euclidean (L²) norm and standard inner product; `x 0, x 1, x 2` are the coordinates | `Analysis/InnerProductSpace/PiL2.lean` |
| `!₂[a,b,c]` | the vector (a,b,c) in E3 (`WithLp.toLp 2 ![a,b,c]`) | `PiL2.lean:131-139` |
| `EuclideanSpace.single j 1` | standard basis vector e_j | `PiL2.lean:318` |
| `crossProduct a b` | (a₁b₂−a₂b₁, a₂b₀−a₀b₂, a₀b₁−a₁b₀), the usual a×b | `LinearAlgebra/CrossProduct.lean:47-49` |
| `fderiv ℝ f x` | Fréchet derivative; **0 if f is not differentiable at x** | `Analysis/Calculus/FDeriv/Defs.lean:150-162` |
| `gradient f x` | Riesz dual of `fderiv ℝ f x`; **0 if not differentiable** | `Analysis/Calculus/Gradient/Basic.lean:83-84` |
| `iteratedFDeriv ℝ m f x` | m-fold iterate of `fderiv` (m = 0 is f(x)); junk propagates if f is not smooth near x; depends only on the germ of f at x | `ContDiff/FTaylorSeries.lean:804-806` |
| `∞` (scoped `ContDiff`) | `((⊤ : ℕ∞) : WithTop ℕ∞)`: C^∞, **not** analytic (analytic is `ω`) | `FTaylorSeries.lean:116-120` |
| `ContDiffOn ℝ ∞ f S` | C^∞ within S at each point of S; for open S this is ordinary smoothness at each point of S | `ContDiff/Defs.lean:471-472, 957-959` |
| `ContDiff ℝ 1 X` | X is C¹ on the whole space | `ContDiff/Defs.lean:1067-1071` |
| `VectorField.lieBracket ℝ V W x` | DW(x)·V(x) − DV(x)·W(x), the usual [V,W] | `Analysis/Calculus/VectorField.lean:58-59` |
| `LinearMap.det` | determinant of an endomorphism; **1 if the module has no finite basis** | `LinearAlgebra/Determinant.lean:160-166` |
| `Set.OrdConnected D` | x,y ∈ D ⇒ [x,y] ⊆ D | `Order/Interval/Set/Defs.lean:91-93` |
| `IsConnected S` | S nonempty and preconnected | `Topology/Connected/Basic.lean:50-56` |
| `Function.Periodic b c` | b(x+c) = b(x) for all x | `Algebra/Ring/Periodic.lean:43-44` |

`HasDerivAt`, `Set.EqOn`, `IsCompact`, `IsOpen`, `Nat.Coprime`, `Int.natAbs`, `Real.pi`, `''` (image), `×ˢ` have their
standard meanings; I did not re-read them.

## 2. Project definitions, unfolded

Coordinates x = (x₀,x₁,x₂). All functions are total on E3 (or ℝ); the definitions constrain them only on the named
sets.

### 2.1 Vector calculus (`Space.lean`)

- `cross v w` = v×w.
- `partialDeriv F x j i` = i-th component of DF(x)·e_j = ∂F_i/∂x_j.
- `curl F x` = (∂₁F₂−∂₂F₁, ∂₂F₀−∂₀F₂, ∂₀F₁−∂₁F₀), the usual curl.
- `divergence F x` = Σ_i ∂F_i/∂x_i.

### 2.2 Band and leaves (`Equilibrium.lean`, `Filling.lean`, `RegularBand.lean`)

- `leaf V s t` = L_t := {x ∈ V : s(x) = t}.
- `IsEquilibrium V B p`: V open; B and p are C^∞ on V; B ≠ 0 on V; div B = 0 on V; (curl B)×B = ∇p on V.
- `IsRegularLabel V B p s I`: V open; I is open, order-connected and nonempty (a nonempty open interval, possibly
  unbounded); s(V) = I; s is C^∞ on V; ∇s ≠ 0 on V; B·∇s = 0 on V; for every t ∈ I, L_t is compact and connected; for
  every t ∈ I, p is constant on L_t.
- `IsRegularBand V B p s I` = `IsEquilibrium V B p` and `IsRegularLabel V B p s I`.
- `IsBandInterval I D`: D ⊆ I, D open, order-connected, nonempty. Argument order is (ambient, sub-interval).

### 2.3 Angles on a leaf (`LeafAngles.lean`)

- `SameAngle u v`: u − v ∈ 2πℤ.
- `HasBoozerCoefficients B s X v b c`: for every u ∈ ℝ², with x = X(u) and w = DX(u)·v:
  B(x)·w = b and ∇s(x)·(B(x)×w)/|∇s(x)|² = c.
- `IsJointChart S B s X` (X : ℝ² → E3): X is C¹ on ℝ² (only C¹); X(ℝ²) = S; X(u) = X(u′) iff u − u′ ∈ 2πℤ²; DX(u) is
  injective for every u; there are constants bθ, bφ, cθ, cφ with `HasBoozerCoefficients` for v = (1,0) giving
  (bθ, cθ) and for v = (0,1) giving (bφ, cφ). In words: 2π-periodic angles (θ,φ) on S in which the covariant
  components B·∂_θX, B·∂_φX are constant on S and so are ∇s·(B×∂_θX)/|∇s|², ∇s·(B×∂_φX)/|∇s|² (these equal, up to
  sign, the contravariant components of B times the Jacobian); that is, Boozer-type angles on the single surface S.
- `HasPrimitivePhase B X M N b` (M,N ∈ ℤ, b : ℝ → ℝ): gcd(|M|,|N|) = 1; b is 2π-periodic; b is not constant;
  |B(X(u))| = b(M u₁ − N u₂) for all u ∈ ℝ². Since (M,N) ≠ (0,0), "b not constant" is the same as "|B| not constant
  on X(ℝ²)".
- `IsPrimitiveRepresentation S B s X M N b` = `IsJointChart S B s X` and `HasPrimitivePhase B X M N b`.
- `HasAngularLeaves V B s I`: for every t ∈ I there exist X, M, N, b with
  `IsPrimitiveRepresentation L_t B s X M N b`. (M,N) may depend on t; no regularity in t is asked.

Remark (my derivation). With B ≠ 0 tangent to S and ∇s ≠ 0, the map w ↦ (B·w, ∇s·(B×w)/|∇s|²) is injective on the
tangent plane of S. Hence any two joint charts of the same leaf differ by u ↦ Lu + d with L ∈ GL₂(ℤ), and the
direction (N,M) below is the same geometric direction, up to sign, in every primitive representation of that leaf.

### 2.4 Smooth families (`RegularBand.lean`), used only inside `orientation` below

- `IsJointFamily V B s D X` (X : ℝ → ℝ² → E3): (t,u) ↦ X_t(u) is C^∞ on D×ℝ²; for every t ∈ D, X_t is a joint chart
  of L_t.
- `HasFamilyPhase B D X M N`: for every t ∈ D there is b with `HasPrimitivePhase B X_t M N b`.

### 2.5 The angular action (`AngularAction.lean`)

- `strengthSq B x` = |B(x)|². `angularPairing B K x` = B(x)·K(x).
- `IsFreeCircleAction V Φ K` (Φ : ℝ → E3 → E3): (v,x) ↦ Φ_v(x) is C^∞ on ℝ×V; K is C^∞ on V; K ≠ 0 on V;
  Φ_v(V) = V for all v; Φ_0(x) = x on V; Φ_{v+w}(x) = Φ_v(Φ_w(x)) for x ∈ V; for x ∈ V, Φ_v(x) = x iff v ∈ 2πℤ; for
  x ∈ V and v ∈ ℝ, d/dw Φ_w(x) at w = v equals K(Φ_v(x)). So Φ is the flow of K on V, every orbit has period exactly
  2π.
- `IsActionPrimitive V B K Ψ`: Ψ is C^∞ on V and ∇Ψ = B×K on V.
- `HasRadialPrimitive V s I Ψ a`: there is ψ : ℝ → ℝ, C^∞ on I, with ψ′(t) = a(t) for t ∈ I and Ψ = ψ∘s on V.
- `HasAngularOrbit Φ K X M N ε`: with k = ε·(N, M) ∈ ℝ² (note the order: N in the θ-slot, M in the φ-slot, so k
  annihilates the phase Mθ − Nφ): for every u, K(X(u)) = DX(u)·k, and Φ_v(X(u)) = X(u + v k) for every v.
- `IsRegularAngularAction V B s I Φ K Ψ A a` (A, a : ℝ → ℝ) is the conjunction of:
  1. `action`: `IsFreeCircleAction V Φ K`.
  2. `orbit`: for every t ∈ I and **every** (X, M, N, b) with `IsPrimitiveRepresentation L_t B s X M N b`, there is
     ε ∈ {1, −1} with `HasAngularOrbit Φ K X M N ε`.
  3. `orientation`: for every band interval D of I, every joint family X on D and every M, N with
     `HasFamilyPhase B D X M N`, there is one ε ∈ {1, −1} with `HasAngularOrbit Φ K X_t M N ε` for all t ∈ D.
  4. `label_invariant`: s(Φ_v(x)) = s(x) for x ∈ V, v ∈ ℝ.
  5. `strength_invariant`: |B(Φ_v(x))|² = |B(x)|².
  6. `field_invariant`: DΦ_v(x)·B(x) = B(Φ_v(x)).
  7. `volume_invariant`: det DΦ_v(x) = 1.
  8. `tangent`: Ds(x)·K(x) = 0 on V.
  9. `strength_deriv`: D(|B|²)(x)·K(x) = 0 on V.
  10. `commute`: [K,B](x) = DB(x)·K(x) − DK(x)·B(x) = 0 on V.
  11. `solenoidal`: div K = 0 on V.
  12. `pairing_smooth`, `speed_smooth`: A and a are C^∞ on I.
  13. `no_common_zero`: for every t ∈ I, A(t) ≠ 0 or a(t) ≠ 0.
  14. `primitive`: Ψ is C^∞ on V, ∇Ψ = B×K on V.
  15. `radial`: Ψ = ψ∘s on V for some ψ, C^∞ on I, ψ′ = a on I.
  16. `pairing`: B·K = A(s) on V.
  17. `speed`: ∇Ψ = a(s)∇s on V.
  18. `decomposition`: |B|²K = A(s)B + a(s)∇s×B on V.

Remarks (my derivations, none machine-checked). The fields are mutually consistent: 14 and 17 give B×K = a(s)∇s, and
B×(B×K) then reproduces 18 with 16. Several fields are redundant inside the two statements: 3 follows from 2 by
continuity of ε(t) on the connected D; 13 follows from 18 with K ≠ 0; 8, 9 are the derivatives of 4, 5. Redundant
hypotheses do not change the meaning, but every field is a hypothesis of both statements, so each one weakens them.

### 2.6 Rotations (`Rotation.lean`, `RotationMatch.lean`, `RotationJets.lean`)

- `rotateVector e v y` = cos v·y + sin v·(e×y) + (1−cos v)(y·e)·e: Rodrigues' formula, the rotation R^e_v by angle v
  about the direction e, right-handed. It is a rotation only when |e| = 1.
- `rotatePoint o e v x` = o + R^e_v(x − o): rotation about the line through o with direction e.
- `rotationField o e x` = e×(x − o): the velocity field of that rotation at unit angular speed (for |e| = 1,
  d/dv rotatePoint o e v x = e×(rotatePoint o e v x − o); checked by hand).
- `MatchesRotationOn V s D K o e`: for every t ∈ D, K(x) = e×(x−o) for all x ∈ L_t. Equivalently K = e×(·−o) on
  {x ∈ V : s(x) ∈ D}.
- `MatchesRotationToAllOrders S K o e`: for every x ∈ S and every m ∈ ℕ, the m-th iterated Fréchet derivative of
  x ↦ K(x) − e×(x−o) at x is 0. For m = 0 this is K = e×(·−o) on S; for all m it says the full ambient Taylor jet of
  K − e×(·−o) vanishes at every point of S (derivatives in all directions of ℝ³, not only along S). It is a condition
  on K alone, not on B or s.
- `IsRotationSymmetry U Γ B s I o e`: for every v ∈ ℝ: rotatePoint o e v (U) = U; B(rotatePoint o e v x) =
  R^e_v(B(x)) for x ∈ U; for every t ∈ I, rotatePoint o e v maps `leaf (U∖Γ) s t` onto itself.

### 2.7 In the packet but not reachable from the four targets

`ForceFreeProfileOn`, `IsClosedCurve`, `IsMagneticAxis`, `solidCover`, `IsOpenSolidTorus`, `inside`,
`IsAngularFilling`, `HasJointCharts`, `changeAngles`, `HasJointAtlas`, `HasFixedPhaseLine`, `IsExtendedAngularAction`,
`IsAxisCircle`. I read them and did not translate them.

## 3. `ZeroPairingJoin`, in plain mathematics

Let V ⊆ ℝ³, B : ℝ³ → ℝ³, p, s : ℝ³ → ℝ, I ⊆ ℝ be such that

- (RB) `IsRegularBand V B p s I` (section 2.2): a smooth equilibrium (curl B)×B = ∇p, div B = 0, B ≠ 0 on the open
  set V, with a smooth label s, ∇s ≠ 0, B·∇s = 0, s(V) = I a nonempty open interval, all leaves L_t (t ∈ I) compact
  and connected, p constant on each leaf;
- (AL) `HasAngularLeaves V B s I` (section 2.3): every leaf has Boozer-type angles in which |B| is a nonconstant
  function of Mθ − Nφ with coprime integers M, N.

Let Φ, K, Ψ, A, a satisfy (RA) `IsRegularAngularAction V B s I Φ K Ψ A a` (section 2.5). Let o, e ∈ ℝ³ with |e| = 1.
Let D be a nonempty open sub-interval of I and t₀ ∈ D. Assume

- A(t₀) = 0, and
- for every x ∈ L_{t₀} and every m ≥ 0, the m-th derivative of K − e×(·−o) at x vanishes.

Then there is a nonempty open interval E ⊆ D with t₀ ∈ E such that K(x) = e×(x−o) for every x ∈ V with s(x) ∈ E.

Reading notes.

- Parsing: `∀ t₀ ∈ D, A t₀ = 0 → MatchesRotationToAllOrders … → ∃ E, IsBandInterval D E ∧ t₀ ∈ E ∧ …`; the
  existential is the whole conclusion. `IsBandInterval D E` puts E inside D.
- E is open and contains t₀, so the conclusion is a two-sided collar of the leaf L_{t₀}.
- By (RA) 13, A(t₀) = 0 forces a(t₀) ≠ 0; on L_{t₀} then K ⟂ B, K = a(t₀)∇s×B/|B|², and B, K are independent.
- The hypothesis A(t₀) = 0 is at the single value t₀; nothing is assumed about A near t₀.
- D is redundant: the statement for D = I gives E_I, and E_I ∩ D works for any D ∋ t₀. So this is the statement
  "there is an open interval E ⊆ I around t₀", with D a convenience for the caller.
- There is no hypothesis on ∇p (zero or nonzero) and no hypothesis on the jets of B or s.

## 4. `PropagateRotation`, in plain mathematics

Let V, B, p, s, I satisfy (RB) and (AL), let Φ, K, Ψ, A, a satisfy (RA), let o, e ∈ ℝ³ with |e| = 1, and let D be a
nonempty open sub-interval of I. Assume K(x) = e×(x−o) for every x ∈ V with s(x) ∈ D. Then

1. K(x) = e×(x−o) for every x ∈ V (`MatchesRotationOn V s I K o e`; since s(V) = I this is all of V), and
2. `IsRotationSymmetry V ∅ B s I o e`: for every angle v, the rotation ρ_v about the axis (o,e) satisfies ρ_v(V) = V,
   B(ρ_v x) = R^e_v B(x) for x ∈ V, and ρ_v(L_t) = L_t for every t ∈ I (the Lean text has `leaf (V∖∅) s t`, which is
   L_t).

Reading notes.

- Parsing: `… → MatchesRotationOn V s D K o e → (MatchesRotationOn V s I K o e ∧ IsRotationSymmetry V ∅ B s I o e)`.
- Conclusion 2 follows from conclusion 1 and (RA) (my derivation): Φ_w(x) stays in V and solves y′ = e×(y−o),
  y(0) = x, so Φ_w = ρ_w on V; then ρ_v(V) = V is `image_eq`, equivariance of B is `field_invariant`, and leaf
  invariance is `label_invariant` applied to v and −v. So the content of the statement is conclusion 1.
- The statement does not split on whether A vanishes; it holds the hypotheses for all profiles A, a allowed by (RA).
- Nothing is said about invariance of p or s directly; both follow from leaf invariance (p is constant on leaves).
- (o,e) enters only through K = e×(·−o); the conclusion forces V to miss the axis line, since K ≠ 0 on V.
- The conclusion is about V only. The axis curve Γ of a filling is specialised to ∅; nothing is claimed across an
  axis or on a larger set U.
- Sign and speed are fixed: K is exactly +e×(x−o), unit angular speed, consistent with the 2π period in (RA) 1. A
  generator running the other way is covered by replacing e with −e (as the second witness does).

## 5. The witnesses, in plain mathematics

Example data (`FillingExamples.lean`), with q = x₀² + x₁² = R², z = x₂, φ the azimuth:

- s = (q−1)² + q z²; U = {s < 1/4}; Γ = {q = 1, z = 0} = {s = 0}; so U∖Γ = {0 < s < 1/4}; I = (0, 1/4);
  `north` = (0,0,1).
- `resonant` = (−x₁/q, x₀/q, 0) = ∇φ (toroidal vacuum field).
- `varying` = (−2x₀z − x₁/q, −2x₁z + x₀/q, 4(q−1) + 2z²) = ∇s×∇φ + ∇φ (checked by hand).
- `varying − resonant` = (−2x₀z, −2x₁z, 4(q−1) + 2z²) = ∇s×∇φ, a purely poloidal polynomial field.
- `pressure p₀` = p₀ − 10 s.

On U, (q−1)² < 1/4 gives 1/2 < q < 3/2, so U stays away from the z-axis.

### 5.1 `ZeroPairingJoin_witness`

For every p₀ ∈ ℝ, with V = U∖Γ, B = ∇s×∇φ, p = p₀ − 10s:

- (RB) and (AL) hold;
- ∇p ≠ 0 on V (**an extra fact; it is not a hypothesis of `ZeroPairingJoin`**);
- (RA) holds with Φ_v = rotation by v about the z-axis through 0, K = north×x = (−x₁, x₀, 0), Ψ = −s, A ≡ 0,
  a ≡ −1;
- |north| = 1; `IsBandInterval I I` (D = I);
- for every t₀ ∈ I, K − north×(·−0) vanishes to all orders on L_{t₀}.

This instantiates every hypothesis of `ZeroPairingJoin` with D = I, o = 0, e = north, any t₀ ∈ I; the remaining
hypothesis A(t₀) = 0 is `(fun _ => 0) t₀ = 0`, true by computation and not stated.

### 5.2 `PropagateRotation_witness`

For every p₀ ∈ ℝ, with D = (1/16, 3/16):

- D is a band interval of I;
- poloidal example: the same (RB), (AL), (RA) data as in 5.1, |north| = 1, and K = north×(·−0) on all leaves with
  t ∈ D;
- toroidal example: V = U∖Γ, B = ∇φ, p ≡ p₀: (RB), (AL) hold; (RA) holds with Φ_v = rotation by −v about the z-axis,
  K = −north×x, Ψ ≡ 0, A ≡ −1, a ≡ 0; |−north| = 1; K = (−north)×(·−0) on all leaves with t ∈ D.

This instantiates every hypothesis of `PropagateRotation` twice (e = north and e = −north).

### 5.3 Hand checks of the witnesses

- ∇s = (x₀c, x₁c, 2qz) with c = 4(q−1) + 2z²; on U it vanishes only on Γ. So ∇s ≠ 0 on V.
- s(V) = I; each L_t (0 < t < 1/4) is {s = t}, closed and bounded, a torus of revolution around Γ.
- Poloidal example: div B = −2z − 2z + 4z = 0; curl B = (10x₁, −10x₀, 0); (curl B)×B = (−10x₀c, −10x₁c, −20qz) =
  −10∇s = ∇p. B·∇s = 0. |B|² = c² + 4qz² = |∇s|²/q ≠ 0 on V. B×K = −∇s, so Ψ = −s, a = −1, ψ(t) = −t; B·K = 0, so
  A = 0; |B|²K = |∇s|²∇φ = −∇s×B. On L_t, |B|² is 16t at z = 0 and 4t² + 4t at q = 1, different for 0 < t < 1/4, so
  |B| is not constant on any leaf. Angles: φ the azimuth and θ a poloidal parameter with B·∂_θX constant; then
  |B| = b(θ), (M,N) = (1,0), K = ∂_φ, ε = 1.
- Toroidal example: div ∇φ = 0, curl ∇φ = 0, so (curl B)×B = 0 = ∇p₀. |B| = 1/R is not constant on any leaf. B×K = 0
  gives Ψ = 0, a = 0; B·K = −1 gives A = −1; |B|²K = −B. Angles: φ the azimuth, θ a poloidal parameter with
  |∂_θX| proportional to R|∇s|; (M,N) = (1,0), ε = −1.
- Rotation checks in both: det = 1, Φ_v(x) = x iff v ∈ 2πℤ off the axis, [K,B] = 0 and DΦ_v·B = B∘Φ_v because B is
  axisymmetric, div K = 0.
- `orbit` quantifies over all primitive representations; by the remark in 2.3 it holds for all of them once it holds
  for one. I did not write out the corresponding argument for `orientation` beyond the continuity remark in 2.5.

I found no field of either witness that fails. The remaining risk is in the fields that quantify over all charts
(`orbit`, `orientation`), which need the chart-rigidity argument in Lean.

## 6. Junk values

| Where | Junk if | Excluded by |
|---|---|---|
| `curl B`, `divergence B`, `lieBracket K B` (via `fderiv B`) at x ∈ V | B not differentiable at x | B is C^∞ on V and V is open (RB) |
| `divergence K`, `lieBracket K B` (via `fderiv K`) at x ∈ V | K not differentiable | K is C^∞ on V open ((RA) 1) |
| `gradient p`, `gradient s`, `fderiv s` at x ∈ V | not differentiable ⇒ 0 | p, s are C^∞ on V open (RB) |
| `gradient Ψ` at x ∈ V | not differentiable ⇒ 0 | Ψ is C^∞ on V open ((RA) 14) |
| `fderiv (strengthSq B)` at x ∈ V | not differentiable | \|B\|² is C^∞ on V open |
| `fderiv (Φ v)` at x ∈ V (fields 6, 7) | Φ_v not differentiable | (v,x) ↦ Φ_v(x) is C^∞ on ℝ×V, V open |
| `LinearMap.det` (field 7) | 1 if no finite basis | E3 is finite-dimensional |
| `fderiv X u` in Boozer coefficients and `HasAngularOrbit` | X not differentiable | every chart is C¹ on ℝ² (`IsJointChart.contDiff`); in `orbit`/`orientation` the chart hypothesis is present |
| `/ ‖gradient s x‖ ^ 2` in Boozer coefficients | ∇s(x) = 0 ⇒ quotient 0 | x = X(u) ∈ L_t ⊆ V and ∇s ≠ 0 on V (RB). `IsRegularAngularAction` alone does not exclude it; both statements pair it with (RB) |
| `iteratedFDeriv ℝ m (K − rotationField o e) x`, x ∈ L_{t₀} | K not smooth near x | K is C^∞ on the open set V ∋ x, the rotation field is affine; values of K off V are irrelevant (germ) |
| `A (s x)`, `a (s x)`, `A t₀` | A, a unconstrained off I | s(V) = I (RB); t₀ ∈ D ⊆ I |
| `leaf V s t` | empty for t ∉ s(V) | only t ∈ I, D ⊆ I, E ⊆ D occur |
| `-x 1 / q x`, `x 0 / q x` in `resonant`, `varying` | q = 0 ⇒ division gives 0 | q > 1/2 on U; `varying − resonant` is the polynomial field everywhere |
| `HasDerivAt` (velocity, radial) | none (relational) | — |
| `Nat.Coprime M.natAbs N.natAbs` | none; (0,0) has gcd 0 and is excluded | — |

Values of B, p, s, K, Ψ, Φ off V and of A, a, ψ off I are unconstrained and never used: every hypothesis and both
conclusions evaluate them only on V (resp. I). In `IsRotationSymmetry`, B is evaluated at ρ_v(x) with x ∈ V, which is
in V by the first clause.

## 7. Quantifiers and structure

- Both statements: ∀ V B p s I, (RB) → (AL) → ∀ Φ K Ψ A a, (RA) → ∀ o e, |e| = 1 → ∀ D, `IsBandInterval I D` → …
  All data are universally quantified; nothing is existential except E in `ZeroPairingJoin`.
- (AL) is "∀ t ∈ I ∃ representation"; (RA) 2 is "∀ t ∈ I ∀ representation ∃ ε". Together they are non-vacuous on
  every leaf.
- (RA) 3 is vacuous when no smooth joint family exists; neither statement assumes one exists. It is implied by
  (RA) 2 anyway (section 2.5).
- A, a, Ψ are part of the data of (RA), not derived; they are determined on I and V by B, K (fields 16, 14, 17).
- `IsRegularAngularAction` does not itself require s(V) ⊆ I or ∇s ≠ 0; these come from (RB), which precedes it in
  both statements.
- Smoothness classes: B, p, s, K, Ψ, Φ, A, a, ψ are C^∞ (not analytic); leaf charts are only C¹; chart families in
  (RA) 3 are C^∞ jointly.
- The four files open no extra namespaces except `FillingExample` in the witnesses, where `s`, `U`, `Γ`, `I`,
  `north`, `resonant`, `varying`, `pressure` resolve to the example data (no bound variable shadows them).

## 8. Satisfiability, consistency, triviality

- **Hypotheses can be met.** Section 5: two explicit axisymmetric equilibria, hand-checked. The (RA) fields are
  mutually consistent (section 2.5). The free 2π period is consistent with the charts: Φ_{2π}(X(u)) =
  X(u + 2πε(N,M)) = X(u), and coprimality of (M,N) gives freeness.
- **`ZeroPairingJoin` hypotheses can be met**: poloidal example, every t₀ ∈ I. Only A ≡ 0 is witnessed; no example
  has A vanishing at an isolated t₀.
- **`PropagateRotation` hypotheses can be met**: both examples. Neither has A and a both nonzero; `varying` alone
  (A = 1, a = −1, my computation) would be such an example and is defined in the packet but not used by these
  witnesses.
- **Not trivially true.** The hypotheses without the rotation assumption describe general quasisymmetric equilibria
  with a symmetry field K; the rotation assumption is on a sub-band (resp. on jets at one leaf) and the conclusion
  is about other leaves. No formal step gives it.
- **Not trivially false, as far as I can see.** If B is axisymmetric on all of V, then K is ± the rotation field on
  every leaf (K is fixed up to sign by the chart direction (N,M) and |B| is nonconstant), so a counterexample needs a
  non-axisymmetric quasisymmetric equilibrium that agrees with an axisymmetric one on a sub-band, or to infinite order
  on a leaf. I know of no such object and cannot rule one out blind.
- **Strength of the claim.** Both are unique-continuation statements in the C^∞ class. `ZeroPairingJoin` passes from
  infinite-order contact on one compact leaf to equality on an open collar; this is false for general smooth fields
  and must come from the equilibrium and symmetry equations. `PropagateRotation` passes from an open sub-band to the
  whole band. The two fit together: equality on a sub-band gives infinite-order contact on its boundary leaves, and
  `ZeroPairingJoin` is the continuation step at leaves with A = 0; a separate step is needed at leaves with A ≠ 0 and
  is not among the targets.
- **Witness adequacy (for the mechanical phase).** The witnesses assert the hypotheses and not the conclusions, which
  is what a nonvacuity witness should do. They are `def … : Prop`; whether they are proved must be checked.

## 9. Points to carry into the comparison

Each is a blind observation, not yet a verdict.

1. Smoothness class C^∞ throughout, charts C¹: does the source say smooth or analytic?
2. `ZeroPairingJoin` has no hypothesis on ∇p, but its witness asserts ∇p ≠ 0 on V. Does the source's zero-pairing
   statement assume a nonzero pressure gradient (or anything else at t₀ besides A(t₀) = 0)?
3. The jet hypothesis is on the full ambient jet of K only, at every point of the leaf. Does the source state it for
   K, for B, or for the pair, and for normal jets or all jets?
4. The collar E in `ZeroPairingJoin` is two-sided and lies in D; D is otherwise redundant.
5. `PropagateRotation` assumes exact equality on an open sub-band D (any nonempty open sub-interval), concludes on all
   of I, and adds rotation symmetry of V, B and the leaves with Γ = ∅. Does the source conclude more (for example
   symmetry on a filled torus U including an axis) or less?
6. K is matched to +e×(x−o) at unit angular speed, period 2π. Does the source normalise the same way?
7. (RA) carries 18 fields, several redundant. Does the source's notion of the angular action have the same content,
   in particular `orbit` for every primitive representation and the identities 16-18 with given profiles A, a?
8. `HasAngularLeaves` requires |B| nonconstant on every leaf of I and allows (M,N) to vary with t.
9. Witness coverage: A ≡ 0 and a ≡ 0 only; the generic case A·a ≠ 0 is not exercised by these two witness files.
