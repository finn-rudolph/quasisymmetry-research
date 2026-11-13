# Lemma (C7): vacuum fields from the inhomogeneous Weierstrass representation are never quasisymmetric

## The class
ζ(x) is defined implicitly by N(ζ)·x = g(ζ), N(ζ) = (1 − ζ², i(1 + ζ²), 2ζ), g holomorphic (Baird–Wood: locally
every submersive harmonic morphism R³ → C has this form after a rotation). Then ∇ζ·∇ζ = 0 and Δζ = 0, so
χ = Im F(ζ) is harmonic for every holomorphic F, and B = ∇χ is a vacuum field. López (arXiv:2610.29921,
`refs/vacuum_closed_line_field.tex`) is F = log ζ, g = 2ζ² + 2iζ³; his configurations A–D are F = log ζ,
g = c₂ζ² + c₃ζ³ + c₄ζ⁴. Two free holomorphic functions (F, g).

**Lemma.** Let B = ∇ Im F(ζ) be of this class on a region filled by compact invariant tori. If B is
quasisymmetric in the weakest sense (for some choice of flux function ψ, the profile of |B| along the field
lines of one surface is the same up to a shift of χ; implied by the triple-product, two-term, Boozer and
symmetry-field forms, also with profile functions that vary from line to line as in C1's caveat), then
g(ζ) = c₀ + c₁ζ − c̄₀ζ² with c₁ real and F = k⁻¹ log ζ after a rotation: B = k⁻¹∇φ about the vertical axis through
(Re c₀, Im c₀, c₁/2). So the class contains no quasisymmetric field except the axisymmetric one.

Evidence: proof by hand below; all formulas of §1 checked to 1e-40 with mpmath on random Laurent polynomials g, and
the algebra of §4 exactly with sympy (`hm_class.py`, PASS).

## 1. Geometry of the class
The fibre ζ = const is the straight line x = x₀(ζ) + t n(ζ), with n(ζ) = (2Re ζ, 2Im ζ, |ζ|² − 1)/(1 + |ζ|²) and
x₀ = Re(g N̄)/(1 + |ζ|²)². With G = g − N·x, D = ∂_ζG, one has ∇ζ = N/D and

    D = E(ζ) + 2t,   E = g′ − 2ζ̄ g/(1 + |ζ|²),        |B|² = |F′|² (1 + |ζ|²)² / ((2t + Re E)² + (Im E)²).

(Im E is the twist of the line congruence.) B is orthogonal to the fibres. Along a field line ζ moves on a level
curve of u = Re F, and t + κ is conserved, dκ = n·dx₀ = −2Re(g dζ̄)/(1 + |ζ|²)² along the curve.
A field line in a compact set projects to a compact piece of a level curve of the harmonic function u, hence to a
closed level curve Γ_λ = {u = λ}, and must return to the same t: ∮_{Γ_λ} dκ = 0. So all field lines are closed,
labelled by (λ, β), β = t + κ, and parametrised by χ, with a common period T. Along the line (λ, β)

    |B|⁻² = a (β + A/2)² + a c²/4,     a = 4/(|F′|²(1+|ζ|²)²),  A = Re E − 2κ,  c = Im E     (functions of (λ, χ)),

a quadratic polynomial in β whose leading coefficient a(u, χ) is the conformal factor of the round metric of the
ζ-sphere in the conformal coordinate F = u + iχ: 4|dζ|²/(1+|ζ|²)² = a (du² + dχ²).

## 2. Consequence of weak quasisymmetry
Any ψ(λ, β) is a flux function. Weak QS: |B|⁻²(λ, β, χ) = w(ψ(λ,β), χ − χ₀(λ,β)). Fourier coefficients in χ:
P_n(λ,β) := â_n β² + 2b̂_n β + d̂_n = ŵ_n(ψ) e^{−2πi n χ₀/T}. Since P₀ = ŵ₀(ψ) depends on β (â₀ > 0), ψ is locally
a function of P₀, so |P_n|² and P_n^m/P_m^n are functions Θ(P₀) of P₀ alone.

*Leading-coefficient rule.* If Q(λ,β) is rational in β, Q ∼ q(λ)β^{2k} as β → ∞, and Q = Θ(P₀) on an open set,
then q(λ)/p(λ)^k is constant, where p is the leading coefficient of P₀. (For λ₁, λ₂ close, the identity
Q(λ₂, β) = Q(λ₁, β₁(P₀(λ₂, β))), β₁ a branch of the inverse of P₀(λ₁, ·), holds on an interval, hence along
analytic continuation to β → ∞; both branches have β₁² ∼ P₀/p(λ₁) and the leading power of Q is even.)

Applied to |P_n|² and P_n^m/P_m^n: |â_n|/â₀ and (â_n^m/â_m^n) â₀^{n−m} do not depend on λ, i.e.

    a(u, χ) = â₀(u) h(χ − χ₁(u))      with a fixed T-periodic h > 0 of mean 1.

## 3. The Liouville equation forces F = k⁻¹ log ζ
Curvature 1 means Δ ln a = −2a. With α = ln â₀(u), η = ln h(ξ), ξ = χ − χ₁(u):
α″ + (1 + χ₁′²)η″ − χ₁″η′ = −2e^α e^η. Its ξ-average is α″ = −2e^α; the difference, multiplied by η′ and averaged,
gives χ₁″⟨η′²⟩ = 0. Where χ₁″ ≠ 0 this is η′ ≡ 0. Where χ₁″ = 0 on an interval, (1+χ₁′²)η″ = −2e^{α(u)}(e^η − 1) with
η independent of u forces η ≡ 0 or e^α constant, and the latter contradicts α″ = −2e^α. So h ≡ 1: the round metric is
a(u)(du² + dχ²) with ∂_χ a Killing field, i.e. a rotation field of the sphere. Its orbits, the level curves of u, are
circles of latitude about some axis; after rotating that axis to the vertical, F = k⁻¹ log ζ + const.
(The class is rotation invariant: a rotation of x acts on ζ by a Möbius rotation and on g by a multiplier.)

## 4. F = log ζ: only translations
Now ζ = √λ e^{iφ}, χ = φ, a = 4λ/(1+λ)², g = Σ_j c_j ζ^j (Laurent series on the annulus), c₁ real (closed lines),
κ = 2λ(1+λ)⁻² Re Σ_{j≠1} c_j ζ^{j−1}/(j−1). With s = 2β + Â₀, P₀ = (a/4)(s² + q(λ)) and for n ≠ 0
P_n = (a/4)(2Â_n s + …), where the n-th Fourier coefficient of A is

    Â_n = [c_{n+1} λ^{n/2} p_n(λ) − c̄_{1−n} λ^{−n/2} p_{−n}(λ)] / (2n(1+λ)²),   p_m = m(m+1) + (2m²−4)λ + m(m−1)λ².

The leading-coefficient rule for |P_n|² (k = 1) gives 4λ|Â_n|²/(1+λ)² = K_n, a polynomial identity in λ:
|c_{n+1}λⁿp_n − c̄_{1−n}p_{−n}|² = K_n n² (1+λ)⁶ λ^{n−1}.
For |n| ≥ 2 the coefficients of λ^{2n+4} and λ⁰ are n²(n−1)²|c_{n+1}|² and n²(n−1)²|c_{1−n}|², outside the range of
the right side: c_{n+1} = c_{1−n} = 0. For n = 1 the identity is 4λ²(1−λ)²|c₂ + c̄₀|² = K₁(1+λ)⁶: K₁ = 0, c₂ = −c̄₀.
Hence g = c₀ + c₁ζ − c̄₀ζ² = N(ζ)·x* with x* = (Re c₀, Im c₀, c₁/2): ζ is the stereographic coordinate of the
direction of x − x*, and B = ∇ arg ζ = ∇φ. ∎

## Remarks
- López's own surfaces and "any other surfaces" for his cubic were already excluded numerically
  (`src/test_vacuum_closed_line_qs.py`); this lemma covers every (F, g), including the knotted-axis ι = 3 example.
- The Sengupta et al. fields (Whittaker/Bergman integrals over an algebraic curve) are sums of two such building
  blocks and are not covered; they were excluded numerically (`vns_test2.py`, `vns_scan.py`).
