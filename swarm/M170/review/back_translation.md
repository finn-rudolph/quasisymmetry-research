# M170: blind back-translation

Started 2026-12-09 13:11 EST (`date`). Written from the blind packet `swarm/M170/review/blind/` (12 files) and the
Mathlib sources only; brief, result, English texts and sources not yet read.

## The objects (frozen and new), unfolded

**Chart ring.** `Poly = ℂ[t,c,d,a,u,v,η, ξ0,ξ1,ξ2]`; `ChartRing = Poly/(tξ0−1, cξ1−1, dξ2−1)`
≅ `ℂ[t,c,d,a,u,v,η][1/t,1/c,1/d]`: the coordinate ring of the open set `U = {tcd ≠ 0} ⊂ 𝔸⁷_ℂ`. An integral domain,
finitely generated over ℂ, Krull dimension 7. Its prime ideals are the irreducible closed subvarieties `S ⊆ U`
(`S = V(I)`), `I` maximal ⟺ `S` a point. `coord i` is the coordinate function `i` on `U`.

**The field and D.** `Constants ℂ` = 14 complex constants `k = (δ, h_F, h_FF, h_FFF, h_FFFF, ω_F, ω_G, λ_FF, λ_FG,
λ_GG, μ_FFF, μ_FFG, μ_FGG, μ_GGG)`. `field k i ∈ Poly` (i ∈ {t,c,d,a,u,v,η}) are the frozen term tables evaluated with
ξ_j for 1/t, 1/c, 1/d (e.g. `F_t = t(2(c + d − a) − δt)`, `F_a = h_F − a² − 2δtc`; correction made at step 2,
13:16: my first decoding of the term tables was off by one in the bijective base-24 index and gave wrong examples
here; the statements below refer to `F(k)` only abstractly, so nothing else changes). `D k` is the unique
ℂ-derivation of `ChartRing` with `D(coord i) = F_i` (it sends `ξ_j ↦ −ξ_j² F_{pos j}`, i.e. `D(1/x) = −F_x/x²`): the
polynomial vector field `F(k)` on `U` acting on functions.

**Rows and J.** `row k j` (j = 0..3) are the four frozen row functions (Ξ, W12, W21, H04) on `U`;
`J k = (Dⁿ row_j : n ≥ 0, j)`: the smallest D-stable ideal containing the rows (the differential ideal they
generate). `V(J k)` = the points of `U` where all rows and all their D-derivatives vanish.

**Frozen `TStar4`:** ∀ k with `δ·h_F ≠ 0`, ∀ i, `F_i ∈ rad(J k)`. Since `ChartRing` is Jacobson,
`rad J = ∩_{P prime ⊇ J} P = ∩_{m maximal ⊇ J} m`: the field vanishes at every point of `V(J k)`.

**New definitions (`QS/Defs/TStarPrimes.lean`).**
- `IsDStable k I`: `D(I) ⊆ I` (a differential ideal; for `I` prime: `V(I)` is invariant under the flow of `F`).
- `Moving k I`: `∃ i, F_i ∉ I`. For `I` prime (= `I(S)`, Nullstellensatz): `F` is not identically zero on `S`
  ("D ≠ 0 on S" read as "D ≢ 0 on S", i.e. nonzero at the generic point / on a dense open subset of S; NOT "nonzero at
  every point of S"). The seven coordinates suffice: `D(ξ_j) = −ξ_j² F_{pos j}`, and a derivation that kills ℂ and
  sends all generators into `I` sends all of `ChartRing` into `I`. So `¬Moving k I` ⟺ `D(ChartRing) ⊆ I` ⟺ every
  point of `S` is stationary. A non-moving ideal is automatically D-stable.
- `ConstMod I f`: `∃ c ∈ ℂ, f − c ∈ I`. For `I` prime: `f` is constant on `S` (⇐ clear; ⇒ by the Nullstellensatz,
  `I(V(I)) = I`). Equivalent also to "f is algebraic over ℂ in the function field ℂ(S)" (ℂ algebraically closed,
  `ChartRing/I` a domain).
- `trdegMod I = Algebra.trdeg ℂ (Frac(ChartRing/I))`, a `Cardinal`: the supremum of the cardinalities of
  ℂ-algebraically independent subsets (Mathlib `RingTheory/AlgebraicIndependent/Basic.lean:44`). For `I` prime:
  `Frac(ChartRing/I) = ℂ(S)`, its transcendence degree = `dim S` (Noether normalization; finite, ≤ 7).
  `trdegMod I < 2` ⟺ `dim S ≤ 1`; `= 1` ⟺ `S` a curve; `= 0` ⟺ `S` a point; `2 ≤` ⟺ `dim S ≥ 2`. The numerals
  are `Nat.cast` into `Cardinal`; no truncation.

## Junk values

- **`trdegMod` off primes.** For `I = ⊤`: `ChartRing/⊤ = 0`, its fraction ring is 0, `algebraMap ℂ 0` is not
  injective, so no set is algebraically independent and `trdegMod ⊤ = 0` (`trdeg_eq_zero_of_not_injective`). For
  `I` proper non-prime, `Frac` is the total ring of fractions (not a field) and the number is not a dimension in
  the plain sense. **Every statement and both witnesses assume `I.IsPrime`** (which includes `I ≠ ⊤`), so neither
  case enters. `TStar4OfParts` quantifies over no ideal.
- **ConstMod with `I = ⊤`** would be true trivially; excluded by `IsPrime`.
- **Moving** compares all seven components with `I`; no junk.
- **`k.dl * k.hF ≠ 0`** over ℂ: exactly `δ ≠ 0 ∧ h_F ≠ 0`. `TConstCurv` assumes only `δ ≠ 0`.
- Division: the inverses 1/t, 1/c, 1/d are genuine ring elements of the localization, no `x/0` junk. The `scale`
  rationals of the term tables are nonzero constants (frozen).

## The statements in plain mathematics

Write `S = V(I)` for a prime `I`, "an invariant subvariety of the zero set" for "`I` prime, `J k ⊆ I`, `D(I) ⊆ I`",
i.e. `S` an irreducible closed subset of `V(J k) ⊆ U` invariant under `F(k)`.

1. **`TCore`**: for all `k ∈ ℂ¹⁴` with `δ h_F ≠ 0`, every invariant irreducible `S ⊆ V(J k)` on which `F(k) ≢ 0`
   has `dim S ≤ 1`.
2. **`TCurve`**: for all `k` with `δ h_F ≠ 0`, every invariant irreducible curve `S ⊆ V(J k)` (`dim S = 1`) on which
   `F(k) ≢ 0` has `t` constant on `S`.
3. **`TConstCurv`**: for all `k` with `δ ≠ 0` (any `h_F`), every invariant irreducible `S ⊆ V(J k)` (any dimension)
   on which `t` is constant has `F(k) ≡ 0` on `S` (all of `S` stationary). Equivalently: no invariant irreducible
   `S ⊆ V(J)` has both `t` constant and `F ≢ 0`.
4. **`TStar4OfParts`**: `TCore → TCurve → TConstCurv → TStar4`.
5. **`TParts_witness_stationary`**: some `k` with `δ h_F ≠ 0` has a stationary point `p ∈ V(J k)`: a maximal
   (`trdeg 0`) prime containing `J`, D-stable, `t` constant, not moving.
6. **`TParts_witness_moving`**: some `k` with `δ h_F ≠ 0` has an invariant irreducible `S ⊆ U` (NOT required to lie
   in `V(J)`) with `F ≢ 0` on `S`, `dim S ≥ 2`, `t` non-constant on `S`. (`I = 0`, `S = U`, already does it whenever
   `F(k) ≢ 0` and `t` is a coordinate.)

## Components versus all invariant subvarieties

The statements quantify over every D-stable prime over `J`, not only the minimal ones (the irreducible components of
`V(J)`). Facts used below (char 0, Noetherian; Seidenberg/Kaplansky): the minimal primes over a D-stable ideal are
D-stable; a prime `Q ⊆ P` with `P` moving is moving (`V(P) ⊆ V(Q)`).
- `TCore` over components ⟺ `TCore` over all invariant primes (a moving invariant `P` of dim ≥ 2 lies in a
  component `Q ⊆ P`, moving, of dim ≥ 2).
- `TCurve` over all invariant primes is stronger than over components only, unless `TCore` is also given; given
  `TCore`, a moving invariant curve `V(P)` lies in a moving component of dim ≤ 1, hence is that component. Together
  `TCore ∧ TCurve` say the same over components and over all invariant primes.
- `TConstCurv` over all invariant primes is stronger than over components only (a constant-`t` invariant `P`
  inside a component on which `t` is not constant is covered by the Lean, not by a components-only statement).

## Can the hypotheses be met? Trivially true or false?

- `TStar4 (at k)` ⟺ no prime `P ⊇ J k` is moving (since `rad J = ∩ P`). So if (T*) is true, the full hypothesis set
  of `TCore` and `TCurve` (`J ⊆ I` and `Moving`) is **never** met for `δ h_F ≠ 0`, and that of `TConstCurv` is met
  only by non-moving primes when also `h_F ≠ 0`. This is the proof-by-contradiction shape of the core and cannot be
  avoided by any faithful rendering; a witness cannot exhibit a moving prime over `J` without refuting `TStar4`.
  Conversely `TStar4 → TCore ∧ TCurve` (vacuously) and `TStar4 → TConstCurv` at `h_F ≠ 0`; at `h_F = 0, δ ≠ 0`
  `TConstCurv` says something `TStar4` does not.
- Not trivially true for a silly reason: `J k ≠ ⊤` for some admissible `k` (witness 5), `trdegMod` takes the values 0
  (witness 5) and ≥ 2 (witness 6), `ConstMod` is true (5) and false (6), `Moving` true (6) and false (5).
- Not trivially false: each conclusion holds on the witness instances where the hypotheses partly meet.
- What the witnesses do not test: `J ⊆ I` together with `Moving` (impossible if the theorem is true, see above); a
  positive-dimensional invariant prime over `J` (a stationary curve or surface in `V(J)`), which would show that
  `Moving` is needed in `TCore`/`TCurve` (`trdeg = 1` with `J ⊆ I` is never realized by a witness).
- `TStar4OfParts` is provable from the three parts with Seidenberg's lemma: every minimal prime `P` over `J` is
  D-stable; if moving, `TCore` gives `dim ≤ 1`; `dim 1` → `TCurve` → `t` constant → `TConstCurv` → not moving;
  `dim 0` → `P` maximal, `t − t(p) ∈ P` → `TConstCurv` (δ ≠ 0 from `δ h_F ≠ 0`) → not moving. Hence every minimal
  prime is non-moving and `F_i ∈ ∩ P = rad J`. So the parts fit their use; `TConstCurv` at dim 0 is used in that
  proof (or the D-stable-maximal-ideal argument, which gives it directly).

## Points for step 2

- Is "D ≠ 0 on S" in the source "D ≢ 0 on S" (as here)? Does the source quantify over components of `V(J)` or over
  invariant subvarieties? Is (P5) a statement about curves only or about every `S`?
- Does the source of (T) carry `δ h_F ≠ 0`, of (P4) `δ ≠ 0`, of (P5) `δ ≠ 0`?
- Real or complex constants and points (Lean: complex).
