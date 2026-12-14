# X180 statement referee: blind back-translation

Time: 2026-12-14 09:21:28 EST (as supplied in the task; this phase had no shell, so `date` was not run by me).

Targets:
- `QS/Statements/IndependentClockDimension.lean`
- `QS/Statements/IndependentClockDimension_witness.lean`
- `QS/Statements/IndependentClockExclusion.lean`
- `QS/Statements/IndependentClockExclusion_witness.lean`

Read for this phase: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, the packet `swarm/X180/review/blind/` (FILES.txt and
all 14 project files, comments already removed), and Mathlib source. Nothing else: no source, no `result.md`, no
`lean/statements/*.md`, and not `rules/COMMON.md` or `lean/README.md` either (the task said to read nothing else yet).

Limits of this phase:
- No Lean was run. Coercions and instance choices below are read off the text and Mathlib source; they still need
  the mechanical check.
- The rows `Q d m`, `C d m i` are unfolded as the recursion that defines them (section 2.5). I did not expand
  `Q d 2`, `Q d 3`, `C d 3 2`, `C d 4 3` into closed formulas; that is not feasible by hand. Three hand checks of my
  reading of the recursion are in section 2.6.
- All four targets are `def … : Prop`. They are statements, not theorems; nothing in the packet proves them.

---

## 1. Mathlib notions, with what the source says

| Lean | Meaning (checked in Mathlib source) |
|---|---|
| `LaurentSeries ℂ` | `HahnSeries ℤ ℂ`, the field ℂ((X)). ℂ acts by constants (`HahnSeries.C`). |
| `(p : PowerSeries ℂ) : LaurentSeries ℂ` | `HahnSeries.ofPowerSeries ℤ ℂ`, the injective ring map ℂ[[X]] → ℂ((X)). |
| `iteratedDeriv j f s` | j-th Fréchet derivative on all of 𝕜 = ℝ, applied to (1,…,1); equals `deriv^[j] f s`. Depends only on the germ of f at s (`Filter.EventuallyEq.iteratedDeriv_eq`). Junk 0 where the derivative does not exist. |
| `deriv f l` | ordinary derivative at l; 0 if f is not differentiable at l. |
| `ContDiffOn ℝ ∞ f J` | `∞ = ((⊤ : ℕ∞) : WithTop ℕ∞)`: C^∞ on J (within J), not analytic. On open J this is ordinary smoothness at each point. |
| `AnalyticOnNhd ℝ f J` | f has a convergent power series at every point of J. |
| `IntermediateField.adjoin ℂ S` | smallest subfield of ℂ((X)) containing the constants and S. |
| `IsAlgebraic R x` / `Transcendental R x` | x is / is not a root of a nonzero polynomial with coefficients in R. |
| `Algebra.trdeg ℂ E` | a `Cardinal`: the supremum of the cardinalities of ℂ-algebraically independent subsets of E. `r = 2`, `r = 3` are equalities of cardinals. |
| `IntermediateField.extendScalars h` for `h : F ≤ E` | the same underlying set E, viewed as an intermediate field of ℂ((X)) over F. |
| `FiniteDimensional F (extendScalars h)` | [E : F] < ∞ (finite as an F-vector space, not merely algebraic). |
| `MvPolynomial.homogeneousComponent m` | part of total degree m (all weights 1). |
| `Nat.Coprime p.natAbs h` | gcd(|p|, h) = 1. |

---

## 2. Project definitions unfolded

### 2.1 Polynomials (`DiskPolynomial`)

𝔽 := the ring of all functions ℝ → ℝ with pointwise operations (variable l). `Poly` = 𝔽[u, v], u = X₀, v = X₁.
- `q` = u² + v². `axial f` = the constant polynomial f. `scalar r` = the constant polynomial with constant function r.
- `coeff f i j` ∈ 𝔽: coefficient of uⁱvʲ.
- `degreePart f m` = [f]ₘ, homogeneous part of total degree m. `through f m` = Σ_{i≤m} [f]ᵢ.
- `du`, `dv` = formal ∂ᵤ, ∂ᵥ. `R f` = u ∂ᵥf − v ∂ᵤf (the angular derivative ∂/∂θ for u + iv = ρe^{iθ}).
- `D f` = apply `deriv` (d/dl) to every coefficient. (Written as a sum over the support; the support is global but
  the result is the coefficientwise derivative because `deriv 0 = 0`.)
- `integralV f` = Σ c_e u^{e₀}v^{e₁} ↦ Σ c_e/(e₁+1) u^{e₀}v^{e₁+1}, i.e. ∫₀^v f dv.

### 2.2 Data (`TransportPairs`, `PressureProfiles`)

- `TransportPairs`: two families of functions a_{jm}, b_{jm} : ℝ → ℝ, j, m ∈ ℕ.
- `slot j m`: 1 ≤ m ≤ j and j ≡ m (mod 2). For j ≤ 4 the slots are (1,1), (2,2), (3,1), (3,3), (4,2), (4,4).
- `OscillatesOn c n J j m`: a_{jm}, b_{jm} are C^∞ on J and on J: a′ = −m n b, b′ = m n a.
  (So a + ib = const · e^{i m n l} on each component of J.)
- `AbsentOn c J j m`: a_{jm} = b_{jm} = 0 at every point of J.
- `IsReducedSpeed w p h` (w ∈ ℝ, p ∈ ℤ, h ∈ ℕ): p ≠ 0, h > 0, gcd(|p|, h) = 1, w = p/h.
- `PressureProfiles`: real constants b_{ij} (i, j ∈ ℕ), g, n, I₂, I₄, I₆, j₂, j₄, pp, pp2, pp4.
- `PressureData` d: profiles, functions k, τ, σ : ℝ → ℝ, and modes (a `TransportPairs`).
- Derived functions of l:
  - `kSq` = k²
  - `x` = −n σ
  - `pD` = k′/k + x (with `deriv` and real division)
  - `Yc` = τ − I₂ + n/k²
  - `Gc` = pD² + Yc²
- `RegularOn d J`: J open; n ≠ 0; k > 0 on J; k, τ, σ are C^∞ on J; every slot (j, m) with j ≤ 4 oscillates on J
  with rate n.
- `CompatibleOn d J`: g > 0, b₀₃ = 0, and one of
  - (A) every slot mode with j ≤ 4 is absent on J; or
  - (B) j₂ = j₄ = 0 and there are p ∈ ℤ, h ∈ ℕ with g·n = p/h reduced (p ≠ 0, h > 0, coprime), and every slot
    mode with j ≤ 4 and h ∤ m is absent on J.
- `RiccatiOn d J`: for l ∈ J, 2τ + k²σ′ + n(k⁻² + k²(1 + σ²)) = 2I₂.
  (Equivalent on J, given k ≠ 0, to x′ = x² + n²(1 − k⁻⁴) + 2nYc/k², the second line of `RatesOn`; the first line
  of `RatesOn`, k′ = k(pD − x), is the definition of pD.)

### 2.3 Source polynomials (`PressureSources`), all with constant coefficients except `radial`

- `strength` S = 1 + u + Σ_{m=2}^{5} Σ_{j=0}^{m} b_{m−j,j} u^{m−j}vʲ.
- `invStrengthSq` = through(Σ_{a=0}^{5} (−1)ᵃ(a+1)(S−1)ᵃ, 5), i.e. S⁻² to total degree 5.
- `angular` Ω = I₂ + I₄q + I₆q². `speed` ι = n + j₂q + j₄q². `pressureSlope` Π = pp + pp2·q + pp4·q².
- `mean₂ s` = ½(s₂₀ + s₀₂); `mean₄ s` = ⅛(3s₄₀ + s₂₂ + 3s₀₄) (circle averages of the degree 2 and 4 parts).
- `combined` H: h₂ = 1 − (pp/2)q; μ₂ = mean₂(S⁻²h₂); h₄ = h₂ + ¼(2j₂I₂ − pp2 − pp·μ₂)q²; μ₄ = mean₄(S⁻²h₄);
  H = h₄ + ⅙(2j₂I₄ + 4j₄I₂ − pp4 − pp·μ₄ − pp2·μ₂)q³.
- `longitudinal` Λ = through(H − ι·q·Ω, 6). `density` ρ = through(S⁻²·H, 5).
- `angularInverse f` = −R f₁ − ¼R f₂ − (1/9)(10R f₃ + R³f₃) − (1/64)(20R f₄ + R³f₄), fᵢ = [f]ᵢ.
  (I checked: this is R⁻¹ on the angular harmonics m ≠ 0 in degrees 1 to 4, and 0 on m = 0.)
- `particular` = through((1/n − (j₂/n²)q) · angularInverse(Π·(ρ − 1 − mean₂(ρ)q − mean₄(ρ)q²)), 4).
  Zero when pp = pp2 = pp4 = 0. Lowest term: −(2pp/n)v.
- `harmonic m` = (Re (u+iv)ᵐ, Im (u+iv)ᵐ).
- `transported c j` = Σ_{1≤m≤j, m≡j mod 2} q^{(j−m)/2}(a_{jm} Re zᵐ + b_{jm} Im zᵐ), z = u + iv.
- `radial d` = particular + Σ_{j=1}^{4} transported_j. Only slot modes with j ≤ 4 enter.

### 2.4 Shape recursion (`PressureShape`)

`Triple` X = (N, L, T) ∈ Poly³; `dot` the Euclidean product; `det(a,b,c)` = (a × b)·c in the order (N, L, T).
- `Xu`, `Xv`: componentwise ∂ᵤ, ∂ᵥ.
- `Xl d X` = (D N + kT − τL, D L + τN, 1 + D T − kN).
- `W d X` = Xl + ι·(R N, R L, R T).
- `Pu` = W·Xᵤ − ρ(u·radial − v·Ω); `Pv` = W·Xᵥ − ρ(v·radial + u·Ω).
- `euler` = u·Pu + v·Pv; `longResidual` = W·Xl − ρΛ; `jacResidual` = det(Xᵤ, Xᵥ, Xl) − ρ.
- `terminal d X m` = (1/(m+1))·[∂ᵤPv − ∂ᵥPu]_{m−1}.
- `column d X m i` = coefficient of u^{m−1−i}vⁱ in `terminal d X m` (natural subtraction).
- `leading d` = (u/k, k(σu + v), 0).
- `beforeFree d m X`, three successive updates, each computed on the triple already updated:
  T ← T − (1/m)[euler]ₘ; then N ← N + (1/(2k))[longResidual]ₘ; then L ← L − k·∫ᵥ[jacResidual]_{m−1}.
- `free d m X` = (m+1)·column(X, m, 1) / (m(m−1)·n·k), a function of l.
- `advance d m X` = Y with L ← L + free(m, Y)·uᵐ, where Y = beforeFree(m, X).
- `shape d 0` = (0,0,0); `shape d 1` = leading; `shape d (m+2)` = advance(m+2, shape (m+1)).

### 2.5 Rows (`PressureRows`, `PressureClock`)

- `C d m i` = column(shape d m, m, i): the coefficient of u^{m−1−i}vⁱ in (1/(m+1))·[∂ᵤPv − ∂ᵥPu]_{m−1}, computed on
  the shape built through order m. A function ℝ → ℝ.
- `Q d m` = (m−1)·n·C_{m,0}.
- `P4 d J`: `RiccatiOn d J` and, for l ∈ J, Q₂ = 0, C₃,₂ = 0, Q₃ = 0.
- `TaylorRowsThrough d s r`: the Taylor series at s of the Riccati residual
  2τ + k²σ′ + n(k⁻² + k²(1+σ²)) − 2I₂ is zero, and for every m with 2 ≤ m ≤ r+1: the Taylor series at s of Q_m is
  zero and of C_{m,i} is zero for 2 ≤ i < m.
  - For r = 2 this is exactly: Riccati residual, Q₂, Q₃, C₃,₂ are flat at s (all derivatives at s vanish).
    It is the one-point jet version of `P4`. If `P4 d J` holds with J open and s ∈ J, it follows.
  - C_{m,1} is not listed (hand check 2.6(c): it is killed by the choice of `free`).
- Dependence on modes: row m uses `radial` only up to degree m−1, so rows 2, 3 see only the modes (1,1), (2,2);
  C₄,· also sees (3,1), (3,3).

### 2.6 Hand checks of my reading (by hand, not by Lean)

(a) On the leading shape, [∂ᵤPv − ∂ᵥPu]₀ = 2τ + k²σ′ + n(k⁻² + k²(1+σ²)) − 2I₂, the Riccati residual. Later
    corrections to the shape do not change this degree-0 part.
(b) The part of Q₂ that depends on the (1,1) mode is (2/3)(pD·a₁₁ + n·b₁₁). This agrees with the project's own
    `HasIncrementsOn.linear` (a definition in the packet, not used by the targets).
(c) Adding f·u² to L changes the v-coefficient of the degree-1 curl by −2nkf, so `free d 2` makes C₂,₁ = 0.

### 2.7 Germs and fields (`PressureGerms`, `PressureClock`, `IndependentClock`)

- `taylorAt f s` = Σ_j (f^{(j)}(s)/j!) Xʲ ∈ ℝ[[X]] ⊂ ℂ((X)). The formal Taylor series of f at s, variable X = l − s.
- `derivativeSeries f s a` = `taylorAt (iteratedDeriv a f) s`. For f smooth near s this is (d/dX)ᵃ of `taylorAt f s`;
  for a = 0 it is `taylorAt f s`.
- `clockAt d s` = Σ_j (d/dl)ʲ[e^{i l/g}](s)/j! · Xʲ = e^{i(s+X)/g}. (Uses the real number g⁻¹.)
- `clockField d s` = ℂ(clockAt d s).
- `pairClockAt d s` = Taylor series at s of l ↦ e^{i|n|l}, i.e. e^{i|n|(s+X)}. Real absolute value of n.
- `pairClockField d s` = ℂ(pairClockAt d s).
- `pairStateField d s` = ℂ(pairClockAt d s, and for all a ∈ ℕ the Taylor series at s of k^{(a)}, x^{(a)}, pD^{(a)},
  Yc^{(a)}).
  - Not among the generators: σ, τ, the modes, the profile clock e^{il/g}. Under `RegularOn` near s this does not
    matter: σ = −x/n, τ = Yc + I₂ − n/k², the mode series are ℂ-combinations of ξ^{±m}, and the profile clock is
    algebraic over ℂ(ξ) once g·n is rational. So the field is the differential field generated over ℂ by the germs
    of k, σ, τ, with ξ adjoined.
- `ActiveAt c s j m`: a_{jm}(s)² + b_{jm}(s)² > 0.
- `ActiveThroughAt d s r`: some slot (j, m) with j ≤ r is active at s. For r = 2: (1,1) or (2,2) is nonzero at s.
- `AnalyticOn d J`: k, τ, σ analytic at every point of J. `MovesOn d J`: k takes two different values on J.

---

## 3. `IndependentClockDimension`

### 3.1 Plain mathematics

For all pressure data d and all sets J ⊂ ℝ: suppose
- (H1) `RegularOn d J`: J open, n ≠ 0, k > 0 on J, k, τ, σ smooth on J, the six slot modes with j ≤ 4 are smooth on J
  and satisfy a′ = −m n b, b′ = m n a there;
- (H2) `CompatibleOn d J`: g > 0, b₀₃ = 0, and (A) or (B) of 2.2;
- (H3) s ∈ J;
- (H4) the Riccati residual, Q₂, Q₃ and C₃,₂ are flat at s;
- (H5) the (1,1) mode or the (2,2) mode is nonzero at s.

Write K = Taylor series of k at s, ξ = e^{i|n|(s+X)}, c = e^{i(s+X)/g}, x̂ = Taylor series of x = −nσ at s,
E = ℂ(ξ, all derivatives of the Taylor series of k, x, pD, Yc at s), r = trdeg_ℂ E (a cardinal),
B = ℂ(K, ξ), T = ℂ(K, ξ, x̂). Then all three of:

1. There are p ∈ ℤ and h ∈ ℕ with p ≠ 0, h > 0, gcd(|p|, h) = 1, g·n = p/h, h ∈ {1, 2}, and ξʰ = c^{|p|} in ℂ((X)).
2. K is transcendental over ℂ(c) if and only if K is transcendental over ℂ(ξ).
3. If K is transcendental over ℂ(ξ), then
   - (3a) if the Taylor series of Gc = pD² + Yc² at s is zero, then r = 2; and
   - (3b) either r = 2 and [E : B] < ∞, or r = 3 and x̂ is transcendental over B and [E : T] < ∞.

Parsing: the Lean is `(∃ p h, …) ∧ (… ↔ …) ∧ (Transcendental … → (… → r = 2) ∧ (… ∨ …))`. The `h : ℕ` of part 1
is closed off by its parentheses; the later `∃ h : B ≤ E` is a different variable.

### 3.2 What each part amounts to

- Part 1 follows from (H2), (H3), (H5) alone. (A) is impossible because a mode with j ≤ 2 is nonzero at s ∈ J. So
  (B) holds; the active mode has m ∈ {1, 2} and h ∣ m, so h ∈ {1, 2}. With g > 0, g·n = p/h gives h|n| = |p|/g,
  hence ξʰ = e^{ih|n|(s+X)} = e^{i|p|(s+X)/g} = c^{|p|}. p and h are unique. The rows (H4) are not used.
- Part 2 follows from part 1 by algebra: ξ is algebraic over ℂ(c) and c over ℂ(ξ) (h ≥ 1, |p| ≥ 1).
- Part 3 is the only part with content from the rows.
  - B ≤ E and T ≤ E always hold (K, x̂ are the a = 0 generators), so `∃ h : B ≤ E, …` just names the inclusion.
  - Under the guard, ξ is transcendental over ℂ (n ≠ 0) and K over ℂ(ξ), so trdeg B = 2. Then [E : B] < ∞ already
    gives r = 2, and [E : T] < ∞ with r = 3 already gives x̂ transcendental over B. The conjuncts `r = 2`, `r = 3`,
    `Transcendental B x` are redundant with the finiteness claims, harmlessly. The two alternatives exclude each
    other.
  - r is over ℂ and counts the clock ξ itself. Over ℂ(ξ) the degrees would be 1 and 2.
  - Nothing is claimed about r when K is algebraic over ℂ(ξ).

### 3.3 Clause (3a) is vacuous

Under (H1), (H3), the Riccati part of (H4), and "Taylor series of Gc at s is zero", K is algebraic over ℂ(ξ). So
inside the guard "K transcendental over ℂ(ξ)" the premise of (3a) can never hold. Hand derivation:

- pD, Yc are smooth near s with real Taylor series P̂, Ŷ, and P̂² + Ŷ² = 0 over ℝ forces P̂ = Ŷ = 0.
- P̂ = 0 gives K′/K = nΣ (Σ the series of σ). Ŷ = 0 gives τ̂ = I₂ − n/K².
- Substituting in the Riccati series: Σ′ = n/K⁴ − n(1 + Σ²). With w = K²: 2w w″ − w′² + 4n²(w² − 1) = 0.
- A formal solution with w(0) = k(s)² > 0 is fixed by (w(0), w′(0)). For any such data,
  A = (w₀² + 1 + w₁²/(4n²))/(2w₀) ≥ 1 and w = A + √(A²−1)·cos(2nX + φ) is a solution with the same data.
- So K² = A + √(A²−1)·cos(2nX + φ) ∈ ℂ(ξ), and K is algebraic over ℂ(ξ).

In that situation E = ℂ(ξ, K) and r = 1, not 2. So (3a) is true only because it is guarded; without the guard it
would be false for any data with Gc flat that satisfies the hypotheses (the second Exclusion witness claims such
data exists).

---

## 4. `IndependentClockExclusion`

### 4.1 Plain mathematics

For all d and J: under (H1), (H2), (H3), (H4), (H5) exactly as in section 3, and in addition
- (H6) C₄,₃ is flat at s (the v³-coefficient of (1/5)[∂ᵤPv − ∂ᵥPu]₃ on the shape through order 4),

the Taylor series K of k at s is algebraic over ℂ(ξ) = ℂ(e^{i|n|(s+X)}) and algebraic over ℂ(c) = ℂ(e^{i(s+X)/g}).

### 4.2 Remarks

- The hypotheses are those of `IndependentClockDimension` plus (H6). So this says: the guard of part 3 there fails
  once C₄,₃ is flat at s.
- Only C₄,₃ is added. Q₄ and C₄,₂ are not assumed, so this is weaker than `TaylorRowsThrough d s 3` and than `P5`.
- The two conclusions are equivalent to each other given (H2), (H3), (H5) (same algebra as part 2 above).
- The conclusion is about the series of k, not k², σ or τ. It is immediate when k is constant near s.
- (H6) involves the modes (3,1), (3,3) as well; (H5) still only asks for an active mode with j ≤ 2.

---

## 5. Witness statements

Both are conjunctions of two existence claims, with J = ℝ and the field conditions taken at s = 0.

### 5.1 `IndependentClockDimension_witness`

(D1) There is d with: `RegularOn` ℝ; `CompatibleOn` ℝ; k, τ, σ analytic on ℝ; `P4` on ℝ; n > 0; g·n = 1;
pp = pp2 = pp4 = 0; the series of k at 0 is algebraic over ℂ(e^{inX}); a₁₁(0) = 0; the (2,2) mode is absent on ℝ;
and for every l, Gc(l) > 0 and the (1,1) mode is nonzero at l.
- Forced by these: p = h = 1, alternative (B), so j₂ = j₄ = 0; a₁₁ = −β sin(nl), b₁₁ = β cos(nl) with β ≠ 0;
  `particular` = 0.
- Tests: all of (H1) to (H5) hold at every s (P4 on open ℝ gives (H4)). So the hypotheses are jointly satisfiable,
  with zero pressure slope and h = 1.
- Does not test part 3: K is algebraic, so the guard is false. It shows the algebraic case occurs with Gc > 0.

(D2) There is d with: `RegularOn` ℝ; `CompatibleOn` ℝ; k, τ, σ analytic on ℝ; `RiccatiOn` ℝ; g = 1; n = −1;
pp = pp2 = pp4 = 0; the series of k at 0 is transcendental over ℂ(e^{iX}); the series of x at 0 is transcendental
over ℂ(K, ξ); and every slot mode with j ≤ 4 has a² + b² = 1 at every l.
- Forced: p = −1, h = 1 (exercises `natAbs` and |n|), j₂ = j₄ = 0.
- It does not assert Q₂, Q₃, C₃,₂. So it does not satisfy (H4) and is not a witness for the theorem's hypotheses.
- It is true by a direct construction that ignores the rows: k = e^l, σ = l, τ defined by the Riccati equation,
  a_{jm} = cos(m n l), b_{jm} = sin(m n l), g = 1, n = −1, all other constants 0. Then K = e^X, x̂ = X, ξ = e^{iX}.
- So it only shows that the two transcendence predicates of the r = 3 alternative are satisfiable for Riccati data.

### 5.2 `IndependentClockExclusion_witness`

(E1) There is d with: `RegularOn` ℝ; `CompatibleOn` ℝ; analytic; k not constant; `P4` on ℝ; C₄,₃ = 0 on ℝ;
C₄,₂ ≠ 0 somewhere; Q₄ ≠ 0 somewhere; the series of k at 0 algebraic over ℂ(ξ) and over ℂ(c); n > 0; g·n = 1;
pp > 0; modes (2,2), (3,3) absent on ℝ; modes (1,1), (3,1) nonzero at every l.
- Tests (H1) to (H6) at every s, with h = 1, nonzero pressure slope, k not constant, and `P5` failing. So the
  hypotheses are satisfiable strictly outside the `P5` case and the conclusion is not the trivial constant case.

(E2) There is d with: `RegularOn` ℝ; `CompatibleOn` ℝ; analytic; k not constant; `P4` on ℝ; C₄,₃ = 0 on ℝ; the
series of k at 0 algebraic over ℂ(ξ) and over ℂ(c); n > 0; g·n = 1/2; pp = 0; pp2 ≠ 0; and for every l: Gc(l) = 0,
the (2,2) mode is nonzero, and the (4,2), (4,4) modes have a² + b² = 1.
- Forced: p = 1, h = 2, so (1,1), (3,1), (3,3) are absent and j₂ = j₄ = 0. By 3.3, k² = A + √(A²−1)cos(2n(l − l₀))
  with A > 1, σ = (k′/k)/n, τ = I₂ − n/k²; the algebraicity conjuncts then hold automatically.
- Tests (H1) to (H6) at every s in the h = 2 case with Gc ≡ 0.

---

## 6. Junk values

| Where | Junk | Excluded by |
|---|---|---|
| `deriv`, `iteratedDeriv` of k, τ, σ, modes j ≤ 4 | 0 if not differentiable | smooth on open J ∋ s (H1). Taylor data at s depend only on germs, so values off J are irrelevant. |
| `deriv k / k`, `(k)⁻¹`, `1/(2k)`, `n/kSq`, `(kSq)⁻¹`, division by `m(m−1)·n·k` in `free` | x/0 = 0 | k > 0 on J, n ≠ 0 (H1); `free` is only called with m ≥ 2. |
| `r.n⁻¹`, `j₂/n²` in `particular` | 0 | n ≠ 0 (H1). |
| `g⁻¹` in `clockAt` | 0, clock would be the constant 1 | g > 0 (H2). |
| `1/m` in `beforeFree`, `1/(m+1)` in `terminal`, `/(e₁+1)` in `integralV` | none | m ≥ 2; denominators positive. |
| `p/h` in `IsReducedSpeed` | none | h > 0 is part of the predicate. |
| ℕ subtraction `m − 1`, `m − 1 − i`, `m − j`, `(j − m)/2` | truncation | all uses have m ≥ 2, i ≤ m−1, j ≤ m, m ≤ j with equal parity. (For i ≥ m, `column` would silently be 0; not reached.) |
| `|n|`, `p.natAbs` | none | consistent with each other for n < 0. |
| `Algebra.trdeg` | a cardinal, no junk | – |
| Truncations `through … 4/5/6`, modes only for j ≤ 4 | rows of high order would be wrong | targets use rows m ≤ 4 only. Whether the truncation orders suffice for m ≤ 4 needs the source. |
| modes with j ≥ 5 or non-slot (j, m) | unconstrained | never used by `radial`, the rows, or `ActiveThroughAt`. |
| Witnesses | – | J = ℝ, so k > 0 and smoothness hold everywhere. |

No junk value reaches the targets under their hypotheses, as far as I can see by reading.

---

## 7. Quantifiers and scope

- d and J are universally quantified; J is any open set, not necessarily an interval. Only the component of J
  containing s matters to (H4), (H6) and to the conclusions.
- Everything is at one point s: (H4), (H6) are infinite-order vanishing at s, and the conclusions are about formal
  series at s. Data are C^∞, not assumed analytic, so (H4) does not imply the rows vanish near s. For analytic data
  the two coincide on the component of s.
- Not assumed: analyticity, k non-constant, periodicity, `P4` on J, anything on modes beyond j ≤ 4,
  `HasIncrementsOn`.
- In `CompatibleOn` the absence of modes is on all of J; activity in (H5) is at s only. An active mode stays active
  on the component of s (a² + b² is constant there).

---

## 8. Satisfiability and triviality

- Hypotheses (H1) to (H5): satisfiable if (D1), (E1) or (E2) is true. I cannot confirm any of the three blind; each
  needs the rows in closed form.
- Hypotheses (H1) to (H6): satisfiable if (E1) or (E2) is true.
- `IndependentClockDimension`, parts 1 and 2: true from the hypotheses by elementary arguments (3.2).
- Part 3, guard: no witness in the packet has (H1) to (H5) together with K transcendental over ℂ(ξ). (D2) drops the
  rows. So part 3 may be vacuously true as far as the packet shows. `IndependentClockExclusion` says that the
  guard fails whenever C₄,₃ is also flat, so part 3 can only bite on data where C₄,₃ is not flat at s.
- Part 3, clause (3a): vacuous, by 3.3.
- `IndependentClockExclusion`: not trivially true (hypotheses are claimed satisfiable with k non-constant) and I see
  no trivial counterexample. Its truth depends on the rows.
- No inconsistency found between the two statements, or between them and the four witness claims. Check done:
  (E2) has Gc ≡ 0 and K algebraic, so part 3 of Dimension is not triggered; (D2) has K transcendental but no rows,
  so Exclusion does not apply.

---

## 9. Points to settle against the source in the comparison phase

1. Clause (3a) "Gc ≡ 0 ⇒ r = 2" is vacuous in Lean, and r = 1 in the only situation where Gc is flat. What does
   the source claim for G ≡ 0, and over which field does it count?
2. Is the transcendental branch of the Dimension statement known to be non-empty? If not, does the lane say so?
   (D2) is not evidence for it.
3. r is the transcendence degree over ℂ and includes the clock. Does the source count over ℂ or over the clock
   field (values 2/3 against 1/2)?
4. Generators of E: ξ and all derivatives of k, x, pD, Yc. Does the source's state field match (σ, τ, modes, which
   clock)?
5. "Finite over ℂ(K, ξ)" and "finite over ℂ(K, ξ, x̂)": does the source say finite, or algebraic?
6. Pair clock frequency |n|, profile clock frequency 1/g, and the relation ξʰ = c^{|p|} with h ∈ {1, 2}.
7. Hypotheses: rows through order 2 means Riccati, Q₂, Q₃, C₃,₂; activity means (1,1) or (2,2). The extra row in
   the Exclusion statement is C₄,₃ alone.
8. One-point Taylor (jet) hypotheses for C^∞ data, against whatever regularity and domain the source uses.
9. The rows themselves: the Lean recursion of 2.4 against the source's construction, since I did not expand them.
