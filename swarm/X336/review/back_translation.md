2026-12-21 16:05:01 EST

# X336: blind back-translation of `QS/Statements/PressureP5Rigidity_witness.lean`

Phase: blind (step 1 of `rules/lean/STATEMENT_REFEREE_CAREFUL.md`).
Read: the rule, `swarm/X336/review/blind/FILES.txt`, the ten `.lean` files of the blind packet, and the Mathlib source
for the `∞` notation (`Analysis/Calculus/ContDiff/FTaylorSeries.lean:120`), `deriv` (`Analysis/Calculus/Deriv/Basic.lean:153,
239, 638, 824`), `MvPolynomial.pderiv` (`Algebra/MvPolynomial/PDeriv.lean:60,68`) and `homogeneousComponent`
(`RingTheory/MvPolynomial/Homogeneous.lean:535,548`).
Not read yet, as this turn instructed: the natural-language source, the lane's `result.md`, `lean/statements/*.md`,
`rules/COMMON.md` and `lean/README.md`. I did not run Lean.

---

## 0. What the file is

`QS.PressureP5Rigidity_witness : Prop := W₁ ∧ W₂`, a closed proposition made of two independent existentials over
`PressureData`. The file only *states* it. Whether a proof exists, and has no `sorry`, is a question for the mechanical
phase.

---

## 1. Ambient objects

**Coefficient ring.** `Poly = MvPolynomial (Fin 2) (ℝ → ℝ)` is the ring of polynomials in two variables u = `X 0`,
v = `X 1` whose coefficients are functions of an arc-length parameter l ∈ ℝ, with pointwise ring operations. Write
q := u² + v². A numeral or a `scalar r` is the constant polynomial with the constant function r. `axial f` is the
constant polynomial (in u, v) with coefficient function f.

**Coefficient extraction.** `coeff f i j` is the coefficient function of uⁱvʲ, written [uⁱvʲ]f.

**Degree parts.** `degreePart f m` is the total-degree-m homogeneous part of f, written [f]ₘ. Mathlib's
`coeff_homogeneousComponent` keeps the monomials with `d.degree = m`, the sum of the exponents. `through f m` is
Σ_{i≤m} [f]ᵢ, the truncation to total degree ≤ m, written [f]_{≤m}.

**Formal operators.**
- `du`, `dv`: formal partials ∂_u, ∂_v (`pderiv`). On a monomial, the exponent is cast to a constant function and
  multiplied in.
- `R f = u ∂_v f − v ∂_u f`: the angular derivative ∂_θ in polar coordinates (u, v) = (r cos θ, r sin θ).
- `D f`: the coefficientwise l-derivative ∂_l, using Mathlib `deriv`. It is written as a sum over `f.support`, but
  for e ∉ support the coefficient is 0 and `deriv 0 = 0`. So [e](D f) = `deriv` ([e]f) for **every** exponent e.
  This is exact.
- `integralV f`: the formal antiderivative ∫₀^v f dv, sending uⁱvʲ to uⁱvʲ⁺¹/(j+1). The constant of integration
  is 0.

**Analysis notions.**
- `ContDiffOn ℝ ∞ f J`: f is C^∞ on J. Here `∞` is `((⊤ : ℕ∞) : WithTop ℕ∞)`, i.e. smooth, not analytic (`ω` would
  be analytic).
- `deriv f l = fderiv ℝ f l 1`: the true derivative when f is differentiable at l, and **0 otherwise**. It is local:
  it depends only on the germ of f at l.
- `IsPreconnected S` for S ⊆ ℝ: S is an interval. Nonempty + open + preconnected means S is a nonempty open
  interval, possibly unbounded, possibly ℝ.

---

## 2. Project definitions unfolded

### 2.1 Transport modes (`TransportPairs.lean`)

**Mode data.** `TransportPairs` is two families of functions a_{j,m}, b_{j,m} : ℝ → ℝ indexed by (j, m) ∈ ℕ².
Write Z_{jm} := a_{jm} + i b_{jm}.

**Slots.** `slot j m` ⟺ 1 ≤ m ≤ j and j ≡ m (mod 2). The slots with j ≤ 4 are exactly six:
(1,1), (2,2), (3,1), (3,3), (4,2), (4,4).

**`OscillatesOn c n J j m`.** a_{jm} and b_{jm} are C^∞ on J, and on J:
- a′ = −m n b and b′ = m n a;
- equivalently Z′_{jm} = i m n Z_{jm}, so on each interval of J, Z_{jm} = Z⁰ e^{i m n l} with constant modulus.

**`AbsentOn c J j m`.** a_{jm} = b_{jm} = 0 on J.

**`IsReducedSpeed w p h`.** p ∈ ℤ \ {0}, h ∈ ℕ, h > 0, gcd(|p|, h) = 1 and w = p/h. So w is a nonzero rational in
lowest terms with denominator h.

**Unused by the target.** `without` and `IsPeriodicFamily`.

### 2.2 Profiles and data (`PressureProfiles.lean`)

**Profiles.** `PressureProfiles` holds real constants: b : ℕ → ℕ → ℝ, g, n, I₂, I₄, I₆, j₂, j₄, pp, pp2, pp4.

**Data.** `PressureData` holds profiles, the curve functions k (curvature), τ (torsion) and σ (tilt), all ℝ → ℝ,
and the mode families.

**Derived quantities.**
- kSq = k²
- x = −nσ
- pD = k′/k + x = k′/k − nσ
- Yc = τ − I₂ + n/k²
- (Gc = pD² + Yc² is unused.)

**`RegularOn d J`.**
- J is open;
- n ≠ 0;
- k > 0 on J;
- k, τ, σ are C^∞ on J;
- for each of the six slots (j, m) with j ≤ 4, `OscillatesOn` holds with speed n, i.e. Z′_{jm} = i m n Z_{jm} on J.

**`CompatibleOn d J`.** g > 0, b_{0,3} = 0, and either
- (i) all six slots with j ≤ 4 are absent on J, or
- (ii) j₂ = 0, j₄ = 0, and there are p, h with IsReducedSpeed(g·n, p, h) such that every slot with j ≤ 4 and h ∤ m
  is absent on J.

**`RiccatiOn d J`.** On J:

  2τ + k² σ′ + n(k⁻² + k²(1 + σ²)) = 2 I₂.

**Unused by the target.** `RatesOn` and `without`.

### 2.3 Sources (`PressureSources.lean`)

All of these have **constant** coefficient functions except `radial`, which contains the mode functions.

**Basic profiles.**
- strength h := 1 + u + Σ_{2 ≤ i+j ≤ 5} b_{i,j} uⁱvʲ. The linear part is fixed to u. b_{0,3} is the v³
  coefficient, which `CompatibleOn` sets to 0.
- invStrengthSq := [Σ_{a=0}^{5} (−1)^a (a+1)(h−1)^a]_{≤5}. Since h − 1 has no constant term, this is exactly the
  degree-≤5 Taylor polynomial of h⁻².
- angular ι := I₂ + I₄ q + I₆ q².
- speed s := n + j₂ q + j₄ q².
- pressureSlope π := pp + pp2 q + pp4 q².

**Angular means.**
- mean₂(S) := ½([u²]S + [v²]S), the angular mean of [S]₂ / r².
- mean₄(S) := ⅛(3[u⁴]S + [u²v²]S + 3[v⁴]S), the angular mean of [S]₄ / r⁴. The weights 3/8, 1/8, 3/8 are the
  circle means of cos⁴, cos²sin², sin⁴; the odd monomials average to 0.

**`combined` Φ.** With inv := invStrengthSq:
- h₂ = 1 − (pp/2) q
- μ₂ = mean₂(inv·h₂)
- h₄ = h₂ + ¼(2 j₂ I₂ − pp2 − pp μ₂) q²
- μ₄ = mean₄(inv·h₄)
- Φ = h₄ + ⅙(2 j₂ I₄ + 4 j₄ I₂ − pp4 − pp μ₄ − pp2 μ₂) q³

Φ is a polynomial in q with constant coefficients, and Φ₀ = 1.

**Longitudinal and density.**
- longitudinal λ := [Φ − s q ι]_{≤6}
- density ρ := [inv · Φ]_{≤5}

**`angularInverse f`.** With fᵢ = [f]ᵢ:

  −R f₁ − ¼ R f₂ − (1/9)(10 R f₃ + R³ f₃) − (1/64)(20 R f₄ + R³ f₄).

On the angular harmonic e^{ikθ}, R acts as ik. I checked by hand that each term acts as 1/(ik) on the harmonics
present in its degree (k = ±1; ±2; ±1, ±3; ±2, ±4) and kills k = 0. So this is R⁻¹ on the mean-free parts of
degrees 1–4. Degree 0 and degrees ≥ 5 are discarded.

**`particular` ψ_p.** With f := π·(ρ − 1 − mean₂(ρ) q − mean₄(ρ) q²), which is mean-free in each degree 1–4 because
π is radial and ρ₀ = 1:

  ψ_p := [(n⁻¹ − (j₂/n²) q) · R⁻¹ f]_{≤4}.

The prefactor is the first-order expansion of 1/s.

**Harmonics.** `harmonic m` = (Re(u+iv)^m, Im(u+iv)^m).

**`transported c j`.** Σ_{slots (j,m)} q^{(j−m)/2} (a_{jm} Re(u+iv)^m + b_{jm} Im(u+iv)^m), the degree-j field
r^j Σ_m (a_{jm} cos mθ + b_{jm} sin mθ). The index set `Icc 1 j` with the parity test is exactly the set of slots,
and (j−m)/2 is exact.

**`radial` ψ.** ψ := ψ_p + Σ_{j=1}^{4} transported_j. Only the six slot modes enter.

### 2.4 Shape recursion (`PressureShape.lean`)

**Triples.** A Triple X = (N, L, T) ∈ Poly³.
- `dot` is the Euclidean dot product.
- `det(a,b,c)` = (a × b)·c, with components in the order (N, L, T).
- X_u, X_v are componentwise ∂_u, ∂_v.

**Frame derivative.** `Xl d X` = X_l := (∂_l N + kT − τL, ∂_l L + τN, 1 + ∂_l T − kN). This is the l-derivative of
γ(l) + N e_N + L e_L + T e_T in a Frenet-type frame with T′ = k e_N, e_N′ = −k T + τ e_L, e_L′ = −τ e_N.

**Velocity-like field.** W(X) := X_l + s · R X, componentwise.

**Pressure-gradient residuals.**
- P_u(X) := W·X_u − ρ(u ψ − v ι)
- P_v(X) := W·X_v − ρ(v ψ + u ι)

So (P_u, P_v) = W·(X_u, X_v) − ρ[ψ (u, v) + ι (−v, u)], with a radial source ψ and an angular source ι.

**Other residuals.**
- E(X) := u P_u + v P_v (`euler`)
- Λ(X) := W·X_l − ρ λ (`longResidual`)
- 𝒥(X) := det(X_u, X_v, X_l) − ρ (`jacResidual`)

**Curl.** curl(X) := ∂_u P_v − ∂_v P_u, the integrability obstruction for (P_u, P_v).

**`terminal`, `column`.**
- terminal_m(X) := (1/(m+1)) [curl X]_{m−1}
- column(X, m, i) := [u^{m−1−i} v^i] terminal_m(X)

**`shape`.**
- shape₀ = 0
- shape₁ = `leading` = (u/k, k(σu + v), 0)
- shape_m = advance_m(shape_{m−1}) for m ≥ 2

**`advance`.** Starting from X = shape_{m−1}, the steps run in order, each using the previous result:
1. T ← T − (1/m)[E(X)]_m. Call the result Y.
2. N ← N + (1/(2k))[Λ(Y)]_m. Call the result Z.
3. L ← L − k ∫₀^v [𝒥(Z)]_{m−1} dv. Call the result Y′ (`beforeFree`).
4. Free term: f_m := (m+1)·column(Y′, m, 1) / (m(m−1) n k) = [u^{m−2}v][curl Y′]_{m−1} / (m(m−1) n k).
5. shape_m := Y′ with L ← L + f_m u^m.

### 2.5 Rows (`PressureRows.lean`)

**Coefficients.**
- C_{m,i} := column(shape_m, m, i) = (1/(m+1)) [u^{m−1−i} v^i] curl(shape_m). This is evaluated **after** the free
  term.
- Q_m := (m − 1) n C_{m,0}. Since n ≠ 0, Q_m = 0 ⟺ C_{m,0} = 0 for m ≥ 2.

**Integrability conditions.** Each holds on J:
- P4(J): Riccati, and Q₂ = C_{3,2} = Q₃ = 0.
- P5(J): P4, and C_{4,2} = C_{4,3} = Q₄ = 0.
- P6(J): P5, and C_{5,2} = C_{5,3} = C_{5,4} = Q₅ = 0.

So P_{N} says that every non-pivot column (i ≠ 1) of terminal_m(shape_m) vanishes for 2 ≤ m ≤ N−1. Column i = 1 is
**never** required to vanish. Presumably the free term f_m is designed to kill it; that is what `HasIncrementsOn.pivot`
asserts, but `HasIncrementsOn` is not used by the target.

**Unused by the target.** `initialTerminal`, `deltaQ`, `deltaC` and `HasIncrementsOn`.

### 2.6 Arc conditions (`PressureArc.lean`, `PressureConic.lean`)

**`ParticularThrough d J r`.** Every slot (j, m) with j ≤ r is absent on J. For r = 4 all six slots vanish and ψ = ψ_p.

**`MovesOn d J`.** k(s) ≠ k(t) for some s, t ∈ J.

**`ConstantOn d J`.** k, τ, σ are all constant on J, with one triple of constants.

**`HasConicOn d J a A ω l₀`.** a ∈ {1, 2}, A > 1, ω ≠ 0, n = aω, and for l ∈ J:
- k² = A + c cos(2ω(l − l₀)), where c := √(A² − 1) > 0;
- σ = (k′/k)/ω;
- τ = I₂ + (1 − a)Aω − ω/k².

**`HasLowerWaveOn d J a A ω U V`.** Let ξ := k² − A and η := −k k′/ω. Under the conic, ξ + iη = c e^{iφ} with
φ = 2ω(l − l₀) (I checked the sign of η). Write "(j,m) = w" for Z_{jm} = (U + iV)·w on J. The condition is: (1,1)
is absent, and one of:
- a = 1: (2,2) = ξ + iη, and (3,1), (3,3) absent;
- a = 2: (2,2) absent, (3,1) = ξ + iη, (3,3) absent;
- a = 4/3: (2,2), (3,1) absent, and (3,3) = (ξ + iη)².

(U, V) = (0, 0) is allowed, and then every lower mode is absent.

**Unused by the target.** `HasConicTypeOn`, which is the same as `HasConicOn` but allows a = 4/3.

### 2.7 Fifth slots and Π (`PressureFifthSlots.lean`)

**`ConicExpansion d J ω F`.** This is *data*: real polynomials p, q such that, for l ∈ J,

  k(l)^{20} F(l) = p(k(l)²) + η(l) q(k(l)²), with η = −k k′/ω.

**`FifthSlots d J ω`.** Three such expansions:
- t.q₅ for F = Q₅;
- t.c₅₂ for F = C_{5,2};
- t.c₅₃ for F = C_{5,3}.

**Coefficient combinations.** Write [xᴺ]p for the coefficient of xᴺ in p:
- H(t) := [x⁸] p_{Q₅}
- L(t, A) := [x¹⁰]p_{Q₅} − 2ω [x¹⁰]p_{C₅₂} + (4/3)Aω [x¹¹]p_{C₅₂} + 4Aω [x¹⁰]**q**_{C₅₃} + (8/3)(3A² + 1)ω [x¹²]p_{C₅₂}
- B(t, A) := [x¹²]p_{C₅₂} − (5A² + 1) [x¹⁴]p_{C₅₂}

Note that L takes the η-polynomial q of C_{5,3} but the p-polynomials of the others.

**`Pi d J` (Π).** For every nonempty, preconnected S ⊆ J with RegularOn(S), so S is a nonempty open interval, and
for all reals a, A, ω, l₀, U, V:

  if HasConicOn(S, a, A, ω, l₀) and HasLowerWaveOn(S, a, A, ω, U, V), then for every t : FifthSlots(d, S, ω),
  (a = 1 ⇒ H(t) = 0 ∧ L(t, A) = 0) and (a = 2 ⇒ B(t, A) = 0).

**The expansion is unique.** Suppose the conic holds on a nonempty open interval S. Let
G(φ) = p(A + c cos φ) + c sin φ · q(A + c cos φ).
- If p(k²) + η q(k²) = 0 on S, then G vanishes on an open φ-interval.
- G is entire, so G ≡ 0.
- From G(φ) + G(−φ) = 0, p vanishes on [A − c, A + c], so p = 0.
- Then q vanishes on (A − c, A + c), so q = 0.

So the polynomials p, q, and with them H, L, B, are uniquely determined. "For every t" is therefore not an
over-strong quantifier; it is equivalent to "for the expansion, if it exists". If no expansion exists, Π holds
vacuously for that S.

---

## 3. The statement in plain mathematics

### W₁ (first conjunct)

There is a configuration on ℝ with constant profiles and
- g = 1, n = 1, I₂ = 2, pp = 1, j₂ ≠ 0, j₄ ≠ 0, and b_{0,3} = 0 (from `CompatibleOn`);
- k ≡ 1, τ ≡ 1, σ ≡ 0 on ℝ;
- all six slot modes with j ≤ 4 identically zero (`ParticularThrough univ 4`), so ψ = ψ_p;
- RegularOn(ℝ) and CompatibleOn(ℝ);
- P6(ℝ);
- P5(ℝ) ∧ Π(ℝ).

The other mode functions are unconstrained and never enter. The free parameters are the remaining b_{ij}, I₄, I₆, j₂,
j₄, pp2 and pp4.

**What this reduces to.**
- Every coefficient function in the recursion is constant, and ∂_l kills constants (`deriv_const`).
- So P6(ℝ) is the Riccati identity plus ten algebraic equations in those parameters: C_{m,0} = 0 for m = 2..5,
  C_{3,2} = 0, C_{4,2} = C_{4,3} = 0 and C_{5,2} = C_{5,3} = C_{5,4} = 0.
- **Riccati holds:** 2·1 + 1·0 + 1·(1 + 1) = 4 = 2I₂.
- **RegularOn(ℝ) holds:** ℝ is open, n = 1 ≠ 0, k = 1 > 0, the functions are constant, and zero modes oscillate.
- **CompatibleOn(ℝ) holds through branch (i)**, because all slots are absent. Branch (ii) is impossible since j₂j₄ ≠ 0.
- **P5(ℝ) is a conjunct of P6(ℝ)**, so it is redundant.
- **Π(ℝ) is vacuously true.** HasConicOn(S) would need 1 = A + c cos(2ω(l − l₀)) on an open interval with c > 0,
  ω ≠ 0, which is impossible.
  - In fact (k, σ, τ) = (1, 0, I₂ − ω) with ω = n = 1 is exactly the **A = 1 endpoint** of the a = 1 conic family,
    which `1 < A` excludes.
  - Also pD ≡ 0 and Yc ≡ 0 here.

So W₁'s real content is: {RegularOn, CompatibleOn, P6, ParticularThrough 4} are jointly satisfiable with these
values. The conjunct (P5 ∧ Π) adds nothing.

### W₂ (second conjunct)

There is a configuration d on ℝ such that the following hold.

**Profiles.**
- n > 0 and g·n = ½.
- pp = 0 and pp2 ≠ 0.
- `CompatibleOn` forces branch (ii), since (2,2) ≠ 0 rules out branch (i). That gives j₂ = j₄ = 0, so s ≡ n.
  It also gives IsReducedSpeed(½, p, h), hence p = 1, h = 2: the odd-m slots (1,1), (3,1), (3,3) are absent.
  b_{0,3} = 0.

**Conic, a = 1, globally.** There are A > 1, ω, l₀ with ω = n (so ω > 0) and, on all of ℝ:
- k² = A + c cos(2ω(l − l₀));
- σ = k′/(ωk);
- τ = I₂ − ω/k².

Consequently pD ≡ 0 and Yc ≡ 0. **Riccati holds automatically:** I checked by hand that
x·(LHS − 2I₂)/ω = x² − 2c x cos φ − c² sin²φ − 1 = A² − 1 − c² = 0, with x = k². It also holds for a = 2 and a = 4/3.

**Modes.**
- (1,1), (3,1), (3,3) ≡ 0.
- Z₂₂ = (U + iV) c e^{iφ}, with |Z₂₂| > 0 everywhere, i.e. U + iV ≠ 0. This matches the required oscillation speed
  2n = 2ω.
- |Z₄₂| ≡ 1 and |Z₄₄| ≡ 1. Together with RegularOn this means Z₄₂ = e^{i(2ωl + α)} and Z₄₄ = e^{i(4ωl + β)}.

**Rows.** P5(ℝ): Riccati, and C_{2,0} = C_{3,0} = C_{3,2} = C_{4,0} = C_{4,2} = C_{4,3} = 0 on ℝ.

**Expansions.** Q₅, C_{5,2} and C_{5,3} each have expansions k^{20}F = p(k²) + η q(k²) on ℝ
(Nonempty FifthSlots(d, ℝ, ω)).

**¬Π(ℝ).** There is an open interval S, conic and lower-wave data on S, and an expansion t on S such that either
(a = 1 and (H ≠ 0 or L(A) ≠ 0)) or (a = 2 and B ≠ 0).
- **a = 2 is impossible here.** It needs ω′ = n/2 = ω/2, and A′ + c′cos(ω(l − l₀′)) = A + c cos(2ω(l − l₀)) on S
  forces c = 0, by analyticity and the independence of 1, cos ωl, sin ωl, cos 2ωl, sin 2ωl.
- **a = 1 on S forces the same conic:** same A, same ω, phase equal mod period, and the same U, V because
  ξ + iη ≠ 0.
- By uniqueness of the expansions, ¬Π(ℝ) amounts to H ≠ 0 or L(A) ≠ 0 for the global conic.

**Redundant conjuncts.** MovesOn(ℝ) and ¬ConstantOn(ℝ) follow from the conic (c > 0, ω ≠ 0). The inner
"∃ A ω l₀ U V" is not tied syntactically to the ¬Π witness, but it is forced to coincide with it, as above.

So W₂'s real content is: there is a non-degenerate a = 1 conic configuration satisfying RegularOn, CompatibleOn and
P5 (with the (2,2), (4,2) and (4,4) modes present) for which the fifth-order coefficient H or L is nonzero.
Therefore RegularOn ∧ CompatibleOn ∧ P5 does not imply Π.

---

## 4. Junk-value audit

| Site | Expression | Junk if… | Excluded? |
|---|---|---|---|
| `D`, `pD`, `RiccatiOn`, `OscillatesOn`, `HasConicOn`, `HasLowerWaveOn`, `ConicExpansion` | `deriv f l` | f not differentiable at l (gives 0) | Yes, on J. RegularOn requires J open and k, τ, σ, slot modes C^∞ on J, with k > 0. Every coefficient function of every shape polynomial is built from these, constants, k⁻¹, 1/(2k), 1/(n k) and `deriv` of such, so it is C^∞ on J. `deriv` is local, so values off J never matter. In Π, S is open and RegularOn(S) is assumed. |
| `leading` | (k l)⁻¹ | k l = 0 | k > 0 on J |
| `beforeFree` | 1/(2k l), 1/m | k = 0; m = 0 | k > 0; only m ≥ 2 occur (`shape (m+2)`) |
| `free` | ÷(m(m−1) n k) | m ∈ {0,1}, n = 0, k = 0 | m ≥ 2; n ≠ 0 (`transverse`); k > 0 |
| `particular` | n⁻¹, j₂/n² | n = 0 | n ≠ 0 |
| `terminal`, `column`, `beforeFree` | m − 1, m − 1 − i (ℕ) | truncated subtraction | every use has m ≥ 2 and i ≤ m − 1 |
| `transported` | (j − m)/2 (ℕ) | inexact | slots have m ≤ j and the same parity, so exact |
| `strength` | m − j (ℕ) | | j ∈ range(m+1), so j ≤ m |
| `HasConicOn` | √(A² − 1) | negative argument (gives 0) | A > 1 |
| `HasConicOn` | /k, /k², /ω | k = 0, ω = 0 | k > 0 (RegularOn on the same set); ω ≠ 0 is in HasConicOn |
| `HasLowerWaveOn` | /ω in η | ω = 0 (η ≡ 0) | only ever used together with HasConicOn for the same ω |
| `ConicExpansion` | /ω | ω = 0 | in Π and in W₂, ω comes from HasConicOn |
| `RiccatiOn` | (k²)⁻¹ | k = 0 | k > 0 |
| `Polynomial.coeff N` | beyond deg p | (not junk, gives 0) | p, q are unique under the conic (§2.7), so H, L, B are well defined |
| `pderiv` | exponent cast | | constant function of the exponent; formal partial is correct |

I found no junk that the hypotheses fail to exclude. In particular, no statement is evaluated at a point where
k ≤ 0, n = 0 or ω = 0.

---

## 5. Quantifiers

**Outer structure.** Two independent `∃ d`, so W₁ and W₂ use different configurations. W₂ has an inner
`∃ A ω l₀ U V`, discussed in §3.

**Π.**
- ∀ S runs over all nonempty open subintervals of J; for J = ℝ, RegularOn(S) adds nothing beyond S being open.
- ∀ a A ω l₀ U V: l₀, U, V appear only in hypotheses, which is harmless.
- ∀ t: harmless because the expansion is unique (§2.7).
- The conclusion is a pair of implications keyed on a ∈ {1, 2}.
- The a = 4/3 branch of HasLowerWaveOn can never fire inside Π, because HasConicOn needs a ∈ {1, 2}.

**The other definitions.**
- `CompatibleOn`: ∃ p h is inside branch (ii) only.
- `ParticularThrough`: ∀ over slots with j ≤ r.
- `MovesOn`: ∃ two points.
- `ConstantOn`: one triple of constants for the whole set.

---

## 6. Consistency and nonvacuity

**Checked by hand.**
- W₁: RegularOn, CompatibleOn, Riccati and Π (vacuously).
- W₂: RegularOn and compatibility of the conic, the oscillation speeds and the mode support with CompatibleOn
  (h = 2 kills exactly the modes that HasLowerWaveOn a = 1 also kills); Riccati; MovesOn and ¬ConstantOn.

**Not checked by hand.** These are heavy symbolic computations through the order-5 recursion:
- W₁: the ten algebraic P6 equations have a real solution with pp = 1 and j₂j₄ ≠ 0. There are about 23 free
  constants against 10 equations, so this is plausible.
- W₂: P5 holds, the three expansions exist (in particular no odd powers of k survive), and H or L is nonzero.

The mechanical phase must confirm that `PressureP5Rigidity_witness` has a proof without `sorry`.

**Triviality.** W₁ ∧ W₂ is not trivially true or false: it is a substantive computational claim. Regarding Π itself:
- W₂ shows Π can fail, so Π is not trivially true, under RegularOn ∧ CompatibleOn ∧ P5.
- W₁ shows Π can hold, but **only vacuously**.
- No configuration in the witness satisfies Π non-vacuously.

---

## 7. Points to carry into the comparison phase

1. **W₁'s conclusion part is vacuous.** Π holds because k is constant: the excluded A = 1 endpoint. P5 is a conjunct
   of P6. So W₁ tests satisfiability of the hypotheses only. Check whether the brief or source wants the conclusion
   witnessed non-vacuously, e.g. a conic configuration satisfying P6 together with Π.
2. **W₂ does not satisfy ParticularThrough 4** ((2,2) ≠ 0), says nothing about P6, and has pp = 0 where W₁ has pp = 1.
   It shows RegularOn ∧ CompatibleOn ∧ P5 ⊬ Π. Check against the main statement which hypothesis (presumably P6) W₂
   is meant to show is needed, and whether W₂ really sits in the main theorem's setting minus that one hypothesis.
3. **The pivot column is never tested.** P4, P5 and P6 never require C_{m,1} = 0; this relies on the free term. Check
   that the source's P_N omits the pivot column in the same way, and that f_m's normalisation (m+1)/(m(m−1)nk)
   matches the source.
4. **Normalisations in `strength`.** The linear part is exactly u (coefficient 1, no v term), and `CompatibleOn`
   imposes b_{0,3} = 0. Compare with the source.
5. **Expansion normalisation.** The factor is k^{20}, the second basis function is η = −kk′/ω, and the coefficient
   indices are 8, 10, 11, 12 and 14, with q (not p) for C_{5,3} in L. The exact rational coefficients of L and B
   (2, 4/3, 4, 8/3(3A²+1), 5A²+1) must be compared verbatim with the source.
6. **Conic constraints.** HasConicOn allows a ∈ {1, 2} only. HasConicTypeOn (with 4/3) and the 4/3 branch of
   HasLowerWaveOn exist but are unreachable or unused here. Check that the source's Π concerns only a = 1 and a = 2.
7. **Conic parametrisation.** k² = A + √(A²−1) cos(2ω(l−l₀)), σ = k′/(kω), τ = I₂ + (1−a)Aω − ω/k², n = aω. These
   agree with the Riccati equation for each a (checked above); compare the signs and the factor 2 in the cosine with
   the source.
8. **Redundant conjuncts in W₂.** MovesOn, ¬ConstantOn and Nonempty FifthSlots are redundant but harmless.
