# M329 · referee review (NL2: 25 at P5 as a Lean change list)

Referee, 21 Dec, cores 6-7. Read: BRIEF, BRIEF_NOTES, result.md, NOTES.md, INBOX.md, NL2a.md, NL2b.md, map.tsv, scan/,
cluster/, the Lean sources named below, X313 REVIEW, the plan, X325 REVIEW, X332's result and REVIEW (branch X332),
the census README, JOBS.md (R24, R25) and the m4 and level5 outputs. My scripts and logs are in [review/](review/).

**Since the lane ended:** decision 1 = A, so 25E, 25F, 25C and 26′ are frozen exactly as NL2a wrote them (X325 REVIEW:
FAITHFUL). X332 did NL2b steps 1–2: the three splits, and a proof of 25F (ACCEPTED by its proof review; the cluster
build of the splits is pending). X331 found that 29′ does not use 25E's ¬(3,3). **m4 has returned** (JOBS.md line 118,
08:58). It ended FAILED at scratch's file limit, but its answer is readable: reading (b), no early cutoff. I check it
below. The coordinator's note says m4 is still running; JOBS.md says otherwise.

## Reruns

| check | command (from the repository root) | time | result |
|---|---|---|---|
| lane's cost model | `SW_CORES=6-7 swarm/sw run M329 swarm/M329/scan/critical_path.py`, and the same for `coexist.py` | 1 s each | byte-identical to `critical_path.txt` and `coexist.txt` |
| §3.2 structure and `reduce_at` | `swarm/sw lean-pressure M329 lake env lean ../swarm/M329/review/CurveLvlProbe.lean` | 6.5 s | exit 0, no messages ([log](review/CurveLvlProbe.log)) |
| NL2a probe | `swarm/sw lean-pressure M329 lake env lean ../swarm/M329/probe/NL2aStatements.lean` | 3.0 s | exit 0, no messages |
| ρ = 3/4 checks | `swarm/sw run M329 swarm/M329/review/ordinary34.py` | < 1 s | [ordinary34.txt](review/ordinary34.txt) |
| merge-1 schedule | `swarm/sw run M329 swarm/M329/review/merge1_schedule.py` | 1 s | [merge1_schedule.txt](review/merge1_schedule.txt) |
| declarations on `Curve` | `swarm/sw run M329 swarm/M329/review/count_curve_lemmas.py` | < 1 s | [count_curve_lemmas.txt](review/count_curve_lemmas.txt) |

The local `.olean` of `ClockCurveExclusionCurve` was built from the file's current text: the file is unchanged since
the commit that created it. So the probe tests the present `Curve`.

## Verdicts

| # | result (hypotheses, scope) | grade | evidence | what is missing |
|---|---|---|---|---|
| 1 | NL2a: 25E, 25C (on 20's subarc), 26′, with their consumers and witnesses | **ACCEPTED** (statement design) | frozen verbatim after X325's careful review; the probe elaborates (my rerun) | proofs (N6–N8) |
| 2 | 25F as a separate statement, with no `Curve` and no `CompatibleOn` | **ACCEPTED** | frozen; proved by X332 (its review ACCEPTED it) | — |
| 3 | No frozen statement looks wrong; 24 allows r = 3 | **accepted** | agrees with X325 REVIEW; 24's `r` range (2 ≤ r ≤ 4) is used at r = 3 in my probe | — |
| 4 | "Among kept modules, only three read level five" (Incr, Bounded, Filters) | **rejected as stated**; the map as an edit list is **accepted in outline** | true for level five read *by name*. Also false through numerals: see Errors 1 | correct the summary; add the numeral call sites to the map |
| 5 | The three splits make Local → … → Spin and the P5 roots free of the 101 cut modules; about 13 modules rebuild | **ACCEPTED** (static) | X332 carried them out; its reviewer reconstructed the closures (27 → 0) | X332/splits cluster build. Not every name stays visible: Errors 4 |
| 5b | level5: 43 of 46 roots reach no cut constant and no *named* level-five or P6 constant; the three hits come through the type of 19's discarded conjunct | **ACCEPTED** as a reading of the used-constant graph (exact) | output in git; the paths were read from the sources | the inference drawn from it is wrong (Errors 2) |
| 6 | A P5 curve needs activity through three; the brief's (rows 3, activity 4) structure loses `k_pole` | **ACCEPTED** | traced in the source (Errors 1) | — |
| 7 | ρ = 3/4: signature (−1/4, 1/16), four nonzero ordinary differences, divergent miss 13/216 | **ACCEPTED** (exact) for the numbers; `Calm5` / `classify5` / about 150 lines: CLAIM | recomputed from the Lean `OrdinaryTable` (Profiles:27–31) and `Coeff.profile` (Full:66), with signature formula Δ = 1/2 − ρ, C₀ = ρ² − 4ρ/3 + 1/2 (StationaryEnd:133). Results: −13/48, 245/1296, 24202965/5438224, 14533625/115808; g = −1/12, miss 13/216 | the Lean |
| 8 | `Curve` with `lvl`; `reduce_at` returns `u.d = d ∧ u.J = J ∧ u.s = s ∧ u.lvl = r`; `reduce` stays as a corollary | **ACCEPTED** (the structure and its interface) | my probe typechecks NL2b §3.2 verbatim. It also checks that the old `Curve` maps field by field to `lvl = 4` (`rfl`), and that 25E's `obtain ⟨u, rfl, rfl, rfl, h3⟩` turns the curve's `p` into `taylorAt d.pD s` | the 33 edited modules (merge 1) |
| 9 | Migration: `lvl` in `Curve`, one merge, 610 modules, 68,759 CPU s, peak 540 GB, wall ≥ 5.4 h for any number of cores, "resources as for 33884030" | design **accepted in outline**; module count **ACCEPTED**; CPU seconds CLAIM; **the wall-time lower bound and the resources are rejected** | see "Merge 1's cost" | resources and limit restated below |
| 10 | 25F is 500–900 lines | **superseded** | X332: 297 lines, plus a 68-line helper module | — |
| §5.4 | The only weaker structure that receives both curves and keeps `k_pole` is indexed by level; prices of the alternatives | **accepted in outline** | see "§5.4" | three corrections, below |

## §5.4: does the argument hold?

**The core claim holds.** I traced `k_pole` (`Proofs.ClockCurveExclusionLocal`:63):
- `u.active` gives an active pair of degree l ≤ 4. `frame_zero` calls `ZeroFrame.regular_modes`
  (`ClockCurveExclusionFrameEnd`:90).
- `regular_modes` is `four (three (two))` and always builds `ThroughModes … 4`.
- `four` calls `FrameDelta.delta_mem` at n = 3. That reads `u.rows.2 5`, so C₅₂ and C₅₄, which are level five
  (FrameDelta:45–50).
- `not_unit`, which `k_pole` calls first, passes `u.rows` to `recover_late` at r = 4 (Unit:106). That reaches the
  quartic pairs from rows through five.

A curve with rows through three can therefore run `k_pole` only if its active pair has degree ≤ 3. Then `three`
(C₄₂, C₄₃) and `recover_late` at r = 3 are enough. A structure that receives the old curve (rows 4, activity 4) and a
P5 curve (3, 3) and still supports `k_pole` must link its row depth to its active degree.

**Three corrections:**
1. "**The only** weaker structure … is indexed by level" is slightly too strong. What is forced is the link between
   row depth and active degree. A conditional field (rows through 3, activity through 4, and rows through 4 when no
   pair through 3 is active) also receives both curves. It is no better, since every frame lemma then splits on
   cases. `lvl` is the simplest encoding, and the field form beats a parameter `CurveAt r`: the 390 modules with a
   `variable (u : Curve)` or `EndPlace` binder need no edit.
2. "About 600 lemmas … are stated for `u : Curve`" (NL2b:456) undercounts by almost an order of magnitude. The 521
   modules that name `Curve` hold 5,014 theorem and def commands, 3,291 of them in the 390 modules with a curve-typed
   variable (review/count_curve_lemmas.txt). This strengthens the case against re-basing (option 2) and against
   copying (option 3).
3. Option 3 (copies) is priced and judged unevenly.
   - The 27,600 s is the own time of all 521 Curve-naming modules. It includes three heavy checks that name `Curve`
     (8,417 + 2,920 + 1,556 s). It is an upper bound, and which modules the P5 route needs was not counted. The
     census's use graph could count them.
   - "Every fix must land twice" (NL2b:476) is weak: the old route is proved and frozen until retirement, so fixes
     land in the copies only.
   - §5.4 omits option 3's one real advantage. An edit to the copied curve would not rebuild the old route's
     `MatchedLast` (12,373 s, 540 GiB) or `ClockBoundedCheck`, and possibly not `ProfileSteps` and `ProfileIdentity`
     if their Curve-free statements are shared.
   - Option 3's real costs: a few hundred duplicate files on `swarm` until retirement, against the cleanup direction
     of this round. The copies must be selected and generated. After retirement the copies are the canonical theory
     under new names.

**Option 2** (a structure beside `Curve`, every lemma re-based) is priced correctly: re-basing Modes, Domain and the
rest edits the heavy upstream, so it costs the same rebuild plus edits in about 390–521 modules.

**My view for the user.** Option 1 (`lvl` in `Curve`) is the right recommendation:
- about 36 edited files instead of hundreds;
- one theory, which survives retirement unchanged;
- the old proofs compile at `lvl = 4` throughout.

The departure from decision 5 is real, not only a matter of wording. The plan proposed "Curve3 coexistence" to
avoid a heavy rebuild ([plan](../../rounds/R25/X313_ending/plan.md) §7, risk 3). M329 shows that coexistence
without that rebuild requires duplication, and m4 shows that Lake rebuilds everything downstream of any edit to
`Curve`. So the user chooses between:
- **(1)** one heavy cluster rebuild per edit to `Curve`'s heavy upstream: merge 1, and any later fix of that kind;
- **(3)** a few hundred duplicated files until retirement, with cheaper iteration.

I recommend (1).

## Merge 1's cost: is it stated soundly?

- **Module count: sound.** The static rebuild set predicted 107 modules for m4's two targets. m4 built 106, and the
  107th (`ClockDivergentCheck`) elaborated and failed only at writing its `.olean`. With no early cutoff (m4,
  reading (b)), merge 1 rebuilds the static set: 610 modules with the old route present.
- **CPU seconds: a model figure, not a measurement.**
  - NL2b:10 says the costs are the module times of build 33884030. They are not. That build rebuilt 494 cheap
    modules from a cache in 40 min, and none of the heavy checks. The script's weights are M273's uniform
    measurement (`swarm/M273/modules.tsv`, job 33713390) with records as fallback, plus X315's times.
  - m4 measured two of them on node2008 (which has a PIN WARNING): `ClockSylvesterTests` took 3,355 s against
    2,185 s in the model, and `ClockDivergentCheck` at least 5,339 s against 1,556 s. Per module the model can be
    1.5–3.4× low.
- **"At least 5.4 h for any number of cores": not a sound lower bound.**
  - The 19,583 s path takes `ProfileSteps` at 7,204 s. That is one M273 measurement that timed out. The successful
    Lake builds of record took 3,676 s and 4,439 s (X273 symbolic 33403879, parameter 33424951).
  - `ProfileIdentity` succeeded at 7,672 s (33403879) and 10,621 s (33440778). NL2b quotes only the second, and
    calls it uncertain because of M273's own "error" status.
  - With the successful times the path is 13,106–16,818 s (3.6–4.7 h). The path is otherwise the lane's: 77 modules,
    ending in `ProfileSteps` → `ProfileIdentity` (review/merge1_schedule.txt).
  - Two effects can move it either way. Node effects (m4) can lengthen it. Lean 4.36 elaborates theorems of one
    module in parallel (`ProfileIdentity` has two independent `decide +kernel` theorems), which can shorten it.
  - **Sound statement:** critical path about 3.6–5.4 h by the module times of record, node-dependent. Under the
    shortest times, `MatchedLast`'s chain (12,804 s) nearly ties it, so decoupling `ProfileSteps` and
    `ProfileIdentity` alone (D0) would not cut merge 1 below about 3.6 h while the old route is present.
- **"Peak 540 GB" and "resources as for build 33884030": wrong.**
  - 540 GiB is `MatchedLast` alone. In an unconstrained parallel schedule, `MatchedLast` (540) runs at the same time
    as `ProfileIdentity` (380), `ClockOrdinaryPoleDivergentCheck` (130) and `ProfileSteps` or `ClockBoundedCheck`
    (111–127). That is 1,088–1,177 GB at once in every variant.
  - Build 33884030 had 16 cores and 384 GiB. That cannot build `MatchedLast` at all, nor `ProfileIdentity` next to
    anything else.
  - Merge 1 needs one of two things:
    - a node of about 1.2–1.5 TB (mit_preemptable has nodes up to about 1.5 TB);
    - a staged build that keeps `MatchedLast` and `ProfileIdentity` apart, for example on 768 GB. That costs about
      6.5–8 h of wall time by the model.
  - **The limit should be 12 h, not "at least 6 h".** That is what the integrated checks use, and m4 shows slowdowns
    of up to 3.4×. Build in pool, which survives a restart: preemption then loses only the modules in flight.
- **The orchestrator's m4 note** (JOBS.md:118, "critical path ≥ 5.4 h") inherits the overstatement.

## Checking the cluster results

**m4 (33921400).**
- **Code.** It was submitted at 146e51d and started at checkout 4b68999. `m4_cutoff.sh` is identical at both
  (sha256 2e907f2c…).
- **Input.** Before the edit, `lake build --no-build` returned 0 ("All targets up-to-date", 7,607 jobs). So the copy
  of 33884030 was current, and the edit was only the appended `Curve.m4Probe`.
- **Answer.**
  - After the edit, Lake rebuilt `QS.Data.ClockSylvesterTests` (3,355 s). That module does not name `Curve`, and its
    direct imports' public interfaces cannot have changed: only `Curve` gained a declaration. It also began
    `ClockDivergentCheck`, which elaborated for 5,339 s and failed only at writing its `.olean`, because the disk quota
    was exceeded.
  - The script's VERDICT lines read "not rebuilt" only because `built.txt` could not be written. `build.log` shows the
    rebuilds.
  - Reading (b) is correct: Lake v4.36 has no early cutoff here.
  - An appended declaration is the best case for cutoff, so the field-type changes of merge 1 rebuild too.
- **What it means.**
  - Merge 1 costs the full 610 modules (with the cost corrections above).
  - The user's condition for D0 ("only if M4 shows rebuilds") is met.
  - node2008 printed a PIN WARNING (16 of 32 CPUs on NUMA nodes without memory). CLUSTER.md says to exclude such
    nodes. It is not on the list in `rules/CLUSTER.md`.

**level5 (33921845).** It returned during the lane, and its reading is in the verdict table (row 5b, Errors 2).

## Errors and overstatements

1. **NL2b:22–28 and result.md row 4,** "only three kept modules read level five".
   - Kept modules on the P5 route's `k_pole` path read level five through numerals:
     - `ClockCurveExclusionFrameEnd` (`ZeroFrame.four`, through `delta_mem` at n = 3: C₅₂ and C₅₄);
     - `ClockCurveExclusionUnit` (`not_unit`, through `recover_late` at r = 4).
   - Correct statement: three kept modules read level five *by name*. The generic families (FrameStep, FrameDelta,
     FrameEnd, `recover_late`) read it at their top instance, and every call site at that instance needs a level
     bound.
   - The map's `deg` and `bound` rows cover these families. Two of their entries are wrong or missing:
     - The row for `regular_modes` ("l ≤ u.lvl (was l ≤ 4)") misdescribes it: it has no `l`. It needs a split on the
       level, as `recover_late` already does with `by_cases`: `three` at lvl 3, `four` at lvl 4.
     - The `(by decide)` level bounds of the `delta_mem` calls in `two`, `three` and `four` (FrameEnd:41, 48–49,
       71–72) are not in map.tsv.
2. **NL2b:519–520,** "The P5 route depends on level five through none of the 46 roots".
   - level5 follows used constants. A read such as `u.rows.2 (n+2)` at n = 3 names no level-five constant.
   - `k_pole` and `frame_zero` report `hits 0`, yet as written they read C₅₂ and C₅₄ (item 1).
   - Correct statement: no P5 root reaches a cut module or a named level-five lemma. Reads at numeral indices are
     not visible to the query. NL2b's own last sentence ("bounds passed as numerals") points at this, but the
     conclusion drawn is stronger than the query supports.
3. **NL2b:10.** The costs are not build 33884030's module times; see "Merge 1's cost".
4. **NL2b:182,** "every importer of a changed module still sees it through a public import". False for the
   design's own purpose. Local no longer imports Bounded, so Mixed, Branch and Spin lose eight fifth-order
   theorems, which no caller uses (X332 REVIEW). Correct statement: every *use* keeps its import path.
5. **NL2b:43–44, 402, 425, and result.md row 9.** "Wall time at least 5.4 h for any number of cores", "peak 540 GB",
   "resources as for build 33884030", "a limit of at least 6 h". Correct statements:
   - critical path about 3.6–5.4 h by the module times of record, and node-dependent;
   - concurrent memory about 1.1–1.2 TB, or a staged build;
   - limit 12 h.
6. **NL2b:456.** "About 600 lemmas": 5,014 declarations in 521 modules (§5.4, correction 2).
7. **NL2b:476.** "Every fix must land twice": the old route is frozen; see §5.4, correction 3.
8. **NL2b §4 N9 and result.md row 10.** The 500–900 lines rested on F2–F5 (a global model and three inductions).
   X332 proved 25F in 297 lines without them, through a periodic analytic ring and 20's `radial_low` and
   `Inputs.column`. Size estimates in NL2b are likely high where a reuse of 20's machinery exists.
9. **NL2a §2, consumer E, step 3,** takes ¬(3,3) from 25E. Step 6 (25F at a = 1) gives it again through 25F's second
   conjunct, so 25E's ¬(3,3) is redundant (X331's finding). It is harmless. Its proof is very likely free:
   `Full.Pole.third_missing` (FullEnd:64) exists. It reads rows only through `u.four_rows` (Fourth:34), which map.tsv
   classes as level four and generic in r, and it is a P5 root with `hits 0`.
   **Keep the frozen row;** reopen it only if N6 shows a real cost.

## Relation to the graph

- No new mathematics. The mathematics of 25E, 25C, 26′ and the frequency test is X313's and lies under
  `cba99382` (P5 rules out the first pair and determines the active quadratic pair) and `ad58b373` (the cubic-first
  P5 geometry). M329 contradicts no fact.
- **New evidence (exact, referee recomputation)** for the ρ = 3/4 bounded alternative that X313 REVIEW already
  lists. Proposed text, if the graph records it:
  - *At a bounded end with ratio ρ = 3/4 the P5 signature is (Δ, C₀) = (−1/4, 1/16).*
  - *All four ordinary-table entries differ from C₀: −13/48, 245/1296, 24202965/5438224, 14533625/115808.*
  - *The divergent profile requires C₀ = 53/432 at g = −1/12, a miss of 13/216.*
  - *So an ordinary pole and a full divergent end are excluded next to a ρ = 3/4 bounded end.*
  - [exact | ACCEPTED], M329 NL2b §4 N2, `swarm/M329/review/ordinary34.txt` (after commit).
- The Lean engineering facts (rebuild scope, cutoff, the level link) belong in the plan and the HOWTO, not in the
  graph.

## Open questions

1. Does Lean 4.36's parallel elaboration shorten `ProfileIdentity` (two independent `decide +kernel` theorems)
   when it is given more threads? This decides whether merge 1's path is nearer 3 h or 5 h.
2. Which modules does the P5 route actually need? That is, the module closure of the P5 roots in the census's use
   graph, not import closures. It decides option 3's real size, and the set D0 would have to free.
3. Can D0 free `MatchedLast` and `ClockBoundedCheck` (old route only) from `Curve`? Without that, every later edit to
   `Curve` still costs at least about 3.6 h and 540 GiB while the old route is present.

## What it answers

- **NL2a** answered fully and in time. X325 froze all four statements verbatim, and X332 has already proved 25F
  from them.
- **NL2b** answers items 1–4 with two gaps. The level-five reads through numerals (Errors 1–2) are covered in kind
  by the map but miscounted in the summary. The migration's cluster cost is misstated (Errors 5).
- **The premise check.** The brief carried over "a weaker structure beside `Curve`". M329 found that this premise
  fails in the form the plan intended, namely coexistence without a heavy rebuild and without duplication. That
  finding, with m4, is the lane's most useful result for the user.

## Tools and techniques

- **The rebuild-set model** (`scan/map.py`, `users_in` over import headers) predicted m4's rebuilt set exactly
  (107 of 107). It can be trusted for planning merges. Its module *times* need a node factor.
- **A pattern for the level split:** `recover_late` (`ActiveClockFieldRecovery`:89) already does `by_cases` on
  3 ≤ r and 4 ≤ r. `ZeroFrame.regular_modes` and the FrameEnd chain should copy it.
- **A blind spot:** the level5 query sees only constants. Any future "does X reach level five" query should also
  scan proof terms for `OfNat` literals at the row index, or instantiate `u.rows` at level 3 and typecheck, which is
  merge 1 itself.

## Important

1. **m4 is back** (FAILED at the file limit, readable). Reading (b): no early cutoff. Merge 1 rebuilds all 610
   modules, and the user's D0 condition is met.
2. **Merge 1's job as NL2b states it would fail.** 384 GiB cannot build `MatchedLast` (540 GiB). Concurrent heavy
   modules need about 1.1–1.2 TB. Submit merge 1 one of two ways, with a 12 h limit, in pool:
   - on a node of about 1.2–1.5 TB;
   - staged (MatchedLast apart from ProfileIdentity).
3. **"≥ 5.4 h" is not a lower bound.** By the successful module times of record it is 3.6–4.7 h, and node effects
   can make it longer.
4. **For C1:** level five is read through numerals on the P5 route's `k_pole` path (FrameEnd `four`, Unit
   `not_unit`). `regular_modes` needs a split on the level, not only a bound. The level5 query cannot see this.
   Use the merge-1 build itself as the check.
5. **The decision on §5.4:** recommend option 1, with the trade-off stated honestly (above).

## Next steps

- **Merge 1 in two stages.**
  - Stage A: build only the 33 edited modules and the cheap modules downstream of them that do not lie behind
    `ProfileIdentity` or `MatchedLast` (minutes, little memory). Type errors in the edits then surface before the
    heavy build.
  - Stage B: the full build on a large node.
  - Before the stages, make C1's first step a local typecheck of the edited upstream modules where the cache allows.
    The structure and `reduce_at` already typecheck (my probe).
- **D0.** If D0 is done, bundle it into merge 1's heavy build. D0's own edit rebuilds the heavy checks once, so done
  separately it costs an extra heavy build. It is worth it only if it also frees `MatchedLast` and
  `ClockBoundedCheck`, or once a second edit to `Curve`'s heavy upstream becomes necessary.
- **After merge 1:** its integrated check becomes the new donor cache. Lanes on the 33884030 donor that touch
  anything downstream of `Curve` rebuild until then.
- **For the user (rules):** add node2008 to the exclude list in `rules/CLUSTER.md` (PIN WARNING in m4's log).
- **The lane's tool notes** (result.md, "Tool refusals") concern `LANE.md`'s rule against retrying a refused call in
  another form. That is for the user. The lane reported each substitution plainly.
