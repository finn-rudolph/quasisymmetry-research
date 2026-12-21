# M329 · NL2: companion 25 at P5, as a Lean change list

**Rules:** `rules/LANE.md` and `rules/COMMON.md`. A repository lane: write in `swarm/M329/` only. Lean probes go in
your directory too (below); you do not edit `lean-pressure/`.

## The problem

X313's shorter ending of the definite branch replaces 25 (`QS.ClockCurveExclusion`, at P6) and 26
(`QS.CubicFirstExclusion`, at P6) by three statements at P5: **25E**, **25C** and **26′**
([plan](../../rounds/R25/X313_ending/plan.md) §§2–4). Write this move as a change list for the Lean, in natural
language, precise enough that
- the statement lane X325 can state 25E, 25C and 26′ in Lean without going back to the mathematics;
- the proof lanes C1 and C2 of the plan (§4) can make the changes without first mapping the code themselves.

**Terms.** At a Taylor center, P5 is `TaylorRowsThrough d s 3` and P6 is `TaylorRowsThrough d s 4`
(`QS/Defs/PressureClock.lean`). **Level five** means the rows `Q d 5` and `C d 5 i` (i = 2, 3, 4): what P6 adds to
P5 (`QS/Defs/PressureRows.lean`).

### NL2a · the statements (first: X325 is waiting for it)

For each of 25E, 25C and 26′:
- hypotheses and conclusion in the terms of the frozen Defs and of X325's drafts D1 `HasConicTypeOn` and D2
  `HasLowerWaveOn`, with every quantifier and domain;
- what it returns, as equalities and activity facts about its input `d, J, s`;
- its consumers, and how its output meets their hypotheses: 25E → E (inside 29′); 25C → 26′; the 4/3 branch of 25C
  → 26C (X325's draft `ThirdSpeedExclusion`); 26′ → 23H (inside 29′; 23H is stated after X324's NL1a);
- for 25C, the choice between a statement at one Taylor center (series identities) and one on 20's analytic
  subarc, with your reason;
- where the hypotheses can be met: a witness for each (X313's draft "Controls", the witnesses of the frozen 25
  and 26);
- any new definition it needs, and any frozen statement that looks wrong.

Write it as `swarm/M329/NL2a.md`. When it is ready, write `NL2a READY` in your status line and sync: the
orchestrator forwards it to X325. If later work changes NL2a, say so in the status line at once.

### NL2b · the map and the migration

1. **The map, declaration by declaration.** Every use of level five in the proofs of 25 and 26, direct or through a
   derived object, and what replaces it. Every other use of `Curve`'s P6-typed fields `rows`, `active` and `finite`,
   and what changes there (often a bound).
2. **What stays, what is replaced, what leaves with X313's cut** (the 101 modules of
   [price.txt](../X313/price.txt)), **and what is new.** In Lean's terms in particular:
   - the third bounded ratio ρ = 3/4: the third alternative of the bounded classification, its signature, its
     ordinary and divergent checks;
   - the frequency filter, which replaces the Half and Matched harmonic filters.

   For each new proof obligation: its statement, its inputs and a size estimate.
3. **The changes to 26's proof** (`QS/Proofs/CubicFirstExclusion*.lean`) and to `Curve.reduce`, which returns
   `Nonempty Curve` and so forgets the input (X313 REVIEW, Errors item 4).
4. **A migration design.** The old route (25, 26 and 29 at P6) and the new one coexist on `swarm` until the end, and
   each step is a small merge. For each step: the files touched, what Lake rebuilds, and its cost
   ([static.txt](../../rounds/R25/X313_ending/static.txt) §5 gives the cost of an edit per file).

Write it as `swarm/M329/NL2b.md`, with a table in `.tsv` if that helps C1 and C2.

## Decisions already taken (the user, 21 Dec)

- X313's shorter ending is formalized now. There is no deadline.
- Migration: a weaker structure beside `Curve`, on `swarm`; not a long-lived branch.
- 23, 25, 26 and 29 are retired only at the end, after the new route passes the integrated check. Until then the old
  proofs keep compiling.
- 23F, 23H and 19π assume `CompatibleOn` (b₀₃ = 0), as 29 does.
- Every frozen row stays unchanged. Where a frozen statement looks wrong, report it.

## What is known

**Mathematics and route.**
- X313's drafts of 25E, 25C, 26C and 26′, with controls: [ClockAndCubicP5](../X313/statements/ClockAndCubicP5.md).
- [route.md](../X313/route.md): "The P5 audit", "Common compactness argument", "The cubic choice" (steps 1–4, the
  bounded signatures (Δ, C\*) at ρ = 1, 1/2, 3/4, the algebraic frequency test with q = e^{inl/2}) and "Concrete
  changes to the clock proof" (a file-by-file list, accepted in outline only).
- [X313 REVIEW](../X313/REVIEW.md): the verdict table (25C, 26C and 26′ ACCEPTED, including the Taylor form of 25C),
  "Cubic first", "Stronger 25C at a single Taylor center", the four ordinary-minus-bounded values for ρ = 3/4, and
  Errors item 4.
- The plan's NL2 section (§2), statement table (§3) and lane table (§4, C1, C2, D0).

**Lean.**
- Frozen statements: 24 `ActiveClockField` (allows r = 2, 3, 4), 25 `ClockCurveExclusion`, 26
  `CubicFirstExclusion`, 20 `ParticularAlgebraicity`, 28 `IndependentClockExclusion`, 29 `PressureP6Rigidity`, in
  `lean-pressure/QS/Statements/`, with pages in `lean-pressure/statements/`. Defs: `PressureClock`, `PressureRows`,
  `PressureArc`, `PressureProfiles`.
- X325's drafts, under careful review and not frozen: a copy at X325's commit 29e70de in [x325/](x325/)
  (`QS/Defs/PressureConic.lean` for D1 and D2, `QS/Statements/ThirdSpeedExclusion.lean` for 26C, with
  `QS/Lib/ConicType.lean` and the page). The orchestrator refreshes the copy and writes to your `INBOX.md` when
  they change or freeze.
- 25's proof: `QS/Proofs/ClockCurveExclusion.lean` (`Curve.reduce`, then `Curve.exclude` in
  `ClockCurveExclusionFilters.lean`); the structure `Curve` in `QS/Lib/ClockCurveExclusionCurve.lean`. 26's proof:
  `QS/Proofs/CubicFirstExclusion.lean` and `CubicFirstExclusionTaylor.lean`.
- `ActiveClockFieldRecovery` and `ActiveClockFieldTerminal` have 1,027 and 1,028 users in the closure, and
  `recover_late` already takes 2 ≤ r ≤ 4 (plan §2, NL2b item 4).

**The brief writer's first test** (internally checked; files in `swarm/M329/brief/`).
- [curve_uses.txt](brief/curve_uses.txt), a text scan of import headers and sources:
  - the closure of 25's and 26's proofs has 1,953 modules; 605 of them lie downstream of `Curve`;
  - there are 65 direct uses of the fields `rows`, `active` and `finite`, in 27 modules;
  - level five is read directly (`rows.2 5`, `C_eq 5 _`) in three modules, `ClockDiskInputFiveCurve`,
    `ClockHarmonicFifth` and `ClockHarmonicReduced`, all in X313's cut;
  - most other uses pass `u.rows` to lemmas that are generic in r (`pilot_equations`, `jet_model`, `reduced`,
    `riccati`, `corrected_same`, `corrected_vars`, `D_x`, `recover_late`) with a bound proof such as
    `(by decide : 2 ≤ 4)` or `le_rfl`;
  - three lemma families quantify over m up to 5: `FrameStep.zero_column`, `FrameDelta.delta_mem` and
    `ClockDiskInputIncrements`;
  - level five also enters through `base_five` in `ClockEndBalanceBounded` (`half_four_raw`, `half_two_raw`,
    `three_quarters_raw`, `full_four_raw`) and through `checked_five` in the filters;
  - a text scan cannot see every indirect use through derived objects.
- [Curve3Probe.lean](brief/Curve3Probe.lean) typechecks against the local cache in about 10 s:
  - a structure `Curve3` beside `Curve`, with rows, activity and finite state through three, is built from 24 at
    r = 3, with `u.d = d ∧ u.J = J ∧ u.s = s` by `rfl`. So building the structure explicitly keeps the link that
    `Nonempty` loses;
  - `Curve.toCurve3` exists only given activity through three: `Curve.active` is activity through four, and a
    curve whose only active pairs are quartic has no `Curve3`;
  - a structure weaker than both (rows and finite state through three, activity through four) receives both, and
    `pilot_equations` and `D_x` work on it unchanged.
- `u.finite` is read directly twice: `.2 0` in `Domain.state` and `.1` in `Modes.algebraic`. Mode membership through
  degree four comes from the phase laws (`Domain.modes`, `pair_mem`), not from `finite`.
- `Stationary.speeds` (`ClockEndBalanceStationaryEnd`, line 127) already returns the three ratios 1/2, 1 and 3/4.
  `three_quarters_profile` (`ClockEndBalanceBounded`) gives the signature (−1/4, 1/16). `Slow` requires that no pair
  through degree three be active.

**Rebuilds.**
- An edit to `ClockCurveExclusionCurve` rebuilds 571 modules (49,076 s). They include `ClockProfileIdentity`
  (10,621 s, 380 GiB) and `ClockOrdinaryPoleDivergentCheck` (8,417 s). A new file that imports `Curve` rebuilds
  nothing old.
- Measurement M4 (plan §6) decides whether Lake rebuilds the heavy checks after an interface change of `Curve`. It
  has not been run. You may request it (`rules/LANE.md`, Cluster) if your design depends on it.

**The census.** `rounds/R25/lean_redundancy_census/` is still running. Its job 33917256 wrote, from the verified build
33884030, the module-level use edges among the constants reached from the top roots. A README follows when it
reports. If NL2b needs declaration-level reachability (which declarations of 25 reach level five), a query of the
same kind on the verified build is cheap: the census took 13 min and 15 GB.

**Local Lean.** 936 of the 1,133 modules of 25's closure have compiled modules in the local cache (not checked for
staleness). Check a probe from
`lean-pressure/` with `swarm/sw lean-pressure M329 lake env lean ../swarm/M329/<file>.lean`.

## What is wanted, and what we learn

- **If it works:** X325 states 25E, 25C and 26′ from NL2a. C1 and C2 start from NL2b with a known list of edits,
  new obligations and rebuild costs, and the two routes coexist on `swarm`.
- **Where the risk stays even then:**
  - level-five dependencies that the source does not show (derived objects, `QS/Data` checks used through Lib
    lemmas). The first build of C1 shows them; the census's use graph or a declaration-level query shows them
    earlier;
  - the new proofs: ρ = 3/4 (one row of four ordinary differences and the divergent check) and the frequency
    filter. NL2b sizes them;
  - the rebuild cost of the coexistence (M4).
- **If it fails,** for example because lemmas that X313 marks as staying read level five or facts derived from P6,
  then the plan's 25 side (C1, C2, its critical path) is mispriced. Say which lemmas, and price the alternative for
  25C: X158 L, standalone (route.md, "Standalone L").

## Setup

Opus xhigh, cores 6-7, 3 GB, time limit 4 h (the orchestrator adds the start time), cluster.

## Reading

1. The plan, §2 NL2, §3 and §4.
2. X313: [ClockAndCubicP5](../X313/statements/ClockAndCubicP5.md); route.md, "The cubic choice" and "Concrete changes
   to the clock proof"; REVIEW, the verdict table, "Cubic first", "Stronger 25C at a single Taylor center" and
   Errors item 4.
3. The Lean files named above.
4. `swarm/M329/brief/`: curve_uses.txt and Curve3Probe.lean.
