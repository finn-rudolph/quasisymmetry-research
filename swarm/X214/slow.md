# Companion 28 · How to continue the five slow comparisons

**Open in Lean.** The five exact targets and their consumers are in [Projection](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean). They all start from the same `ChartAt e`. The finite checks below never supply an expansion. Construct it once for both pairs, keeping the data of both places and the original Taylor equations. No change to a statement, witness or assumption is needed.

## Where the checked reductions meet

Use `QS.ClockExclusion` below. [LossEnd](../../lean-pressure/QS/Lib/IndependentClockExclusionLossEnd.lean), [LogLift](../../lean-pressure/QS/Lib/IndependentClockExclusionLogLift.lean), [EulerLift](../../lean-pressure/QS/Lib/IndependentClockExclusionEulerLift.lean) and [SquareZero](../../lean-pressure/QS/Lib/IndependentClockExclusionSquareZero.lean) are self-contained additions at `2aee34b`. Import them in the future comparison proof. They have been tested alongside Projection and are outside the current main theorem's import closure.

1. Open `h.place` as in the two tested examples below. [StationEnd](../../lean-pressure/QS/Lib/IndependentClockExclusionStationEnd.lean) gives `p.Realizes e`. Rewrite the orientation using its first component. Its remaining components identify the composed order and the specializations of speed and spin at the second place. Retain `p.law` and `f.law`. The residue derivations are fixed.
2. Start **before either reduction** with `f.local_system` in the first valuation ring `u.Loc`. For a homomorphism `φ : u.Loc →+* K` into any commutative ring, `f.all_rows φ` transfers all four rows. With `hD : ∀ a, D (φ a) = φ (f.act a)`, `f.system_of_map φ D hD` also transfers every needed jet rule. Use `f.data_inputs`, `f.data_map`, `f.data_profile` and `f.read_part` to connect normalized inputs, actual slots and selected contributions. For a finite truncation it suffices to realize those equations on the finite data.
3. Put j = orientation f.r, n = u.N, t = φ f.tick, H = φ (Fibre.param u), y = f.dataAt φ. Then j² = −1, D is the original derivative divided by jn, and φ f.back = t⁻¹ in a field by `f.tick_back`. Map constants through φ composed with `Fibre.baseMap u`. The following table refers to y, before `Harmonic.inputs` restores the integer row variables.

| Slots | Meaning |
| --- | --- |
| 0, 2, 3 | j, n, n⁻¹ |
| 4 | X |
| 5 through 11 | U through D⁶U |
| 12 through 18 | V₀ = T, Vᵢ₊₁ = DVᵢ + (U−X)Vᵢ |
| 19, 20 | A/t, Bt for the first pair |
| 21, 22 | A/t², Bt² for the second pair, with that pair's A,B |
| 23, 24 | two-sided sums in t to powers ±1 and ±3 respectively |

Use `first_pair`, `second_pair`, `no_first`, `no_second`, `cubics`. A is always the growing amplitude here. [X165 second](../X165/second.md) calls the second growing amplitude B. Distinguish the opposite coefficient B from j b₁₁. The exact differential equations include Dt = t, DH = (X−U)H, DX = X²−1+H⁴−2HT/n.

### Explicit H support and normalization

[Loss](../../lean-pressure/QS/Lib/IndependentClockExclusionLoss.lean) proves `Harmonic.q_support`, `c_support`, `m_support`, `n_support` on the actual encoded monomials. Each exponent is d minus the degree for `Edge.base.w`. For the table, d = (2,3,2,4). The raw rows are the H-scaled 3Q, 24C, 12M, 360N. To match [columns.py](columns.py) divide additionally by (jn) to powers (2,2,2,3) and remove those integer factors. The Square and Resonance row readers keep the integer factors. `Station.change` handles powers of j on the selected unforced faces.

| Dependence | Q | C | M | N |
| --- | --- | --- | --- | --- |
| Unforced | ≥0 | ≥0 | ≥0 | ≥0 |
| First linear | ≥2 | ≥2 | ≥1 | ≥1 |
| First quadratic | absent | absent | 4 | 4 |
| Second linear | absent | 3 | ≥2 | ≥2 |
| Either cubic harmonic | absent | absent | absent | 4 |

There are no other cases or mixed families. [LossSource](../../lean-pressure/QS/Lib/IndependentClockExclusionLossSource.lean) and LossEnd prove the following directly for these slots.

* `f.first_leading` factors the H¹ terms in M and N by (X−1)A/t + (X+1)Bt, before specializing any jet.
* `f.second_leading` factors the H² term of N as 96jn⁴H² times (X−1)(DU−2U²−3U−1)A/t² − (X+1)(DU−2U²+3U−1)Bt², with the multiplier on the whole difference.
* `f.second_source` covers the **entire** second pair in Q,C,M, including the opposite terms. In the divided rows the growing terms are 0, −AH³/(2t²), and A t⁻² times the expression below.

```text
2nH²(1−X)(1+U) − 8H³T − 2I₂H⁴ + 7nH⁶
```

## Common missing construction

**First test for the next proof.** Realize the two places of [Fibre](../../lean-pressure/QS/Lib/IndependentClockExclusionFibre.lean) and StationEnd on the finite data of `f.local_system` by iterated ramified expansions. Start with [X162 fields §2](../X162/fields.md) and [X165 projection §§2–4](../X165/projection.md). Preserve the specified residue maps, clock and scalar profiles. Establish a discrete lattice of H exponents, a Laurent lower bound and finite log degree at each H degree, with compatible denominators for each finite comparison. At H degree zero the second expansion is log-free and has limiting triple (1,1−R,T₀), with R = e.speed, T₀ = e.spin.

### A route that retains the specified places

**Proposed construction, only the product calculation is formalized here.** X162 §2 constructs an embedding. Its existence alone does not identify a previously specified place. The following alternative should let the proof keep both maps in `h.place`.

1. Work with a finite extension over the rational parameter z, where z is H first and t second. The order of z is one. Elements with distinct order classes modulo ℤ are linearly independent over the rational base, by the unique least term. Hence the group is (1/e)ℤ for some positive e. Lifts of independent residues are likewise independent after dividing the base coefficients by their common least z power. This bounds the residue degree. At the second stage allow the finite extension by the root used below, extending the chosen valuation first. The bound is needed only for a common finite tuple.
2. Let Δ be e times Euler differentiation in z fixing the coefficient field. In the first stage use the negative of k-Euler and the extension estimates underlying [Rates](../../lean-pressure/QS/Lib/IndependentClockExclusionRates.lean). In the second use the clock Euler law. For elements of order ≥ i/e, Δ−i raises the bound to (i+1)/e. Thus for integral x, Pᵢ x = binom(Δ,i)x has order ≥ i/e. Prove this by commuting Δ past its own polynomial and using the recurrence in [EulerLift](../../lean-pressure/QS/Lib/IndependentClockExclusionEulerLift.lean). The auxiliary variable there only counts i. `EulerLift.product` gives the exact convolution before any reduction.
3. Choose π of order 1/e and γ with γᵉ = red(πᵉ/z). Take coefficient i to be γⁱ red(Pᵢ x / πⁱ). The convolution gives multiplication, the constant term is the prescribed residue, and z maps to the e-th power of the series variable. For x of exact order m/e the first surviving coefficient is at m since binom(m,m) = 1. Extend by fractions. This avoids a choice of compatible lifts of all residue elements.
4. For a coefficient derivative ∂ fixing z, prove preservation of the order bound and commutation with Δ by separability. On residues extend ∂ to γ by ∂γ/γ = red(∂π/π), obtained by differentiating γᵉ. Then differentiation of γⁱ cancels the denominator derivative in step 3. At stage one take the coefficient variables t and, when independent, c. At stage two c is a residue constant for the clock derivative. Combine the two maps before the logarithmic change below.

### Logarithms and support

In dimension three the coordinate c = t⁻²(X−1)/(X+1) can move at positive H order. Straighten this motion as in X165 §3 before computing the columns. For each positive H degree a the equation has the following **proved scalar recursion**. At exponents q + m/b, let A(k) be a times the coefficient of X₀−U₀ at k/b for k > 0, where the subscript denotes H degree zero here. Use derivatives at ℓ = log t = 0 for log coefficients, meaning i! times the ordinary polynomial coefficient. Then `LogLift.lattice` solves

```text
(q + m/b + aR) x[m,i] + x[m,i+1] + Σ(k<m) A(m−k) x[k,i] = w[m,i].
```

A common zero tail from i = d on the right gives a zero tail from d+1 on the left with the same lower Laurent bound q. The diagonal can vanish at most once. This forward recursion avoids the integrating factor. It remains to construct the substitution, prove the chain rule, show that it preserves the leading H coefficient and verify compatibility with the chosen data. In dimension two there is no extra coordinate to straighten.

Use **Z = H/t** throughout. The rate on Zᵃtˢ is S = s + (R−1)a, with the shift i ↦ i+1 added for the log derivative. No common lower t bound over all a may be assumed initially. Prove the following support facts from the equations.

* Induct in Z degree for negative t exponents and the t-constant triple. At a first offending exponent use the X pivot S−2, then the homogeneous columns of [X161 matrix](../X161/matrix.md). `h.rank` supplies the common-root exclusions for the indicated minors below 3/5. Their identification with the leading coefficients and the zero-spin pivots still needs proof.
* At R = 1, T₀ = 0 and t order zero, first get X = 1. Then use **`Square.Flat.vanish`**. Index positive Z degrees by naturals after clearing ramification. Supply `Flat.lower` from Q below 2a, `Flat.spin` from C at a, and `Flat.twice` from Q,M at 2a when earlier spins vanish. At a the spin jets use ∂ℓ−1. At 2a the two constant equations are −6u+18v² = 0 and (12−18r)u+(54r−132)v² = 0. Eliminating u gives −96v² = 0. The Lean proof handles higher logs and the induction, without dividing by v or imposing reality on r. The same integer coefficient checks serve both square windows.
* For 0 < s < 1 exclude X variations. Nonzero U,T terms require s ≥ 3/5 except at half speed, where S = 1/2 is possible and s = 1/2 requires a = 0. Thus products of positive orders cannot enter at s = 1 in positive Z degree. Riccati gives [t]X = 2ZT₀/(n(2−R)). The leading growing terms above use only this tilt correction. At t order one the unforced source has degree one, the first pair degree two and the second pair degree three. Cubic harmonics start at Z⁴.

## Five consumers

### 1 and 2 · First and second columns

Set g = T₀², r = d₀−3j b₁₁, W = nI₂. Use [Tests](../../lean-pressure/QS/Lib/IndependentClockExclusionTests.lean) for the exact cases. Normalize the **absolute** variation of T and the variation of U by the nonzero growing amplitude A in the forced equations. Multiply the free Zt equation, including the unknowns, by n. [LogColumn](../../lean-pressure/QS/Lib/IndependentClockExclusionLogColumn.lean) needs only finite log tails and the equations at i when both unknowns vanish above i. The source then has coefficient 1 at i = 0 and 0 elsewhere. The augmented-minor proof needs no separate independence assumption.

* `first_column` supplies `Corner.FirstTest` at Z²t, S = 2R−1. For R = 1 and T₀ ≠ 0 provide also the free Zt comparison in the same coefficient field. The M component of the free source can be arbitrary. The test reduces to R = 1, g = −1, r = 26/3.
* `second_column` supplies `Corner.SecondTest` at Z³t, S = 3R−2 with the first pair absent. The growing source in the divided rows at full speed is (0,−1/2,−12T₀,12T₀/5). The fourth row eliminates both exceptional nonzero spins. The test leaves only half or full speed with T₀ = 0.

For full speed use [Source](../../lean-pressure/QS/Lib/IndependentClockExclusionSource.lean) with M′ = M−9rQ/8 and J = 15(N−(18j b₁₁−9d₀+4W)Q/30)+4M′. In particular the second J source is −12T₀. For [Short](../../lean-pressure/QS/Lib/IndependentClockExclusionShort.lean) use M′+krQ.

| R | k for first | k for second |
| --- | --- | --- |
| 1/2 | 3/8 | go to the square test |
| 2/3 | 9/32 | 3/8 |
| 7/16 | 81/200 | 243/472 |

At zero spin use Q and M for the first pair with a zero dummy variation in the C position. For a first finite test of the remaining extraction compare [columns.py](columns.py) with the actual coefficient of the selected row sum, using δV₀ = δT and δVᵢ₊₁ = (S−R)δVᵢ + (δU−δX)T₀(−R)ⁱ at the top log degree. Keep the two orientations. The Python check supplies no Lean premise.

### 3 · Opposite polarization

`opposite_window` supplies [Resonance.Test](../../lean-pressure/QS/Lib/IndependentClockExclusionResonanceRead.lean) with w = T₀nB. At the surviving first-pair values use the Q,C determinant with roots 3, 2, 3/5. Show that positive orders below two lie in the semigroup generated by 1 and 3/5. At order two only 1+1 is possible and both factors would have positive Z degree. At Z⁰t² and Zt² Riccati therefore gives log-independent tilt. Compare at Z⁰ first with zero source. The next comparison is conditional on the vanishing of this first tilt, which kills the growing contribution at Zt².

For `Levels.compare` use aᵢ = δUᵢ and vᵢ = T₀δTᵢ as log derivatives. Assume terms above i+1 vanish and aᵢ₊₁ = 2vᵢ₊₁/3. Keep the derivative of the rate column. `args` inserts vᵢ₊₁/3 at slot 4. `Raw` uses the row reader that restores T₀ and the scaled slots 27,28,37. Require Q = C = 0, M + 24w = 0, N − 96w = 0 in those integer units, with w only at i = 0 of the second comparison. The lower-level argument and final contradiction with B ≠ 0 are already checked.

### 4 and 5 · Second-pair square

For [Square.Logs](../../lean-pressure/QS/Lib/IndependentClockExclusionSquareLogs.lean) use log derivatives of T at Z³t, X at Z⁴t² and U at Z⁶t². Supply finite support, the C and Riccati equations, the high-log Q equation and the top Q,M equations. The latter two fields allow earlier log bounds as hypotheses. [SquareEnd](../../lean-pressure/QS/Lib/IndependentClockExclusionSquareEnd.lean) derives those bounds and both contradictions.

* `half_window` supplies `Square.Response true`. Follow [X165 second §2](../X165/second.md). For weight 3s−a the triple has weight ≥0 and X−1 weight ≥2. At weight zero first changes occur at Z³t, then at Z⁶t². Use jet rate −1 on the spin at Z³t and speed rate −1 at Z⁶t². With v the spin and y the tilt, ny = v and M gets −36nAy−96Av in integer units. The unforced part after Q is 24v².
* `full_window` supplies `Square.Response false`. Use the zero-rate result above and [X165 second §4](../X165/second.md) to exclude fractional exponents below two. At order one X and U vanish. The spin may have an arbitrary log-constant term. Isolate log² at Z⁶t² using the log-linear spin, and divide second derivatives by 2. Now ny = −v, the explicit M term is −24nAy, and the unforced term is −48v².

In both cases v = −2A. Dividing by 12 leaves 30A² and −20A² respectively. The outstanding work is to derive these windows from the untruncated equations, including exclusion of all other contributions.

## Reproducible small test

The following was checked as `lean-pressure/scratch/X214Slow.lean` at `2aee34b`. Build the four new entry modules and Projection with the cached targeted workflow. Run `SW_MEM_GB=5 swarm/sw lean-pressure X214 lake lean scratch/X214Slow.lean`. The two examples start directly from the hypotheses of the comparison lemmas.

```lean
module
import QS.Lib.IndependentClockExclusionEulerLift
import QS.Lib.IndependentClockExclusionSquareZero
import QS.Lib.IndependentClockExclusionLogLift
import QS.Lib.IndependentClockExclusionLossEnd
import QS.Proofs.IndependentClockExclusionProjection

open QS.ClockExclusion
#print axioms Harmonic.q_support
#print axioms Harmonic.c_support
#print axioms Harmonic.m_support
#print axioms Harmonic.n_support
#print axioms Site.Fibre.local_system
#print axioms Site.Fibre.system_of_map
#print axioms Site.Fibre.read_part
#print axioms Site.Fibre.data_profile
#print axioms Site.Fibre.first_leading
#print axioms Site.Fibre.second_source
#print axioms Site.Fibre.second_leading
#print axioms Site.Fibre.no_first
#print axioms Site.Fibre.no_second
#print axioms Site.Fibre.cubics
#print axioms Site.Fibre.tick_back
#print axioms Site.slow_limits
#print axioms Site.slow_spin
#print axioms Corner.FirstTest.endpoints
#print axioms Corner.SecondTest.endpoints
#print axioms Corner.OppositeAtTwo.test
#print axioms Square.Response.half
#print axioms Square.Response.full
#print axioms Resonance.Test.response
#print axioms Site.first_column
#print axioms Site.second_column
#print axioms Site.opposite_window
#print axioms Site.half_window
#print axioms Site.full_window
#print axioms Site.Slow.impossible
#print axioms LogLift.regular
#print axioms LogLift.solve
#print axioms LogLift.lattice
#print axioms Square.flat_zero
#print axioms Square.flat_spin
#print axioms Square.Flat.before
#print axioms Square.Flat.vanish
#print axioms EulerLift.shift_series
#print axioms EulerLift.product

namespace QS.ClockExclusion.Site

variable {u : Site} {e : u.EndPoint} {A B : ℂ}

example (h : ChartAt e) (pol : u.Polar e.rev 1 A B) :
    ∃ (f : u.Fibre) (p : f.Watch), p.Realizes e ∧
      Harmonic.System f.act f.tick (Fibre.param u) f.localData ∧
      f.localData 19 = Fibre.baseMap u A * f.back ∧
      f.localData 20 = Fibre.baseMap u B * f.tick := by
  obtain ⟨f,p,hp⟩ := h.place
  rw [hp.1] at pol
  exact ⟨f,p,hp,f.local_system,f.first_pair (RingHom.id u.Loc) pol⟩

example (h : ChartAt e) (ha : ¬u.present 1 1) (pol : u.Polar e.rev 2 A B) :
    ∃ (f : u.Fibre) (p : f.Watch), p.Realizes e ∧
      Harmonic.System f.act f.tick (Fibre.param u) f.localData ∧
      (f.localData 19 = 0 ∧ f.localData 20 = 0) ∧
      f.localData 21 = Fibre.baseMap u A * f.back^2 ∧
      f.localData 22 = Fibre.baseMap u B * f.tick^2 := by
  obtain ⟨f,p,hp⟩ := h.place
  rw [hp.1] at pol
  exact ⟨f,p,hp,f.local_system,f.no_first (RingHom.id u.Loc) ha,
    f.second_pair (RingHom.id u.Loc) pol⟩

end QS.ClockExclusion.Site
```
