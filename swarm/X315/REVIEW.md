# X315 review · build speed of 13's generated data and 20's interface

Referee (Opus 5.5), 20 Dec 2026, cores 14-15. Lane tree: branch X315 at `9161d15`, whose `lean-pressure/` is
byte-identical to `8ba1846` (`git diff 8ba1846 9161d15 -- lean-pressure` is empty). Base `9efd254`. The
lean-pressure workflow (`lean-pressure/README.md`, Proof checks) replaces the generic end check: I reviewed the
lane's cluster evidence and reran every check that the workstation can run. I built no Lean target: neither the
worktree's nor the main checkout's cache holds 13's transverse modules (no `TransverseInvRawTangent.olean`), so any
target in the cone would mean a local rebuild of the heavy chain. My scripts and logs are in `swarm/X315/review/`.

**Summary.** All results hold as stated. No frozen file or row changed. The 49 edited modules hold the same
2,564 declarations, word for word once the numeric type ascriptions are erased. Seven of them moved to two new files.
The generator reproduces all 117 outputs. All 11 affected companions and both witnesses are proved with the three
standard axioms at `8ba1846`. Every timing in `result.md` and `measurements.md` follows from the jobs' own output, and
every timed input hash matches the committed file. **The merge into swarm needs no integrated cluster check of its
own** (see Important 1). I found one unrelated check failure already on swarm (Important 2).

## Check summary

| Check | Command (referee) | Result |
|---|---|---|
| Frozen rows and files | `python3 -I review/frozen.py 9efd254 8ba1846`; and `swarm 3a4d070` vs the merge tree `d2e37d8` | 139 frozen rows identical, 139 frozen files byte-identical; 351 rows, every row hash = its file; no file without a row. Merge tree: 193 frozen rows and files identical to swarm, 407 rows consistent ([frozen.txt](review/frozen.txt)) |
| Register and forbidden constructs (steps 1–2 of `lean/check.py`, no build) | `swarm/sw run X315 review/static_check.py` on extracted trees | X315 tree: 0 problems, 0 hits. Merge tree: 0 register problems, **1 hit, in a swarm file** (Important 2) ([static_check.txt](review/static_check.txt)) |
| Generator | `swarm/sw run X315 lean-pressure/gen/transverse.py --check` | rc 0, 117 outputs equal to the tree, 103 s, 188 MiB ([gencheck.txt](review/gencheck.txt)) |
| Same declarations | `python3 -I review/erase.py 9efd254 8ba1846` (my own, keyed by name across all 49 files) | 2,564 → 2,564 declarations, no name lost or gained, 0 texts differ after erasing `(lit : ℕ/ℝ/F/R)`; 7 moved ([erase.txt](review/erase.txt)) |
| Cluster inputs | `python3 -I review/hashes.py`; `git archive <rev> lean-pressure \| sha256sum` | All 27 timed whole files match the committed file at the claimed revision, except the bench Mid trial (one literal, disclosed; [midtyped.txt](review/midtyped.txt)). Archives: 2df7ddd `e7cc847d…`, 8ba1846 `3820586c…`, equal to JOBS.md / result.md |
| Timings | `python3 -I review/timings.py` | Every JSON equals its job's own stdout line; each pair has the same host and the same cores ([timings.txt](review/timings.txt)) |
| 20's compiled dependencies | `python3 -I review/walk.py before.tsv after.tsv` | 79,643 D + 116 S records identical after mapping module indices to names; QS imports 1,224 → 1,217; no reached declaration in the 9 late or 2 new modules ([walk.txt](review/walk.txt)) |
| Coverage of the builds | `python3 -I review/affected.py` (my own import graph) | 443 modules affected by the 49 edits; all in the closure of the 15 targets of `build.sh`/`weights.sh`; all 49 edited modules have a `Built` line in 33815017 ([affected.txt](review/affected.txt)) |
| Axiom method | planted `sorry` two module levels down (`review/modtest_*.lean`, Lean 4.36.0) | `#print axioms` in a `module` file reports `[sorryAx]` through private proof bodies: the lane's axiom reports are reliable |
| Lane replays | the 8 commands of `result.md` and `measurements.md` | `terms`, `audit`, `build_coverage`, `results` ×3, `weight_build`, `build_results`: all rc 0, output byte-identical to the committed reports |

The planted-axiom test ran the bare toolchain on three Init-only files of a few lines each (taskset 14-15, the
last two under a 1 GB systemd scope), not through `swarm/sw`: `lean -o` refuses input files outside its root, and
`sw lean-pressure` runs in `lean-pressure/`.

## Status table (8ba1846, jobs 33815017 at 2df7ddd and 33835183 at 8ba1846)

| Companion | Root | Status |
|---|---|---|
| 13 | `QS.TransverseKernelRigidity.proof`, witness | proved, standard axioms |
| 16, 20, 22, 23, 26, 29, 30, 41, 43, 44 | `RankOneCircle`, `ParticularAlgebraicity` (+ witness), `ParticularConics`, `QuarticRigidity`, `CubicFirstExclusion`, `PressureP6Rigidity`, `DefiniteCircle`, `AngularRigidity`, `ForceFreeProfile`, `PressureRigidity` | proved, standard axioms |

My graph puts exactly these 11 statement proofs in the affected cone. The axiom file of 33835183 covers them, both
witnesses and 10 lemmas (`Flow.correct`, `Germ.correct`, `Path.fastCoefficient`, `Correct.constant`, six
`FastSpin` weights). **Named `sorry` lemmas:** none, new or inherited. **GAPs:** none. **Proposed changes to frozen
statements:** none.

## Verdicts

1. **Frozen interfaces unchanged.** No frozen statement, definition or witness file changed. No file in `QS/Data/`
   is frozen (all 212 Data rows are drafts), so no frozen data hash exists that could change. The 34 changed or new
   Data rows carry the new hashes. **ACCEPTED** (independent script, both trees).

2. **Same mathematics.** (a) The 35 generated files (34 Data, `TransverseInvParams`) are reproduced by the
   committed generator. (b) Every declaration in the 49 files has the same text after erasing the ascriptions. The
   moves are `Correct`, `Correct.fixed` and `Correct.fixed_r` (InvCorrect → new `TransverseInvConditions`) and
   `Jet.Q`, `C`, `M`, `N` (InvCorrections, InvN → new `TransverseInvEquations`). The other 13 handwritten Proofs files
   change imports only. The only new top-level lines are the headers of the two new files, with the same `variable`
   line as their sources. No heartbeat budget changed. (c) No ascription can produce a junk value. Every `: ℕ`
   ascription is an exponent and no fraction is ascribed `ℕ`. The `R` of the pole tests is `[Field R] [CharZero R]`.
   (d) The generated identities still take the actual inputs as hypotheses
   (e.g. `theorem Flow.val_W20 (h : Flow z) : z.W20 = z.vW20`). `Flow.correct` (`Flow z`, `System z`, `z.G ≠ 0` ⟹
   `Correct z`) is unchanged and proved. **ACCEPTED.**

3. **Proof status** as in the table. Evidence: the stripped Slurm logs `rounds/R25/cluster_out/X315_{build,weights}/`
   and the returned logs (hashes in `weight_build.txt`, `build.txt`). The drivers check `git get-tar-commit-id`
   against the revision; I recomputed both archive digests. Lake checked freshness from the verified 33707756
   cache and then from 33815017's project. Under the module system's early cutoff, 422 of the 443 affected modules
   were rebuilt at 2df7ddd and 6 at 8ba1846 (only proof bodies changed there). **ACCEPTED** on the evidence; I did
   not rebuild.

4. **20 no longer imports the derivation chain.** The 9 late modules (InvLow, Mid, Corrections, RawTangent,
   RawNormal, RawArea, RawR43, N, Proofs.InvCorrect) leave the closures of 20, 22, 23, 26, 29 and 30 (each −7
   modules). They stay in 13 and 44 (+2 each). 20's proof reaches the same 79,643 constants before and after, and
   none of them lies in the 11 modules. So 20 never used the chain: the dependency was an import artifact. The lane
   says correctly that this compares dependency edges, not proof terms. **ACCEPTED.**

5. **Diagnosis.** RawTangent's ten definitions alone reproduce 99.1 % of the module's typeclass counter and 95.6 % of
   its CPU. Typing the exponents takes `Jet.vW40` from 1,320 to 37.8 s of inference, and typing the coefficients as
   well takes it to 0.875 s. Kernel time does not move. **ACCEPTED** as measured. The explanation (default instances
   for `^` and numerals, resolved late across a large `binop%` tree) is plausible but not needed: CLAIM.

6. **Timings** (single matched measurements, numerical):
   - RawTangent: 5,087.83 → 114.10 s wall, 5,201 → 215 s CPU, 4,640 → 6.69 s typeclass.
   - Mid: 2,364.88 → 98.83 s, on a trial file one literal away from production.
   - Six families: factors of 4.0 to 49 in wall time.
   - Six weight pairs: EndForceN 1,993.97 → 66.70 s, EndForceQ unchanged.

   The pairs ran on the same host and cores, one module per `lean` process, imports included. **ACCEPTED** with
   this scope. These are module elaboration times, not a project build time, and the lane claims none.
   EndForceN's baseline is the lane's own intermediate 2df7ddd: against the original source there is no matched
   pair. The historical Lake record is 4,778 s (M273 `modules.tsv`) and 2df7ddd's Lake time is 1,715 s.

**Context, not a claim:** the summed Lake times of the 422 rebuilt modules are 12,115 s at 2df7ddd and about
10,100 s after the weights edit, both at 12 threads. M273's per-module figures for the same modules add up to about
155,500 s. Those were mostly 4-thread single-module runs, with historical maxima for 14 modules, among them
RawNormal at 45,354 s. The protocols differ, so this shows only the order of magnitude.

## Errors and overstatements

- `lean-pressure/QS/Data/TransverseInvEquations.lean:15-17`: the docstring "The identities are proved here against
  the frozen moving-coordinate recurrence" is wrong for this file, which holds the four definitions only. It comes
  from the generic header in `gen/transverse/gen.py:13`, via `emit('Equations', …)` in `gen/transverse/correct.py`.
  It should say: "Definitions only; the identities are proved in TransverseInvCorrections and TransverseInvN."
  Cosmetic.
- `swarm/X315/weight_build.txt` hashes the worktree copy of `weights_33835183.txt` (`55565f4f…`). The copy committed
  on swarm, `rounds/R25/cluster_out/X315_weights/weights_33835183.txt`, has `b176f450…`, and the two differ only in
  the copy's timestamp line (16:12 vs 16:14). Cosmetic.
- Quoting the second step as "EndForceN 1,994 s → 67 s" is exact only against the lane's 2df7ddd (Verdict 6).

## Relation to the graph

No mathematical fact changes. Proposed evidence line for the Lean status of the pressure theorem (fact 9bf982ee,
note on the Lean files):

> Lean (pressure tree), after X315 at `8ba1846`: the 11 companions whose imports changed (13, 16, 20, 22, 23, 26,
> 29, 30, 41, 43, 44) and the witnesses of 13 and 20 remain proved with only `propext`, `Quot.sound`,
> `Classical.choice`. Cached cluster checks 33815017 (2df7ddd) and 33835183 (8ba1846) passed; no frozen file changed
> (swarm/X315/REVIEW.md). 20, 22, 23, 26, 29 and 30 no longer import the nine modules of 13's derivation chain.

## Open questions

1. Where is the critical path into 44 now? M273's model put it at about 30,566 s through 25's clock chain once 13's
   families are free. Those modules (and 21's `PlaceMixtureJCheck`, 11,146 s recorded) show almost no typeclass time
   in M273's table, so their cost is kernel checking and leaf typing will not help them.
2. 20's heaviest remaining module is `QS.Proofs.AlgStarDirect`, X271's check: 2,927 s and 338 GiB recorded,
   approved by the user. Is there a smaller certificate for it?

## What it answers

The brief's three items are done. Item 1 (§7 item 1 of M273's cost map) is answered: the time sits in the
definitions, and a term shape removes it. Item 2 goes beyond M273's review, Next step 1: all four equations moved,
not just N. Item 3 was applied family by family, with matched pairs on 13 of the 34 changed Data modules.
The premise is right: R25 wants a faster, lighter build, and typeclass inference was 92 % of 13's measured rows.

The Lean got no more complicated. No lemma was added, no proof changed, and no `sorry` or GAP appeared. The changes
are a printing rule and an interface/implementation split of one hypothesis structure (`Correct` early, its
derivation `Flow.correct` late). That split is the natural shape: consumers take `Correct z` as a hypothesis, and
only the four 13-side callers import the derivation privately.

## Tools and techniques

- **Type the leaves of generated ring expressions:** `(c : F)` for each coefficient, `^ (n : ℕ)` for each
  exponent, and `ℝ` before `algebraMap`. It costs nothing and gave wall-time factors of up to 178 here (44.6 on
  the whole RawTangent). It belongs in the generator guidance next to the large-`Nat` pitfall of `lean/README.md`
  (Data), for every future generator.
- **Splitting definitions from proofs** of a timed module (bench.py's definitions-only variant) tells elaboration
  cost from proof cost in one run.
- **X235 walk comparison before and after an import split:** identical dependency records with module names
  normalized show that a split removed only unused imports.

## Important

1. **Merge without a separate integrated cluster check.** `git merge-tree swarm(3a4d070) 9161d15` merges
   `lean-pressure/` cleanly; only `rounds/R25/JOBS.md` conflicts, and swarm's ledger should be kept. In the merge
   tree, `lean-pressure/` differs from X315's `8ba1846` only by swarm's 207 added files and STATEMENTS.md rows. It
   differs from swarm only by X315's 64 files. No module added on swarm imports any of the 443 affected modules,
   even transitively, and no affected module imports an added one. X315 adds no declaration name (2,564 before and
   after). So every module of the merge tree has the same dependency closure, with the same bytes, as in one of the
   two parents. The X315 half was verified by 33815017 and 33835183. The static steps pass on the merge tree except
   for item 2. An integrated check like X261's (33707756) was needed there because several lanes edited the same
   cone. Here it would verify nothing that is not already implied.
2. **swarm fails step 2 of the check by itself**, independent of X315. In
   `lean-pressure/QS/Proofs/IsodynamicJoinShearClaimD.lean:1399` (M306, `ba55e0b`), `set_option maxHeartbeats
   4000000 in` has no comment saying why. Fix it before the next full `check.sh`.
3. **The verified donor cache 33707756 is stale for X315's 443 modules.** After the merge, cached pressure builds
   that touch 13's cone or anything above it (16–44, for example M282's `QS.Proofs.Rigidity` through 41's proof)
   should copy X315's private project
   `../out/X315/weights/run-8ba1846b9b0d9fc16695928aaf64f0a3793fc61f/project/lean-pressure`. A lane built on
   33707756 has not seen X315's import changes. Eight files no longer re-export the chain publicly: AlgForced,
   AlgHead, EndRows, InvPathBase and InvScale now import InvConditions instead of InvCorrect; InvCompact and
   InvParams import InvFlow instead of InvLow; InvFlat imports InvEquations instead of InvCorrections. A new module
   that reached `Flow.correct` or a `Jet.v*`/`val_*` lemma through those imports needs an explicit import after the
   merge. That lane's own merge check (on the cluster, from X315's cache) catches this. X315's does not.

## Next steps

1. After the merge and the fix of Important 2, run one full `check.sh` of swarm on the cluster from X315's private
   project. It becomes the new verified base in place of 33707756, and it is cheap now (X315's whole cone rebuilt
   in about 80 min at 12 threads even from 33707756).
2. Repeat M273's uniform measurement for the top 50 modules only, from that base, to locate the new critical path
   (Open question 1) before choosing the next build-speed lane. By M273's model that is 25 (M273's review, Next steps
   2–3; X313's route may remove it) and 21, where certificates, not printing, are the lever.
3. Fix the InvEquations docstring in `gen/transverse/correct.py` at the next regeneration.
4. Not worth doing without a measurement: several generated families still print untyped exponents
   (EndMeetingRaw 2,470, EndPartsSM/N/M, EndMixHigher, RankMixedQuartic), but each now takes 90 s or less in Lake.
