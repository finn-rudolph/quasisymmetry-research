# M312 · Proof of `QS.CauchyKovalevskaya` (periodic scalar Cauchy–Kovalevskaya)

Statement: [`lean-pressure/QS/Lib/CauchyKovalevskaya.lean`](../../lean-pressure/QS/Lib/CauchyKovalevskaya.lean)
(X320, unchanged). The equation is

  uₜₜ = F(t, s, u, uₜ, uₛ, uₜₛ, uₛₛ), u(0,s) = g(s), uₜ(0,s) = h(s),

on the periodic cover. F is L-periodic in s. g and h are periodic and analytic. F is analytic at every
initial jet J(s) = ((0,s), g, (h, g'), (h', g'')). The theorem gives an analytic solution u on one strip
|t| < δ. That solution is L-periodic in s, unique as a germ at each initial point (0,s) among analytic
solutions defined only near that point, and unique on common strips.

Lean status: proved except for one named lemma, `CK.quasilinearLocal`. That lemma is the textbook
quasilinear first-order Cauchy–Kovalevskaya theorem, local about one point, for unknowns in a
finite-dimensional space (§4).

| Lean declaration | File | Status |
|---|---|---|
| `QS.CauchyKovalevskaya` | `CauchyKovalevskaya.lean` | proved from the lemmas below |
| `CK.periodicCauchyKovalevskaya` | `CauchyKovalevskayaGlue.lean` | proved (§2) |
| `CK.germUniqueness` | `CauchyKovalevskayaUnique.lean` | **proved**, no `sorry` (§1) |
| `CK.localExistence` | `CauchyKovalevskayaLocal.lean` | proved from `quasilinearLocal` (§3) |
| `CK.quasilinearLocal` | `CauchyKovalevskayaLocal.lean` | **open**, named `sorry` (§4) |

The `CK` definitions were moved verbatim into `CauchyKovalevskayaDefs.lean`.
`CauchyKovalevskaya.lean` imports that file publicly. Without the move, the proof modules would have
to import the file that states the theorem they prove, a circular import. Every downstream import
(`CauchyKovalevskayaCurve`, `CauchyKovalevskayaWitness`, `swarm/X320/fit.lean`) is unchanged and
still builds.

Notation: d₁ = ∂ₜ and d₂ = ∂ₛ are the `fderiv` directional derivatives of the statement. For an
analytic u, Dⁱu means d₁ iterated i times, and cᵢᵘ(r) = Dⁱu(0,r).

## 1. Germ uniqueness (`CK.germUniqueness`, proved)

**Claim.** Let F be analytic at J(s). Let u and v be analytic at (0,s), solve the equation near (0,s),
and have the data g, h on a neighbourhood of s. Then u = v near (0,s).

**Proof.**
1. **Shrinking.**
   - The jet of u on the initial line is the prescribed jet: jet u(0,s) = J(s) (`jet_initial`).
     Here uₛ(0,r) = g'(r), uₜₛ(0,r) = h'(r) and uₛₛ(0,s) = g''(s), because uₛ(0,·) = g' near s.
   - r ↦ jet u(0,r) is continuous, and F is analytic near J(s).
   - So one ball B = B((0,s),ρ) = (−ρ,ρ) × (s−ρ,s+ρ) carries all of the following: u and v analytic,
     both equations, both data on I = (s−ρ,s+ρ), and F analytic at jet u(0,r) for r ∈ I.
2. **Induction** (`step`). Claim: cᵢᵘ = cᵢᵛ on I for all i ≤ m+1.
   - **Base, m = 0:** the data.
   - **Step, m ≥ 1.** Fix r ∈ I and set φ(t) = jet u(t,r), ψ(t) = jet v(t,r).
   - Along the line t ↦ (t,r), Dⁱ is the i-th derivative of the restriction (`iteratedDeriv_row`),
     and d₂ commutes with Dⁱ on B (`d₂_iterate_d₁`, from the symmetric second derivative).
   - The components of jet u − jet v are u−v, uₜ−vₜ, uₛ−vₛ, uₜₛ−vₜₛ and uₛₛ−vₛₛ. Their time derivatives
     at (0,r) up to order m−1 are, respectively:
     - cᵢᵘ − cᵢᵛ and cᵢ₊₁ᵘ − cᵢ₊₁ᵛ, which vanish by the hypothesis;
     - (cᵢᵘ − cᵢᵛ)′, (cᵢ₊₁ᵘ − cᵢ₊₁ᵛ)′ and (cᵢᵘ − cᵢᵛ)″, which vanish because the cᵢ agree on the
       open interval I (`d₂_line_congr`).
   - Each component is analytic in t. Vanishing of its Taylor coefficients below m gives a bound
     O(tᵐ) (`isBigO_pow_of_iteratedDeriv`, through Mathlib's `analyticOrderAt`). So φ − ψ = O(tᵐ).
   - F is C¹, hence Lipschitz, near φ(0) = ψ(0). So F∘φ − F∘ψ = O(tᵐ) (`comp_isBigO`).
   - By the equation this is t ↦ uₜₜ(t,r) − vₜₜ(t,r), an analytic function. By
     `iteratedDeriv_of_isBigO_pow` (analytic order with `isTheta_pow_sub`), its Taylor coefficients
     below m vanish.
   - The one of order m−1 is cₘ₊₁ᵘ(r) − cₘ₊₁ᵛ(r).
3. **Conclusion.** For r ∈ I, t ↦ u(t,r) − v(t,r) is analytic on (−ρ,ρ) with all derivatives zero at
   t = 0. So its analytic order is ⊤, it vanishes near 0, and by the identity theorem it vanishes on
   (−ρ,ρ). Hence u = v on B. ∎

F is used only through C¹ near the initial jets. So germ uniqueness holds for F that is merely C¹
there, given analytic u and v.

## 2. Periodic assembly (`CK.periodicCauchyKovalevskaya`, proved)

1. **Uniform local solutions** (`uniformLocal`).
   - Local existence at s₀ gives sizes ε(s₀), η(s₀).
   - Cover [0,L] by the intervals (s₀ − η(s₀)/2, s₀ + η(s₀)/2) and take a finite subcover T.
   - Set ε* = min_T ε and η* = min_T η/2.
   - For any s, write s − kL ∈ [0,L] with k = ⌊s/L⌋, and pick s₀ ∈ T covering s − kL.
   - Translate the solution at s₀ by kL. It is a solution because F, g and h are L-periodic
     (`shift_solves`). Its box about s has sizes ε*, η*.
2. **Gluing** (`glue`).
   - With V_s the chosen local solution about s, put u(t,s) = V_s(t,s).
   - For |s − s'| < η*, the boxes about s and s' meet in a convex set containing (0,s').
   - Both solutions are germ solutions at s'. By §1 they agree near (0,s'), and by the identity theorem
     on the whole overlap.
   - So u = V_{s₀} near each (t₀,s₀) of the strip |t| < ε*. Hence u is analytic, solves the equation
     (the jet and uₜₜ are local), and has the data.
3. **Uniqueness.**
   - Clause (iii) is §1 applied to u.
   - For clause (iv): strip δ ∩ strip ε is convex, and both solutions agree near (0,0) by (iii); the
     identity theorem then gives agreement on all of it.
4. **Periodicity.** u(t, s+L) is a solution on the same strip (`shift_solves` with k = −1). By (iv)
   it equals u.

This is the docstring's argument. The one change: u is defined pointwise by local solutions of
uniform size, not by finitely many rectangles and their translates.

## 3. Second order to quasilinear first order (`CK.localExistence` from `CK.quasilinearLocal`, proved)

1. **The system.** Take six unknowns V = (u, p, q, a, b, c), meant as (u, uₛ, uₜ, uₛₛ, uₜₛ, uₜₜ), and
   put Φ = ((t,s), u, (q, p), (b, a)) ∈ Args. Solve

     uₜ = q,  pₜ = b,  qₜ = c,  aₜ = bₛ,  bₜ = cₛ,  cₜ = DF(Φ)((1,0), q, (c, b), (cₛ, bₛ)),

   with V(0,·) = (g, g', h, g'', h', F(J(·))).
   - The last equation is ∂ₜ of uₜₜ = F(Φ), with uₜ, uₜₜ, uₛₜ, uₜₜₛ and uₜₛₛ replaced by q, c, b, cₛ
     and bₛ.
   - The system is affine in Vₛ, because DF(Φ) is linear.
   - G is analytic at the initial point: projections, plus x ↦ DF(Φ(x)) applied to an affine
     expression. Φ sends the initial point to J(s₀), where F is analytic, and evaluation is a bounded
     bilinear map.
2. **Shrinking.**
   - DF is meaningful along the solution only where F is differentiable at Φ. Otherwise `fderiv`
     returns the junk value 0.
   - So pass to a box B′ ⊂ B about (0,s₀) on which F is analytic at Ψ(q) = Φ(q, V(q)).
   - This box exists because Ψ is continuous and Ψ(0,s₀) = J(s₀).
3. **Four defects, each with zero time derivative** (helper `eq_initial`: a function whose d₁ vanishes
   on the box equals its value at t = 0). The order matters:
   - **b − qₛ:** (b − qₛ)ₜ = cₛ − (qₜ)ₛ = cₛ − cₛ = 0. Initially it is h' − h' = 0.
   - **p − uₛ:** (p − uₛ)ₜ = b − (uₜ)ₛ = b − qₛ = 0. Initially it is g' − g' = 0.
   - **a − pₛ:** (a − pₛ)ₜ = bₛ − (pₜ)ₛ = bₛ − bₛ = 0. Initially it is g'' − g'' = 0.
   - **c − F(Ψ):** by the chain rule,
     (F∘Ψ)ₜ = DF(Ψ)((1,0), uₜ, (qₜ, pₜ), (bₜ, aₜ)) = DF(Ψ)((1,0), q, (c, b), (cₛ, bₛ)) = cₜ.
     Initially c(0,r) = F(J(r)) = F(Ψ(0,r)).
   Mixed partials commute by `d₂_d₁`.
4. **Conclusion.** On B′, jet u = (q, u, (q, p), (qₛ, pₛ)) = (q, u, (q, p), (b, a)) = Ψ, and
   uₜₜ = qₜ = c = F(Ψ) = F(jet u). The data are u(0,·) = g and uₜ(0,·) = q(0,·) = h.

No uniqueness theorem is used, only constancy along t. An earlier commit (`0d965f8`) reduced instead
to fully nonlinear first-order CK for (u, uₛ, uₜ), the form in X320's docstring. The quasilinear
kernel is strictly weaker, and it is the form that the majorant proof treats directly.

## 4. Quasilinear first-order Cauchy–Kovalevskaya (`CK.quasilinearLocal`, open)

**Statement.**
- E is a finite-dimensional real normed space, V₀ : ℝ → E is analytic at s₀, and
  G : (ℝ×ℝ) × E × E → E is analytic at ((0,s₀), V₀(s₀), V₀'(s₀)).
- G is affine in its last argument: G(x,v,w + c·w') = G(x,v,w) + c·(G(x,v,w') − G(x,v,0)).
- Then some ε, η > 0 and an analytic V on (−ε,ε) × (s₀−η, s₀+η) satisfy Vₜ = G(t, s, V, Vₛ) there,
  with V(0,·) = V₀.

The statement is true.
- By affinity, G(x,v,w) = A(x,v)w + B(x,v) with A(x,v) linear.
- A and B are analytic near the initial point: A(x,v)(δeᵢ) = G(x,v,w₀+δeᵢ) − G(x,v,w₀) for small δ.
- This is the standard quasilinear CK. Sources:
  - Evans, *PDE*, §4.6.3, Theorem 2;
  - Folland, *Introduction to PDE*, Theorem 1.25;
  - Dubrovin–Bertola, *Istituzioni di Fisica Matematica*, Modulo A (2019), §7, Theorem 7.3.

**Proof (majorants, as in Evans).**
1. **Normalization.** Take coordinates E ≅ ℝⁿ and s₀ = 0.
   - Put W = V − V₀(s). Then Wₜ = A(t,s,W+V₀)(Wₛ+V₀') + B(·), which is again quasilinear, with
     W(0,·) = 0.
   - Adding τ with τₜ = 1, τ(0) = 0 removes the t-dependence.
   - The result is U ∈ ℝ^{n+1} with Uₜ = Ã(s,U)Uₛ + b̃(s,U) and U(0,·) = 0, where Ã and b̃ are
     analytic at 0.
2. **Formal solution.** Write U = Σ u_{jk} tʲ sᵏ. Comparing coefficients gives
   (j+1)u_{j+1,k} = [tʲsᵏ](Ã Uₛ + b̃). The right side is a polynomial with nonnegative rational
   coefficients in the Taylor coefficients of Ã and b̃ and in the u_{il} with i ≤ j. So the series is
   unique.
3. **Majorant problem.**
   - Take M, r bounding |∂^αÃ|/α! and |∂^αb̃|/α! by M r^{−|α|}.
   - Then Ã* = b̃* = Mr/(r − s − ΣUᵢ) (all entries) majorize Ã and b̃.
   - The majorant problem has the explicit analytic solution Uᵢ* = (1/(2m))(r − s − √((r−s)² − 4mMrt)),
     with m = n+1. This is Evans' formula with one space variable.
   - Its coefficients are nonnegative and dominate |u_{jk}|, by induction on j.
4. **Conclusion.** The formal series converges near 0. Its sum is analytic and solves the system,
   because both sides have the same Taylor coefficients.

**For a Lean formalization.** The pinned Mathlib has no multivariable power-series construction of
this kind.
- **(a) Majorants:** double sequences ℕ×ℕ → ℝⁿ⁺¹ with the recursion as a definition, the explicit
  majorant series, and an analyticity lemma for summable double power series in ℝ×ℝ. For the last:
  build the FormalMultilinearSeries pₙ = Σ_{j+k=n} a_{jk} · (fst^{⊗j} ⊗ snd^{⊗k}) from
  `ContinuousMultilinearMap.mkPiAlgebra` composed with the projections. Its radius is at least r when
  Σ|a_{jk}| rʲ⁺ᵏ < ∞, which gives analyticity on the square (−r,r)².
- **(b) Nirenberg–Nishida:** an abstract CK in a scale of Banach spaces of bounded holomorphic
  functions on discs. Cauchy estimates are in Mathlib. It needs a complexification of the
  real-analytic coefficients, which Mathlib does not provide.

Route (a) seems shorter. The tools built here can be reused:
- line restrictions and analytic order (`iteratedDeriv_row`, `isBigO_pow_of_iteratedDeriv`, …);
- symmetry of mixed partials (`d₂_d₁`);
- "constant along t" (`eq_initial`);
- the defect pattern of §3.

Either route is a lane of several days.

## 5. Checks

All targets build with the cached Mathlib and the 4 GB cap (§ result.md):
- `QS.Lib.CauchyKovalevskaya`, `QS.Lib.CauchyKovalevskayaCurve` and `QS.Lib.CauchyKovalevskayaWitness`
  build, and `swarm/X320/fit.lean` typechecks.
- [`axioms.lean`](axioms.lean): `CK.germUniqueness` uses only `propext`, `Classical.choice` and
  `Quot.sound`. `QS.CauchyKovalevskaya`, `CK.periodicCauchyKovalevskaya` and `CK.localExistence` add
  `sorryAx`, through `CK.quasilinearLocal` only.
