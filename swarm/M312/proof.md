# M312 · Proof of `QS.CauchyKovalevskaya` (periodic scalar Cauchy–Kovalevskaya)

Statement: [`lean-pressure/QS/Lib/CauchyKovalevskaya.lean`](../../lean-pressure/QS/Lib/CauchyKovalevskaya.lean)
(X320, unchanged). The equation is

  uₜₜ = F(t, s, u, uₜ, uₛ, uₜₛ, uₛₛ), u(0,s) = g(s), uₜ(0,s) = h(s),

on the periodic cover. F is L-periodic in s. g and h are periodic and analytic. F is analytic at every
initial jet J(s) = ((0,s), g, (h, g'), (h', g'')). The theorem gives an analytic solution u on one strip
|t| < δ. That solution is L-periodic in s, unique as a germ at each initial point (0,s) among analytic
solutions defined only near that point, and unique on common strips.

Lean status: proved except for one named lemma, `CK.firstOrderLocal`. That lemma is the textbook
first-order Cauchy–Kovalevskaya theorem for three unknowns, local about one point (§4).

| Lean declaration | File | Status |
|---|---|---|
| `QS.CauchyKovalevskaya` | `CauchyKovalevskaya.lean` | proved from the lemmas below |
| `CK.periodicCauchyKovalevskaya` | `CauchyKovalevskayaGlue.lean` | proved (§2) |
| `CK.germUniqueness` | `CauchyKovalevskayaUnique.lean` | **proved**, no `sorry` (§1) |
| `CK.localExistence` | `CauchyKovalevskayaLocal.lean` | proved from `firstOrderLocal` (§3) |
| `CK.firstOrderLocal` | `CauchyKovalevskayaLocal.lean` | **open**, named `sorry` (§4) |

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

## 3. Second order to first order (`CK.localExistence` from `CK.firstOrderLocal`, proved)

1. **The system.** Put V = (u, p, w) and V₀ = (g, g', h), and solve

     Vₜ = G(t, s, V, Vₛ) := (w, wₛ, F(t, s, u, (w, p), (wₛ, pₛ))).

   G is analytic at ((0,s₀), V₀(s₀), V₀'(s₀)): it is projections and F composed with a linear map that
   sends this point to J(s₀).
2. **Components.** The system reads uₜ = w, pₜ = wₛ and wₜ = F(t, s, u, w, p, wₛ, pₛ).
3. **Consistency** (`cons`). Put δ = p − uₛ.
   - Then δₜ = wₛ − (uₜ)ₛ = wₛ − wₛ = 0, by symmetry of mixed partials and uₜ = w on the open box.
   - At t = 0, δ = g' − g' = 0.
   - So δ ≡ 0: a zero derivative on an interval gives a constant (`IsOpen.is_const_of_deriv_eq_zero`).
4. **Conclusion.** Now uₛ = p and uₜ = w on the box, so jet u = (q, u, (w, p), (wₛ, pₛ)) and
   uₜₜ = wₜ = F(jet u). The data are u(0,·) = g and uₜ(0,·) = w(0,·) = h.

No uniqueness theorem is needed for the consistency, only constancy along t. This is the docstring's
"Theorem 7.3 applied to (u,uₛ,uₜ) with data (g,g',h)".

## 4. First-order Cauchy–Kovalevskaya (`CK.firstOrderLocal`, open)

**Statement.** Let V₀ : ℝ → ℝ³ be analytic at s₀, and G : (ℝ×ℝ) × ℝ³ × ℝ³ → ℝ³ analytic at
((0,s₀), V₀(s₀), V₀'(s₀)). Then some ε, η > 0 and an analytic V on (−ε,ε) × (s₀−η, s₀+η) satisfy
Vₜ = G(t, s, V, Vₛ) there, with V(0,·) = V₀ on (s₀−η, s₀+η).

This is the classical theorem in its standard form for fully nonlinear first-order systems in normal
form. Sources:
- Dubrovin–Bertola, *Istituzioni di Fisica Matematica*, Modulo A (2019), §7, Theorem 7.3 (X320's
  reference);
- Evans, *PDE*, §4.6.3, Theorem 2, for the quasilinear form;
- Folland, *Introduction to PDE*, Theorem 1.25.

**Proof (majorants).**
1. **Normalization.**
   - Take s₀ = 0 and W = V − V₀(s). Then Wₜ = G₁(t, s, W, Wₛ) with W(0,·) = 0 and G₁ analytic at 0.
   - **Quasilinearization:** put P = Wₛ. Then Wₜ = G₁(t,s,W,P) and
     Pₜ = ∂ₛG₁ + ∂_W G₁·P + ∂_P G₁·Pₛ, with W(0) = P(0) = 0.
   - The defect D = P − Wₛ solves the linear ODE Dₜ = ∂_W G₁·D in t with D(0) = 0, so D ≡ 0.
   - Adding τ with τₜ = 1, τ(0) = 0 removes the t-dependence.
   - The result is U = (W, P, τ) ∈ ℝ⁷ with Uₜ = A(s,U)Uₛ + b(s,U) and U(0,·) = 0, where A and b are
     analytic at 0.
2. **Formal solution.** Write U = Σ u_{jk} tʲ sᵏ. Comparing coefficients gives
   (j+1)u_{j+1,k} = [tʲsᵏ](A(s,U)Uₛ + b(s,U)). The right side is a polynomial with nonnegative rational
   coefficients in the Taylor coefficients of A and b and in the u_{il} with i ≤ j. So the series is
   unique.
3. **Majorant problem.**
   - Take M, r with |∂^α A|/α! ≤ M r^{−|α|} and |∂^α b|/α! ≤ M r^{−|α|}.
   - Then A* = b* = Mr/(r − s − ΣUᵢ) (all entries) majorize A and b.
   - The majorant problem Uₜ = A*Uₛ + b*, U(0) = 0, has the explicit analytic solution
     Uᵢ* = (1/(7·2))(r − s − √((r−s)² − 2·7·2·M r t)). This is Evans' formula with m = 7 and one
     space variable.
   - Its Taylor coefficients are nonnegative and dominate |u_{jk}|, by induction on j, using the
     positivity in step 2.
4. **Conclusion.** So Σ u_{jk} tʲ sᵏ converges on a bidisc. Its sum is analytic and solves the
   equation, because both sides have the same Taylor coefficients.

**For a Lean formalization.** Mathlib (pinned) has no multivariable power-series construction of this
kind. Two routes seem viable:
- **(a) Majorants:** double sequences ℕ×ℕ → ℝ⁷ with the recursion as a definition, the explicit
  majorant series, and an analyticity lemma for summable double power series in ℝ×ℝ.
- **(b) Nirenberg–Nishida:** an abstract CK in a scale of Banach spaces of bounded holomorphic
  functions on discs (Cauchy estimates are in Mathlib). It needs a complexification of the real-analytic
  G, which Mathlib does not provide directly.

Route (a) seems shorter. The pieces built here can be reused:
- the consistency argument of §3;
- the "constant along t" step;
- the line restrictions and analytic-order tools of §1.

Either route is a separate lane of several days, not a step of this one.

## 5. Checks

All targets build with the cached Mathlib and the 4 GB cap (§ result.md):
- `QS.Lib.CauchyKovalevskaya`, `QS.Lib.CauchyKovalevskayaCurve` and `QS.Lib.CauchyKovalevskayaWitness`
  build, and `swarm/X320/fit.lean` typechecks.
- [`axioms.lean`](axioms.lean): `CK.germUniqueness` uses only `propext`, `Classical.choice` and
  `Quot.sound`. `QS.CauchyKovalevskaya`, `CK.periodicCauchyKovalevskaya` and `CK.localExistence` add
  `sorryAx`, through `CK.firstOrderLocal` only.
