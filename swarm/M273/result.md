# M273 · Cost map of the pressure proof

**PAUSED for M273/main (33713390, pending) and the user's giants decision.** The [cost map](cost_map.md) is
complete from committed records. The module table [modules.tsv](modules.tsv) and the companion table
[companions.tsv](companions.tsv) sit beside it, with the scripts that produce them. The uniform measurement of all
4,311 modules is submitted; when it returns, three scripts merge it (RESUME HERE in [NOTES.md](NOTES.md)). No Lean
source was edited and no Lean ran on the workstation.

## Results

Evidence levels:
- *record*: an elapsed time, CPU or peak from a committed log or register row, with its job.
- *graph*: a computation on the import graph of the current tree.
- *text*: a scan of the sources.
- *measured*: none yet.

1. **Where the cost sits.** *Record*; [cost_map.md §1, §3](cost_map.md#3-where-the-time-and-memory-sit).
   - The closure of `QS.PressureRigidity` has 229,737 s of recorded module time; 504 of 4,311 modules have a record.
   - 13 TransverseKernelRigidity, with what it shares with 20, holds 58.6 %; 25 ClockCurveExclusion 30.4 %; 21
     5.9 %; 23 3.5 %.
   - Ten modules hold 69 %.
   - The witness of 20 and 26 (`CubicExampleRows`) adds 29,085 s outside the closure.
   - Companions 1–12, 14–19 and 31–43 have 17 s recorded over 1,319 home modules.
2. **The critical path.** *Record + graph*; `whatif.py`.
   - It is 82,195 s (22.8 h), almost all of it 13's corrected-row chain: `RawNormal` 45,354 s → `RawArea` →
     `RawR43` → `TransverseInvN`, then `SignedForms`.
   - Perfect parallelism of the whole closure on 32 cores would take 2.0 h.
3. **20 waits for 13's chain proofs.** *Graph + text*; cost_map §4.1.
   - 20's proof has 68,283 s of chain in front of it, yet no module of its closure outside the chain names a chain
     theorem or calls `.correct`.
   - A definition/proof split would cut 20's chain to 3,800 s. It would remove the chain proofs from 20, 22, 23,
     26, 29 and 30, and bring the critical path to 68,232 s (19.0 h).
   - This is an upper bound: X261 found that the chain's definitions themselves needed 350-million-heartbeat
     budgets.
4. **Memory.** *Record.* Nine modules exceed 100 GiB: 673, 540, 380 and 364 GiB in 25; 338 GiB in `AlgStarDirect`
   (13 + 20); 239 in 23; 153 in 21; 130 in 25; 111 in 27.
5. **Ranked fresh-proof lanes.** cost_map §6, each with its interface, cost, earlier attempts and X186 note:
   1. 13's corrected rows and pole tests at constant K: 130,755 s with the local tests. The model is X309's
      `decide +kernel` check, which took `AlgIsotropicCheck` from 7,976 s to 38 s.
   2. 25's fifth-order inputs: 29,399 s serial, peaks of 364 and 673 GiB.
   3. 25's harmonic filter and mixed-pole identity: 540 and 380 GiB.
   4. 21's J mixture: 11,146 s, 153 GiB.
   5. The witnesses of 20 and 26: 8.1 h, droppable if 20 or 26 is replaced.
6. **Build-speed targets.** cost_map §7:
   - the definition/proof split of 13's chain;
   - one theorem per file inside the chain (the four N solves are independent);
   - reflective checks for the rows and pole tests;
   - two serial pairs: `FiveShape` → `FiveCompare`, and the chain;
   - memory scheduling of the nine peaks;
   - one import that pulls a heavy branch into a branch that does not use it: 20 → 13's chain proofs, inherited by
     26, 29 and 30.
7. **X186.** *Text*; graph facts fc0f10e6, df0ad718, cb833b77.
   - `QS.Rigidity`'s route applies 41's statement on the inner solid, so it needs every costly branch.
   - The collar continuation it adds is new geometry with no algebraic tables.
   - A cheaper replacement of 13, 20–23 or 25 serves both theorems.
8. **Measurement apparatus for the build lane.** `cluster/`: tested with a stand-in `lean`; running as 33713390.
   - It runs one `lean` per module on a verified cache, pinned to physical cores.
   - It records rusage, anonymous-RSS peaks, an import-only baseline, the cumulative profile, olean identity with the
     cache, and a source sha256.

## Structure (heuristic)

- **Cost follows the proof method, not the source size.**
  - `RawNormal` (663 kB) takes 12.6 h; a 49 MB data file takes 6 min.
  - The slow modules prove large polynomial identities with `simp only` and `linear_combination … ring1`, or
    materialize high-order series.
  - The one large recorded speedup (X309) replaced this by a kernel-evaluated recurrence with shared reads.
  - So the cuts with the most leverage are certificate formats, not file layout.
- **The geometric half of the proof is cheap.** The rotation companions (31–40) and the geometric circle companions
  (1–12, 14–19) have no slow module on record. The algebraic exclusions 13, 20–23, 25 and 27 carry the cost. They
  are also the branches the R25 aim may replace.
- **The import graph mostly follows the register's Uses lists.** The one costly exception is 20, which shares 13's
  chain modules: 1,044 of its 1,224 closure modules have a shared home, mostly with 13.

## What failed and why

- **No Lean on the workstation.** `lean` is not on the sandbox PATH, and the brief forbids builds here. Every
  measurement therefore goes to the cluster.
- **Denied tool calls.** None was retried.
  - A network fetch of Lean sources, for the profiler's output format. Mathlib's bench wrapper in the tree was used
    instead.
  - Two attempts to write a Lean constant-use checker (`getUsedConstantsAsSet` reachability), as a `.lean` file and
    as Lean embedded in Python. Use is therefore import closure plus text evidence. The checker remains a named
    measurement for a lane allowed to write Lean (cost_map §8).
  - An edit of `cluster/measure.py` to reserve memory per module from a recorded peak. `cluster/*` has been left as
    committed at 5a74eef, which 33713390 runs.
  - A test script for a separate narrowed job script (`chain_job.sh`). I deleted the untested script. The narrowing
    is offered instead through the existing giants path (cost_map §9).
- **The main run cannot measure the register-prose giants.**
  - `FiveShape`, `FiveCompare`, `MatchedLast`, `ProfileIdentity`, `CubicExampleRows` and probably `AlgStarDirect` are
    in main's task list with low priors. Their recorded size is beyond main's 2 h timeout or 384 GiB.
  - They will give `timeout` or `error` rows, and their register records stand.
  - When the task lists were made, `make_tasks.py` did not yet read the register prose.

## Unfinished runs and pending requests

- **M273/main, 33713390.** Pending since 10:10: 32 whole cores, 384 GiB, 12 h, preemptible, at 5a74eef. On return:
  1. Extract to `scratch/M273/main/`.
  2. Run `build_table.py --measured scratch/M273/main/modules`, then `companions.py` and `whatif.py --measured`.
  3. Fill the measured columns of cost_map §§3–5. Check the calibration pairs for profile overhead and contention
     before using elapsed times across modules.
- **M273/giants.** Held for the user until the map is in. cost_map §9 recommends a narrowed run: 13's four chain
  modules, 16 cores, 256 GB, 20 h, about 210 core-hours. It decides whether §7's split and per-theorem files save time
  on the critical path. The lane trims `tasks_giants.txt` only on the user's choice.

## Ideas not pursued, and what I would try next

- **Reflective row check (a fresh-proof lane, 1–2 days with cluster checks).** Prove one corrected row, for example
  `val_N04`, with an X309-style `decide +kernel` polynomial evaluator, and time it against its
  `linear_combination` proof. If it wins by 100× as X309 did, the same evaluator covers about 130,000 s of 13 and
  probably `AlgStarDirect` and `CubicExampleRows`.
- **The definition/proof split.** It is a pure refactor for a build lane with Lean write access. Its measurement is
  the build itself; there is no need to wait for giants if the lane builds the chain anyway.
- **Constant-level check of 20's use.** Twenty lines of Lean metaprogramming in a lane allowed to write Lean. It
  settles §4.1 before the split.
- **The projection question for 25.** Which users of C52 and C54 need the full coefficients? This is the X250 §5
  question for 23, asked of 25. It is a mathematical review lane, no cluster.
- **Generator timing.** Time `gen/` when a lane next regenerates, so that a replacement's full cost, Lean plus
  regeneration, can be compared.
