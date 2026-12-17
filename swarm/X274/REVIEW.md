# X274 and X273 · Both mixed profiles of statement 25

**ACCEPTED at `abcd6dce0841e585876e689885d0251d58354c8c`.** Both
original exclusions are proved with their original hypotheses. No new or
inherited admission remains in either exclusion, the four certificates
or their four immediate callers. I found no mathematical GAP, change of
meaning or proposed frozen change. This verdict covers the mixed-profile
step of 25.

`Lean: QS.ClockCurve.Curve.Mixed.Jet.exclude_fast, commit abcd6dce0841e585876e689885d0251d58354c8c, targeted check passed`

`Lean: QS.ClockCurve.Curve.Mixed.Jet.exclude_linear, commit abcd6dce0841e585876e689885d0251d58354c8c, targeted check passed`

## Evidence and scope

I compared X274 at `d070b78141bea9f4bd85ad73fea48238c2af7e27` with
X273 at `abcd6dc` via Git. The former still has two admissions
in `ClockMixedPoleProjection`. The latter fills both without
changing the signatures or the eight callers. The Sylvester sources,
shared inputs and corresponding generators match across `afd6075`,
`d070b78` and `abcd6dc`. I checked the four generated SHA-256 values
against the register at the joint pin (Leading, Shared, Steps and
SylvesterTests).

I read `d070b78:swarm/X274/result.md`, `376ccc1:swarm/X273/result_6.md`,
the two lanes' `core.txt` reports and the actual logs in
`ed0ec16:rounds/R24/cluster_out/`. Both jobs completed with exit 0.
Every printed root in both logs lists only `propext`, `Classical.choice`
and `Quot.sound`.

- `X274_profile/shared_33358497.txt` at `afd6075` covers
  `ClockProfileShared`, `ClockSylvesterSound` and
  `ClockSylvesterApplication`. The four queries cover both
  `Witness.*Tests` and both `Kind.*_projection` lemmas. Each projection
  still takes the row equality.
- `X273_symbolic/symbolic_33403879.txt` at `abcd6dc` resolves the
  pending status in X273's report. I matched the eight cached builds
  and 29 queries to `swarm/X273/stages.in` and the target script at
  `3ffdcc075`. The script checks the X274 archive digest and compares
  the Sylvester sources before reusing its artifacts. The builds cover
  Stages, Steps data and proof, Identity, Cached, Direct, SylvesterApplication
  and MixedPoleProjection. The queries cover `J.packed_eq`, `Steps.advance`,
  `Steps.Valid.{full,quad,mixed}`, both profiles' steps, agreements,
  cached checks, original checks, tests, projections, conditional exclusions,
  both final applications and all eight immediate callers.

## From the recurrence to the three minors

I checked the correspondence with `ClockMixedJetStep`,
`ClockMixedJetEight` and [X258's handoff](../X258/projection.md).
With G equal to 1228g or 8497225g, the nonsquare discriminant gives
an injective embedding of the integral quadratic order for either
complex root. The rational basis is used for the recurrence. The prime
maps act on integral coefficients only.

- `Tracks` and `Root.residuals` use the original packed Q, C and M
  inputs. The Euler derivative acts coefficientwise. `J.packed_eq`
  justifies skipping a zero product. `Steps.advance` uses tilt, phase
  and both solved increments, including the phase correction m δz.
  The order-two solve uses zero current, then mix₂/48 supplies the
  current through order six. At three the first row is H₃ minus
  E times next. Elsewhere it includes U², in particular at four.
  `Pivot.units` covers both profiles at orders 2 through 6.
- The kernel checks the current and five pairs per profile.
  `Valid.full`, `quad` and `mixed` recover the original eight residuals,
  including [s³](U² quad)/3, [sʲ](U² mix)/12 and the subtraction of top
  times E² in H₄. `Agrees` checks that E = τ + R/2 makes Q₃ affine in
  R with constant invertible slope. It checks both pivot inverses and
  the Rc quotient of M₃. The solution for R works even at A = 0. Reducing p
  to [Rc]M₃ · p − M₃ · quot(p) preserves zeros before substitution.
  It is done twice on M₆ and H₆. Neither R nor c is divided out.
- The equality is of all seven projected lists in order M₃, M₄, H₄,
  M₅, H₅, M₆, H₆. `row_eq_cached` uses the same indices and multipliers
  1, F, c, τ on each of the first five and appends the two cubics.
  `Agrees.checked` and `tests.projection` therefore use the same 22 rows.
  `P.test` verifies every recombination with row scale denom(p) d⁶ and
  D′ = dD. Moving D′ − dβ from the F³ column onto vector entry 3
  leaves entry 0 equal to 1, including at β. All selected minors vanish
  at a putative solution.

| Minor | Omitted rows, zero-based | Total bound | W bound |
|---|---|---:|---:|
| f | 20, 21 | 37 | 25 |
| h | 2, 6 | 38 | 25 |
| k | 18, 21 | 36 | 24 |

For each replacement `Op.ok` witnesses a nonzero coefficient of
the multiplier on the replaced column. Its outer exponent is a lower
bound on the degree to deduct. `Cell.check` sums repeated terms,
`weighted` bounds every nonzero permutation product, and `Plan.undo`
uses the determinant identity over a domain. The four plans per minor
measure total degree via (D′X,X), W degree, and strict drops at both
distinct scaled roots. Thus b = (D′ − dα)(D′ − dβ) divides each
coefficient at the stated W bound.

## Projection and modular checks

- In each transposed Sylvester matrix the last column is divisible by b.
  `Sylvester.project` chooses the quotient **before** evaluation. Moving
  b to the last power of W leaves the constant entry 1. Hence a common
  zero forces both quotient determinants to vanish even when b vanishes.
  For heights m,n and totals t,u the shifted row weights give
  m u + n t − m n. This gives 1250 and 1188 before removal of b,
  1248 and 1186 afterwards.
- I checked the residue arithmetic adapted from `2da49c6` in
  `ClockSylvesterArithmetic`, `Det` and `Resultant`. The pressure proofs
  use Mathlib and the pressure inputs. The determinant step with pivot a
  in row k and n other rows satisfies
  aⁿ (−1)ᵏ det(A) = a det(B), preserving the order of the remaining rows.
  For descending polynomials with leading slots a,b, the swap sign
  is (−1)^(mn). A zero second leading slot costs a factor a. Replacing
  f by bf − aX^(m−n)g and dropping its top slot multiplies the old
  resultant by bⁿ on the left and the new one by (−1)ⁿ b on the right.
  This retains the fixed sizes across degree drops. Mathlib places the
  second polynomial's shifts first, explaining the generator's sign
  reversal for (25,25) alone.
- Both loops prove original determinant times F equals V. Missing pivots
  and exhausted fuel fail. `confirms` requires F nonzero modulo the prime
  and V equal to the claim times F. The last test needs only V nonzero,
  which forces the resultant nonzero and gives a Bézout identity.
  Shape and residue bounds justify the list reads and natural subtractions.
- The maps use (prime, image of g) = (65519,30538), (65449,28575).
  They send G to the corresponding multiple of that image. Both primes
  exceed 1250. `minorTest_sound` interpolates W and then each D′
  coefficient using the proved bounds and checked list lengths.
  `resultTest_sound` checks the **raw** resultants against bP and bQ on
  0 through 1250 and 0 through 1188 respectively. Monicity permits
  cancellation in the residue polynomial ring. No pointwise inverse of b
  is used.
- The first list has 1249 slots and nonzero head modulo the prime.
  `Sylvester.lift` pads the second degree to the characteristic-zero
  degree of Q via `resultant_add_right_deg`. The only extra factor is
  a power of the first leading coefficient. Coprimality thus contradicts
  the zero resultant forced by evaluation of the Bézout identity and
  injectivity of the complex embedding. The observed 1184 is never a
  characteristic-zero hypothesis.

## Arithmetic cross-checks

I ran two supplemental FLINT checks via `SW_THREADS=1 SW_MEM_GB=1
swarm/sw run X274 -` with the Lean data read from Git. Both exited 0.

1. I adapted [X258's direct recurrence](../X258/compare.py) in memory,
   using [X242's decoder](../X242/review/direct.py). I read the stored
   terms as (a + bG)/den, substituted the two values of G above and
   reduced modulo the corresponding quadratic.
   The current, all ten z and y increments and every coefficient of
   the seven rows after reduction and shear matched on each profile.
2. From the shared rows I rebuilt the scaled cells, divided the F³
   column and took dense modular determinants in the stated row order.
   All three grids per profile matched (38 × 26, 39 × 26, 37 × 25).
   I also computed the 50 × 50 and 49 × 49 Sylvester determinants
   with the last column divided polynomially by b, on the full grids
   and at both scaled exceptions. The stored quotients matched, with
   degrees 1248 and 1184 and gcd 1 in each field. The reduced triples
   (d, dα, dβ) were (18891,25245,62767) and (19748,45583,47393).

## Applications and remaining scope

For example, `Jet.exclude_fast` supplies `fast_checked` and
`fast_projection (row_eq_cached fast_agrees.2.2)` to `fast_exclusion`.
`Jet.exclude_linear` supplies the corresponding linear proofs.
The original premises are just the profile quadratic and `Jet.Eight`
on arbitrary complex D, W, E, F, R, c. The four `certificate_*` lemmas
use `fast_eight` or `linear_eight` with D = L, F = n⁴ and c = c₁₂.
They discard the first-amplitude case hypothesis. The four
`Mixed.{fast,linear}_{absent,present}` callers supply the scaled tests
via `Transform.check` at (−1/2,1) and (20/583,0), respectively.

I also traced `Curve.fast_mixed`, `linear_mixed`, `fast_first` and
`linear_first` in `ClockCurveExclusionMixed` by source. They still use
the inherited `ordinary_partner` via `Common.mixed_test` at this pin.
`Full.regular` also uses `ordinary_table`, `finite_zero`, `finite_unit`,
`first_zero` and `first_unit` through the other branch and finite bounds.
These outer results and the whole of 25 are outside the 29 queries.
The pinned evidence sufficed without another local Lean build.
ORCH retains the combined pre-merge check. I ran no package audit or
comparator.

## Optional grouped-input change at `d94bb28`

**Sound reduction on inspection. Job 33424951 remains pending for this
review.** I restricted this assessment to `ClockProfileTail`, its inputs
and its use in `ClockProfileIdentity`. The relevant Q, C, M packed
lists are unchanged (generator hash comments changed). The Tail sources
and generator match `376ccc1` and the Tail data match the registered
digest at `d94bb28`.

The cut is after 211 of 881 raw M terms, before decoding. I checked the
slot boundary and used the order-six state above to evaluate the terms
with original slots 25 or higher. All seven suffix coefficients per
profile matched the proposed data **before** multiplication by U²/12.
`J.cut` uses append under `flatMap` and resumes the same right fold.
`saved` uses the proposed values at 0 through 6 and the original suffix
above 6. Given `TailCheck`, `Valid.splitMixed` gives the same function at
every order. Identity still targets `Agrees`. The four symbolic checks in
`376ccc1:swarm/X273/tail.txt` cover that argument. The closed
`fast_tail`, `linear_tail`, both revised agreements and the joint Lean
checks at the grouped pin still need a successful run. No speed or peak
improvement is established.

## Cluster assessment for ORCH

| Job | Reserved GiB | Elapsed | Batch peak KiB | Stage | Largest process KiB | Wall / user / system s |
|---|---:|---:|---:|---|---:|---|
| 33358497 | 256 | 00:43:52 | 46,501,940 | SylvesterApplication | 39,513,388 | 2435.18 / 2232.02 / 162.45 |
| 33403879 | 768 | 03:15:21 | 405,497,536 | ProfileSteps proof | 135,703,660 | 3675.67 / 3175.38 / 450.91 |
| 33403879 | same | same | same | ProfileIdentity | 401,794,724 | 7672.18 / 6288.54 / 1311.16 |

The two jobs are separate. The target scripts set one Lean thread and
build the stages in sequence. Identity alone reached about 411 GB
(383 GiB) for the largest process. The batch peak includes other
processes. These peaks do not add. Keep the simpler verified `abcd6dc`
proof available for integration now. The suffix split is the one
straightforward alternative already under test. Compare its total time
including Tail and the individual peaks if it passes. I see no reason
to delay acceptance for a memory target or start further optimization.
