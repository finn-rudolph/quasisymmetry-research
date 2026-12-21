# NL2b · the map, the new obligations and the migration

M329, 21 Dec. For C1 and C2 (the 25 side), D0 and the orchestrator. It goes with [NL2a](NL2a.md) (statements) and
[map.tsv](map.tsv) (one row per use).

**Evidence.**
- Static scans of the sources and import headers at `e17a7a9`, in [scan/](scan/). Their totals agree with the
  brief's `curve_uses.txt` (65 direct uses) and with X313's `price.txt` (101 cut modules, the direct cut edges).
  Line numbers were verified by reading the sources.
- Costs come from the per-module times of the verified build 33884030, under the assumption that Lake rebuilds
  every module downstream of an edit. Job m4 tests that assumption.
- Sizes are heuristic.
- No Lean was run locally: this lane's sandbox hides `~/.elan`. The Lean snippets below are unchecked sketches.
  Only the cluster query level5 ran Lean, as a reader of the verified build.
- X325's statement drafts at 10d83f5 (copy in [x325/](x325/)) match NL2a word for word. X325 reports that the NL2a
  probe elaborates (NL2a §8). There is no mismatch with this document.
- Cluster: the declaration-level query level5 is done (§6.1) and confirms the map. The rebuild measurement m4 is
  pending (§6.3).

## 0. Summary

1. **Only three kept modules read level five:**
   - `ClockDiskInputIncrements`, in `base_five_columns`, `_cancel` and `_unit`;
   - `ClockEndBalanceBounded`, in the four `*_raw` lemmas, through `u.base_five Quintic.five_identity`;
   - `Proofs.ClockCurveExclusionFilters`, in `Half.filter` and `Matched.filter`, through `Quintic.checked_five`.

   The other level-five readers lie in X313's cut. Of the 88 rows of map.tsv, 70 are generic in r or read level
   four, which P5 supplies after a bound edit.
2. **Only two kept modules on this route import the cut** (X313 price.txt, "direct cut edges"): Bounded (three
   imports) and Filters (seven).
   - Through `Proofs.ClockCurveExclusionLocal` → Bounded, the chain from Local to Spin inherits 27 cut modules.
   - Three moves fix this: Local's three old-route declarations go to a new `LocalSix`, Bounded's P5 lines go to a
     core, and `Full.exclude` leaves Filters. About 13 modules rebuild (§3.1). A static check passes (§6.2).
   - At the declaration level, job level5 finds no P5 root that uses level five (§6.1).
3. **The bounded classification needs no new end analysis.** `Stationary.speeds` already returns the three ratios,
   and P5 pieces exist for each one: the signature and the missing pairs. New work: a `classify5` with a third
   alternative `Calm5` at ρ = 3/4, and a `SmallType5` with its ordinary and divergent checks. About 150 lines,
   mostly copies (§4, N2–N5).
4. **The frequency filter is the one sizeable new proof.** 25F (NL2a §5) replaces the Half and Matched filters. It
   does not depend on `Curve` and is 500–900 lines (§4, N9).
5. **Migration: index `Curve` by its level.**
   - Add one field `lvl` with 3 ≤ lvl ≤ 4, and generalize `Curve` in place in one planned merge.
   - That merge rebuilds 610 modules: 68,759 s, peak 540 GB while the old route is present. Its wall time is at
     least 5.4 h for any number of cores, because of the `ClockProfileSteps` → `ClockProfileIdentity` chain (§5.2).
     If Lake stops at unchanged interfaces (job m4), it rebuilds far fewer.
   - Every other step adds files or rebuilds at most about 20 modules.
   - **This departs from the wording of the decision "a weaker structure beside `Curve`".** §5.4 explains why: the
     only weaker structure that both routes can project to while keeping `k_pole` is indexed by level. It also
     prices the literal alternatives.

## 1. The map (item 1)

[map.tsv](map.tsv) has 88 rows, one per use, with these columns:
- module;
- `CUT` if the module is among X313's 101;
- line, declaration, field and kind;
- the edit under `lvl`;
- the source line.

[scan/decl_map.py](scan/decl_map.py) generated it. It finds every direct use of `rows`, `active` and `finite` on a
`Curve` (the brief's 65), plus the lemma families with literal level bounds. It works on the text, so it cannot see a
use through a derived object that names neither a field nor a bound. Merge 1's build would fail on such a use, and
job level5 finds it earlier (§6).

| kind | what the use does | kept | cut | edit under `lvl` |
|---|---|---:|---:|---|
| gen | passes `u.rows`, `u.active` or `u.finite` to a lemma generic in r (`pilot_equations`, `pilot_of_active`, `recover_late`, `reduced`, `riccati`, `corrected_same`, `corrected_vars`, `jet_model`, `D_x`, `clock_of_state`) | 41 | 3 | the literal bound proofs (`(by decide : 2 ≤ 4)`, `le_rfl`) become `u.two_le` and `u.le_four` (27 rows); 14 rows need no edit |
| L4 | reads `Q d 4` or `C d 4 i` (`u.rows.2 4 (by decide) …`) | 5 | 4 | `(by decide)` becomes `u.four_le : 4 ≤ u.lvl + 1` |
| bound | a family that quantifies `m ≤ 5` or `n + 1 ≤ 4` where it reads rows (`FrameStep.zero_column`, `regular_slot`, `advance`, `shape_mem`; `FrameDelta.delta_mem`; `FrameFree.raw_free`; Incr `baseC_eq`, `baseQ_eq`) | 12 | 0 | `m ≤ u.lvl + 1` and `n + 1 ≤ u.lvl`; ambient memberships keep `m ≤ 5` |
| deg | the active degree `j ≤ 4` from `u.active` (`k_pole`, `not_unit`, `FrameEnd.regular_modes`, `frame_zero`) | 5 | 0 | `j ≤ u.lvl`; the phase laws take `hj.trans u.le_four` |
| L5 | reads `Q d 5` or `C d 5 i` (P6) | 9 | 9 | old route only, through a hypothesis `h6 : u.lvl = 4` |
| **total** | | **72** | **16** | 33 modules: 26 kept, 7 cut |

**All 18 uses of level five.**
- **Kept (9):**
  - `ClockDiskInputIncrements`: `base_five_columns` (line 100), `base_five_cancel` (119), `base_five_unit` (125).
  - `ClockEndBalanceBounded`: `half_four_raw` (77), `half_two_raw` (87), `three_quarters_raw` (115) and
    `full_four_raw` (123), each through `u.base_five PressurePlace.Quintic.five_identity`. Their consumers are
    `half_quartics`, `full_quartic` and `Stationary.classify`, then `stationary_parameters`, `bounded_parameters`,
    `bounded_pole` and `local_type`.
  - `Proofs.ClockCurveExclusionFilters`: `Half.filter` (38) and `Matched.filter` (49), each through
    `Harmonic.*_end … Quintic.checked_five`. Their consumers are `Half.exclude`, `Matched.exclude` and `exclude`.
- **Cut (9):**
  - `ClockDiskInputFiveCurve.disk_transfer5` (75, 76);
  - `ClockHarmonicFifth.source` (89, 90);
  - `ClockHarmonicReduced.by_rep` (93);
  - `ClockDiskInputBaseFive.base_five` (46) and `base_five_combinations` (63);
  - `Proofs.ClockDiskInputFive`: `five_identity` (24) and `five_input` (33).
- **A correction to map.tsv.** Its two rows for `Proofs.ClockDiskInputFive` say "Half/Matched filters stay in
  Filters". They should say "cut; old route only: feeds Bounded's `*_raw` through `base_five`". I could not
  regenerate the file in this session because a tool call was refused.

**The other fields.** `u.finite` is read twice, generically: `.2 0` in `Domain.state` and `.1` in
`Modes.algebraic`. Mode membership through degree four comes from the phase laws, not from `finite`, so
`FiniteClockStateAt s lvl` is enough.

**Why the activity bound must equal the rows bound.**
- `k_pole` (`Proofs.ClockCurveExclusionLocal`:63) takes the active pair from `u.active`, of degree l.
- It then calls `frame_zero` with `l ≤ 4`. Through `ZeroFrame.regular_modes`, that reads rows up to m = l + 1.
- P5 gives rows up to m = 4, so l ≤ 3 is needed. A P5 curve therefore needs activity through three, not four.
- The brief's weaker structure (rows through 3, activity through 4) loses `k_pole` for a curve whose only active
  pairs are quartic.
- In a `Curve` indexed by `lvl`, both bounds are `lvl`. All three P5 consumers have activity through three: 25E
  (through two), and 25C and 26′ (a cubic).

## 2. What stays, what is replaced, what leaves (item 2)

### 2.1 What stays

- **Unchanged text:** about 540 kept modules downstream of `Curve` in 25's closure that read none of these fields
  (565 minus the 26 of map.tsv; 495 of them name `Curve`). They recompile in merge 1 (§5) but are not edited.
- **Bound edits only:** the 26 kept modules of map.tsv.
  - `ClockCurveExclusion*`: Curve, Modes, Domain, Unit, FrameStep, FrameDelta, FrameFree, FrameEnd, Low, PullMap,
    Scale, ShiftEquation and Fourth.
  - Others: `ClockPhaseSubstitution`, `ClockZeroPlaceSlowInput`, `ClockDiskInputBase`, `ClockDiskInputCurve`,
    `ClockDiskInputQ4Curve`, `ClockDivergentRows`, `ClockEndBalanceBoundaryRows`, `ClockEndBalanceSteepEnd`,
    `ClockLeadingMatchInput` and `Proofs.ClockCurveExclusionLocal`.
  - Incr, Bounded and Filters, which also carry the old route's `h6`.
- **Reused as they are by the P5 route** (NL2a; these are the roots of job level5):
  - `ClockEndBalanceStationaryEnd`: `Stationary.speeds` (:127, ratios 1/2, 1 and 3/4, the last with m = 1/72),
    `signature` (:133), `half_absent` (:144, `NoEarly`).
  - Bounded lines 29–69: `Signed.full_zero`, `spin_value`, `half_profile`, `full_profile`,
    `three_quarters_profile`.
  - `Full.of_stationary`, `Full.Pole.first_missing` (FullEnd:44), `third_missing` (FullEnd:64).
  - `Calm.data`, `Calm.Data.first_missing` (CalmFirst:69), `second_gone` (CalmBounds:98).
  - Local: `k_pole`, `divergent_rates`, `divergent_pole`, `three_fifths`, `finite_bounds`, `ordinary_table`,
    `no_second_regular`, `ordinary_partner`.
  - `bounded_at`; in Cases, `bounded_conic` and `Full.common`; `Conic.*`.
  - `Full.exclude` (Filters), `Full.filter`, `Slow.filter` (Spin).
  - `CubicFirstExclusionArc`, already at P5: `P5.cubic_trig`, `P5.cubic_residual`, `particularThrough_of_inactive`.
- **Statements:** every frozen statement. 24 already allows r = 3 (NL2a §6).

### 2.2 Old route only (kept until retirement; each gains `h6 : u.lvl = 4`)

- **The chain:** `Curve.exclude` → `local_type` → `bounded_pole` → `bounded_parameters` → `stationary_parameters` →
  `Stationary.classify` → `half_quartics`, `full_quartic`, `three_quarters_raw` → the four `*_raw` → `base_five`.
- **The filters:** `Half.filter`, `Matched.filter`, `Half.exclude`, `Matched.exclude`.
- **Incr's** `base_five_*`.
- **The cut readers,** through a field `six : u.lvl = 4` of `Harmonic.Setup` or through an argument, whichever
  needs fewer lines.
- `QS.ClockCurveExclusion.proof` takes `h6` from `reduce_at` (§3.2).

In all, about 20 declarations gain one hypothesis. `classification` reads no rows and is unchanged.

### 2.3 What is replaced

| old (P6) | new (P5) | module |
|---|---|---|
| `Curve.reduce : … → Nonempty Curve` | `Curve.reduce_at`, which returns `u.d = d ∧ u.J = J ∧ u.s = s ∧ u.lvl = r`; `reduce` stays as a corollary | Curve (§3.2) |
| `Half`, `Matched` (both carry quartic facts from level five) | `Half5 := Signature 0 (1/12) ∧ NoEarly`; `Matched5 := Signature (-1/2) (1/6) ∧ ¬11 ∧ ¬33`; new `Calm5 := Signature (-1/4) (1/16) ∧ ¬11 ∧ ¬22` | new CasesP5 |
| `SmallType`, `no_ordinary`, `no_full`, `small_regular` | `SmallType5 := SmallType ∨ Signature (-1/4) (1/16)`, with the same three lemmas | new CasesP5, LocalP5 |
| `Stationary.classify` (two alternatives, through `base_five`) | `classify5` (three alternatives, no level five) | new BoundedP5 |
| `stationary_parameters`, `bounded_parameters`, `bounded_pole`, `LocalType`, `local_type`, `classification` | the same names with suffix 5 | new BoundedP5, CasesP5, LocalP5 |
| the Half and Matched harmonic filters, `Half.exclude`, `Matched.exclude`, `exclude` | 25F and a split by type (below) | statements 25E, 25C, 25F; 26C |
| `QS.ClockCurveExclusion.proof` | the proofs of 25E and 25C | new Proofs |
| `QS.CubicFirstExclusion.proof` | the proof of 26′ (§3.3) | new Proofs |
| `P6.taylorRowsThrough` | `P5.taylorRowsThrough` | new, 2–10 lines |

The split by type that replaces the filters:
- Half5 gives a = 2: 25C, then 26′, then 23H.
- Matched5 gives 25E's output: then E, then 23F.
- Calm5 gives a = 4/3: 25C, then 26C.

### 2.4 What leaves with X313's cut (the 101 modules, at the end only)

- **39 of the 101 lie downstream of `Curve`** (19,683 s of own time). They include `ClockHarmonicMatchedLast`
  (12,373 s, 540 GB) and `ClockBoundedCheck` (5,003 s, 111 GB). Because of them, a `Curve` edit now costs 610
  modules and 68,759 s, against 571 modules and 49,076 s after the cut ([scan/coexist.txt](scan/coexist.txt)).
- **Kept modules in the closure of 44 that import the cut** (X313 price.txt; 8 example modules outside it also do,
  §6.2):
  - Bounded imports `ClockBoundedApply`, `ClockBoundedCheck` and `Proofs.ClockDiskInputFive`;
  - Filters imports `ClockHarmonicHalfFive`, `HalfFour`, `MatchedFive`, `MatchedFour`, `MatchedLast`,
    `ClockDiskInputFiveCompare` and `ClockHarmonicFinish`;
  - `QuarticRigidity` imports `QuarticRigidityMoving`, which is not on this route.
- At retirement, the old-route modules made by §3.1 leave with the cut: Bounded (without its core), `LocalSix` and
  Filters.

## 3. Splits, `Curve.reduce` and 26's proof (item 3)

### 3.1 Three splits (moves only, before any `Curve` edit)

A move keeps each name, and every importer of a changed module still sees it through a `public import`.

**The import chain** (read from the headers, 06:25). Bounded is imported only by `Proofs.ClockCurveExclusionLocal`
(publicly). Local is imported by `ClockCurveExclusionMixed`, and from there the chain runs to
`Proofs.ClockCurveExclusionSpin`, then Filters, then `Proofs.ClockCurveExclusion`. So today **Spin and everything
between Local and Spin have the cut in their import closure**, through Local → Bounded. The P5 roots `Full.filter`
and `Slow.filter` (Spin) and `Full.exclude` (Filters, which uses Local's `finite_bounds`) sit in that chain.

The fix is therefore to move the **old-route** declarations out of Local, not the P5 ones (this corrects my first
draft):
- **Bounded.**
  - Lines 29–69 (`Signed.full_zero`, `spin_value`, `half_profile`, `full_profile`, `three_quarters_profile`) move
    to a new `QS.Lib.ClockEndBalanceBoundedCore`. It imports only Bounded's three public imports: FullEnd, Match
    and IntegerInput.
  - Bounded keeps lines 71–168 and its imports of the cut, and `public import`s the core.
- **Local.**
  - `bounded_parameters`, `bounded_pole` and `local_type` move to a new old-route module
    `QS.Proofs.ClockCurveExclusionLocalSix`, which imports Local and Bounded.
  - Local replaces `public import QS.Lib.ClockEndBalanceBounded` with `public import …BoundedCore`.
  - Uses, by name (grep, 06:25):
    - the three moved declarations are used only in Local itself and in Filters' `exclude`;
    - Local's remaining declarations name nothing that Bounded defines;
    - Bounded's level-five lemmas (`*_raw`, `half_quartics`, `full_quartic`, `classify`, `stationary_parameters`)
      are used only in Bounded, in Local's three and in cut modules.
  - After the move, Local, the chain from Mixed to Spin and the P5 route are free of the cut at the module level.
- **Filters.**
  - Filters imports `LocalSix`.
  - `Full.exclude` (lines 65–77) moves to a new module that imports Spin (by then free of the cut), so that the P5
    route never imports Filters.
  - Filters keeps the Half and Matched parts and `exclude`.
- **Rebuild:** everything lies inside Bounded's 13 downstream modules (251 s); Local's 12 (227 s) and Filters' 8
  (143 s) are subsets. The step therefore costs about 13 modules plus the new files.
- **What the names show.** In the closure of 44, the only kept modules that import the cut are Bounded, Filters and
  `QuarticRigidity` (X313 price.txt; 8 example modules outside it, §6.2). The kept declarations that use cut
  constants or level-five lemmas are the ones listed above. So no P5 root reaches the cut except through those
  declarations, and none names one. This was internally checked by name, and job level5 confirms it at the
  declaration level (§6.1). The module-level effect of the splits is checked in §6.2.
- Had level5 shown that a P5 declaration uses an old-route one, that declaration would have stayed behind, with a
  copy for the P5 route. It found none.
- **Check after the splits:** the import closure of the new P5 modules contains none of the 101. This is a static
  script like X313's `static.py`, run at every merge.

### 3.2 `Curve` indexed by its level, and `Curve.reduce`

~~~lean
structure Curve where
  d : PressureData
  J : Set ℝ
  s : ℝ
  hr : d.RegularOn J
  hc : d.CompatibleOn J
  hs : s ∈ J
  lvl : ℕ
  three_le : 3 ≤ lvl
  le_four : lvl ≤ 4
  rows : TaylorRowsThrough d s lvl
  active : d.ActiveThroughAt s lvl
  moving : derivative ℂ (taylorAt d.k s) ≠ 0
  finite : d.FiniteClockStateAt s lvl

theorem Curve.two_le (u : Curve) : 2 ≤ u.lvl := le_trans (by decide) u.three_le
theorem Curve.four_le (u : Curve) : 4 ≤ u.lvl + 1 := by have := u.three_le; omega
theorem Curve.rows_six (u : Curve) (h6 : u.lvl = 4) : TaylorRowsThrough u.d u.s 4 := h6 ▸ u.rows

theorem reduce_at (h24 : QS.ActiveClockField) {d : PressureData} {J : Set ℝ} {s : ℝ} {r : ℕ}
    (h3 : 3 ≤ r) (h4 : r ≤ 4) (hr : d.RegularOn J) (hc : d.CompatibleOn J) (hs : s ∈ J)
    (h : TaylorRowsThrough d s r) (ha : d.ActiveThroughAt s r)
    (hk : IsAlgebraic (d.clockField s) (taylorAt d.k s)) :
    ∃ u : Curve, u.d = d ∧ u.J = J ∧ u.s = s ∧ u.lvl = r := by
  obtain ⟨⟨a, ha₀, ha₁⟩, _, _, _, _, _, hf⟩ := h24 d J hr hc s hs r (by omega) h4 h ha
  exact ⟨⟨d, J, s, hr, hc, hs, r, h3, h4, h, ha,
    fun he => ha₁ (flat_iff_D_zero.mpr he a ha₀), hf hk⟩, rfl, rfl, rfl, rfl⟩

-- the old signature, kept for 25's proof until retirement
theorem reduce (h24 : QS.ActiveClockField) {d J s} (hr hc hs) (h : TaylorRowsThrough d s 4)
    (ha : d.ActiveThroughAt s 4) (hk) : Nonempty Curve :=
  (reduce_at h24 (by decide) le_rfl hr hc hs h ha hk).elim fun u _ => ⟨u⟩
~~~

- **Field order.** `lvl` must come before `rows`. Fields `d` to `hs` keep their positions 0–5. The only anonymous
  constructor is the one in `reduce`, and the type checker catches any numbered projection the scan missed.
- **25's proof** (`QS/Proofs/ClockCurveExclusion.lean`) becomes
  `obtain ⟨u, -, -, -, h6⟩ := reduce_at … (by decide) le_rfl …`, then `u.exclude h6 (…)`.
- **The P5 proofs** use `obtain ⟨u, rfl, rfl, rfl, h3⟩ := reduce_at … (r := 3) …`. After that, `u.p = 0` is
  literally `taylorAt d.pD s = 0`, which is 25E's conclusion.
- **REVIEW Errors item 4, point by point:**
  - The link to the input is the four equalities.
  - The recovery lemma: `recover_late` (`ActiveClockFieldRecovery`:89) already takes `2 ≤ r` and `r ≤ 4`. Its use
    in `not_unit` (`ClockCurveExclusionUnit`:106) passes `u.two_le u.le_four` instead of `(by decide) le_rfl`
    (a map.tsv row). `ActiveClockFieldRecovery` itself is not edited, so its 1,027 users do not rebuild because
    of it.
  - `NoEarly` includes ¬33. The P5 route uses it only as a conclusion (`half_absent`, at ρ = 1/2), never as a
    hypothesis.
  - The stationary and bounded lemmas give the pre-P6 signatures; they are reused as they are (§2.1).
  - Mode membership through four uses the phase laws: these are the `deg` rows.

### 3.3 26's proof

- **Until retirement,** `QS/Proofs/CubicFirstExclusion.lean` and `…Taylor.lean` do not change. They use statement
  25, not `Curve`, plus `P6.taylorRowsThrough`. An edit to either rebuilds 6 modules (109 s) or 7 (137 s).
- **26′'s proof is new** and follows NL2a §4. From 26's modules it reuses:
  - `P5.cubic_trig`, `P5.cubic_residual` and `particularThrough_of_inactive` (`CubicFirstExclusionArc`, already at
    P5);
  - `curvature_algebraic` (`CubicFirstExclusionTaylor`), retyped from rows through 4 to rows through an implicit r.
    It already calls `clock_of_state` with a bound in r. 26's call at r = 4 still elaborates, and the edit
    rebuilds 7 modules (137 s).

## 4. New obligations: statement, inputs, size

| # | obligation | statement | inputs | lines |
|---|---|---|---|---:|
| N1 | the level fields | §3.2 | — | 30, plus the 88 map edits |
| N2a | signature at ρ = 3/4 | exists: `three_quarters_profile` | `Stationary.signature` | 0 |
| N2b | ordinary check | `SmallType5.no_ordinary (h : u.SmallType5) (ht : u.OrdinaryTable) : False` | `SmallType.no_ordinary`; the four table entries at (Δ, C₀) = (−1/4, 1/16) | 6 |
| N2c | divergent check | `SmallType5.no_full (h : u.SmallType5) (hf : u.Coeff r L) : False` | `Coeff.profile`, `Coeff.ng` | 6 |
| N2d | no ordinary pole | `small_regular5 (h : u.SmallType5) (ha : ¬u.present 1 1) : u.NoPole` | `ordinary_table`, N2b | 6 |
| N3 | P5 types | `Half5`, `Matched5`, `Calm5` (§2.3) | — | 6 |
| N4 | `classify5` | for `f : Stationary w 1 t a b l m` with the verified tests: `(u.Half5 ∧ w.index u.k = 1/2) ∨ (u.Matched5 ∧ … = 1) ∨ (u.Calm5 ∧ … = 3/4)` | `speeds`, the three profiles, `half_absent`, `Full.of_stationary` with `first_missing` and `third_missing`, `Calm.data` with `first_missing` and `second_gone` | 15 |
| N5 | end types | `stationary_parameters5`, `bounded_parameters5`, `bounded_pole5` (three alternatives with `BoundedAt v (1/2)`, `0`, `1/4` from `bounded_at`), `LocalType5`, `local_type5`, `classification5` | N4, `k_pole`, `divergent_pole`, N2 | 90 (copies) |
| N6 | 25E's proof | NL2a §2 | N1, N5, `small_regular5`, `finite_bounds`, `bounded_conic`, `Full.exclude`, 19's increments | 40–80 |
| N7 | 25C's proof | NL2a §3 | N1, N5, 25F, `curvature_algebraic` at r = 3, the identity theorem | 300–500 |
| N8 | 26′'s proof | NL2a §4 | 24 at r = 3, 20, 25C, 26C, N10 | 120–200 |
| N9 | 25F's proof | NL2a §5 | 19 (`HasIncrementsOn`), D1, the pair laws | 500–900 |
| N10 | helpers | `P5.taylorRowsThrough`; `absentOn_of_inactive` for one pair; `ActiveThroughAt.mono`; restriction of `RegularOn`, `CompatibleOn`, `ParticularThrough J r` and `P5` to an open `I ⊆ J` | Defs | 60–100 |

**N2: the ρ = 3/4 alternative.**
- **Signature.** `three_quarters_profile` (Bounded:65, at P5) gives `u.Signature (-1/4) (1/16)`.
  - The old route kills this case at level five, through `three_quarters_raw`.
  - In the new route it survives as `Calm5`: ¬(1,1) by `Calm.Data.first_missing`, ¬(2,2) by `second_gone`.
- **Ordinary check.**
  - At Δ = −1/4 and C₀ = 1/16, the four entries of `OrdinaryTable` (Profiles:27) give the differences
    −13/48, 245/1296, 24202965/5438224 and 14533625/115808 (X313 REVIEW line 60; the reviewer's `reproduce.txt`,
    line 80).
  - **Internally checked:** I recomputed all four exactly by hand from the Lean table, in the convention table value
    minus C₀.
  - All four are nonzero, so the existing proof pattern closes them:

    ~~~lean
    def SmallType5 := u.SmallType ∨ u.Signature (-1/4) (1/16)

    theorem SmallType5.no_ordinary {u : Curve} (h : u.SmallType5) (ht : u.OrdinaryTable) : False := by
      rcases h with h | ⟨_, _, hδ, hc⟩
      · exact h.no_ordinary ht
      · rcases ht.2.2 with ⟨hd, hh⟩ | ⟨hd, hh⟩ | ⟨hd, hh⟩ | ⟨hd, hh⟩ <;> norm_num [hd, hδ, hc] at hh
    ~~~
- **Divergent check.** The full divergent value at g\* = −1/12 misses by 13/216 (REVIEW line 62; I did not
  recheck it). The proof follows the same pattern as `SmallType.no_full`.
- **The ends.**
  - `bounded_at` gives `BoundedAt v (1/4)`, and `bounded_conic` gives `Conic u (1/4)`.
  - `Conic.wave` does not apply: V = U z^m with m = 2(1 − b) = 3/2.
  - 25C's proof produces the (3,3) wave on the interval instead, where z₃₃/Z² has derivative zero.
- **`classification5`.** The four signatures have distinct Δ (0, −1/2, −1/4 and 3/2), so the type is global, as in
  `classification` (Cases:63). `SmallType5.no_full` excludes a full end next to a bounded one.

**N9: 25F, the frequency filter.** The statement is in NL2a §5. Its pieces:
- **F1.** The identity a₃₁ − 3a₃₃ = 5·C(d.without 3) 4 3 on J follows from 19 (`HasIncrementsOn`). 10–30 lines to
  state it in this form.
- **F2.** A model d̃ on ℝ, built from D1's formulas and the pair phases (`OscillatesOn.phases`), regular on ℝ and
  equal to d on J. 150–250 lines: `PressureData` has many fields, and `RegularOn ℝ` needs smoothness of each.
- **F3. Locality:** rows at l depend only on the germs at l. `D` is `deriv` on each coefficient of
  `Poly := MvPolynomial (Fin 2) (ℝ → ℝ)`, so `EventuallyEq` passes through `shape`, `column` and `terminal`.
  80–150 lines.
- **F4. Analyticity** of the rows for analytic data.
  - No such lemma exists: 20's `analytic_coords` (`ParticularAlgArc`) covers only the 8 lower coordinates.
  - The proof is an induction with `AnalyticOnNhd` closed under `deriv`, sums and products. 100–200 lines.
- **F5. Translation covariance:** the rows of d̃(· + T) are the shifted rows of d̃ (`deriv_comp_add_const`).
  80–150 lines.
- **F6.** Fourier independence at the frequencies n and 3n on an open interval, then the conclusion. 50–100 lines.

In total 500–900 lines:
- F3–F5 use one induction over the row recursion, which should be written once.
- 25F imports only Defs, 19 and Mathlib, not `Curve`. It can start now, in parallel with C1, and its merges rebuild
  nothing old.
- If the orchestrator wants no fifth statement, the same proof becomes a Lib lemma outside `Curve`'s closure.
- X313's verbatim 25E (with ¬(3,1)) would instead need the single-center test, an automorphism of ℂ(q, k) inside
  the `Curve` world. I estimate 800–1,500 lines (heuristic), none reusable by 25C, so I do not recommend it.

**N7: 25C's proof, from series to the interval.** `Conic`'s fields are series identities at s. Two things are
needed to reach `HasConicTypeOn J`:
- `eqOn_zero_of_taylorSeries_eq_zero` (`TaylorFieldAnalytic`:61). It is stated with `taylorSeries`, so each function
  (k, σ, τ and the cosine term) needs a bridge `taylorAt = taylorSeries`, unless the library already has one.
- `RegularOn J` includes `IsOpen J`, so derivative zero implies a constant on the preconnected J.

A route for K. `Conic u b` (`ClockCurveExclusionConic`:29) has the fields `static` (DF = 0), `strong` (x ≠ 0),
`speed` (p = b·x) and `tilt`.
1. With F = (K(1 + x²/n²) + K⁻¹)/2 ≡ A, p = P + x and ρ = 1 − b, the first two give
   (DK)² = 4ω²((A² − 1) − (K − A)²) as series at s, with ω = ρn.
2. Differentiate and divide by DK. DK ≠ 0 because Dk ≠ 0 on 20's subarc. This gives the linear equation
   D²K = 4ω²(A − K).
3. Choose l₀ so that g = A + √(A² − 1)·cos(2ω(l − l₀)) matches K and DK at s.
4. The series of K − g at s then vanishes, by the coefficient recursion of the linear equation.
5. The identity theorem gives K = g on J. σ follows from `speed`, and τ from `tilt` and Y = T + n/K.

This route needs no argument at turning points.

Sizes: 150–250 lines for the passage, 100–200 for the wave and the case split, about 50 for the inputs from 20.

## 5. Migration (item 4)

### 5.1 The cost of editing one module ([scan/coexist.txt](scan/coexist.txt))

Each entry is modules rebuilt and CPU seconds, with the old route present.

| class | modules |
|---|---|
| the Curve module | `ClockCurveExclusionCurve`: 610 modules, 68,759 s, peak 540 GB (571 modules and 49,076 s after the cut) |
| heavy | Modes 589 / 67,346; Domain 588 / 67,323; Profiles 534 / 66,002; Conic 533 / 65,983; Sinusoid 532 / 65,966; Cases 531 / 65,943; Fourth 442 / 50,775 (peak 380 GB) |
| medium, through `MatchedLast` (cut) | DiskInputBase 39 / 14,609; Incr 40 / 14,638; DiskInputQ4Curve 43 / 14,689; DiskInputCurve 113 / 16,495; SteepEnd 141 / 10,029 |
| cheap | Unit 18 / 412; FrameStep 15 / 308; FrameDelta 14 / 281; FrameFree 16 / 337; FrameEnd 13 / 253; Low 25 / 596; Scale 15 / 325; PullMap 35 / 1,046; ShiftEquation 31 / 3,759; PhaseSubstitution 49 / 1,299; ZeroPlaceSlowInput 18 / 516; DivergentRows 20 / 424; BoundaryRows 110 / 2,761; LeadingMatchInput 86 / 2,152; StationaryEnd 82 / 2,040; Bounded 13 / 251; Local 12 / 227; Filters 8 / 143; CubicFirstExclusionTaylor 7 / 137; CubicFirstExclusion 6 / 109 |

Merge 1 edits the Curve module itself. Every other module it edits lies inside those 610, so merge 1 costs exactly
the Curve figure.

### 5.2 The steps

| step | what | files | what Lake rebuilds | cost (static) |
|---|---|---|---|---|
| 0 | X325's statements 25E, 25C, 26′ (and 25F) | new `QS/Statements/*.lean` | the new files only | minutes |
| 1 | the three splits and the closure check (§3.1) | new BoundedCore, LocalSix and FullExclude; edits to Bounded, Local and Filters | about 13 modules (Bounded's downstream set contains the other two) | about 5 CPU minutes, 2 GB |
| 2 | 25F's proof (N9), the helpers (N10), `curvature_algebraic` in r | new Lib files; an edit to CubicFirstExclusionTaylor | the new files; 7 modules | about 5 minutes |
| 3 | **merge 1:** `lvl` (§3.2), `reduce_at`, the 88 map edits, `h6` on the old chain (§2.2) | Curve, 25 more kept and 7 cut modules from map.tsv, `LocalSix` (step 1), `Proofs.ClockCurveExclusion`, the `Harmonic.Setup` module | 610 modules, unless Lake cuts off early (job m4) | 68,759 CPU seconds, peak 540 GB. **Wall time is at least 5.4 h for any number of cores** (critical path below). Resources as for build 33884030 |
| 4 | the P5 classification (N2–N5) | new CasesP5, BoundedP5, LocalP5 | the new files only | minutes |
| 5 | the proofs of 25E, 25C and 26′ (N6–N8) | new Proofs files | the new files only | minutes |
| 6 | A's assembly of 29′ and the integrated check | other lanes | — | — |
| 7 | retirement | deletions: 23, 25, 26, 29, X313's 101, Bounded (without its core), `LocalSix`, Filters, the `h6` lemmas | nothing (no user remains) | about 0, then one clean full build for the record |

**Why this order.**
- Steps 0–2 do not depend on the `Curve` edit and touch only cheap modules.
- Every edit to an existing module downstream of `Curve`'s heavy upstream (Modes, Domain, Cases, Profiles, …) goes
  into merge 1. Each separate merge of that kind would cost about 66,000 s again. For the same reason, the P5
  classification lives in **new** modules (step 4), not in edits to Cases or Profiles.
- Merge 1 is the one step that cannot be small. Its diff is mechanical: about 120 changed lines in about 36 files.
- After merge 1 the old route compiles at `lvl = 4`, and steps 4–5 only add files.

**Merge 1's wall time** ([scan/critical_path.py](scan/critical_path.py), static).
- Among the 610 rebuilt modules, the longest import chain weighted by module seconds is 19,583 s (5.44 h, 77
  modules). It runs through `ClockProfileSteps` (7,204 s) and then `ClockProfileIdentity` (10,621 s), which do not
  name `Curve`. After the cut it is the same.
- Caveats on the two times:
  - 7,204 s is one attempt that timed out; the successful stages took 3,676 s and 4,439 s (X313 REVIEW, Errors
    item 1). With 4,439 s the path is about 16,800 s (4.7 h).
  - `ClockProfileIdentity` is recorded as `error 10621.0` in X313's retained check (price.txt). Its build time is
    therefore uncertain too.
- **So merge 1 needs a cluster job with a limit of at least 6 h,** whatever the core count. 32 cores already cover
  the 68,759 CPU seconds in 0.6 h.
- If m4 answers (c), these two do not rebuild and the path shrinks. D0 would shorten it as well.
- **Where the path enters the heavy pair** (critical_path.txt lists all 77 modules):
  - It runs from Curve through Modes, Domain, Cases, …, `ClockCurveExclusionLift`, the `ClockMixedPole*` and
    `ClockMixedJet*` chains, and `ClockProfileSeries` … `ClockProfileStages` (about 14 `ClockProfile*` Lib modules,
    most of which name `Curve` in their text).
  - From there it passes through `QS.Data.ClockProfileSteps` to `Proofs.ClockProfileSteps` and
    `Proofs.ClockProfileIdentity`.
  - For D0 to take these two off merge 1, the `ClockProfile*` Lib chain (or the data the two checks read) must stop
    depending on `Curve`. Whether those modules use `u : Curve`, or only name it, is not checked here.

**D0** (the plan: decouple the heavy checks from `Curve`).
- It pays off only if more than one merge must touch `Curve`'s upstream, or if merge 1's wall time of at least
  5.4 h is a problem. This design has one such merge.
- The plan's D0 figure (a `Curve` edit then rebuilds 564 modules, 15,414 s, 26 GB) assumes the cut is done. With the
  old route present, the 39 cut modules downstream of `Curve` (19,683 s, `MatchedLast` at 540 GB) still rebuild,
  unless D0 also decouples `MatchedLast` and `ClockBoundedCheck`.

### 5.3 Invariants checked at every merge

- The old proofs of 23, 25, 26 and 29 compile (the cluster check's full build).
- The import closure of the new P5 modules contains none of the 101 modules (static).
- The frozen statements are unchanged (a diff of `QS/Statements` against the frozen list).
- No new module imports Bounded, `LocalSix` or Filters.

### 5.4 Why `lvl` in place, and not a separate structure beside `Curve`

The user's decision reads "a weaker structure beside `Curve`". I recommend generalizing `Curve` itself. **The
orchestrator or the user should confirm or overrule this.**
- A lemma stated for `u : Curve` can serve a P5 curve only if it is stated on a type that the P5 curve inhabits.
  About 600 lemmas in the 521 kept modules that name `Curve` are stated for `u : Curve`, and the P5 route needs many
  of them. `k_pole` alone reaches the analyses of unit, zero and ordinary-pole places. In job level5, `k_pole` reaches
  2,727 project constants, `divergent_pole` 8,115 and `Full.exclude` 12,115, out of 65,210 loaded.
- §1 shows that a weaker structure which receives both the old curve (rows 4, activity 4) and a P5 curve (3, 3) and
  still supports `k_pole` must tie its activity bound to its rows bound. The brief's (3, 4) structure loses `k_pole`.
  So the weaker structure is a level-indexed one, and there are three ways to place it:
  1. **`lvl` in `Curve` (recommended).**
     - `Curve` itself becomes the weaker structure, and the old route is `Curve` with `u.lvl = 4`.
     - Edits: the 88 uses in 33 modules, plus about 20 `h6` hypotheses.
     - One rebuild: 610 modules, 68,759 s, peak 540 GB, or tens of modules if m4 answers (a).
     - The old proofs compile throughout, and nothing is duplicated.
  2. **A `CurveAt` beside `Curve`, with `Curve.toCurveAt` (lvl = 4), and every lemma re-based onto `CurveAt`.**
     - The same rebuild, because Modes, Domain and the rest are re-based.
     - Edits in about 500 modules: `variable (u : Curve)`, `EndPlace u`, `Place`, and coercions at the old call
       sites.
     - It ends where option 1 starts, with `Curve` as a thin wrapper.
  3. **Duplication:** copy the Curve-naming modules that the P5 route needs, for a `Curve3` in a new namespace.
     - No old module rebuilds.
     - Up to about 500 copied files, and about 27,600 s of build for the copies. level5 counts constants, not
       modules, so the exact number of files is not known. The heavy checks that do not name `Curve` are shared.
     - Two copies of the same theory exist until retirement, and every fix must land twice.
     - It is the only literal "beside" without a heavy rebuild, and I do not recommend it.
- If the decision meant "the old route keeps working, on `swarm`, without a branch", option 1 meets it: the old
  proofs keep compiling with one extra hypothesis, and the new route lives beside them on the same structure.

## 6. Cluster checks: results and what they change

### 6.1 level5: done (job 33921845, 82 s, 6.7 GB)

The output is [level5.txt](../../rounds/R25/cluster_out/M329_level5/level5.txt). The query searches from each root
through the used constants of the verified build. It reports every constant it reaches that lies in a cut module,
is a named level-five or P6 constant, or has a level-five name fragment. It does not search below a hit.
- **The controls hit, so the query works:**
  - `local_type`: `stationary_parameters`;
  - `Stationary.classify`: `three_quarters_raw`, `half_quartics`, `full_quartic`;
  - `exclude` (17), `Half.exclude` (8), `Matched.exclude` (10): the harmonic checks, `Quintic.checked_five` and
    `Harmonic.Setup`.
- **43 of the 46 roots found report `hits 0`.** They include `k_pole`, `frame_zero`, `three_fifths`,
  `finite_bounds`, `ordinary_table`, `small_regular`, `no_second_regular`, `ordinary_partner`, `Full.exclude`,
  `Full.filter`, `Slow.filter`, `bounded_conic`, `Conic.*`, `SmallType.no_*`, `speeds`, `signature`, `half_absent`,
  the three profiles, `Signed.full_zero`, the FullEnd and Calm lemmas, `EndPlace.bounded_at`, `Full.of_stationary`,
  `sign_exists`, `curvature_algebraic`, `P5.cubic_*`, `particularThrough_of_inactive`, and the proofs of 20 and 28.
  The roots in Local, Spin and Filters thus use nothing of Bounded's or Filters' level-five content, although
  their modules import it.
- **Three roots hit, and none of the hits is a level-five dependency:**
  - `divergent_rates` and `divergent_pole` reach `QS.Pressure.P6` through `HasPressureRows` (path: …
    `divergent_table` ← `Rates.Fast.classify` ← … ← `c43_charts` ← `base_four_columns` ← `HasPressureRows` ←
    `P6`). `base_four_columns` (Incr:57) uses `PressureRows.proof.2`, the increments clause of 19. 19's statement
    is (a Boozer-disk clause whose type contains `HasPressureRows`, which contains `P6`) ∧ (∀ d J, `RegularOn` →
    `HasIncrementsOn`). P6 enters only as the type of the discarded first conjunct, through `And.right`'s implicit
    argument. Read from `QS/Statements/PressureRows.lean`:12–16.
  - `ActiveClockField.proof` (24) has the same P6 hit, and a hit on `ActiveClock.jetVars.eq_1` attributed to
    `QS.Lib.ClockHarmonicInput`, a cut module. That is an equation lemma of `jetVars`, which is defined in
    `ActiveClockFieldPilot`, a kept module in 24's closure. 24's proof closure (276 modules) does not contain
    `ClockHarmonicInput` ([scan/split_check.txt](scan/split_check.txt)), so this is an attribution artifact, most
    likely the module that also realized the lemma.
- **Four names were not found** (my guesses at the names):
  - `Curve.bounded_at` and `Full.Pole.of_stationary`: the right names (`EndPlace.bounded_at`,
    `Full.of_stationary`) were also roots, with hits 0.
  - `EndPlace.stationary` and `Curve.stationary`: the right name is `QS.ClockCurve.Curve.Rates.stationary`
    (`ClockEndBalanceRatesOrigin`:107), which `stationary_parameters5` needs. Statically, its module is kept, lies
    in BoundedCore's closure, and its import closure contains no cut module (split_check.txt). It was not checked at
    the declaration level.
- **Consequence:** NL2b §1 needs no new row. The P5 route depends on level five through none of the 46 roots. The
  remaining risk is bounds passed as numerals, which merge 1's build checks.

### 6.2 Static check of the splits ([scan/split_check.py](scan/split_check.py))

- Today the import closures of Local and of Spin each contain 27 cut modules, all through Local → Bounded.
- With the §3.1 splits simulated (Local imports BoundedCore in place of Bounded), they contain none.
- Every other P5 root module contains none today: Cases, Conic, Sinusoid, Profiles, StationaryEnd, FullEnd,
  FullBounds, CalmFirst, CalmBounds, TiltPole, EnvelopeEnd, `CubicFirstExclusion*`, and the proofs of 24, 20 and
  28. PASS.
- `classify5`'s inputs come from StationaryEnd, FullEnd, FullBounds, CalmFirst, CalmBounds, TiltPole, Cases,
  Profiles and `RatesOrigin` (`Rates.stationary`). All lie in BoundedCore's import closure, so BoundedP5 needs
  nothing beyond BoundedCore. Closure does not imply visibility: where a name is not re-exported publicly, BoundedP5
  imports its module directly.
- **Outside this route:** 8 example modules outside the closure of 44 import cut modules of 23's side directly:
  - `ClockQuadraticExample` (`QuarticRigidityChart`);
  - `CubicExampleLower`, `CubicExampleSubstitution`, `HalfSpeedExampleRoot`, `HalfSpeedExampleRows`
    (`QuarticRigidityHalf*` data);
  - `QuarticExampleHelix`, `QuarticExampleLower`, `QuarticExampleRows` (`QuarticRigidityFifth`,
    `QuarticRigidityFullLower`).

  X313's cut must retire or re-point them, or they stop building. This is not an issue for 25.

### 6.3 Still pending

- **m4** (job 33921400). It tests whether Lake rebuilds two checks downstream after a public edit of `Curve`.
  - Status at 08:39: still queued (submitted 05:55). It needs about 1 h once it starts, so it lands after this
    lane's 09:30 deadline. Whoever reads its output applies (a), (b) or (c) below.
  - Its own cost, statically: if nothing is cut off, 107 modules rebuild (6,189 CPU seconds, critical path 3,575 s,
    peak 39 GB), so about 1 h of wall time, within its 3 h limit
    ([scan/critical_path.txt](scan/critical_path.txt)).
  - A timeout would therefore point to the copy step or to a queue delay, not to the build.
  - (a) Neither rebuilds: merge 1 rebuilds only the modules whose public interface changes, and D0 is unnecessary.
    - Caveat: m4 appends one new definition, which is the best case for early cutoff. Merge 1 also changes the
      types of `rows`, `active` and `finite`.
    - Every module whose public statements, or whose `@[expose]` definitions, mention those types changes its
      interface too: the 33 edited modules and an unknown number of their users. The cascade stops at the first
      modules whose interfaces stay the same.
    - So (a) bounds the saving from above. Merge 1 then rebuilds tens to a few hundred modules, not the full 610.
  - (b) Both rebuild: merge 1 costs 610 modules and 68,759 s, once, as in §5.2.
  - (c) Only the Curve-naming check rebuilds: plan with the Curve-naming set, about 28,000–48,000 s.
- **Lean.** Nothing was typechecked in this lane. X325 reports that the NL2a probe elaborates; the sketches of §3.2
  and §4 are unchecked. C1's first action should be to typecheck §3.2's structure and `reduce_at` against the local
  cache.
