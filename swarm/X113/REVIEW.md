# Proof referee review of X113 (R20, K4b: the regular leaves)

Referee: proof referee (Opus), 10 Dec 2026. Branch X113, last commit 70d22ec (proof commit 659a446; 70d22ec
changes only `swarm/X113/NOTES.md` and `result.md`). Rules: `rules/lean/PROOF_REFEREE.md`.

## 0. Verdict

The check passes. None of the four statements is proved: each is derived conditionally on named `sorry` lemmas,
18 in all (3 + 6 + 3 + 6), and `RegularSubwall`, `RegularWallMoving` also on the frozen `EightRowsAreFour.proof`
(still `sorry`, another lane's). Every one of the 18 statements is **exact** against its source and **plausibly
true**. None restates its frozen target, and every hypothesis is supplied by the lane's own proof. Three of them
(`endpoint_mixed_resultants` given `hx`, `flat_mixed_order`, `constant_amplitude_gcd`) contradict their own
hypotheses: each is a whole terminal case of its source, written in the form of the source's final computation. That is acceptable, though restating them as the computed congruence would make them smaller (§3).
I found no lemma that fails step 3. The parts proved outright are sound. Where they depart from the sources they
are faithful, and simpler in places (§4). The two data files feed only proofs (§5).

Two corrections to `result.md`, both about planning rather than mathematics:
- The six `RegularBoundedCentre` lemmas do **not** need a missing format. They are exact congruences modulo powers
  of one parameter t, with integral letters, which is X99's "exact congruence chart" (`CertRegularCoeffSound`, kind
  10 regular mode). The exclusion X106 inherits from X99 is about *truncated* series with coefficients in a residue
  field of transcendence degree one (`swarm/X99/REVIEW.md` l. 141-146). These certificates still have to be
  generated, D1 does not contain them, and the chart rows must first be cleared of 1/c, 1/d. Separately,
  `bounded_leading_profile` needs a genuine argument that no certificate gives: X75's growth argument (§3, group B).
- `RegularSubwall` does not need `EightRowsAreFour`. The source and the K4 sheet (§2.5: "Four rows suffice") use only
  C3, W11 (field identities) and R0..R3. The dependency comes from the hypothesis `hrows` (all eight rows) of the
  two polar remainder lemmas. Splitting off a four-row version for the subwall rows (C3, W11, W30, W31, H30, H40)
  removes it.

## 1. The check

`SW_MEM_GB=4 swarm/sw lean X113 lean/check.sh` in `~/Code/mhd_wt/X113`, worktree clean at 70d22ec (only
`swarm/X113/review/` untracked): **exit 0, PASS** (`review/check_full.txt`). 192 register rows, 190 frozen, hashes
match. Forbidden constructs: 0 hits. Build exit 0. Axioms: 6242 declarations, only the three standard axioms plus
`sorryAx` in `QS/Proofs/`, `QS/Lib/`. No `--comparator` was asked.

## 2. Status table (the four statements)

| Statement | Status | Named `sorry` dependencies |
|---|---|---|
| `RegularSlope` | sorry | `interior_mixed_face`, `singular_pivot_face`, `endpoint_mixed_resultants` |
| `RegularBoundedCentre` | sorry | `bounded_leading_profile`, `bounded_mixed_cubic`, `bounded_trace`, `bounded_transverse`, `flat_radial_order`, `flat_mixed_order` |
| `RegularSubwall` | sorry | `EightRowsAreFour`, `even_polar_remainder`, `other_polar_remainder`, `subwall_linear_forms` |
| `RegularWallMoving` | sorry | `EightRowsAreFour`, `moving_amplitude_eliminants`, `constant_amplitude_gcd`, `unit_amplitude_faces`, `four_amplitude_slope`, `four_amplitude_profile`, `wall_normal_rows` |

All 18 lemmas live in namespace `QS.TStar.RegularChartPoint`. The two polar remainder lemmas
(`QS/Proofs/RegularPolarFaces.lean`) are public. The status line of `RegularWallMoving` does not list them, because
its three residue-face lemmas bundle their own transfer (§3, recommendation R2).

Proved outright and used: `x_bounded`, `tz_bounded` (the first two conjuncts of `RegularSlope`), `bounded_velocity`,
`sum_order`, `subwall_speed`, `subwall_leading`, `subwall_profile_of_faces`, `residue_face_zero`,
`polar_residue_motion`, `WallMinor.determinant_unit`, `valuation_mulVec_gt_iff`, the `ResidueIndep` transfers
(`QS/Lib/RegularPlaceResidue.lean`), and the case analyses in `half_bound`, `bounded_false`, `subwall_false`,
`wall_amplitudes`, `unit_amplitude_false`, `wall_false`.

## 3. The 18 lemmas

Each lemma was read against its source. Where the source output is a polynomial, I compared it term by term. For
five lemmas I recomputed the claimed identity from the generator's own input (`review/verify_x113.py`, transcript
`review/verify_x113.txt`, all PASS, internally checked).

### RegularSlope (X78 `logarithmic_unbounded.md` l. 13-37, transcript `logarithmic_faces.txt`)

| Lemma | Exact? | True / smaller | Work it carries |
|---|---|---|---|
| `interior_mixed_face` (1<w<2: `hw`, `0<ν(βtz)`) | yes: `interiorPoly` = the transcript's "1<w<2 mixed sum" numerator 13230X⁸−19775X⁶h+12712X⁴h²−1844X²h³+672h⁴; the denominators 13X, 7X²−4h are units by transcendence | true; one case of three | face transfer at 1<w<2, then a rational-function identity in ℚ(X,h) with ∂=(h−X²)d/dX |
| `singular_pivot_face` (w=2, pivot 40B−7X²+4h ∈ 𝔪) | yes: `pivotPoly` = "Exceptional C3 ... 6265X⁴−2168X²h+976h²" | true; one case | face transfer at w=2, then a small residue identity |
| `endpoint_mixed_resultants` (w=2, pivot a unit) | yes: the transcript's gcd X² (h=1) and X²⁰ (h=0); weighted homogeneity in (X,h) covers every h | true; under `hx` the conclusion `0<ν(x²⁰)` is equivalent to False, so the lemma is the whole case | face transfer at w=2, ∂F, two resultants Res_B |

β-normalization: X78 sets β=1. The lane's `amplitude = β·t·z` has weight 2, like h, so both polynomials and the
pivot are the source's in unnormalized variables.

Simplification for `endpoint_mixed_resultants`: since X̄ is transcendental, one resultant Res_B(F,G) ∈ ℂ[X], if
nonzero, already gives the contradiction. The gcd, and with it any coprimality certificate, is unnecessary. Restating
the conclusion as `R(x) ∈ 𝔪` for a stored R (kind 7a) makes the lemma a calculation.

### RegularBoundedCentre (X78 `regular_center.md`, X75 `regular_position_prime.md`, transcript `regular_check.txt`)

| Lemma | Exact? | True / smaller | Work it carries |
|---|---|---|---|
| `bounded_leading_profile` | yes: `BoundedProfile` is X78's list at h≠0 (where hω_G=0 forces ω_G=0, so all G-terms vanish) and at h=0 (ℓ_FG=−2g, ℓ_GG=−g², m=(8,6g,4g²,2g³), h_FFF=h_FFFF=0); `0<ν S` is S̄=0 | true; smaller (first stage), but the largest lemma | rows modulo t, X75's proposition **including its "S varies" case**, then coefficient comparisons in the transcendental X̄ |
| `bounded_mixed_cubic` | yes: X75's cubic at ω_F=4, h_FF=5h, hω_G=0 is S(8S²−10xS−8x²+2h) (checked by hand); no `hx` is needed, since the derivation only substitutes and differentiates | true | a congruence mod t |
| `bounded_trace` | yes: transcript "D²Y=x(P+2βω_G)" | true | a congruence mod t |
| `bounded_transverse` | yes: the transcript's two first transverse coefficients, −8x²Y²/3 and 8x²Y³−8xY²P+8xYs₀ (+2βh or −8xY²βg); the lane's single formula covers both h cases | true | two coefficients mod t² |
| `flat_radial_order` | yes: C3/t ∈ 2βY + (Y,P)² + t(Y,P) + t²𝒪, with ν P ≥ ν Y | true | the three-order recursion (pivots 4x/3 and −2, units) and an elementary min estimate |
| `flat_mixed_order` | yes: W30 ≡ −32β³t³ mod t⁴ on Y,P ∈ t²𝒪; the conclusion `4νt ≤ ν(−32β³t³)` is equivalent to False | true; the terminal step | the same recursion and one congruence mod t⁴ |

### RegularSubwall (M154 `subwall.md`, Lemma 1 and Steps 1-3; M154 REVIEW verdict 1)

| Lemma | Exact? | True / smaller | Work it carries |
|---|---|---|---|
| `even_polar_remainder` (C3, W31, H30, H40: face ∈ B s 𝒪, s = 1/z, for ν B ≥ 0) | yes: M154 Lemma 1's even case in its sharp form. Layer a ≥ 1 monomials TᵃZʲ with a+j even are B^{(a+j)/2} sᵃ, so ν ≥ ν t + ν z = ν(Bs) | true, given (P), (F1) and the raw-row ↔ chart-row dictionary | transfer of four rows to polar letters |
| `other_polar_remainder` (W11, W30 after the factor Z; every row at ν B = 0) | yes: odd monomials give B^{(a+j−1)/2} sᵃ; H32, H42, H44 (files ρ₀/B, ρ₀/B²) are in s𝒪 when B is a unit | true, same conditions | transfer of 13 rows |
| `subwall_linear_forms` | yes. **Check B1:** on `SubwallProfile` (both h=0 and ω_G=m_GGG=0) the zeroth order of C3, H30, H40 vanishes, and their first order in (n, Dn, B) is exactly the Lean matrix (rows 4C3, 6H30, 24H40). The only other linear term is the βBs part of Dℓ, of valuation > ν B. DP enters only multiplied by B. Determinant −128x³ = 576·(−2/9)x³ | true, given `even_polar_remainder` | a `ring` identity on the existing face data, plus bookkeeping |

### RegularWallMoving (X83 `wall.md`; transcripts `F_Q`, `G_Q`, `constant_Q`, `exceptional`, `normal`)

| Lemma | Exact? | True / smaller | Work it carries |
|---|---|---|---|
| `moving_amplitude_eliminants` (∂b̄ ≠ 0) | yes: X83's F/G charts and the Bézout over ℚ(b) give q(b̄)=0 with q ≠ 0; if c(b̄)=0, q=c works | true; one chart case | residue faces, W11/W30 solved for u, v, the factors F·G of W31, J, J₁, J₂, resultants up to degree (151,18), gcd over ℚ(b) |
| `constant_amplitude_gcd` (∂b̄ = 0) | yes: `constant_Q.txt` "32B²(B−4)(B−1)²" | true; contradicts its own hypotheses (terminal case) | l-resultants, coefficient gcd in ℚ[b], and X̄ transcendental over the differential constants (∂X̄ ≠ 0) |
| `unit_amplitude_faces` (B̄=1) | yes. **Check B2:** with P=L/2 and the W11 pivot u=−(3L²−9LX+10X²−4h)/2, W30 = (3/4)(L²−2LX+2X²−2h) and W31 = (3/8)(4L³−18L²X+28LX²−4hL−17X³+9hX) identically | true | residue faces + `linear_combination` |
| `four_amplitude_slope` (B̄=4) | yes. **Check B3:** with the W11 pivot, the iterated invariant gcd of W30, W31, H33, q''' in ℚ(X,h)[L] is 3L−4X, as in `exceptional.txt` | true | residue faces + a Bézout identity with stored cofactors |
| `four_amplitude_profile` (B̄=4, L̄=4X̄/3) | yes. **Check B4:** the X-coefficients of all 13 faces at B=4, L=4X/3, P=2X/3 generate exactly `WallProfile` (h=1, h=3); this is X83's ideal with h restored by weights | true | residue faces + coefficient comparison, as in `SubwallProfiles` |
| `wall_normal_rows` | yes as far as it can be checked: the matrix is generated from X83's own `wall_normal.py` (replayed, check A). The columns n=a(ℓ−4x/3), aD, v=(B−4)/4, T=2βa²/z, m_FFF·T agree with X83's n, D, Z−2, βT, mβT, up to products of two normals (valuation ≥ 2μ) and the weight scaling (x, ℓ, D weight 1, h weight 2, βT weight 2, B weight 0) | true | rows through their next layer (the forcing column comes from layer T¹, which the face file does not hold), their D-derivatives, and the 2μ precision |

### Grouped by kind of work

**A. Identities the kernel can check from generated data**
- *No certificate format needed* (`ring`, `linear_combination` and coefficient extraction on `QS/Data/RegularPolarFaces`,
  as the lane did in `SubwallResidues` and `SubwallProfiles`):
  - `subwall_linear_forms`, given `even_polar_remainder`;
  - `unit_amplitude_faces`, `four_amplitude_profile` and `four_amplitude_slope` (its Bézout cofactors stored, kind 2),
    given `other_polar_remainder`;
  - the residue halves of `interior_mixed_face` and `singular_pivot_face`.
  
  Checks B1-B4 show the needed identities hold.
- *Kind 7a (stored resultant)*:
  - `endpoint_mixed_resultants` (one resultant suffices);
  - `constant_amplitude_gcd`, plus the coefficient gcd as a kind-2 identity in ℚ[b];
  - `moving_amplitude_eliminants`, plus derivative identities (kind 3). Its coprimality over ℚ(b) is **not** covered
    by the frozen 7b, which is univariate over ℚ. It needs a double resultant through 7a (degree in b up to about
    83·20+100·15, probably over 2 MB), or 7b at a specialization b₀ plus a small new lemma that coprimality at a b₀
    with nonvanishing leading coefficients implies coprimality over ℚ(b).
- *Kind 10 regular (exact congruence charts, `CertRegularCoeffSound`)*: `bounded_mixed_cubic`, `bounded_trace`,
  `bounded_transverse`, `flat_mixed_order`, `flat_radial_order`, and the row part of `bounded_leading_profile`.
  The chart is in t with letters x, Y, P, s=S/t and the corrections with their jet towers, with kind-5 pivots for the
  recursion. One obstacle: in regular mode the residual must be free of inverse symbols. At this place c, d ∈ 𝔪, so
  the chart rows must first be cleared of 1/c, 1/d. The frozen clause-T clearing (`CertTwistClearSound`; its twisted
  jets are X78's Bishop jets Q_j) is the format for that. M152's pilot `dreg_a5f03b8f_first` covers only the C3 step,
  which the lane proved outright from the field tables.
- *Kind 8*: not needed. The 9×9 wall minor is proved by a kernel-checked integral left inverse.

**B. Valuation estimates or arguments that are not identities**
- `bounded_leading_profile`: X75's "S varies" case argues on the residue curve ℂ(X, S) (S integral over ℂ[X] and
  O(X) at the places over X=∞, the field ℂ(X, √(h−X²)), opposite signs at the two places at infinity). It is a
  genuine argument about places of the residue field. This is the one substantive non-computational step among the
  18. With `hx` it is needed, unless a ∂-invariance argument on the cubic's factors over ℂ(X) replaces it.
- `wall_normal_rows`: a precision lemma at the wall (layers T² and above, and products of normals, ≥ 2μ; D
  preserves the cutoffs). This is elementary but new.
- `flat_radial_order`: the min estimate, elementary.
- `constant_amplitude_gcd`: X̄ transcendental over the differential constants (since ∂X̄ = h − X̄² ≠ 0), small.

**C. Needs a format that does not exist yet: the face transfers**
- With **two independent small elements**, no frozen format applies: s = 1/z and B = tz² in the subwall
  (`even_polar_remainder`, `other_polar_remainder` at ν B > 0), s and tz in the interior slope case
  (`interior_mixed_face`). Kind 10 takes one parameter. Kind 11 gives residue-level forms at one fixed integer weight
  vector and a normalized uniformizer, not a cone of weights and not a remainder in B s𝒪. M154 says the same
  ("Evidence": "Not done: a certificate in M152's format ...").
- The lane's own route needs no new certificate format, only new data: an exact identity "normalized row = face +
  s·B·u" with u a polynomial in the integral polar letters (x, ℓ_j, P_j, B, s). That means the raw-row ↔ chart-row
  dictionary (K4 sheet §4, "one stated lemma, shared with K2"; kinds 2 and 4) and the polar-letter expansion of
  C3, W11, R0..R7.
- At the wall and at w=2 there is a single small element s = 1/z (the other polar remainder cases,
  `singular_pivot_face`, `endpoint_mixed_resultants`, `wall_normal_rows`). The same identity route works there.
  Kind 10 regular, with s as parameter, would also need the c,d clearing first, since c, d ~ ±1/(4s) and 1/c has no
  finite window. Nobody has tried it.

## 4. Departures from the sources (all kernel-checked; each a sound replacement)

1. **x bounded** (`x_bounded`, `RegularSlopeBound.lean`): X78 uses the dominant term −T⁻⁶x⁶/4 of C3. The lane instead
   uses the frozen velocity sum D_u + D_v (`velocityRow_zero`, from the field tables) at s = 1/x. At s = 0 the scaled
   row reduces to m·n·(−12j + 4P) with residues m=1, n=−1, j=1, P=2, giving 4 ≠ 0 (checked by hand; in Lean
   `norm_num` on the residue). It uses no rows and no residue hypothesis. It is sound, and the K4 sheet itself calls
   C3 a field identity.
2. **tz bounded** from level two (D_a): the same as the source.
3. **Singular pivot at w=2:** X78 argues "B = X²−h, h = 11X²/12, inconsistent". The lane uses "the quartic is a
   nonzero polynomial at the transcendental X̄". Simpler and sound.
4. **Bounded centre:** the first C3 congruence mod t𝒪 is proved from the frozen D_u, D_v at any ramification
   (`bounded_velocity`). S ∈ t𝒪 (unit cofactor 2h−8x²+S(8S−10x)), h=0 (from 2βh), g=0 (from the trace) and the final
   `omega` steps follow X78 exactly.
5. **Subwall:** s = 1/z with t = B s² replaces the cover T = √t (an exact identity, no clause E). (L−2X)(3L−4X) = 0
   comes from (35W11−W30)/8, which is M154 Step 1. The root 3L=4X is excluded through W31 after two derivatives,
   giving the factor x(3h−5x²), as M154's 2X(3h−5X²)/27. The profile from the three radial faces is Step 2. Both
   are sound.
6. **Wall, B̄ = 1:** X83 iterates a gcd with H33 and q'''. The lane uses a Bézout identity in W30, W31 alone, with
   q = 9X⁶−42hX⁴+65h²X²−32h³ = (X²−h)(9X⁴−33hX²+32h²) (expanded by hand). It is sound given `unit_amplitude_faces`,
   whose two equations check B2 confirms.
7. **Wall, B̄ = 4, first order:** (B−4)/4 and 2/z replace Z−2 and T. The differences are products of two normals.
   The minor's nonvanishing is a kernel-checked left inverse at x=2 (det −4940587520/9 times the row scales, also
   asserted by the generator, replayed), transferred to the transcendental a·x̄.
8. **Split of the wall amplitudes** by ν(δB): if b̄ is a constant c, then δ(B−c) = δB ∈ 𝔪 by regularity,
   contradicting the case hypothesis. Sound.

## 5. Data

- `QS/Data/RegularPolarFaces.lean` (from M154 `lane/faces_hsym.txt`) and `QS/Data/RegularWallMinor.lean` (from
  X83 `wall_normal.py`), both with register rows `draft X113`. Check A replays both generators with their writes
  captured: the SHA-256 values equal the register's and the files on disk (e0c16d3a…, 99bda5d9…). `git status` is
  clean afterwards. The generator's "written" line in the transcript is its own print; the write was intercepted.
- They are imported only by `QS/Proofs/` files (RegularChart, RegularVelocity, RegularPolarFaces, SubwallResidues,
  SubwallProfiles, RegularSubwall, RegularWallMinor, RegularWallMoving). No file in `QS/Statements/` or `QS/Defs/`
  was changed or imports them. **No frozen statement depends on them.**
- Integers are at most 12 digits (no 2⁶⁴ hazard). The data are ring expressions, not `MvPolynomial` term lists, so
  no `QS/Tests` evaluation is required.

## 6. GAPs and frozen statements

- The lane reports no GAP and proposes no change to a frozen statement. I agree: every source step I traced matches.
- Not GAPs, but planning points:
  - **R1.** Drop `EightRowsAreFour` from `RegularSubwall`: give the polar remainder lemmas a four-row hypothesis for
    the rows the subwall uses.
  - **R2.** Restate `unit_amplitude_faces`, `four_amplitude_slope`, `four_amplitude_profile` (and
    `singular_pivot_face`, `interior_mixed_face`, once a slope-regime analogue of `residue_face_zero` exists) on the
    residue faces. They then become pure residue algebra, provable now from the existing face data. Together with
    `subwall_linear_forms`, they are the cheapest next proofs.
  - **R3.** `endpoint_mixed_resultants`: one resultant suffices.
  - **R4.** Correct `result.md`'s format claim for the bounded centre (§0).

Proposed changes to frozen statements: none.

## Files (`swarm/X113/review/`)

- `check_full.txt`: the full check output (PASS).
- `verify_x113.py`, `verify_x113.txt`: checks A (generator replay) and B0-B4 (face identities), all PASS. Run from the
  repository root: `swarm/sw run X113 swarm/X113/review/verify_x113.py`.

Lean: X113, commit 70d22ec, check passed
