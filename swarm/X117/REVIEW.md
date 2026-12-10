# Proof referee review of X117 (R20, K4b continued: the regular leaves)

Referee: proof referee (Opus), 10 Dec 2026. Branch X117, last commit a6404de. The proof commits are ef446a0 and
3d07795; a6404de changes `swarm/X117/NOTES.md`, `result.md` and only line breaks and whitespace in two proof files.
Rules: `rules/lean/PROOF_REFEREE.md`. Inherited verdicts: `swarm/X113/REVIEW.md`.

## 0. Verdict

The check passes. None of the four statements is proved. Each one is derived conditionally on named `sorry` lemmas,
12 in all, down from X113's 18:

| Lemma group | Count |
|---|---|
| New | 2 (`slope_trace_face`, `slope_mixed_face`) |
| Restated | 2 (the polar remainders) |
| Inherited unchanged | 8 |

The six lemmas that are gone now have kernel proofs, through routes that are shorter than the sources' and sound
(§4):
- `interior_mixed_face`, `singular_pivot_face` and `endpoint_mixed_resultants`;
- `subwall_linear_forms`;
- `constant_amplitude_gcd`;
- `unit_amplitude_faces`, `four_amplitude_slope` and `four_amplitude_profile`. These three are proved as
  residue-face lemmas, which is X113's recommendation R2.

Each of the four new or restated lemmas is exact and plausibly true. None restates its target, and every hypothesis
is supplied by the lane's own proof. They are smaller than what they replace:
- the two slope lemmas are bare face equations, where X113's three lemmas also carried the case eliminations;
- the two polar lemmas lost hypotheses that the chart point already supplies (§3.1).

For the two slope faces I recomputed the data in an engine that the lane did not use: the X78 verdict-5 referee's
engine, run with β symbolic. It gives exactly 1/8 of the lane's three polynomials with b = β·t·z (§3.2, check B).
That confirms the β normalization as well as the faces.

X113's recommendation R1 is taken. `RegularSubwall` (and `RegularSlope`) no longer import `QS.Proofs.EightRowsAreFour`,
as a transitive import check confirms. `RegularWallMoving` uses `EightRowsAreFour.proof`, which is now proved (X115).

No GAP. No frozen statement is touched, and none is proposed for change.

## 1. The check

I ran `SW_MEM_GB=3 SW_TIMEOUT=3600 swarm/sw lean X117 lean/check.sh` in `~/Code/mhd_wt/X117`, worktree clean at a6404de.
Result: **exit 0, PASS** (`review/check_full.txt`).
- **Register:** 230 rows, 190 of them frozen, 597 project files. Hashes match.
- **Forbidden constructs:** 0 hits.
- **Build:** exit 0.
- **Axioms:** 9697 declarations, only `propext`, `Quot.sound`, `Classical.choice`, plus `sorryAx` in `QS/Proofs/` and
  `QS/Lib/`.

No `--comparator` was asked for.

## 2. Status table (the four statements)

| Statement | Status | Named `sorry` dependencies |
|---|---|---|
| `RegularSlope` | sorry | `slope_mixed_face`, `slope_trace_face` |
| `RegularBoundedCentre` | sorry | `bounded_leading_profile`, `bounded_mixed_cubic`, `bounded_trace`, `bounded_transverse`, `flat_mixed_order`, `flat_radial_order` |
| `RegularSubwall` | sorry | `even_polar_remainder`, `other_polar_remainder` |
| `RegularWallMoving` | sorry | `even_polar_remainder`, `moving_amplitude_eliminants`, `other_polar_remainder`, `wall_normal_rows` |

All 12 lemmas are in namespace `QS.TStar.RegularChartPoint`. `EightRowsAreFour.proof` appears as proved.
`RegularWallMoving` lists `even_polar_remainder` because `residue_face_zero` refers to both remainder lemmas. The wall
itself uses only the third, eight-row case.

## 3. The `sorry` lemmas

### 3.1 Restated: the polar remainders (`QS/Proofs/RegularPolarFaces.lean` l. 74, 82)

**`even_polar_remainder`.** X113's hypothesis `hrows` (all eight rows vanish) is removed. The claim stays
face(polarJet) ∈ B·s·𝒪 for C3, W31, H30, H40, at ν B ≥ 0.

**`other_polar_remainder`.** `hrows` is now needed only in the unit-amplitude case
(`ν B = 0 ∧ ∀ i, row8 vanishes`). W11 and W30 need no row hypothesis.

- **Exact and true.** The claimed remainder is the same as in X113 (X113 REVIEW §3, B1: the sharp form of M154 Lemma
  1). Dropping `hrows` is sound because the rows involved vanish at every `RegularChartPoint`:
  - `RegularChartPoint.vanishes` gives every element of `J k`, which includes R0..R3.
  - C3 and W11 are field identities.
  - W30 and W31 are combinations of R1 and R2.
  - H30 = (4/3) R0 and H40 = 16 R3 (M154 REVIEW, Step 3; K4 sheet §2.5, "Four rows suffice").
  - Only H31..H33 and H41..H44 at the wall need R4..R7, and that case keeps the eight-row hypothesis.
- **Supplied.** Two callers use the lemmas.
  - `RegularSubwall` (`subwall_false`, `SubwallResidues`) uses only the `Even` disjunct and the W11/W30 disjunct.
  - `wall_false` uses the eight-row disjunct, with `hrows` from `EightRowsAreFour.proof` (proved).
- **Smaller.** The statements are unchanged apart from the hypotheses. The change only removes inputs that the chart
  point already supplies.

### 3.2 New: the supercritical slope faces (`QS/Proofs/SupercriticalFaces.lean` l. 178, 184)

`slope_trace_face` and `slope_mixed_face` share their hypotheses: `k.dl ≠ 0` and ν t + 2ν z < 0. Under these, the
residues of the slope jet satisfy one equation each:
- `trace x l p b h (dp) = 0` for `slope_trace_face`;
- `mixed x l p b h (dl) (dp) = 0` for `slope_mixed_face`.

The slope jet has x, ℓ, P = Dz/z, and b = βtz, which is integral by the proved `tz_bounded`. The polynomials are the
data `QS/Data/SupercriticalSlope.lean`: 8 times the w = 2 faces of X78's raw W11 and of W30 = W12 + W21.

- **Exact.** I checked the data three ways (`review/verify_x117.py`, transcript `review/verify_x117.txt`, all PASS,
  internally checked).
  - **A. Replay.** I replayed the generator with its write redirected. Its SHA-256 equals the register's and the file's
    on disk (71e104b1…), and the worktree is unchanged afterwards. The source hash is asserted by the generator.
  - **B. Engine recomputation.** The X78 verdict-5 referee's own engine (`swarm/X78/review/v5/own_v5_faces.py`) has
    its own Frenet dictionary and Laurent arithmetic and reads the raw X64/X73 rows. That referee ran it at β = 1.
    I ran it here with β symbolic.
    - **The faces.** For C3, L4_W11 and W30, the w = 2 face consists of exactly two layers, of spin degrees j₀ and
      j₀+1.
    - **Every w in (1, 2).** The face is the single layer j₀, the intersection of the faces at w = 1 and w = 2.
    - **Comparison.** After substituting x₁ = h − x² + β·B (B = res(tz)), ℓ₁ = u, z₁ = p and z₂ = v + p², each
      engine face equals **(1/8)·(the lane's polynomial at b = β·B)**. There is no leftover power of β. So the
      identification b = res(βtz) is right at general β, not only at X78's β = 1.
    - **The cases w < 2.** The extra layer then has residue 0, as does b̄. The single face equation therefore covers
      the whole range 1 < w ≤ 2. The upper bound w ≤ 2 is ν(tz) ≥ 0, which the slope jet gets from the proved
      `tz_bounded`.
  - **C. Transcript lines.** The lane's three polynomials reproduce X78's transcript lines:
    - 2·radial + trace = −4(13XP − 5X² + h + 5B);
    - the L-coefficient of the C face is ∝ (40B − 7X² + 4h)/(13X);
    - the exceptional quartic 6265X⁴ − 2168X²h + 976h² appears;
    - at b = 0 the mixed face is ∝ (13230X⁸ − …)/(X²(4h − 7X²)²).
  - **The radial face.** The same generator's radial face is proved in Lean from the frozen velocity row
    (`slope_radial_face`). This is a kernel check of the same face selection on the third row.
- **True.** These are face transfers of a field identity (W11) and of an R1/R2 combination (W30). Both vanish at every
  chart point. The precision argument is X78's (the graph's [0d12eb98], ACCEPTED, with the referee's own engine): every
  letter is integral at a D-regular place, and all layers outside the face have strictly larger valuation. What the
  lemmas still need is the raw-row ↔ chart-row dictionary and an integral remainder. That is the same work as the
  polar remainders, with two small elements. The lane's hint A = tz, r = 1/(tz²) is correct: 1/z = A·r, t = A²·r,
  and ν r > 0.
- **Supplied.** The only caller is `half_bound`, which supplies both hypotheses by `by_contra`.
- **Smaller.** Each is one face equation at the residue. They replace X113's three lemmas, which each bundled a face
  transfer with a terminal elimination. The elimination (`SupercriticalSlope.impossible`) is now kernel-checked.

### 3.3 Inherited unchanged

- **`RegularBoundedCentre` (six lemmas).** These are `bounded_leading_profile`, `bounded_mixed_cubic`,
  `bounded_trace`, `bounded_transverse`, `flat_radial_order` and `flat_mixed_order`. The file is unchanged since
  X113, and X113's verdicts stand (exact, true; kind-10 regular exact congruence charts after clearing 1/c, 1/d;
  `bounded_leading_profile` needs X75's "S varies" argument).
- **`moving_amplitude_eliminants`.** Its statement and caller (`wall_amplitudes`) are unchanged. The only change is
  that `wall_amplitudes` now takes the fixed-amplitude case as an argument, which `wall_false` proves.
- **`wall_normal_rows`.** The statement is unchanged. `WallProfile` moved to `ExceptionalWallProfile.lean` as a
  public definition with the same eleven conjuncts. Its hypotheses are supplied:
  - `hprof` comes from the now-proved `four_amplitude_profile`;
  - `hL` comes from `four_amplitude_slope`;
  - `hrows` comes from `EightRowsAreFour.proof`.

I found no lemma that fails step 3.

### 3.4 What is left, by kind of work

- **Face transfers with an integral remainder.** Four lemmas: the two polar remainders and the two slope faces. They
  share one missing piece: the raw Frenet row ↔ chart row dictionary (K4 sheet §4, "one stated lemma, shared with K2").
  Stating and proving that once would serve all four. `wall_normal_rows` is a precision lemma of the same kind, one
  layer further.
- **Bounded centre.** Five lemmas are exact congruence charts. `bounded_leading_profile` needs a genuine argument
  (X113 REVIEW §3 B).
- **`moving_amplitude_eliminants`.** X83's eliminations over ℚ(b). The lane's slope route already uses X111's
  specialization lemma (coprimality at a specialization). The same tool may give the coprimality over ℚ(b) that X113
  REVIEW said the frozen 7b does not cover.

## 4. Departures from the sources (all kernel-checked; each a sound replacement)

1. **Supercritical slope (X78 l. 13-37).** X78 splits 1 < w < 2 from w = 2, splits the pivot case, and uses W31
   resultants. The lane instead works in the projective coordinates y = h/X², b = B/X², ℓ/X, P/X:
   - It uses one elimination from C3, W11 and W30.
   - It eliminates ℓ from the linear constraint even where its coefficient vanishes.
   - Two coprime polynomials in b remain, at y = 0.
   - Transcendence of X̄ gives transcendence of y for h ≠ 0. The case h = 0 is direct.

   No W31 is needed. This is sound, and it is simpler than the source.
2. **Constant amplitude at the wall.** `constant_amplitude_false` replaces X83's coefficient gcd. It works over any
   field of differential constants, and it also excludes b = 1.
3. **b = 1.** `unit_amplitude_faces` follows from W11, W30 and W31, as X113's check B2 predicted.
4. **b = 4.**
   - **Slope.** `four_amplitude_slope` uses only W11 and C3, through three differentiations and a specialization at
     X = 0. X83 used a gcd with W30, W31, H33 and q'''.
   - **Profile.** `four_amplitude_profile` uses only the three radial faces C3, H30 and H40. X113's check B4 used all
     13 faces.

   Both are sound and use fewer rows than the sources.
5. **Subwall linear forms.** The lane computes in the quotient of 𝒪 by the elements of valuation > μ. This is M154
   Step 3 with the B·s precision of `even_polar_remainder`.

## 5. Data

`QS/Data/SupercriticalSlope.lean` has the register row `draft X117`, with the generator command and SHA-256. Check A
replays the generator. The file is imported only by `QS/Proofs/` files (`SupercriticalElimination`,
`SupercriticalFaces`), so no frozen statement depends on it. It holds 162 integer literals, the largest 2.3·10¹¹, so
there is no 2⁶⁴ hazard. The data are ring expressions, so no `QS/Tests` evaluation is required.

## 6. GAPs and frozen statements

- The lane reports no GAP, and I found none. Every claim of `result.md` that I traced agrees with the check and the
  files, including "no dependency on `EightRowsAreFour.proof`" for the subwall.
- Proposed changes to frozen statements: none.
- Planning observation, not a GAP: inside `wall_false`, the faces C3, W11, W30, W31, H30 and H40 could be taken
  without the eight rows. The eight rows enter the wall only through `wall_normal_rows`, and perhaps through
  `moving_amplitude_eliminants`. Since `EightRowsAreFour` is proved, this does not matter.

## Files (`swarm/X117/review/`)

- `check_full.txt`: the full check output (PASS).
- `verify_x117.py`, `verify_x117.txt`: checks A (generator replay, lint), B (the faces in the X78 verdict-5 referee's
  engine at symbolic β) and C (X78's transcript lines from the lane's polynomials). All PASS, 1.3 s. Run it from the
  worktree root with `swarm/sw run X117 swarm/X117/review/verify_x117.py`.

Lean: X117, commit a6404de, check passed
