# X325 batch 1: blind back-translation of D1, D2 and 26C

Mon 21 Dec 06:01:46 EST 2026 (`date` when this file was written; the blind phase started at 05:33:12 EST).

Tree: `~/Code/mhd_wt/X325-rev1` at 29e70de. Read so far: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, the blind
packet `swarm/X325/review_batch1/blind/` (nine project files, comments removed) and Mathlib source. Nothing else: no
source, no lane notes, no statement page, and not yet `rules/COMMON.md` or `lean/README.md`.

Reviewed:

- D1 = `QS.PressureData.HasConicTypeOn` and D2 = `QS.PressureData.HasLowerWaveOn` (`QS/Defs/PressureConic.lean`);
- 26C = `QS.ThirdSpeedExclusion` (`QS/Statements/ThirdSpeedExclusion.lean`), a `def … : Prop`.

Summary of the blind reading:

- 26C says: a regular arc of conic type with `n = (4/3) ω`, with `j₂ = 0`, whose transported modes of order ≤ 3
  all vanish except a nonzero (3,3) pair, cannot satisfy the row system P5 on the whole arc.
- No junk value survives the hypotheses of 26C. D1 and D2 taken alone do admit junk (section 8).
- The hypotheses can be met, for every `A > 1`, `ω ≠ 0`, `l₀`, `(U,V) ≠ 0`. The statement is neither vacuous nor
  visibly false. Its truth is a real computation (section 9).
- Two hypotheses look logically redundant, which is harmless: `IsPreconnected J` (proved redundant below) and
  `0 < U² + V²` (redundant on the evidence of my own computation, section 9.4).

## 1. Mathlib conventions that matter here

- `deriv f l` is the ordinary derivative of `f : ℝ → ℝ` at `l`, and it is `0` when `f` is not differentiable at `l`
  (`deriv_zero_of_not_differentiableAt`). It is the derivative on all of ℝ, not within `J`.
- `ContDiffOn ℝ ∞ f J`: here `∞` is `((⊤ : ℕ∞) : WithTop ℕ∞)`, so this is "C^∞ on `J`", not analytic. For open `J`
  it gives differentiability at every point of `J`, so on `J` the junk branch of `deriv` is never taken, also for
  iterated derivatives.
- In ℝ: `x / 0 = 0`, `0⁻¹ = 0`, `Real.sqrt x = 0` for `x ≤ 0`. In ℕ: subtraction is truncated, `/` is floor division.
- `IsPreconnected J` for `J ⊆ ℝ` means `J` is an interval (possibly empty, any endpoints)
  (`isPreconnected_iff_ordConnected`).
- `MvPolynomial (Fin 2) (ℝ → ℝ)`: polynomials in two variables whose coefficients are arbitrary functions ℝ → ℝ, with
  the pointwise ring structure. `pderiv i` is the formal partial derivative, coefficients treated as constants.
  `homogeneousComponent m` keeps the monomials of total degree `m`.

## 2. The data (`PressureProfiles`, `PressureData`, `TransportPairs`)

A `PressureData` `d` consists of

- real constants ("profiles"): `b_{ij}` for all `i, j ∈ ℕ`, and `g, n, I₂, I₄, I₆, j₂, j₄, pp, pp2, pp4`;
- three functions `k, τ, σ : ℝ → ℝ`;
- mode functions `a_{jm}, b_{jm} : ℝ → ℝ` for all `j, m ∈ ℕ` (`d.modes`). (The profile constants `b_{ij}` and the
  mode functions `b_{jm}` are different objects; below the modes always carry the argument `l` or the word "mode".)

Derived: `kSq = k²`, `x = −n σ`, `pD = k′/k + x`, `Yc = τ − I₂ + n/k²` (the last three are not used by 26C).

A pair `(j, m)` is a **slot** if `1 ≤ m ≤ j` and `j ≡ m (mod 2)`. The slots with `j ≤ 4` are
(1,1), (2,2), (3,1), (3,3), (4,2), (4,4).

- `AbsentOn J j m`: `a_{jm}(l) = b_{jm}(l) = 0` for all `l ∈ J`.
- `OscillatesOn n J j m`: `a_{jm}` and `b_{jm}` are C^∞ on `J`, and for all `l ∈ J`:
  `a_{jm}′ = −m n b_{jm}`, `b_{jm}′ = m n a_{jm}`; that is `(a_{jm} + i b_{jm})′ = i m n (a_{jm} + i b_{jm})`.

`d.RegularOn J` means all of:

1. `J` is open;
2. `n ≠ 0`;
3. `k(l) > 0` for all `l ∈ J`;
4. `k, τ, σ` are C^∞ on `J`;
5. every slot `(j, m)` with `j ≤ 4` oscillates on `J` with rate `n`.

`d.RiccatiOn J`: for all `l ∈ J`, `2τ + k² σ′ + n (k⁻² + k² (1 + σ²)) = 2 I₂`.

## 3. D1: `HasConicTypeOn d J a A ω l₀`

For real `a, A, ω, l₀` it is the conjunction of

1. `a ∈ {1, 2, 4/3}` (real numbers);
2. `A > 1`;
3. `ω ≠ 0`;
4. `n = a ω`;
5. for every `l ∈ J`, with `θ(l) = 2ω(l − l₀)`:
   - `k(l)² = A + √(A² − 1) · cos θ(l)`;
   - `σ(l) = k′(l) / (k(l) ω)` (written `(deriv k l / k l) / ω`);
   - `τ(l) = I₂ + (1 − a) A ω − ω / k(l)²`.

Remarks.

- The packet also holds `HasConicOn` (`PressureArc.lean`), which is word for word the same with `a ∈ {1, 2}`. So
  `HasConicOn d J a A ω l₀ → HasConicTypeOn d J a A ω l₀`, and the converse holds when `a ≠ 4/3`. D1 adds exactly
  the third speed `a = 4/3`.
- Nothing in D1 says that `J` is open or that `k` is differentiable or positive. Item 5 forces
  `k² ≥ A − √(A²−1) > 0`, so `k ≠ 0` on `J`; the sign of `k` and the meaning of `k′` come from `RegularOn`.
- When `d.RegularOn J` also holds (so `k > 0` is smooth on the open `J`), item 5 is equivalent to
  `k = √(A + B cos θ)`, `σ = −B sin θ / (A + B cos θ)`, `τ = I₂ + (1−a)Aω − ω/(A + B cos θ)`, with `B = √(A²−1) > 0`.
  Then `x = −a k′/k`, `pD = (1−a) k′/k` and `Yc = (1−a) ω (A − 1/k²)`.
- Under `RegularOn` and D1 the Riccati equation holds identically on `J`, for every `a` (computed by hand:
  multiplying `2τ + k²σ′ + n(k⁻² + k²(1+σ²)) − 2I₂` by `k²/ω` gives a polynomial in `cos θ` that is identically `0`;
  confirmed in exact arithmetic).
- `k` is not constant on any nonempty open subset of `J` (`B > 0`, `ω ≠ 0`).
- `A` and `ω` are determined by the data on a nonempty open `J` (`ω = n/a`; `1, cos 2ωl, sin 2ωl` are independent);
  `l₀` is determined modulo `π/ω`.

## 4. D2: `HasLowerWaveOn d J a A ω U V`

For real `a, A, ω, U, V` put, as functions of `l`,

- `ξ = k² − A`,
- `η = −k k′ / ω`,

and for a pair `(j, m)` and functions `x, y` say that **(j,m) carries the wave (x, y)** if for all `l ∈ J`

`a_{jm}(l) = U x(l) − V y(l)` and `b_{jm}(l) = V x(l) + U y(l)`, i.e. `a_{jm} + i b_{jm} = (U + iV)(x + iy)`.

Then D2 is: the mode (1,1) is absent on `J`, and one of

- `a = 1`: (2,2) carries the wave `(ξ, η)`; (3,1) and (3,3) are absent on `J`;
- `a = 2`: (2,2) is absent; (3,1) carries the wave `(ξ, η)`; (3,3) is absent;
- `a = 4/3`: (2,2) and (3,1) are absent; (3,3) carries the wave `(ξ² − η², 2ξη)`, i.e.
  `a₃₃ + i b₃₃ = (U + iV)(ξ + iη)²`.

Remarks.

- `U, V` are constants: the same two reals for all `l ∈ J`.
- D2 is false when `a ∉ {1, 2, 4/3}`. It says nothing about the modes with `j ≥ 4`.
- D2 does not contain D1. Alone it does not require `ω ≠ 0` (for `ω = 0` the division gives `η = 0`), nor any
  relation between `k` and `A`, nor differentiability of `k` (where `k` is not differentiable, `η = 0`).
- With `RegularOn` and D1 for the same `a, A, ω` (and any `l₀`): `ξ = B cos θ` and `η = B sin θ`, so
  `ξ + iη = B e^{iθ}` with `B = √(A²−1)`, `θ = 2ω(l − l₀)`. The three waves are then
  - `a = 1`: `a₂₂ + i b₂₂ = (U+iV) B e^{2iω(l−l₀)}`;
  - `a = 2`: `a₃₁ + i b₃₁ = (U+iV) B e^{2iω(l−l₀)}`;
  - `a = 4/3`: `a₃₃ + i b₃₃ = (U+iV)(A²−1) e^{4iω(l−l₀)}`.
- These are consistent with `RegularOn`, which forces `(a_{jm} + i b_{jm})′ = i m n (a_{jm} + i b_{jm})`: the
  required rates are `2n = 2ω` (a = 1), `n = 2ω` (a = 2) and `3n = 4ω` (a = 4/3). Each matches, for either sign of
  `ω`. With the opposite sign of `η`, or with the conjugate wave, `RegularOn` would force `U = V = 0`; the sign in
  D2 is the consistent one.
- Consequently, for `RegularOn`, D1 and `J` an interval, the wave clause carries no information beyond naming the
  amplitude: on an interval every solution of the mode equation is `c e^{i m n l}`, and `(U, V) ↦ c` is a
  bijection ℝ² → ℂ. So "there are `U, V` with D2" is equivalent to "the slots of order `j ≤ 3` other than the
  resonant one are absent on `J`", and adding `U² + V² > 0` is equivalent to "the resonant pair is not absent"
  (equivalently: it vanishes nowhere on `J`).

## 5. The row system `Pressure.P5 d J`, unfolded

Notation. `𝓟` is the ring of polynomials in `u, v` with coefficients in functions of `l` (section 1). For `f ∈ 𝓟`:
`[f]_{ij}` is the coefficient of `u^i v^j` (a function of `l`), `f_(m)` the homogeneous part of degree `m`,
`f_{≤m} = Σ_{i≤m} f_(i)`, `∂_u, ∂_v` the formal partial derivatives, `q = u² + v²`, and

- `R f = u ∂_v f − v ∂_u f` (the angular derivative),
- `D f` = the derivative in `l` of every coefficient (`deriv`),
- `∫_v f` = the term-by-term antiderivative in `v`: `c u^i v^j ↦ c u^i v^{j+1}/(j+1)`.

A real number stands for the constant function, a function of `l` for the constant polynomial.

**Sources that depend only on the profiles** (coefficients are constants):

- `β = 1 + u + Σ_{2 ≤ i+j ≤ 5} b_{ij} u^i v^j` (`strength`);
- `inv = (Σ_{a=0}^{5} (−1)^a (a+1) (β−1)^a)_{≤5}`, the Taylor polynomial of degree 5 of `β⁻²` (`invStrengthSq`);
- `ang = I₂ + I₄ q + I₆ q²`, `spd = n + j₂ q + j₄ q²`, `slope = pp + pp2 q + pp4 q²`;
- `mean₂ f = ½([f]_{20} + [f]_{02})`, `mean₄ f = ⅛(3[f]_{40} + [f]_{22} + 3[f]_{04})` (angular means of the
  parts of degree 2 and 4, divided by `q` and `q²`);
- `combined`: `h₂ = 1 − (pp/2) q`; `μ₂ = mean₂(inv·h₂)`; `h₄ = h₂ + ¼(2 j₂ I₂ − pp2 − pp μ₂) q²`;
  `μ₄ = mean₄(inv·h₄)`; `G = h₄ + ⅙(2 j₂ I₄ + 4 j₄ I₂ − pp4 − pp μ₄ − pp2 μ₂) q³`;
- `Λ = (G − spd·q·ang)_{≤6}` (`longitudinal`); `ρ = (inv·G)_{≤5}` (`density`);
- `angularInverse f = −R f_(1) − ¼ R f_(2) − (1/9)(10 R + R³) f_(3) − (1/64)(20 R + R³) f_(4)`. (This inverts
  `R` on the parts of degree 1 to 4 that have zero angular mean, and kills the angular means.)
- `Π = ((1/n − (j₂/n²) q) · angularInverse(slope · (ρ − 1 − mean₂(ρ) q − mean₄(ρ) q²)))_{≤4}` (`particular`).

**The radial source** (depends on the modes): with `c_m + i s_m = (u + iv)^m` (`harmonic`),

`𝓡 = Π + Σ_{j=1}^{4} Σ_{1≤m≤j, m≡j (2)} q^{(j−m)/2} (a_{jm}(l) c_m + b_{jm}(l) s_m)` (`radial`).

Only the six slots with `j ≤ 4` enter.

**Shapes.** A `Triple` is `X = (N, L, T) ∈ 𝓟³`, with the componentwise dot product and the 3×3 determinant
`det(a, b, c) = (a × b)·c` in the order `(N, L, T)`.

- `X_u = ∂_u X`, `X_v = ∂_v X` componentwise;
- `X_l = (D N + k T − τ L, D L + τ N, 1 + D T − k N)`. (This is the `l`-derivative of
  `r₀(l) + N n + L b + T t` for a Frenet frame with `t′ = k n`, `n′ = −k t + τ b`, `b′ = −τ n`, `r₀′ = t`.)
- `W = X_l + spd · R X`;
- `P_u = W·X_u − ρ (u 𝓡 − v ang)`, `P_v = W·X_v − ρ (v 𝓡 + u ang)`;
- `euler = u P_u + v P_v`; `longResidual = W·X_l − ρ Λ`; `jacResidual = det(X_u, X_v, X_l) − ρ`;
- `terminal_m(X) = (1/(m+1)) (∂_u P_v − ∂_v P_u)_(m−1)`; `column_{m,i}(X) = [terminal_m(X)]_{m−1−i, i}`.

The recursion (`shape`): `X₀ = 0`, `X₁ = (u/k, k(σ u + v), 0)`, and for `m ≥ 2`, `X_m = advance_m(X_{m−1})`, where
`advance_m(X)` is computed in four steps:

1. `t = (1/m) euler(X)_(m)`; `Y = (N, L, T − t)`;
2. `a = (1/(2k)) longResidual(Y)_(m)`; `Z = (N + a, L, T − t)`;
3. `b = k ∫_v jacResidual(Z)_(m−1)`; `Y′ = (N + a, L − b, T − t)` (this is `beforeFree`);
4. `f(l) = (m+1) column_{m,1}(Y′)(l) / (m (m−1) n k(l))` (`free`); `advance_m(X) = (N + a, L − b + f u^m, T − t)`.

`X_m` has degree ≤ `m` in `(u, v)`.

**Rows.** `C_{m,i} = column_{m,i}(X_m)` and `Q_m = (m−1) n C_{m,0}` (functions of `l`).

- `P4 d J`: Riccati on `J`, and for all `l ∈ J`: `Q₂ = 0`, `C_{3,2} = 0`, `Q₃ = 0`.
- `P5 d J`: `P4 d J`, and for all `l ∈ J`: `C_{4,2} = 0`, `C_{4,3} = 0`, `Q₄ = 0`.

So, since `n ≠ 0` under `RegularOn`:

`P5 d J` ⟺ Riccati holds on `J` and `C_{2,0} = C_{3,0} = C_{3,2} = C_{4,0} = C_{4,2} = C_{4,3} = 0` at every point
of `J`.

In words: for `m = 2, 3, 4`, the part of degree `m−1` of the curl `∂_u P_v − ∂_v P_u`, computed for `X_m`, vanishes
on `J`, except for its coefficient of `u^{m−2} v`. (That coefficient, `C_{m,1}`, is not asked for by P5. On random
regular data I found it identically `0`, which is what step 4 is built for.)

What the rows read (degree count, confirmed on random regular data in exact arithmetic):

- P4 rows: `k, τ, σ`, modes (1,1) and (2,2), and `n, I₂, I₄, j₂, pp, b_{ij}` with `i+j ≤ 3`. Not the modes with
  `j ≥ 3`.
- P5 adds: modes (3,1) and (3,3), `pp2`, `b_{ij}` with `i+j = 4`. P5 never reads the modes with `j = 4`, the
  `b_{ij}` with `i+j = 5`, `I₆`, `j₄`, `pp4` or `g`.

## 6. 26C: `ThirdSpeedExclusion`

Literal form:

> For all `d : PressureData` and `J ⊆ ℝ`: if `J` is nonempty, `J` is preconnected, `d.RegularOn J` and `j₂ = 0`,
> then for all real `A, ω, l₀, U, V`: if `HasConicTypeOn d J (4/3) A ω l₀`, `HasLowerWaveOn d J (4/3) A ω U V` and
> `0 < U² + V²`, then `¬ P5 d J`.

Unfolded. Let `J ⊆ ℝ` be a nonempty open interval and `d` a data set such that

1. `n ≠ 0`; `k > 0` on `J`; `k, τ, σ` are C^∞ on `J`; the six mode pairs (1,1), (2,2), (3,1), (3,3), (4,2), (4,4)
   are C^∞ on `J` and satisfy `a_{jm}′ = −m n b_{jm}`, `b_{jm}′ = m n a_{jm}` there;
2. `j₂ = 0`;
3. there are reals `A > 1`, `ω ≠ 0`, `l₀` with `n = (4/3) ω` and, for all `l ∈ J`,
   - `k² = A + √(A²−1) cos(2ω(l − l₀))`,
   - `σ = k′/(k ω)`,
   - `τ = I₂ − (1/3) A ω − ω/k²`;
4. the modes (1,1), (2,2), (3,1) vanish on `J`;
5. there are reals `(U, V) ≠ (0, 0)` with, for all `l ∈ J`, `a₃₃ + i b₃₃ = (U + iV)(ξ + iη)²`, where
   `ξ = k² − A`, `η = −k k′/ω` (the same `A, ω` as in 3); given 1 and 3 this reads
   `a₃₃ + i b₃₃ = (U + iV)(A²−1) e^{4iω(l − l₀)}`.

Then P5 does not hold on `J`: it is not the case that the Riccati equation and the six equations
`Q₂ = 0, C_{3,2} = 0, Q₃ = 0, C_{4,2} = 0, C_{4,3} = 0, Q₄ = 0` all hold at every point of `J`.

Since the Riccati equation holds automatically under 1 and 3 (section 3), the conclusion is: at some point of `J`
at least one of the six row functions is nonzero.

Equivalent shorter form, using section 4: *a regular arc of conic type with `n = (4/3)ω` and `j₂ = 0`, whose modes
(1,1), (2,2), (3,1) vanish and whose mode (3,3) does not vanish, does not satisfy P5 on the arc.*

The literal `4 / 3` is real division in all three places (the arguments have type ℝ), so only the third branch of D2
is live: `4/3 ≠ 1` and `4/3 ≠ 2`.

## 7. Quantifiers and logical form

- `A, ω, l₀, U, V` are universally quantified in front of an implication, so they are existential in the
  hypothesis, as written in section 6. The same `A` and `ω` are used in D1 and D2.
- The conclusion is the negation of a statement "for all `l ∈ J`". It gives one bad point, not failure at every
  point. Because the hypotheses pass to every nonempty open subinterval, the statement itself yields failure on
  every nonempty open subinterval of `J`, so the bad points are dense in `J`.
- `J.Nonempty` is necessary: for `J = ∅` all hypotheses can hold and `P5 d ∅` is true.
- `IsPreconnected J` is harmless and not needed for truth: the hypotheses and `P5` restrict from an open `J` to an
  open interval inside it, so the statement for intervals implies the statement for all nonempty open `J`.
  (The interval is what makes "(3,3) not absent" and "`U² + V² > 0`" the same thing, see section 4.)
- 26C says nothing about `a = 1` or `a = 2`, nothing when (1,1), (2,2) or (3,1) is present, and nothing when
  `j₂ ≠ 0`. With the (3,3) pair absent (`U = V = 0`) it also says nothing; see 9.4.
- The modes (4,2), (4,4) are free in the hypotheses (only smooth and oscillating), and P5 does not read them.

## 8. Junk values

Inside 26C every junk branch is excluded by the hypotheses:

| place | junk | excluded by |
|---|---|---|
| `deriv d.k` in D1 (σ), D2 (η) | `0` where `k` is not differentiable | `RegularOn`: `J` open, `k` C^∞ on `J` |
| `/ d.k l` in D1 | `0` if `k = 0` | `k > 0` on `J` (also `k² ≥ A − √(A²−1) > 0` from D1) |
| `/ ω` in D1, D2 | `0` if `ω = 0` | `ω ≠ 0` in D1 |
| `ω / d.kSq l` in D1 | `0` if `k = 0` | as above |
| `Real.sqrt (A^2 − 1)` | `0` if `A² ≤ 1` | `A > 1` |
| `D` (coefficientwise `deriv`) in `X_l`, repeated through the recursion | `0` where a coefficient is not differentiable | all coefficients are built from `k, τ, σ`, the six mode pairs and constants by `+, ·, /k, /n` and `deriv`; all are C^∞ on the open `J` |
| `(d.k l)⁻¹`, `1/(2 k)`, `/(m (m−1) n k)` in `leading`, `beforeFree`, `free` | `0` | `k > 0` on `J`, `n ≠ 0`, `m ≥ 2` |
| `n⁻¹`, `j₂ / n²` in `particular` | `0` | `n ≠ 0` |
| `1/m`, `1/(m+1)`, `1/(e₁+1)` | none | `m ≥ 2` in the recursion |
| ℕ subtraction `m − 1`, `m − 1 − i`, `m − j`, `(j − m)/2` | truncation, floor | used only with `m ≥ 2`, `i ≤ m−1`, `j ≤ m`, and `m ≤ j` of equal parity |

Further points.

- The row functions are evaluated only at `l ∈ J`, and every operation is pointwise in `l` or a derivative in `l`.
  With `J` open, `P5 d J` therefore depends only on the restriction of the data to `J`. Values of `k, τ, σ` and of
  the modes outside `J` (where `k` may vanish and junk may occur) do not matter.
- `D` and `∫_v` are sums over the support of a polynomial; this is the coefficientwise operation, because the
  derivative of the zero function is zero.
- The modes outside the six slots, and all `a_{jm}, b_{jm}` with `j ≥ 5`, are never read.
- D1 alone: admits junk if `k` is not differentiable on `J` (then `σ = 0` is forced there) and does not fix the sign
  of `k`. D2 alone: admits `ω = 0` (then `η = 0`). Both are meaningful only next to `RegularOn`, and D2 only next to
  D1 with the same `a, A, ω`. 26C supplies exactly that.

## 9. Can the hypotheses be met? Is the statement trivially true or false?

### 9.1 The hypotheses can be met

Take any `A > 1`, `ω ≠ 0`, `l₀`, `(U, V) ≠ (0,0)`, and any profile constants with `n = (4/3)ω`, `j₂ = 0`. With
`B = √(A²−1)` and `θ = 2ω(l − l₀)` define on all of ℝ

- `k = √(A + B cos θ)` (smooth and positive, since `A − B > 0`),
- `σ = k′/(kω) = −B sin θ/(A + B cos θ)`, `τ = I₂ − Aω/3 − ω/k²`,
- all modes zero except `a₃₃ + i b₃₃ = (U + iV) B² e^{2iθ}`,

and let `J` be any nonempty open interval. Then `RegularOn`, `j₂ = 0`, D1 and D2 (both with `a = 4/3`) and
`U² + V² > 0` all hold; the mode equation for (3,3) holds because `3n = 4ω`. So the hypotheses are satisfiable for
every value of the quantified reals, and the whole content of 26C is the conclusion `¬P5`.

### 9.2 Not trivially true from the definitions

- The Riccati part of P5 holds identically (section 3), so it is never the reason for `¬P5`.
- The six row equations are a genuine computation. To test them I re-implemented the packet's definitions
  literally in exact rational arithmetic (functions of `l` as Taylor jets at a point, `𝓟` as polynomials with jet
  coefficients). The re-implementation reproduces, on random regular data, every field of the packet's
  structure `Pressure.HasIncrementsOn` (`direct`, `pivot`, `linear`, `quadratic`, `cubic`, `quartic`; that is, the
  pivots `C_{m,1} = 0` and all increments for `m = 2..5`), exactly. That cross-checks it against the packet, though
  it remains my own code and not Lean.

### 9.3 Not visibly false

With that tool, for conic data with `a = 4/3` (several `A, ω`, base points and waves):

- With random profile constants all six rows are nonzero.
- `Q₂ ≡ 0` is solvable: it forces `b₁₁ = 0`, `b₀₂ = b₂₀ − 1/4` and two more relations between `I₂, b₂₀, pp`,
  leaving a one-parameter family of profiles (parameter `I₂`). It does not read `j₂`.
- The P4 rows `C_{3,2}, Q₃` then force `b₀₃ = b₂₁`, `b₁₂ = b₃₀ − 1/16` and four polynomial equations in the three
  remaining unknowns `I₂, I₄, b₃₀`. At all 31 sampled pairs `(A, ω)` these four have no common solution (exact gcd
  computation). So at generic `(A, ω)` already P4 fails, for every profile, whatever the wave, because the P4
  rows do not read the (3,3) mode.
- The four equations are close to compatible, and along `ω = 1` the gap between two nearly equal roots changes
  sign between `A ≈ 4.888` and `A ≈ 4.919`. So there seem to be special conics (a curve in the `(A, ω)` plane,
  `A ≈ 4.9155` for `ω = 1`) on which P4 does hold for a suitable profile. There the P5 rows decide.
- Near that special point (`ω = 1`, `A ≈ 4.9186`, where the P4 defect is `1e-5`) the P5 rows leave nine linear
  conditions on three unknowns (`b₂₂, b₄₀, pp2`); their least-squares residual is `0.14`, four orders of magnitude
  above the P4 defect. So P5 appears to fail there too. This is numerical evidence at one point, not a proof.

I found no parameter values at which P5 holds. I did not prove that none exist; that is the theorem.

### 9.4 The hypothesis `0 < U² + V²` looks redundant

In the same computation the P5 rows `C_{4,2}, C_{4,3}, Q₄` (after the necessary relations from P4) force

`U = 0` and `V = 4ω³/243` (that is `V = n³/144`),

independently of `A` and of the profile, at all nine sampled pairs `(A, ω)` (three values of `A`, `ω ∈ {1/2, 1, 2}`).
If this holds in general, then P5 with `a = 4/3` forces a nonzero (3,3) pair, so P5 fails for trivial reasons when
`U = V = 0`, and 26C would be equally true without `0 < U² + V²`. The hypothesis is harmless either way. Whether
the source states the exclusion with or without it is a point for the comparison.

### 9.5 Verdict of the blind phase on consistency

- Hypotheses: satisfiable, for all values of the parameters.
- Conclusion: not a formal consequence of the definitions, and not contradicted by any computed example.
- No junk value, vacuous quantifier or wrong orientation found that would make the statement true or false for a
  reason other than the mathematics of the rows.

## 10. Points to compare with the source in the next phase

1. D1: the three formulas in item 5, in particular the sign and normalisation of `σ = k′/(kω)`, the term
   `(1 − a) A ω` in `τ`, the factor `2ω` in the phase, the positive root `√(A²−1)`, and strictness of `A > 1`.
2. D1: whether the source's conic type lists exactly the speeds `1, 2, 4/3` with `n = aω`, and whether the source
   keeps a separate two-speed notion as `HasConicOn` does.
3. D2: the sign of `η = −k k′/ω`; the wave `(ξ + iη)²` for `a = 4/3` and `ξ + iη` for `a = 1, 2`; the convention
   `a_{jm} + i b_{jm} = (U + iV)(x + iy)`; which slots are absent in each branch, and that (1,1) is absent in all.
4. D2: whether the source also restricts the modes of order 4 (the Lean does not).
5. 26C: the hypothesis `j₂ = 0`; the presence of `0 < U² + V²` (section 9.4); the conclusion `¬P5` on the whole arc
   as opposed to a pointwise or stronger/weaker statement (for example `¬P6`, or `¬P4`); nonempty interval.
6. 26C: whether the source assumes more regularity or more of the profiles (for example `0 < g`, `b₀₃ = 0`, which
   appear in the packet's `CompatibleOn` but not here).

## Appendix: the computation

Pure Python with `fractions`, no external packages. Scripts are in the session scratchpad
`/tmp/claude-1000/s/540343430912/scratchpad/x325/` (`qs.py` is the re-implementation; `t_generic.py` the
cross-check against `HasIncrementsOn`; `t_dep.py` the dependence test; `t_p4grid.py`, `t_p4rank.py`, `t_p5uv.py`,
`t_p5curve.py` the conic experiments). They are not part of the repository and are not committed.
