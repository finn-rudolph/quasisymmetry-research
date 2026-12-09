Wed  9 Dec 18:13:55 EST 2026 (written before reading the lane's English text, brief, report, register rows or
`lean/statements/*.md`; read: the blind packet `review/blind/` of `QS/Statements/GenuineRows.lean` and Mathlib only)

# Blind back-translation of `QS.GenuineRows` (M175 careful referee)

Packet: `lean/check.sh blind QS/Statements/GenuineRows.lean -o swarm/M175/review/blind/` at fed9047 (15 project
files). The generated rows were decoded from the packet by a script of mine
(`/tmp/.../scripts/decode_rows.py`, not committed; result reproduced in §4).

## 1. The definitions, unfolded

Notation: E3 = Euclidean ℝ³ (`EuclideanSpace ℝ (Fin 3)`, 2-norm); `cross`, `curl`, `divergence` the standard ones
(checked against `crossProduct` and `partialDeriv F x j i = ∂_j F_i`).

- **Field functions.** F = |B|², G = dF(B) = B·∇F, H = dG(B) = B·∇G, W = (∇F × ∇G)·B (all through `fderiv`,
  `gradient`).
- **`tube σ e₁ e₂ s y`** = σ(s) + y₁ e₁(s) + y₂ e₂(s): the point of the plane through σ(s) spanned by e₁(s), e₂(s).
  No s-dependence enters the fibre derivatives.
- **`taylorCoeff g a b`** for g : ℝ² → ℝ: with ∂ᵢ = iterated Fréchet partials at 0,
  Σ_{p₁+p₂=a, q₁+q₂=b} C(a,p₂) C(b,q₂) (−i)^{p₂} i^{q₂} ∂₁^{p₁+q₁} ∂₂^{p₂+q₂} g(0) / (2^{a+b} a! b!)
  = ∂_z^a ∂_{z̄}^b g(0) / (a! b!), with ∂_z = (∂₁ − i∂₂)/2, ∂_{z̄} = (∂₁ + i∂₂)/2: the coefficient of z^a z̄^b in the
  Taylor expansion of g at 0 in z = y₁ + i y₂ (checked on g = y₁ → c₁₀ = 1/2, g = y₂ → c₁₀ = −i/2). For real g,
  c_{ba} = conj c_{ab}.
- **`fibreCoeff f σ e₁ e₂ s a b`** = that coefficient for y ↦ f(σ(s) + y₁e₁(s) + y₂e₂(s)). Write f_{ab}(s).
- **`multipole χ … n s`** = 2 χ_{0n}(s) (not used by `GenuineRows`).
- **`IsVacuumArc N B σ I`**: N open; B C^∞ on N; curl B = 0 and div B = 0 on N; σ(I) ⊆ N; and `IsAxisArc σ B σ I`:
  σ(s) ∈ range σ (vacuous, the curve is passed as its own γ), σ'(s) = B(σ(s)) (HasDerivAt), |B(σ(s))| = 1, for
  s ∈ I. So σ is a field line of a vacuum field on which |B| = 1, parametrised by arc length.
- **`IsBishopFrameOn σ e₁ e₂ I`**: on I, |σ'| = 1, T = σ' differentiable, |e₁| = 1, T·e₁ = 0, e₂ = T × e₁ (so
  (T, e₁, e₂) is a positive orthonormal frame), e₁' = −(T'·e₁) T, e₂' = −(T'·e₂) T: a rotation-minimising
  (parallel) frame, unique up to a constant rotation.
- **`complexCurvature`** κ(s) = T'·e₁ + i T'·e₂: the curvature vector T' as a complex number in the frame, same
  orientation as z.
- **`quadrupole`** Q(s) = [(⟨DB e₁,e₁⟩ − ⟨DB e₂,e₂⟩) + i(⟨DB e₁,e₂⟩ + ⟨DB e₂,e₁⟩)]/4 at σ(s). For B = ∇φ this is
  (φ₁₁ − φ₂₂ + 2iφ₁₂)/4 = ∂_{z̄}²φ, i.e. 2 × (coefficient of z̄² of φ in the fibre).
- **`axisG`** g(s) = κ'(s) + 2 κ̄(s) Q(s).
- **`IsFormalProfile h w`**: h, w : ℝ² → ℝ are C^∞ at (1,0) (Mathlib: C^n on a neighbourhood for every finite n),
  w(1,0) ≠ 0, and every partial derivative ∂_F^i ∂_G^j at (1,0) of the defect
  h_G − G ℓ_F − h ℓ_G vanishes, where ℓ = log(w / w(1,0)) (`partialFG f i j p` = iterated Fréchet derivative applied
  to i copies of (1,0) then j copies of (0,1) = ∂_F^i ∂_G^j f(p) for f C^{i+j} near p). So the Taylor series of
  h, w at (1,0) satisfy h_G = G ℓ_F + h ℓ_G formally; nothing pointwise off (1,0).
- **residuals** R_H = H − h(F,G), R_W = W − w(F,G) (functions on E3).
- **`IsLevel n … I`**: for all s ∈ I, (R_H)_{ab}(s) = 0 for a + b ≤ n − 1 and (R_W)_{ab}(s) = 0 for a + b ≤ n − 2.
  Level 2: R_H to degree 1 and R_W at degree 0; level 3 adds R_H at degree 2 and R_W at degree 1; level 4 adds
  R_H degree 3, R_W degree 2; level 5 adds R_H degree 4, R_W degree 3.
- **`profileConstants h w`** (complex): h_F, h_FF, h_FFF, h_FFFF, ℓ_F, ℓ_G, ℓ_FF, ℓ_FG, ℓ_GG, ℓ_FFF, ℓ_FFG, ℓ_FGG,
  ℓ_GGG at (1,0), and dl = −i w(1,0)/2 (dl is not read by `jetVal`, so w(1,0) does not enter any row).
- **`axisJets … s`**: variable 0 = i, 1 = κ, 2 = κ̄, 3 = κ⁻¹, 4 = κ̄⁻¹, 5 = g, 6 = ḡ, 7–19 the constants above in
  that order, 20 + 2j = Q^{(j)}(s), 21 + 2j = conj Q^{(j)}(s) (`iteratedDeriv j`).
- **`rowAt p den …`** = (Σ c · Π xᵢ^{dᵢ}) / den, monomials base-256 encoded; dens 2, 1, 24, 8, 8, 32 (all ≠ 0).

## 2. The statement in plain mathematics

For every open N ⊆ ℝ³, every B: N → ℝ³ smooth, curl-free and divergence-free, every σ that on the open interval
I = (a,b) is an arc-length field line of B with |B| = 1 inside N, every Bishop frame (e₁,e₂) along σ|I, every pair of
profiles (h,w) C^∞ at (1,0) with w(1,0) ≠ 0 whose Taylor series satisfy h_G = Gℓ_F + hℓ_G, and if κ ≠ 0 on I:

1. if level 2 holds on I, then level 3 holds on I ⟺ on I: W-residual coefficient (R_W)₀₁ ≡ 0 and C3 ≡ 0;
2. if level 3 holds, then level 4 ⟺ (R_W)₀₂ ≡ 0, W11 ≡ 0, H03 ≡ 0;
3. if level 4 holds, then level 5 ⟺ (R_W)₀₃ ≡ 0, W12 ≡ 0, W21 ≡ 0, H22 ≡ 0;

where C3, W11, H03, W12, W21, H22 are fixed polynomials with rational coefficients in i, κ, κ̄, κ⁻¹, κ̄⁻¹, g, ḡ,
Q^{(j)}, Q̄^{(j)} (j ≤ 5) and the profile constants, evaluated at s.

Reading: at each level n → n+1, the new conditions (R_H of degree n, R_W of degree n−1) are, given the lower levels
on the whole interval, equivalent to the single raw condition (R_W)_{0,n−1} = 0 plus the listed rows. Counting real
conditions: level 3 replaces 5 (H₂₀ complex, H₁₁ real, W₀₁ complex) by 3; level 4 replaces 7 by 5; level 5 replaces
9 by 5 (W21 is redundant, see §4).

## 3. Junk values

- `fderiv`/`gradient` of F, G: B is C^∞ on the open N, so F, G, H, W are C^∞ on N and all fibre derivatives are
  taken at σ(s) ∈ N, locally. No junk.
- h(F,G), w(F,G): h, w are only C^∞ *at* (1,0); along the arc F = 1 (|B| = 1) and G = d/ds F(σ(s)) = 0 (σ' = B∘σ,
  I open), so (F,G)(σ(s)) = (1,0) and the composites are C^n near σ(s) for every n. No junk.
- ℓ = Real.log(w/w(1,0)): w(1,0) ≠ 0 and w is continuous at (1,0), so the ratio is > 0 near (1,0); log is genuine
  there and the derivatives at (1,0) only see the germ. No junk.
- `iteratedDeriv j quadrupole`, `deriv complexCurvature`, `deriv (deriv σ)`: σ' = B∘σ on I gives σ ∈ C^∞(I) by
  bootstrapping; e₁' = −(T'·e₁)T with T' ∈ C^∞(I) gives e₁, e₂ ∈ C^∞(I); so Q, κ, g ∈ C^∞(I) and the derivatives at
  s ∈ I (open) are the true ones. No junk.
- κ⁻¹, κ̄⁻¹: excluded by the hypothesis κ ≠ 0 on I.
- Division by `den`: all dens are positive naturals.
- a ≥ b (I = ∅): every part is vacuously true; harmless.
- `IsAxisArc.mem_range` with γ = σ is vacuous (harmless; σ(I) ⊆ N is required separately).

## 4. Facts about the rows (decoded from the blind data)

- C3 (den 2, 35 terms) uses κ, κ̄, Q, Q', Q'', Q̄, Q̄', Q̄'', g, ḡ, h_F, h_FF, ℓ_F, ℓ_G; it contains
  |κ|⁴(5h_F − h_FF) among its terms. No κ⁻¹.
- W11 (den 1) uses Q up to Q''' and h_F, ℓ up to order 2; H03 (den 24) Q up to Q⁽⁴⁾, h up to h_FFF, ℓ up to order 2;
  W12/W21 (den 8) Q up to Q⁽⁵⁾, ℓ up to order 3; H22 (den 32) everything incl. h_FFFF and ℓ to order 3.
- Under the conjugation κ ↔ κ̄, κ⁻¹ ↔ κ̄⁻¹, g ↔ ḡ, Q^{(j)} ↔ Q̄^{(j)}, i ↦ −i (constants real): C3, W11, H22 are
  self-conjugate (real-valued), W21 = conj(W12), H30 = conj(H03), H21 = conj(H12) exactly. So the conjunct
  "W12 = 0 ∧ W21 = 0" is the single complex condition W12 = 0 written twice: harmless redundancy.
- No row contains g', κ', κ'', or a multipole beyond Q (no sextupole/octupole variable), and no w(1,0). So each row is
  the residual coefficient *after* lower-level conditions have been used to eliminate g' and the higher multipoles
  (the files also contain rows `w0` = 2i(κḡ − κ̄g) = 4 Im(κ̄g), `sextupole`, `octupole`, H12, H21, H30 not used by
  this statement; `w0` looks like W on the axis, `sextupole`/`octupole` like the multipoles solved from
  (R_W)₀₁ = 0, (R_W)₀₂ = 0). This is consistent with the raw conditions (R_W)_{0,n−1} being kept: they fix the next
  multipole.

## 5. Can the hypotheses be met; trivially true or false?

- Hypotheses: an exactly quasisymmetric vacuum field with a curved helical axis (helical symmetry, a helical harmonic
  so that G ≢ 0 and W ≠ 0 on the axis) has (F,G) as coordinates of the 2-d orbit space near the axis, so analytic h,
  w exist with all levels holding, and κ is a nonzero constant. So every premise of each conjunct can hold; whether
  the formal relation then holds is itself a theorem (it should, if the relation is the right one). The field
  B = α e_z + (β/r) e_θ has G ≡ 0, W ≡ 0 and is excluded by w(1,0) ≠ 0 (good: it would make the profile
  ill-defined).
- Not trivially true: the RHS of each ↔ is a nontrivial ODE system in s; both directions carry content. Not
  trivially false: the ↔ with LHS/RHS both true on exact QS fields is the expected case.
- Content of the backward directions: e.g. at level 3, (R_H)₂₀ ≡ 0 must follow from level 2, (R_W)₀₁ ≡ 0 and the
  single real row C3 ≡ 0. If any derivation step divided by a quantity other than κ, w(1,0) (e.g. Q, g, or a
  combination), a hypothesis would be missing. The rows have only κ⁻¹, κ̄⁻¹ as inverses, a good sign; I cannot tell
  blind whether the backward direction needed more.

## 6. Points to compare with the source

1. The levels count R_H to degree n−1 and R_W to degree n−2: compare with the source's level indexing.
2. The source's "genuine" condition at each level: raw (R_W)_{0,n−1} plus rows; is the raw W condition the one the
   source keeps, or a row of its own?
3. W12 and W21 both listed (redundant): intended?
4. The profile relation h_G = Gℓ_F + hℓ_G, with ℓ = log(w/w(1,0)) (sign, which variable is G): check against source.
5. Q normalization (/4, ∂_{z̄}²φ) and g = κ' + 2κ̄Q, orientation e₂ = T × e₁, z = y₁ + i y₂: conventions must match
   the ones under which the rows were generated (the lane says it ran a convention check; rerun or inspect).
6. Whether the source states the equivalences for all s on an open interval (needed: the rows use s-derivatives of
   lower-level conditions, which an interval gives) or pointwise.
7. Whether the source assumes more (Q ≠ 0, w(1,0) sign, |κ| bounds, closed axis) for the backward directions.

---
Addendum after the blind step (18:25): the decoding script cited at the top is kept as `swarm/M175/review/decode_rows.py`
(same method, paths as arguments); its output on the blind data is `review/decode_rows.txt`.
