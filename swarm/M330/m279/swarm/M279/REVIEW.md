# Review of M279 (both sessions: `result_1.md`, `result.md`)

Referee: Opus, 2026-12-20, cores 0–1, workstation in normal power mode. Worktree `~/Code/mhd_wt/M279`, branch M279 at
`422e7f9` (Lean sources last changed at `cabacb1`). Not merged. My scripts and logs are in `review/` (not committed).

**Summary.** The arithmetic of both sessions reproduces: all 20 new modules re-elaborate, the axioms are the standard
three, and the 9 data files regenerate byte for byte. The bench comparison is sound: P5 forces exactly the table
that `terminal5Rg_ok` is about. The bridge theorems are correct as stated.

I found one gap the lane missed. `Rg` sets c₀₃ = b₀₃ = 0, which 19's `CompatibleOn` gives. 23's own statement
`QuarticRigidity` does not assume it, and its tables keep b₀₃ arbitrary on purpose. So route (a), as built, is not
yet a port of 23F under 23's present statement.

I settled the lane's open conjecture exactly: X312's step-4 leaves differ from 23's solves by multiples of the r₃
residue F, and F = (testQ4b − 2A·testQ4a)/(30Aω). So the five open `Pivots` fields follow from 23's `Results`.

## Verdicts

| # | Result (hypotheses, scope) | Grade | Evidence | What is missing |
|---|---|---|---|---|
| 1 | **Bench.** 19's step-5 terminal on X312's pivot-substituted leaves (P5), forced by a fingerprint: 441.8 s wall (433 s kernel), 62.43 GiB. 23's generic terminal (G5): 2,557.0 s (2,540 s kernel, 697 s sys), 237.66 GiB. Same node (node1928, EPYC 75F3), probes one at a time. Also P4 52.4 s / 8.78 GiB against G4 164.5 s / 21.72 GiB; R4 and R5 slower than P (61.3 s, 614.7 s). | **ACCEPTED** as a measurement | `cluster_out/bench/summary.tsv` (sha256 `b4c87c99…e623c862`, matches `result.md`), `bench_33835186.txt` (`087695dd…adab3912`), `results/P5.json` and `G5.json`. `bench.py` asserts every source's sha256 against `tasks.txt` (P5 `936dd635…`, G5 `f66ab5fa…`, equal to the committed files). | Scope: a fingerprint of the whole terminal, not the read-off module. Only the case c₀₃ = 0 (item 9). |
| 2 | **P5 prices what the bridge represents.** P5's `terminalO 5 fifthR fiveR 5` is `terminalO 5 (fifthR Rg) (fiveR Rg) 5` of `ProjectedBridge` with `ProjectedBridgeInputs`. G5 is the term that 23's `FullFifth.checks5` evaluates. | **ACCEPTED** | `review/probe_vs_bridge.py` (text check, run with `python3 -I`, < 1 s): all 17 nonzero leaf literals match slot by slot, the default atoms and fixed leaves match, and the 26 recursion definitions are identical up to the parameter `R` and syntax. `QuarticRigidityFullFifth.lean:9579–9584` checks four jets of `terminalO 5 (fifth 1) (five 1) 5`. | — |
| 3 | **Calibration.** On this node, 23's big modules run at about 0.7× M273's times. G5 is thus at least `FullFifth`'s computation. | **ACCEPTED** | `FullLowerJets` 187.8 s against 248.7 s (0.755), `FullRaw` 20.0 s against 29.5 s (0.68). `FullPivots` is import-bound (10.7 of 12.2 s). G5's kernel time, 2,540 s, scaled by 0.755 gives about 3,360 s against `FullFifth`'s 2,970 s kernel (`M273/modules.tsv`). The peaks agree: 237.66 GiB against 237.05 GB. | — |
| 4 | **Bridge to the terminals.** `inputR_ok`, `fifthR_ok`, `twoR_ok` … `fiveR_ok`, `terminal4R_ok`, `terminal5R_ok`: given `ConicInput d J 1 A ω l₀` and `RInsOk` (each leaf represents its constant at every degree), 23's tables with substituted leaves represent 19's shapes 2–5 and terminals 4, 5. `Rg_ok`, `terminal4Rg_ok`, `terminal5Rg_ok`: the same for `Rg` under `Pivots`. | **ACCEPTED** | Lean. I re-elaborated `ProjectedBridge` (6.2 s, 1.45 GB), `Data.ProjectedBridgeInputs` (1.6 s) and `ProjectedBridgeRg` (1.2 s) with `swarm/sw lean-pressure M279 lake env lean <file>`. `#print axioms` gives `propext, Classical.choice, Quot.sound` (`review/M279RefAxioms.lean`, `review/logs/axioms.txt`). No `sorry`, `native_decide`, `axiom` or `implemented_by` in the new files. | — |
| 5 | **13 of 18 `Pivots` fields** (`zero_pivots`, `pp_`, `b20_`, `b02_`, `c30_`, `c12_`, `I4_`, `j2_of_solve`, `pre_of_j2`). Inputs: 23's raw solves at `Raw.base d A ω`, `ConicInput`, A ≠ 0, ω ≠ 0, and **c₀₃ = 0 from 19's `CompatibleOn`**. `terminal5_bridge` assembles them with five open fields as hypotheses. | **ACCEPTED** | Lean, `ProjectedBridgePivots` re-elaborated (20.2 s, 1.62 GB), standard axioms. Independent check with flint in X312's own ring: each of 23's eleven lower solves vanishes at X312's lower values with c₀₃ = 0 (`review/pivot_gap.py`, part 1). | Scope: c₀₃ = 0 is not a hypothesis of 23 (item 9). `hsolvee13` and `hsolvee31` are internal `have`s of `lower_results`, not fields of `Results`; a port must re-derive them. |
| 6 | **The five open fields** (e₀₄, e₂₂, e₄₀, pp₂, c₄). The lane writes "presumably" they agree on the zero set of the lower tests. | Settled by the referee: **exact** (flint over ℚ), not in Lean | `review/pivot_gap.py` (< 1 s, `review/logs/pivot_gap.txt`). 23's step-4 solves form a triangular system with constant coefficients (pp₂: 24; e₄₀: 96, 24; e₂₂: 48, −192, −24; e₀₄: 96, −64, −8). X312's value minus 23's is q·F for each field: q has 8 terms for e₀₄, e₂₂, e₄₀ and 5 for pp₂. F is X312's r₃ residue `y3`, 12 terms. 23's tests satisfy **testQ4a = −6Aω·I₂²·F** and **testQ4b = (30 − 12AI₂²)·Aω·F**, exactly modulo A·A⁻¹ = ω·ω⁻¹ = 1. Hence **testQ4b − 2A·testQ4a = 30Aω·F**. testQ4a alone leaves I₂ = 0 open. None of these solves involves b₀₃, b₂₁, b₁₃ or b₃₁ (`review/c03_slots.py`). | A generator and kernel certificates: one per field, with the q's above and the multipliers of 23's solves. About half a day, as the lane estimates. |
| 7 | **V branch.** "23's solves force X312's V = 0, so `Rg` covers the whole regular full-speed case under 23's hypotheses." | Correct for j₂ (`j2_of_solve`). **Overstated** as a whole (item 9) | `j2_of_solve`: 4j₂ = ω(1 − 2AI₂²). V is X312's parameter; the content is that `Pivots.j₂` follows from 23's solves. | Add "and b₀₃ = 0". |
| 8 | **Arithmetic of the first session.** `FullChain.regular_L_excluded`, `regular_contraction_excluded`, `Lreg_eq_contraction`; `FullPole.H_rel`, `L_rel`, `regular_tests_excluded`; `HalfChain.half_B_excluded`, `half_contraction_excluded`, `Breg_eq_contraction`; `ThirdChain.third_excluded`; X313's four integer certificates; `Step.sound`, `checkProducts_sound`. Statements as in `result_1.md` (A > 1, ω ≠ 0, the V branch at full speed; Q, M, P at half speed; Q₂[−1] at 26C). | **ACCEPTED** as Lean theorems about the stated polynomials | All 16 modules re-elaborated, 99 s in all (`review/logs/rebuild_session1.txt`; `FullEval` 21.3 s / 1.92 GB, `HalfEval` 43.2 s / 2.15 GB). Standard axioms. In a scratch copy of the tree, all 9 data files regenerate byte for byte from `gen/projected_*.py` and X312/X313 (`review/logs/regen.sha`). X313's `certificates.py --json` reproduces sha256 `736e4158…` ("PASS. Four exact polynomial identities verified over Z"). Every STATEMENTS.md row carries the current sha256. | That these polynomials are 19's tests (F, D, H, L₈₃, B, …) is X313's derivation, i.e. the bridge. |
| 9 | **(Referee) c₀₃.** `Rg` puts b₀₃ = b₂₁ = b₁₃ = b₃₁ = 0, and `Pivots.c03 : b 0 3 = 0`. 23's `QuarticRigidity` (`QS/Statements/QuarticRigidity.lean:12–15`) has no `CompatibleOn`. Its tables keep b₀₃ arbitrary by design (`QS/Lib/QuarticRigidityTables.lean:10, 28`). Its solves give c₂₁ = e₁₃ = e₃₁ = c₀₃ (`solvec21 = b₂₁ − b₀₃`, etc.), and all five of its tests are free of c₀₃. X312 sets c₀₃ = 0 at the start (`swarm/X312/curl.py:38`). So does X313's 23F, which takes 29's data "with B₀₃ = 0" (X313 REVIEW line 15). | **exact** (reading of the sources) | `review/logs/c03_slots.txt`. The only consumer, `PressureP6Rigidity.of_companions` (`QS/Proofs/PressureP6Rigidity.lean:43–46`), has `compat : d.CompatibleOn J` in scope. At step 3 a c₀₃-generic probe (C3: b₀₃, b₂₁, b₁₃, b₃₁ set to the atom of b₀₃) costs the same as P3 locally: 8.2 s / 2.52 GB against 9.5 s / 2.41 GB, a matched pair in one session (`review/logs/probeC3_local.txt`). | Either add b₀₃ = 0 (or `CompatibleOn`) to `QuarticRigidity` and its witness, or price C4/C5 (request below). |
| 10 | **Probe validation** `checks/M279Val3.lean`: on the substituted step-2/3 data, 19's rows Q₂, Q₃, C₃₂ reduce to 0 modulo 23's conic, and a generic control does not. | **ACCEPTED** (scratch check) | Re-run: 27.6 s, 2.5 GB (`review/logs/val3.txt`). | — |
| 11 | **Cost of route (a).** About 700 s and 62 GiB on the bench node. This is the kept lower part (about 220 s), P5 plus read-off (450–500 s) and the chain (15–20 s), against 23F's about 2,800 s / 237 GB. | **CLAIM** (estimate) | The P5 part is measured (item 1). The read-off is not built. | A measured read-off module. With c₀₃ generic, also C5. |
| 12 | **Recommendation:** take route (a) as the interim port of 23F. | **Accepted in outline**, with the corrections under "What it answers" | Items 1–11. | c₀₃ decision. Read-off modulo F. |
| 13 | Retyping of 25 (one field `ClockCurve.Curve.rows`, about two dozen direct users, one rebuild of 25); half-speed extrapolation; the literal-hashing hypothesis; "R costs more than it saves". | CLAIM (static count, extrapolation, heuristic); the last one is measured | `result_1.md` item 6, `result.md` Observations. | A census with per-module seconds; a half-speed probe; a re-encoding test (Next steps). |

## Errors and overstatements

- `result.md:18–19` and `:139`. "`Rg` covers the whole regular full-speed case under 23's hypotheses." The correct
  statement: **under 23's hypotheses together with b₀₃ = 0.** That condition comes from 19's `CompatibleOn`, which
  `QuarticRigidity` does not assume; under 23's hypotheses alone, c₂₁ = e₁₃ = e₃₁ = c₀₃ is arbitrary. The same
  holds at `:113–115`: "Their hypotheses are 19's `CompatibleOn` and 23's solves …, which … `lower_results` derives".
  `lower_results` derives the solves, not `CompatibleOn`.
- `result.md:122–130`. "Presumably the values agree on the zero set of the lower tests." This is now exact: they agree
  modulo F, and F = (testQ4b − 2A·testQ4a)/(30Aω). Both tests are needed, since testQ4a = −6AωI₂²F leaves I₂ = 0. testC42
  is not needed for these fields.
- `result.md:141–142`. Item 3 should say **modulo F**. X312's step-4 leaves are 19's constants only on F = 0, the
  probes carry the r₃ pole, and X313's H and L₈₃ are computed with that pole stripped. So the read-off identities
  need F as a multiplier, which is available. `NOTES.md:74` (the 08:25 caveat) says this; `result.md` does not.
- `result.md:66–68`. bench-e: "E3 was at most a little below R3 locally". The erased inputs g₅ⱼ, j₄, I₆, pp₄ enter
  only at steps 4–5, so E3 says little about E5. The conclusion still stands, since erasure needs an independence
  proof that route (a) avoids. But the cheaper variant worth timing would have been P with erasure, not R with
  erasure.
- No errors in the Lean files.

## Relation to the graph

No fact in the graph is touched. The graph records no Lean build costs for the pressure package, nor X312/X313's
regular tests; `facts search` finds nothing on X312/X313. M279's results are formalization data. Their home is
`lean-pressure/STATEMENTS.md` (draft M279 rows), and they become relevant if the orchestrator merges a port.

Optional new fact (exact, referee computation, `review/pivot_gap.py`), useful to any port of 23F:

> **Dictionary between 23's full-speed lower tests and X312/X313's regular tests.** On 23's full-speed conic data,
> after 23's eleven lower solves (`QuarticRigidityFullPivots`, raw layout, base valuation), the following hold as
> identities in ℚ[A^±, ω^±, I₂], with F the r₃ residue of X312 `Regular(1).complete3` and D its C₄₂[0] after the
> step-4 pivots, both at U = V = c₀₃ = 0:
> - testQ4a = −6Aω I₂² F;
> - testQ4b = (30 − 12AI₂²) Aω F;
> - testC42 − 15A·D ∈ (F);
> - X312's step-4 pivot values e₀₄, e₂₂, e₄₀, pp₂ equal 23's solved values modulo F.
>
> Hence, for A, ω ≠ 0, {testQ4a, testQ4b, testC42} = 0 ⟺ F = D = 0. 23's step-4 solves and all its tests are free of
> b₀₃, b₂₁, b₁₃, b₃₁. Grade: exact (flint over ℚ, one engine); not formalized.

## Open questions

1. Does route (a)'s price change when c₀₃ is kept generic (C5 against P5)? This matters only if 23's statement stays
   without b₀₃ = 0. At step 3 it does not (item 9).
2. Does a half-speed regular probe cut 23H the way P5 cuts 23F? 23H's moving chain is the larger one: 5,336 s and
   92 GB against 3,363 s and 237 GB (M273).
3. How much of G5's cost, and of the G/P ratio, is literal-hash collisions? 23's codes pack variable i at 256ⁱ, so
   every monomial free of the first eight variables has zero low 64 bits (`lean/README.md:115–121`). Generic tables
   are full of such monomials (products of profile atoms); P's leaves mostly carry ω or A. If this is the cause, a
   re-encoding alone could shorten 23's own `FullFifth`, and other 256ⁱ-packed tables in 21 and 25.
4. Would 23's own fully substituted solve values as leaves ("P′") be cheaper than X312's? At step 4 they have 25–32
   terms against X312's 38–50. They would make all `Pivots` fields plain consequences of 23's solves, with no F.

## What it answers

- **Brief.** The brief asked for X313's 19π evaluator for regular L, with the bridge from 19's rows and the pivots,
  measured, and a costed full port. The lane formalized and measured the evaluator and all three certificate
  chains. For the bridge it chose a different route, and said so: route (a) evaluates 19's recursion at the
  regular values, priced by bench, and does not use the evaluator. Route (b), the 19π adjoint identity, is
  estimated (1–2 weeks of Lean) but not built. The clock and cubic changes and the retyping of 25 are static
  estimates only. So the brief is answered for 23F's price and only partly elsewhere.
- **Premise.** The planner judged X313's ending optional (`rounds/R25/rigidity_formalization/plan.md` §2). It saves
  memory and total CPU, not wall time, and the critical path runs through 13. M279 does not change that verdict.
  - Route (a) cuts about 2,100 s and 175 GiB from 23F on the bench node, less the unmeasured read-off. 23 is 3.6 % of
    the closure's own time (M273 §1).
  - So the saving is under 1 % of the closure's own time, off the critical path. 23F's 237 GB peak is not the build's peak:
    25's recorded peaks reach 673, 540, 380, 364 and 338 GiB (M273 §1 item 6).
- **Recommendation (route (a) as the interim port of 23F).** It is technically sound and cheap; I endorse it in
  outline, with three corrections:
  1. **c₀₃.** Either add b₀₃ = 0 (or `CompatibleOn`) to `QuarticRigidity`, or use c₀₃-generic leaves and re-time.
     - The statement change is a one-line change at the only consumer, which has `compat`. R25 allows replacing
       companion statements, but the witness `QuarticRigidity_witness` must then satisfy b₀₃ = 0.
     - The c₀₃-generic leaves need no statement change.
  2. **The read-off works modulo F.** F, D come from 23's tests by the dictionary above.
  3. **Measure before committing.** The read-off module itself, and preferably the half-speed probe, since 23H may
     offer the larger saving.

  Whether to spend 1.5–2 lane days on this is a priority call for the user. It does not touch 13's critical path or
  the build's global peak.
- **Route (b).** The lane's comparison stands. Only (b) removes 19's general P6 from 23's ending. Its value lies in
  X313's full plan for 25, not in 23F, where route (a) already takes most of the kernel cost.

## Tools and techniques

- **Pricing by fingerprint.** `Nat.ble (fpO T) (10^4000) = true` by `decide +kernel` forces every coefficient and
  code of a kernel table. It prices an evaluation before anyone writes the checks, and is reusable for any
  table-based computation in 21, 23 and 25.
- **23's representation layer is generic in the leaves** (`RIns`, `RInsOk`, `ProjectedBridge`, about 430 lines).
  19's recursion at specialized constants needs only leaf identities, with no new recursion theory. It applies
  directly to 23H and to any other data that 23's tables carry.
- **`Step` and `shiftP`** (`QS/Lib/ProjectedStep.lean`): conversions between variable layouts as checked sums of
  products. They are reusable for certificates whose inputs live in different charts.

## Important

1. **Route (a), as built, assumes b₀₃ = 0, and 23's statement does not.** The same holds for X313's 23F data, since
   X312's `curl.py:38` sets c₀₃ = 0. Any brief for a port of 23F on X312/X313 data must decide this first: add
   b₀₃ = 0 or `CompatibleOn` to `QuarticRigidity` (its only consumer has it), or rebuild the leaves with c₀₃
   generic.
2. **The lane's open item 1 is settled exactly.** The five fields follow from 23's `Results`, with F = (testQ4b −
   2A·testQ4a)/(30Aω); multiplier sizes are in item 6.
3. No accepted fact is affected.

## Next steps

1. **If the user wants 23 lighter**, one cluster job first, then a port lane.
   - **Request `M279/bench-c` (referee, optional; not submitted).** One node, 8 physical cores, 380 GB, 4 h,
     preemptible. Use the same cache checks as `bench.sh`, from a checkout of branch M279 that contains
     `swarm/M279/review/` (it must be committed first). The command:
     ```bash
     python3 -Bu swarm/M279/cluster/bench.py --cache <run-33707756-0>/project/lean-pressure --src $PWD/lean-pressure \
       --probes swarm/M279/review/probes --tasks swarm/M279/review/tasks_c.txt --out ../out/M279/bench-c \
       --threads 4 --probe-cap-gb 330
     ```
     - Tasks: P4, P5 (a same-node pair for the comparison), C3, C4, C5 (`review/tasks_c.txt` with sha256s;
       `review/probes/`, C variants generated from P by replacing the four odd leaves). Rehearsed locally with
       `--small`: C3 ok, 9.4 s, 2.38 GiB.
     - **Answers.** If C5 is close to P5, keep the statement and use c₀₃-generic leaves. If C5 is much dearer, add
       b₀₃ = 0 to `QuarticRigidity`. Return `results/*.json`, `summary.tsv` and the Slurm log.
     - A successor could add to the same job, each a small extension of `probe_gen.py`: a half-speed probe (Regular(2)
       pivots including U), P′4/P′5 with 23's own solved values, and G4 with a permuted variable encoding (the
       literal-hashing test, about 3 min at 22 GiB).
   - **Port lane (route (a), 23F)**, about 2 days. Steps:
     1. Settle c₀₃ as above.
     2. Prove the four fields and c₄ with the dictionary's multipliers.
     3. Prove rawF and rawD from testQ4a, testQ4b and testC42.
     4. Build the read-off modulo F of H and L₈₃ from the terminal, with the chart `Step`. This needs a cluster
        build, about 500 s and 62 GiB.
     5. Write a `finish` replacement through `regular_tests_excluded`.
     6. Measure the new 23F against 23's `FullFifth` + `FullCert` on one node.
2. **Literal hashing** (open question 3) may be the cheapest gain of all, because it needs no new mathematics. Test it
   on G4 before any further optimization of 23's or 25's packed tables.
3. Route (b) only as part of X313's full plan for 25, if the user takes it up (plan §2).
