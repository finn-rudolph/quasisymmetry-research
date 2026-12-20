# M273 · Cost map of the pressure proof

**DONE.** The [cost map](cost_map.md) now rests on the uniform measurement M273/main (33713390), with records only
for the modules it could not complete. It supersedes the records-only map of [result_1.md](result_1.md).

Beside it:
- [modules.tsv](modules.tsv): one row per module, measured and recorded columns, node and CPU type;
- [companions.tsv](companions.tsv): 45 companions;
- [main_analysis.txt](main_analysis.txt): calibration, faithfulness, nodes, profile classes.

The scripts that produce them are in this directory. No Lean source was edited; no Lean ran on the workstation.

**Giants: I recommend not running them** (cost_map §9). The measured run already shows the mechanism of every
heavy family. The question left open is where 13's typeclass time sits, in the definitions or in the proofs. A
45-minute experiment on `TransverseInvRawTangent` in a lane that may edit Lean answers it; the giants cannot,
because the profile is cumulative.

## Results

Evidence levels:
- *measured*: M273/main, one `lean` process per module on the verified cache. 4,289 of 4,296 modules completed, on
  three nodes.
- *record*: committed Lake logs and register rows, for the 15 giants and the 7 failed modules.
- *graph*: the import graph. *text*: source scans.

1. **Where the work sits.** *Measured + record*; cost_map §1, §3.
   - The closure of `QS.PressureRigidity` has 280,102 s of own time: elapsed minus the process's import.
   - By home: 13 (with its share of 20) 54.7 %, 25 31.4 %, 21 6.5 %, 23 3.6 %. Every other companion has under
     700 s, except 14, 27 and 28 at 1,000–1,700 s.
   - 77 % of the total sits in 21 modules without a complete measurement: the 15 giants, the 4 timeouts and 3 OOM
     kills minus one witness. Their records stand.
2. **Two mechanisms.** *Measured*: profile categories of 4,289 modules, cost_map §5.
   - Kernel `type checking` is 62 % of measured own time. The certificate checks of 21, 23, 25, 27 and the large
     tilt are 95–100 % kernel.
   - `typeclass inference` is 25 %. 13's generated data families are 83–93 % typeclass inference: `RawTangent`
     2,480 of 2,714 s, while `ring` takes 28 s and the kernel 15 s.
   - 13's cost is therefore elaboration of generated polynomial terms over a generic field: rational literals,
     powers, `algebraMap ℝ F` casts. It is not normalization of the identities.
   - This agrees with X261's heartbeat failures in pending instance problems of the chain's definitions.
3. **Modules the records missed.** *Measured.*
   - 25: `ClockProfileSteps` (at least 7,181 s, 127 GB, timeout), `ClockBoundedCheck` (4,989 s, 111 GB, 2,407 s of
     system time), `ClockSylvesterTests` (2,162 s), `ClockDiskInputQ4Compare` (1,873 s, 195 GB).
   - 13: `TransverseInvRawTangent` (2,714 s), `TransverseInvMid` (2,217 s), `TransverseInvCorrections` (1,778 s).
   - 21: `PlaceSpinLiftDropVerify` (2,387 s, 180 GB).
   - 23: `QuarticRigidityBoundQ4` (1,657 s, 131 GB).
4. **Critical path.** *Measured + record + graph*; `whatif.py --measured`.
   - 87,637 s (24.3 h): `Mid` → `RawTangent` → `RawNormal` → `RawArea` → `RawR43` → `N` → `SignedForms`. The rows
     hold 84 % of it.
   - The definition/proof split brings it to 73,868 s and 20's chain from 74,741 to 5,658 s. This is an upper
     bound; item 2 makes it a weak one.
5. **20 needs only the definitions of 13's chain.** *Text* (unchanged): cost_map §4.1.
6. **Memory.**
   - *Measured* peaks over 100 GB: 237, 195, 180, 131, 114, 111 and 110 GB. *Recorded* giants: 673, 540, 380, 364
     and 338 GiB.
   - Eight modules at a time reached 403 GB of a 384 GiB allocation and lost three.
7. **Imports wait on storage.** *Measured.* The import-only runs took 91,942 s elapsed and 5,796 s CPU, a median of
   23 s per module. Staging `.lake` on node-local disk would save about 20 s per module process in cluster builds.
8. **Ranked fresh-proof lanes and build targets.** cost_map §6–7.
   - The ranking:
     1. 13's generated data: first a generator change (term shape), then a reflective proof as in X309.
     2. 25's fifth-order inputs.
     3. 25's mixed poles and harmonic filters.
     4. 21's place checks.
     5. The witnesses of 20 and 26.
   - Build targets: term shape; the definition/proof split after the `RawTangent` test; per-theorem files;
     kernel-friendly certificates; node-local imports; memory scheduling.
9. **X186.** *Text.* `QS.Rigidity`'s route needs every costly branch. Its collar step (df0ad718, cb833b77) is cheap
   geometry. `QS.Rigidity` (45) exists now as a statement with a `sorry` proof.

## Structure (heuristic)

- **The cost of this proof is in two Lean mechanisms, not in the mathematics.**
  - Kernel reduction of large decision certificates: 21, 23, 25, 27.
  - Instance search while elaborating generated arithmetic over an abstract field: 13.
  - Both have known engineering remedies: sharing in the certificate (X309, 200×) and terms that need no instance
    search. These are cheaper to test than new mathematics.
- **The geometric half of the proof is cheap.** 1–12, 15–19 and 31–45 each have under 700 s of own time.
- **Memory and time come from different modules.**
  - The memory giants sit in 21, 23 and 25, plus `AlgStarDirect`. They are kernel checks wherever measured; the
    four largest are measured only up to their kill.
  - The time giants are 13's generated data. They were measured at 6–12 GB; the chain build's batch peak was
    87.7 GiB. They elaborate slowly but stay small.

## What failed and why

- **The measurement could not finish 7 modules.** 4 hit the 2 h cap; 3 were OOM-killed when the job, eight modules
  at a time, passed its 384 GiB. Their records stand. A large-memory node running one at a time would finish them
  (130–700 GB each).
- **No olean is byte-identical to the cache's**, also without profiling.
  - The likely cause is the main module name, which Lake passes and the plain `lean` call does not. It is
    unverified: there is no Lean here.
  - Faithfulness rests on times instead. 36 of 46 modules with records of at least 60 s fall within
    [0.67 × fastest, 1.5 × slowest record]. Nine are faster, for versions that have since changed, such as
    `QuarticRigidityHalfLast` (11 s against 4,837 s after X254's 96d32c2). One is slower, on the EPYC 7543.
- **`measure.py` drops profile values of 1,000 s or more** (e-notation; `PROF_RE` takes `[\d.]+`).
  - The values were recovered from the stored output tails. The categories that matter (`type checking`,
    `typeclass inference`) sit at the end of the alphabetical list and are always in the tail.
  - Fix `PROF_RE` to `[\d.e+-]+` before any further run. I left `cluster/` unchanged.
- **The node factor is not separated.** 704 modules, including many heavy ones, ran on AMD EPYC nodes and 3,592 on a
  Xeon 8580. The one cross-node pair differs by a factor of 2 in CPU, with node and load confounded.
- **Denied tool calls.** None was retried.
  - Earlier: a network fetch; two Lean constant-use checkers; an edit to `cluster/measure.py` during the run; a
    test script for a narrowed job script.
  - This session: inline Python, and one `sed -i`. The same analyses went into `analyze_main.py`, run through
    `swarm/sw run`, and the edits were made with the Edit tool.

## Unfinished runs and pending requests

- M273/main (33713390) has ended and is merged.
- **M273/giants** is held by the user. I recommend not running it (cost_map §9).
  - If complete numbers are wanted anyway: fix `PROF_RE`, trim `cluster/tasks_giants.txt` to the four chain
    modules, and run on 16 cores with 256 GB.
  - Run the 7 failed modules one at a time on a large-memory node.

## Ideas not pursued, and what I would try next

- **The `RawTangent` experiment** (a build lane allowed to edit Lean, about 1 h on 4 cores with 16 GB):
  - time the module as generated;
  - time it with its theorems removed;
  - time it with `Jet.vW40` re-emitted with type ascriptions and local abbreviations for the casts and powers.

  The first two decide the definition/proof split. The third decides whether a generator change can cut 13's
  145,408 s, and so the critical path.
- **Polynomials as data for 13** (fresh-proof lane, days): emit coefficient and exponent lists with one evaluation
  function, and prove the rows by a verified normal form in `decide +kernel`, following X309. This removes the
  typeclass cost and makes the identities kernel-checkable.
- **Certificate review for the 25 checks**: `ClockBoundedCheck`, `Q4Compare`, `SylvesterTests`, `FiveShape`,
  `FiveCompare`. Profile which reductions dominate, then share reads as X309 did. Also ask which users need the
  full C52 and C54: the X250 §5 question.
- **Constant-level check of 20's use** of the chain: about 20 lines of Lean metaprogramming in a lane that may
  write Lean.
- **Node-local `.lake` staging** for ORCH's cluster builds: a script change in `swarm/ORCH/cluster`, to be measured
  on the next integrated check.
