2026-12-20 07:11:45 EST

# X316: blind back-translation (careful statement referee, phase 1)

Scope. I read `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, `swarm/X316/review/blind/FILES.txt`, every file in the packet
(`QS/Defs/*.lean` and the ten `QS/Statements/*.lean` targets, comments removed) and the Mathlib source under
`lean-pressure/.lake/packages/mathlib/`. I read nothing else. The prompt said to read nothing else yet, so I have not
read the sources, `result.md`, `lean/statements/*.md`, `rules/COMMON.md` or `lean/README.md`. I don't know the
mapping B1–B5 → files, so I name the statements by their file names.

---

## 0. Mathlib notions I checked in the source

| Notion | Meaning here | Source |
|---|---|---|
| `E3 = EuclideanSpace ℝ (Fin 3)` | ℝ³, Euclidean norm, `inner ℝ x y = Σ xᵢyᵢ` | `Analysis/InnerProductSpace/PiL2.lean:113`, `:103` |
| `!₂[a,b,c]` | `WithLp.toLp 2 ![a,b,c]`, the vector (a,b,c) | `PiL2.lean:131–139` |
| `EuclideanSpace.single j 1` | standard basis vector e_j | `PiL2.lean:318` |
| `crossProduct` | `![a1 b2 − a2 b1, a2 b0 − a0 b2, a0 b1 − a1 b0]`, the usual a × b | `LinearAlgebra/CrossProduct.lean:47–49` |
| `fderiv` | Fréchet derivative; **0 if not differentiable at the point** | `Analysis/Calculus/FDeriv/Basic.lean:233` |
| `deriv` | same, **0 if not differentiable** | `Analysis/Calculus/Deriv/Basic.lean:239` |
| `gradient f x` | `(toDual ℝ F).symm (fderiv ℝ f x)`, the Riesz gradient, i.e. Euclidean ∇f here; **0 if not differentiable** | `Analysis/Calculus/Gradient/Basic.lean:83`, `:119` |
| `∞` (under `open scoped ContDiff`) | `((⊤ : ℕ∞) : WithTop ℕ∞)`: C^∞, **not** analytic (analytic would be `ω`) | `Analysis/Calculus/ContDiff/FTaylorSeries.lean:118–120` |
| `IsConnected S` | `S.Nonempty ∧ IsPreconnected S` (so it includes nonemptiness) | `Topology/Connected/Basic.lean:55` |
| `Nat.Coprime M.natAbs N.natAbs` | gcd(\|M\|,\|N\|) = 1; this **excludes (M,N) = (0,0)** and allows (±1,0), (0,±1) | core |
| `Function.Periodic f c` | ∀x, f(x+c) = f x | Mathlib |
| `Set.OrdConnected I` | ∀ x y ∈ I, [x,y] ⊆ I | Mathlib |
| `¬ A ∧ B` | parses as `(¬A) ∧ B` (`¬` takes its argument at precedence 40, `∧` is 35) | core |
| norm on `ℝ × ℝ` / `ℝ × ℝ × ℝ` | sup norm; this doesn't matter, because only `fderiv`/`ContDiff` are used on these spaces and they don't depend on the norm | Mathlib |

---

## 1. Project definitions, unfolded

### 1.1 `Space.lean`
- `cross v w` = v × w (the usual cross product on ℝ³).
- `partialDeriv F x j i` = (DF(x) e_j)_i = ∂_j F_i(x).
- `curl F x` = (∂₁F₂ − ∂₂F₁, ∂₂F₀ − ∂₀F₂, ∂₀F₁ − ∂₁F₀) = ∇×F. The index pattern matches the standard curl.
- `divergence F x` = Σᵢ ∂ᵢFᵢ = ∇·F.
- Junk: at points where F is not differentiable, `curl` = 0 and `divergence` = 0.

### 1.2 `Curves.lean`
- `IsClosedCurve γ L`: L > 0, γ is L-periodic, C¹, injective on [0,L), and γ′(t) ≠ 0 for all t. So γ parametrises a
  simple closed regular C¹ curve with minimal period L.
- `IsMagneticAxis U Γ B`: Γ ⊆ U, and Γ = range γ for some closed curve γ with γ′ = B∘γ. So Γ is a periodic field line
  of B (a closed orbit, run at the speed B gives), and it is a simple closed curve. Γ is compact (the continuous image
  of [0,L]), hence closed.

### 1.3 `Equilibrium.lean`
- `IsEquilibrium U B p`: U open; B and p are C^∞ on U; B ≠ 0 on U; ∇·B = 0 on U; (∇×B) × B = ∇p on U. These are the
  magnetohydrostatic equations with μ₀ = 1 and J = ∇×B, plus a nonvanishing field. Junk: none, since U is open and B, p
  are C^∞ there, so every derivative is genuine.
- `ForceFreeProfileOn U Γ B s I` (**not used by the five targets**): every μ with ∇×B = μB on U equals L∘s on U∖Γ for
  some L that is C^∞ on I. (L is only required to be smooth on I, but the equation is imposed at every x ∈ U∖Γ.)

### 1.4 `LeafAngles.lean`
- `SameAngle u v`: u ≡ v (mod 2π).
- `HasBoozerCoefficients B s X v b c`: for every u ∈ ℝ², with x = X(u) and w = DX(u)v, we have B(x)·w = b and
  ∇s(x)·(B(x) × w) / |∇s(x)|² = c.
- `IsJointChart S B s X`:
  1. X : ℝ² → ℝ³ is C¹;
  2. X(ℝ²) = S;
  3. X(u) = X(v) ⟺ u ≡ v (mod 2π) in both coordinates, so X descends to a continuous bijection T² → S, hence a
     homeomorphism;
  4. DX(u) is injective for every u, so X is an immersion;
  5. there are constants b_θ, b_φ, c_θ, c_φ with (writing X_θ = ∂X/∂u₁ and X_φ = ∂X/∂u₂ on S)
     B·X_θ ≡ b_θ, B·X_φ ≡ b_φ, ∇s·(B×X_θ)/|∇s|² ≡ c_θ, ∇s·(B×X_φ)/|∇s|² ≡ c_φ.

  In plain terms, S is an embedded C¹ torus and X is a **Boozer chart relative to the label s**. Here is the derivation.
  For B tangent to S, write B = B^θX_θ + B^φX_φ and √g := ∇s·(X_θ×X_φ)/|∇s|². This √g is the Jacobian of the
  coordinates (s,θ,φ), and it is intrinsic to S and ∇s. Then c_θ = −√g B^φ and c_φ = √g B^θ. So condition 5 says:
  the covariant components B_θ, B_φ are constant on S, and the √g-weighted contravariant components are constant on S
  (straight field lines). Replacing s by g∘s rescales the c's by 1/g′(t), so the notion only depends on the leaf, up
  to that rescaling. No orientation is imposed.
  - Consequence (used below): X*(B♭|_S) = b_θdθ + b_φdφ is closed. So (∇×B)·n = 0 on S whenever a joint chart exists.
    Also c_θb_φ − c_φb_θ = −√g|B|² ≠ 0, so the two pulled-back 1-forms are independent.
  - Junk: `gradient s x` at x ∈ S, `fderiv X u` (X is C¹, so genuine), and a division by |∇s|². All of these are
    genuine **provided S lies in an open set where s is C^∞ with ∇s ≠ 0**. That holds in every use: S is always a leaf
    of an open V with s ∈ C^∞(V) and ∇s ≠ 0 there.
- `HasPrimitivePhase B X M N b`: gcd(|M|,|N|) = 1; b is 2π-periodic; b is **non-constant**; and
  |B(X(u))| = b(Mu₁ − Nu₂) for all u. Since (M,N) ≠ (0,0), b is determined on all of ℝ by |B∘X|, so b is automatically
  continuous (C¹). b is not required to be smooth.
- `IsPrimitiveRepresentation S B s X M N b` = `IsJointChart S B s X ∧ HasPrimitivePhase B X M N b`. That is: a Boozer
  chart on S in which |B| is a non-constant function of Mθ − Nφ, with primitive (M,N). This is a quasisymmetry of
  helicity (M,N) with **non-constant** |B|. On a leaf where |B| is constant no primitive representation exists
  (b would have to be constant).

### 1.5 `Filling.lean`
- `solidCover` = ℝ × D, where D = {y² + z² < 1} is the open unit disc (`u.1` ∈ ℝ is the angle, `u.2` ∈ D). It is open.
- `IsOpenSolidTorus U`: there is F, C^∞ on ℝ×D, with F(ℝ×D) = U, DF(u) bijective on ℝ×D, and for u, v ∈ ℝ×D:
  F u = F v ⟺ u.2 = v.2 and u.1 ≡ v.1 (mod 2π). So F descends to an injective local diffeomorphism S¹×D → ℝ³ onto U,
  i.e. U is a diffeomorphic image of S¹ × open disc. Junk: none (F is C^∞ on an open set).
- `leaf V s t` = {x ∈ V : s(x) = t}.
- `inside U Γ s t` = Γ ∪ {x ∈ U∖Γ : s(x) ≤ t}, the closed "solid" bounded by the leaf t, together with the axis.
- `IsRegularLabel V B p s I`:
  - V is open;
  - I is open, order-connected and nonempty, i.e. a nonempty open interval, possibly unbounded;
  - s(V) = I;
  - s is C^∞ on V with ∇s ≠ 0 on V;
  - B·∇s = 0 on V;
  - for every t ∈ I the leaf {s = t} ∩ V is compact and connected;
  - p is constant on each leaf.

  Junk: none (V is open and s is C^∞ there).
- `IsAngularFilling U Γ B p s I`:
  - U is an open solid torus;
  - `IsEquilibrium U B p`;
  - Γ is a magnetic axis in U;
  - `IsRegularLabel (U∖Γ) B p s I`;
  - for t ∈ I, `inside U Γ s t` is compact and Γ ⊆ interior(`inside U Γ s t`);
  - for every open W ⊇ Γ there is t ∈ I with `inside U Γ s t` ⊆ W;
  - every leaf t ∈ I has a primitive representation, i.e. quasisymmetric Boozer coordinates with **non-constant** |B|.

  Unlike `IsFluxLabel`, it does not require s > 0 or I = (0,c).

### 1.6 `Rotation.lean`
- `IsAxisCircle Γ o e r`: |e| = 1, r > 0, and Γ = {x : (x−o)·e = 0, |x−o| = r}. That is, Γ is the round circle with
  centre o and radius r in the plane ⟂ e.
- `rotateVector e v y` = cos v·y + sin v·(e×y) + (1−cos v)(y·e)e. This is Rodrigues' formula: for |e| = 1, it is the
  rotation R_v by angle v about e (counter-clockwise seen from the tip of e). If |e| ≠ 1 it is not a rotation, but
  every use has |e| = 1.
- `rotatePoint o e v x` = o + R_v(x − o), the rotation about the line o + ℝe. Changing o along that line does not change
  the map.
- `IsRotationSymmetry U Γ B s I o e`: for every v ∈ ℝ,
  1. R_v(U) = U;
  2. B(R_v x) = R_v B(x) for x ∈ U (B is equivariant; since U is invariant, B is only evaluated in U);
  3. for every t ∈ I, R_v maps the leaf {x ∈ U∖Γ : s x = t} onto itself.

  Clause 3 is a condition on the **label s**, not only on B. On ⋃_{t∈I} leaves it is equivalent to s∘R_v = s. p is not
  mentioned.

### 1.7 `Marking.lean`
- `HasWinding h k`:
  - h is continuous on [0,2π] with h(2π) = h(0);
  - there is a continuous a on [0,2π] with a(2π) − a(0) = 2πk and h(u) = ρ_u(cos a(u), sin a(u)) for some ρ_u > 0.

  So h is a loop in ℝ²∖{0} with winding number k about 0, defined through a continuous lift of the argument. This is a
  correct definition. A loop that passes through 0 has no winding number.
- `HasWindingPair w X m n`: the θ-loop u ↦ w(X(u,0)) has winding m and the φ-loop u ↦ w(X(0,u)) has winding n.
- `coreProjection o f r x` = (R − r, Z), where y = x − o, Z = y·f and R = |y − Z f|. This is the position in the
  meridian half-plane relative to the point (r, 0). For |f| = 1 and Γ the axis circle, it vanishes exactly on Γ, so
  its winding counts **linking with the magnetic-axis circle (poloidal winding)**.
- `azimuthProjection o f d x` = ((x−o)·d, (x−o)·(f×d)), the projection to the plane ⟂ f in the basis (d, f×d). Its
  winding counts **turns around the symmetry axis (toroidal winding)**, counter-clockwise seen from f. Note that
  d × (f×d) = f, so (d, f×d, f) is right-handed.
- `IsPreferredMarking B o e r X`: there are f = ±e and a unit d ⟂ f with B(o + r d)·(f×d) > 0, such that the
  (core, azimuth) windings of the θ-loop are (−1, 0) and those of the φ-loop are (0, +1).
  - o + r d ∈ Γ. On Γ, B is tangent to Γ and nonzero, so the sign of B·(f×d) is the same for every such d (Γ is
    connected). Hence **f is the unique orientation of the symmetry axis for which B on the magnetic axis circulates
    positively (+φ̂_f)**. d is only auxiliary.
  - The φ-loop goes once around the symmetry axis in the direction of B on the axis, and does not link Γ.
  - The θ-loop links Γ once, with winding −1 in the (R−r, Z_f) plane, and does not go around the symmetry axis. Here
    is the check. In the (R,Z) plane, positive rotation is about e_R × e_Z = −φ̂, so winding −1 means the θ-loop
    circulates **right-handedly about φ̂_f**, i.e. about the direction of B on the axis.
  - Junk: B is evaluated at o + r d. That is a genuine value only if o + r d ∈ U, which holds whenever (o,e,r) is the
    `IsAxisCircle` triple of the magnetic axis (always the case in the uses).
- `HasPreferredHelicity S B s o e r`:
  - (a) there is a primitive representation (X,M,N,b) of S such that X is a preferred marking;
  - (b) for **every** primitive representation (X,M,N,b) of S:
    - (b1) the (core, θ/φ) windings relative to e satisfy (w_θ, w_φ) = (M, −N) or (−M, N), i.e. ±(M,−N);
    - (b2) if X is a preferred marking then M = ±1 and N = 0.

  (b2) follows from (b1): a preferred marking has core windings ±(−1, 0) relative to e. (b1) says that the
  |B|-contours Mθ − Nφ = const (the class (N,M) in H₁) have zero poloidal winding (Nw_θ + Mw_φ = 0), i.e. they are
  toroidal, "quasi-axisymmetric" in the geometric sense. On a constant-|B| leaf, (a) is false, because no primitive
  representation exists.

### 1.8 `QuasisymmetricFilling.lean`
- `HasConstantStrength S B`: |B| is constant on S.
- `IsMagnetohydrostatic U B p`: same as `IsEquilibrium` **without** B ≠ 0.
- `IsFluxLabel U Γ B s` (with V := U∖Γ):
  - s is C^∞ on V, s > 0 on V, and s is bounded above on V;
  - ∇s ≠ 0 and B·∇s = 0 on V;
  - for every attained value t ∈ s(V): the leaf is compact and connected, `inside U Γ s t` is compact, and
    Γ ⊆ interior(`inside`);
  - inf_V s = 0 (`small`: for every ε > 0 some x ∈ V has s x < ε; in particular V ≠ ∅);
  - {x ∈ V : s x < ε} shrinks into every open W ⊇ Γ.

  `enclosed` together with `shrinking` gives s(x) → 0 as x → Γ. s(V) is not required to be an interval, and s is not
  required to be a flux: any g∘s with g increasing and g(0⁺) = 0 also qualifies.
  - Junk: s is only C^∞ on V, and `gradient s x` is genuine there only if V is open. V is open whenever U is open and Γ
    is closed. In every use, U is open (`IsMagnetohydrostatic`/`IsEquilibrium`) and Γ is compact (magnetic axis), so
    there is no junk.
- `IsQuasisymmetricOn S B s`: there are a joint chart X, coprime (M,N) and a **C^∞**, 2π-periodic b with
  |B(X u)| = b(Mu₁ − Nu₂). b may be constant. If |B| is constant on S this reduces to "S has a joint chart" (any
  coprime (M,N) works). If |B| is not constant, it is a primitive representation with smooth b. (M,N) is per leaf, and
  nothing is required across leaves.
- `IsQuasisymmetricFilling U Γ B p s`:
  - U is an open solid torus;
  - `IsMagnetohydrostatic U B p` and B ≠ 0 on U (together: `IsEquilibrium U B p`);
  - Γ is a magnetic axis;
  - `IsFluxLabel U Γ B s`;
  - every leaf t ∈ s(U∖Γ) is quasisymmetric in the sense above.

  U∖Γ is the union of the leaves, i.e. it is entirely foliated.
- `HasPreferredPhase S B s o e r`: there are a joint chart X that is a preferred marking and a 2π-periodic b with
  |B(X u)| = b(u₁), i.e. |B| depends only on θ. No smoothness and no non-constancy is required. On a constant-|B| leaf
  the b clause is automatic (take b constant), so the content there is only **existence of a preferred-marked Boozer
  chart**.

### 1.9 `RegularBand.lean`
- `IsRegularBand V B p s I` = `IsEquilibrium V B p ∧ IsRegularLabel V B p s I`. So V is an open "band" foliated by
  compact connected leaves of s over an open interval I, carrying an MHS equilibrium with B ≠ 0, with p constant on
  leaves. Because s is a submersion with compact connected fibres, it is locally trivial, so V ≅ leaf × I and V is
  connected. There is no axis and no solid torus.
- `HasJointCharts V B s I`: every leaf t ∈ I has a joint chart.
- `IsBandInterval I D`: D ⊆ I, and D is open, order-connected and nonempty (a nonempty open subinterval).
- Not used by the five targets (recorded for other lanes):
  - `HasAngularLeaves`: every leaf in I has a primitive representation.
  - `IsJointFamily V B s D X`: (t,u) ↦ X t u is C^∞ on D×ℝ², and each X t is a joint chart of leaf t.
  - `changeAngles L d u` = Lu + d.
  - `HasJointAtlas`:
    - local smooth joint families exist around every t ∈ I;
    - any two joint charts of a leaf differ by u ↦ Lu + d with L ∈ M₂(ℤ), det L = ±1;
    - any two joint families on a band interval differ by one fixed L and a locally C^∞ shift d(r).
  - `HasFamilyPhase`: every X t has a primitive phase with the same (M,N). This **fails if any leaf in D has constant
    |B|**.
  - `HasFixedPhaseLine`: every joint family on every band interval has a common (M,N), unique up to sign.

### 1.10 `FillingExamples.lean` (namespace `QS.FillingExample`)
In cylindrical coordinates (R, φ, z) about the z-axis:
- q = x²+y² = R²;
- s = (R²−1)² + R²z²;
- U = {s < 1/4};
- Γ = {R = 1, z = 0}, the unit circle in the plane z = 0;
- I = (0, 1/4);
- north = (0,0,1);
- `resonant` = (−y/q, x/q, 0) = ∇φ = φ̂/R, the purely toroidal vacuum field;
- `varying` = (−2xz − y/q, −2yz + x/q, 4(q−1) + 2z²) = ∇s×∇φ + ∇φ (I checked the components by hand). This is a
  Grad–Shafranov field with ψ = s and F = 1. Δ*s = 10R², so (∇×B)×B = −10∇s;
- `pressure p₀` = p₀ − 10 s, which matches that equilibrium.

Further facts about the example:
- On U, R² ∈ (1/2, 3/2), so the division by q is never junk on U. (At q = 0 the formulas divide by zero, but q = 0 is
  outside U.)
- ∇s = 0 in U only on Γ, and s(U∖Γ) = (0, 1/4).
- The leaves are nested axisymmetric tori.

---

## 2. The five statements

### 2.1 `FillingBand`
**Lean.**
```
∀ U Γ B p s, IsQuasisymmetricFilling U Γ B p s →
  let V := U∖Γ; let J := s '' V;
  IsEquilibrium U B p ∧ (∀ t ∈ J, ∀ X, IsJointChart (leaf V s t) B s X → ContDiff ℝ ∞ X)
  ∧ (∀ x ∈ V, (∇×B)(x)·∇s(x) = 0) ∧ (∃ c > 0, J = (0,c)) ∧ IsRegularBand V B p s J ∧ HasJointCharts V B s J
```
**Mathematics.** Let (U,Γ,B,p,s) be a quasisymmetric filling:
- U is an open solid torus;
- B is a smooth nonvanishing MHS field with smooth pressure p;
- Γ is a closed field line;
- s is a flux label on U∖Γ (positive, inf 0, bounded, regular, B-invariant, compact connected leaves, enclosing and
  shrinking to Γ);
- every leaf admits Boozer coordinates in which |B| = b(Mθ−Nφ) with b smooth.

Put V = U∖Γ and J = s(V). Then:
1. (B, p) is an equilibrium on U. This only restates the hypotheses.
2. **Every** Boozer (joint) chart of every leaf is C^∞, although the definition only asks for C¹.
3. The current is tangent to the leaves: (∇×B)·∇s = 0 on V.
4. J = (0, c) for some c > 0.
5. V is a regular band over J:
   - the equilibrium restricts to V;
   - J is an open interval;
   - the leaves are compact and connected;
   - **p is constant on each leaf**.
6. Every leaf has a joint chart. This only restates the hypotheses.

**Junk.** curl B and ∇s are evaluated on V ⊆ U, which is open, with B and s C^∞ there, so the values are genuine. V is
open because Γ is compact. Inside `IsJointChart`, ∇s is evaluated on the leaf ⊆ V, and |∇s| ≠ 0 there. None.

**Satisfiable / trivial?**
- The hypothesis holds for the example with `varying` and p = p₀ − 10 s, which has ∇p ≠ 0
  (`FillingBand_witness`). It also holds for `resonant` with constant p (`QuasisymmetricMarking_witness`).
- The conclusion is not trivial. Items 1 and 6, and parts of 5, are restatements. Items 2, 3, 4 and the pressure part
  of 5 have content.
- My sketch says it is true:
  - item 3: B♭ pulled back to a leaf is closed;
  - item 2: the pulled-back forms B♭|_S and ι_B(ι_{∇s/|∇s|²}vol)|_S are smooth and independent, so X⁻¹ is C^∞;
  - item 4: U∖Γ is connected (Γ has codimension 2), s is an open map, s > 0 with inf 0, and s is bounded;
  - item 5, pressure: ∇p = J×B with J and B both tangent to the leaf, so ∇p ∥ ∇s.

  It is not trivially false.

### 2.2 `InnerFilling`
**Lean.**
```
∀ U Γ B p s, IsQuasisymmetricFilling U Γ B p s → ∀ t₁ ∈ s''(U∖Γ),
  (∀ t ∈ s''(U∖Γ), t < t₁ → ¬ HasConstantStrength (leaf (U∖Γ) s t) B) →
  IsAngularFilling (Γ ∪ {x ∈ U∖Γ | s x < t₁}) Γ B p s (s''(U∖Γ) ∩ Iio t₁)
```
**Mathematics.** Let (U,Γ,B,p,s) be a quasisymmetric filling and t₁ an attained level. Suppose every leaf strictly
inside it (s = t < t₁) has non-constant |B|. Then the inner solid U₁ := Γ ∪ {s < t₁}, with interval I₁ = J ∩ (−∞,t₁)
(= (0,t₁) by FillingBand), is an angular filling:
- U₁ is an open solid torus;
- (B,p) is an equilibrium on U₁;
- Γ is a magnetic axis of U₁;
- s is a regular label on U₁∖Γ over I₁, with p constant on leaves;
- the leaves enclose Γ and shrink to it;
- every leaf in I₁ has a primitive quasisymmetric Boozer representation with non-constant |B|.

The leaf at t₁ itself is not constrained (the inequality is strict).

**Junk.**
- U₁∖Γ = {x ∈ U∖Γ : s x < t₁}, and for t < t₁ its leaves and `inside` sets coincide with those of U.
- U₁ is open: the part off Γ is open in V, and Γ ⊆ interior(`inside`(t)) ⊆ U₁ for any attained t < t₁.

None.

**Satisfiable / trivial?**
- `InnerFilling_witness` gives a filling (`varying`, J = I = (0,1/4)) in which **every** leaf has non-constant |B|, so
  the hypothesis holds for every t₁ ∈ I.
- The conclusion has three substantive parts:
  - U₁ is an open solid torus. My sketch: push along ∇s/|∇s|² by a diffeomorphism (0,t₁) → (0,c) that is the
    identity near 0; this gives U₁ ≅ U.
  - J ∩ (−∞,t₁) is an interval (needs FillingBand 4).
  - p is constant on leaves (needs FillingBand 5).

  The angular clause follows directly, because a smooth b on a non-constant leaf is non-constant. The rest is
  bookkeeping. It is neither trivially true nor trivially false.

### 2.3 `InnerVariation`
**Lean.**
```
∀ U Γ B p s, IsEquilibrium U B p → IsMagneticAxis U Γ B → IsFluxLabel U Γ B s →
  (∀ t ∈ s''(U∖Γ), p constant on leaf t) →
  ∃ t₀ ∈ s''(U∖Γ), ∀ t ∈ s''(U∖Γ), t ≤ t₀ → ¬ HasConstantStrength (leaf (U∖Γ) s t) B
```
**Mathematics.** Let B be a smooth nonvanishing MHS field on an open U, with a closed field line Γ and a flux label s
around Γ (as in §1.8), and assume p is constant on every leaf. Then there is an attained level t₀ such that **every**
leaf with s ≤ t₀ has non-constant |B|. That is, near the magnetic axis no flux surface is isodynamic.

The hypotheses are **weaker** than a quasisymmetric filling:
- no solid-torus hypothesis;
- no quasisymmetry and no Boozer charts;
- p-constancy on leaves is *assumed*, not derived.

**Junk.** U is open and Γ is compact, so V is open and every ∇s is genuine. None.

**Satisfiable / trivial?**
- `InnerVariation_witness` (`varying`, p = p₀ − 10 s, ∇p ≠ 0 on U∖Γ) shows the hypotheses are consistent and allow
  nonzero pressure gradient.
- The conclusion is substantive. My sketch says it is true. Suppose constant-|B| leaves accumulate at Γ.
  - In each normal disc to Γ, `enclosed` and `shrinking` give compact neighbourhoods of γ(φ) whose boundary lies on the
    leaf. So |B|² and p restricted to the disc have critical points converging to γ(φ). Hence ∇_⊥|B|² = ∇_⊥p = 0 on Γ.
  - The normal part of B·∇B = ∇(p + |B|²/2) on Γ is |B|²κ n̂, so it vanishes, which gives κ ≡ 0. That is impossible
    for a closed curve.

  It is not trivial.

### 2.4 `IsodynamicContinuation`
**Lean.**
```
∀ V B p s I, IsRegularBand V B p s I → (∀ t ∈ I, IsQuasisymmetricOn (leaf V s t) B s) →
  ∀ o e, ‖e‖ = 1 → ∀ D, IsBandInterval I D →
    IsRotationSymmetry {x ∈ V | s x ∈ D} ∅ B s D o e → IsRotationSymmetry V ∅ B s I o e
```
**Mathematics.** Let V be a regular band over an open interval I, with all leaves quasisymmetric (Boozer charts with
|B| = b(Mθ−Nφ), b smooth, (M,N) per leaf, b possibly constant). Let ℓ be an axis line (o, e unit) and D ⊆ I a nonempty
open subinterval. Suppose, on the sub-band V_D = s⁻¹(D) ∩ V:
- V_D is invariant under all rotations about ℓ;
- B is rotation-equivariant on V_D;
- each leaf t ∈ D is rotation-invariant.

Then the same three properties hold on the whole band V, for every t ∈ I. This is analytic-type continuation of
axisymmetry from a sub-band to the whole band.
- With Γ = ∅, `leaf (V∖∅) s t` = `leaf V s t`. For t ∈ D, the leaves of V_D are exactly the leaves of V.
- There is no axis, no solid torus, and no hypothesis that any leaf is or is not isodynamic. The statement covers bands
  with and without constant-|B| leaves.

**Junk.** Everything is evaluated on V (open, B and s C^∞), and B is only evaluated at R_v x ∈ (invariant set). e is
unit, so R_v is a rotation. None.

**Satisfiable / trivial?**
- `IsodynamicContinuation_witness` (`resonant`, constant p, V = U∖Γ, I = (0,1/4), D = (1/16, 3/16), o = 0,
  e = north) satisfies all hypotheses.
- The conclusion is not trivially true. It is a genuine continuation claim, and I can't check it blind.
- Point for comparison: clause 3 of the conclusion is **rotation invariance of the label s's leaves on all of I**, not
  only of B. Once B is symmetric, leaf invariance is forced on irrational leaves (field lines are dense) and wherever
  ∇p ≠ 0 (leaves are level sets of p). On a sub-band of closed-field-line, force-free leaves (∇p = 0, rational ι),
  the hypotheses don't visibly determine s. Whether the source claims symmetry of the leaves too (and its proof covers
  this case), or only of V and B, must be checked.

### 2.5 `QuasisymmetricMarking`
**Lean.**
```
∀ U Γ B p s, IsQuasisymmetricFilling U Γ B p s → ∀ o e r, IsAxisCircle Γ o e r →
  IsRotationSymmetry U Γ B s (s''(U∖Γ)) o e →
    (∀ t ∈ J, ¬ HasConstantStrength (leaf t) B → HasPreferredHelicity (leaf t) B s o e r) ∧
    (∀ t ∈ J,   HasConstantStrength (leaf t) B → HasPreferredPhase   (leaf t) B s o e r)
```
**Mathematics.** Let (U,Γ,B,p,s) be a quasisymmetric filling whose magnetic axis is the round circle of radius r centred
at o in the plane ⟂ e (e unit). Suppose the configuration is axisymmetric about the line o + ℝe:
- U is invariant;
- B is equivariant;
- every leaf of s is invariant, i.e. s is axisymmetric off Γ.

(Given the symmetry, the circle hypothesis is essentially automatic: an invariant simple closed field line is a circle
centred on the axis. Its only effect is to pin o to that centre.) Then, for every leaf S:
- **If |B| is not constant on S:**
  - (a) S has a quasisymmetric Boozer chart (non-constant |B| = b(Mθ−Nφ)) that is a preferred marking. Preferred
    marking means: φ goes once around the symmetry axis in the direction of B on the magnetic axis and does not link
    Γ; θ links Γ once, right-handedly about that direction, and does not go around the symmetry axis.
  - (b) **every** quasisymmetric Boozer chart of S, with helicity (M,N), has poloidal windings (θ-loop, φ-loop) about
    Γ equal to ±(M, −N). Hence the |B|-contours are toroidal circles, and in a preferred marking (M,N) = (±1, 0).
- **If |B| is constant on S:** S has a Boozer chart that is a preferred marking, with |B| a function of θ alone. On such
  a leaf the latter is automatic, so the content is the existence of a preferred-marked Boozer chart.

**Junk.**
- B(o + r d) lies on Γ ⊆ U, because o, e, r come from `IsAxisCircle` and f = ±e.
- The winding clauses need the loops to avoid Γ (core) and the symmetry axis (azimuth). Leaves lie in U∖Γ. An
  invariant torus has no fixed points of the S¹-action (χ(T²) = 0), so leaves avoid the axis.
- e is unit.

None.

**Satisfiable / trivial?**
- `QuasisymmetricMarking_witness` part 1 (`resonant`, constant p, circle (0, north, 1)) satisfies the hypotheses. In
  that example every leaf is non-constant, and HasPreferredHelicity and HasPreferredPhase both hold. So the
  non-constant branch is consistent and nonvacuous.
- The **constant-|B| branch is not exercised** by either witness. The witnesses contain no axisymmetric QS filling
  with an isodynamic leaf.
- The conclusion is substantive. My sketch of (b1): |B|-level curves at regular values of b are the (N,M)-curves and
  are horizontal circles, so Nw_θ + Mw_φ = 0, and (w_θ, w_φ) is primitive. It is not trivial.

---

## 3. Witnesses: what they assert and what they test

These are statements only; I have not seen or checked the proofs (that is phase 3).

| Witness | Asserts | Tests | Does not test |
|---|---|---|---|
| `FillingBand_witness` | ∀p₀: (U,Γ,`varying`,p₀−10s,s) is a QS filling, and ∇p ≠ 0 on U∖Γ | hypothesis of FillingBand, with genuine pressure gradient | — |
| `InnerFilling_witness` | ∀p₀: same filling, J = (0,1/4), and every leaf has non-constant \|B\| | hypothesis of InnerFilling, for every t₁ ∈ J | the case where a leaf at or above t₁ is isodynamic |
| `InnerVariation_witness` | ∀p₀: `varying` is an equilibrium with axis Γ and flux label s, p is constant on leaves, ∇p ≠ 0 off Γ | all four hypotheses of InnerVariation, with nonzero pressure gradient | — |
| `IsodynamicContinuation_witness` | ∀p₀: (U∖Γ, `resonant`, p₀, s, I) is a regular band with QS leaves; north is unit; D = (1/16,3/16) is a band interval; there is rotation symmetry on V_D; every leaf has a primitive (M,N) = (1,0) chart with ∂_φX = q·`resonant` = north × X (so the Boozer φ-flow is the rotation) | all hypotheses of IsodynamicContinuation | anything about isodynamic leaves (\|B\| = 1/R is non-constant on every leaf); it is a fully axisymmetric example, so the conclusion is immediate there |
| `QuasisymmetricMarking_witness` | (1) ∀p₀: `resonant` QS filling, axis circle (0, north, 1), full axisymmetry, and every leaf is non-constant with HasPreferredHelicity and HasPreferredPhase; (2) ∃ an axisymmetric QS filling with p ≡ 0 that is force-free, ∇×B = μB with μ ≠ 0 everywhere and μ non-constant on W∖C | hypotheses and both conclusion predicates on the non-constant branch; (2) shows the class contains non-vacuum, non-linear force-free fields | the constant-\|B\| branch |

Remarks:
- `QuasisymmetricMarking_witness` parses as `((∀p₀, …) ∧ IsAxisCircle … ∧ IsRotationSymmetry … ∧ ∀ t, (¬Const) ∧
  Helicity ∧ Phase) ∧ ∃ …`. The `∀ p₀` covers only the filling clause, which is harmless.
- Every witness uses `varying` or `resonant` on the same (U, Γ, s). No witness has a leaf with constant |B|.

---

## 4. Points to carry into the comparison phase

1. **Joint chart = Boozer chart relative to s.** The conditions are covariant B_θ, B_φ constant and √g B^θ, √g B^φ
   constant, with √g := ∇s·(X_θ×X_φ)/|∇s|². The chart is only C¹, with no orientation. Check that this is the
   source's notion of "Boozer coordinates", or "joint" angles, on a leaf.
2. `IsQuasisymmetricOn` requires b ∈ C^∞ and allows constant b. `HasPrimitivePhase` requires b non-constant but not
   smooth. Check that the source's "quasisymmetric leaf" and "primitive/angular leaf" match.
3. `IsFluxLabel` asks for: s > 0, inf 0, bounded, compact connected leaves for attained values, enclosure, shrinking.
   It does not ask for s(V) to be an interval; that is derived in FillingBand 4. Check against the source's flux label.
4. `IsOpenSolidTorus`: a diffeomorphic image of S¹ × open disc (C^∞).
5. `IsMagneticAxis`: a closed field line parametrised with γ′ = B∘γ, simple and regular.
6. FillingBand: items 1 and 6 are restatements. The source may list fewer or more items. Check whether "every joint
   chart is C^∞" (item 2) and "current tangent" (item 3) are in the source as stated.
7. InnerFilling: the inner solid is **Γ ∪ {s < t₁}** with t₁ *attained*, and the hypothesis is **strict** (t < t₁).
   Check the source for ≤ vs < and for whether t₁ may be sup J.
8. InnerVariation: the hypotheses omit the solid torus and quasisymmetry, and assume p is constant on leaves. The
   conclusion uses **t ≤ t₀** (inclusive). Check the source's hypothesis set.
9. IsodynamicContinuation:
   - the conclusion's leaf-invariance clause (s, not only B, is symmetric on all of I) is discussed in §2.4;
   - the sub-band hypothesis also includes leaf invariance on D;
   - the name suggests isodynamic leaves, but the statement has no isodynamic hypothesis;
   - check whether the source states it for a regular band (no axis) and for the full rotation group.
10. QuasisymmetricMarking:
    - the preferred-marking orientation conventions: winding −1 for θ about Γ in (R−r, Z_f), and +1 for φ about f,
      where f orients B on the axis;
    - (b1) uses e (not f) with a ± sign;
    - the constant-|B| branch reduces to the existence of a preferred-marked Boozer chart;
    - (b2) is redundant given (b1).
11. Unused definitions in the packet (relevant to other lanes): `ForceFreeProfileOn`, `HasAngularLeaves`,
    `IsJointFamily`, `changeAngles`, `HasJointAtlas`, `HasFamilyPhase`, `HasFixedPhaseLine`. Note that
    `HasFamilyPhase`, and hence `HasFixedPhaseLine`, fails on any band interval containing an isodynamic leaf.
12. Junk values: none of the five statements can be satisfied through a junk derivative, junk gradient or division by
    zero. Every derivative is taken where the function is C^∞ on an open set (B, p, s, F) or C¹ globally (γ, X). Every
    division (by |∇s|², and by q in the examples) happens where the divisor is nonzero.
