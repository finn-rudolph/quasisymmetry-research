# M220 result

No GAP. `QS.PressureInput.c43_input` (statement unchanged) is **proved by a keyed route** of 37 small kernel
evaluations in eleven modules, in place of M213's four whole-table checks. The links are all proved in Lean
(`c43_of_keys`), with no `sorry`, no new axiom and no `native_decide`; the axioms are `[propext, Classical.choice,
Quot.sound]` (cluster and workstation). Both of M213's replays stay available and both passed on the cluster: the four
checks alone (`cert/M213/Stage*.lean`) and M213's whole route with `c43_identified` (`cert/M220/RouteM213.lean`).

**Matched comparison, one cluster node** (job 33071365, node2409, at `98bc418`, `lean-pressure/` = `33d6edf`; each
file alone by `lake env lean`, one Lean thread, one after the other; details and limitations in §3):

| | M213, four whole-table checks | M220, eleven keyed modules |
|---|---|---|
| largest process (GNU time, KiB → GiB) | 27.88 GiB (`b4`), 20.06 GiB (`a4`), 7.02 / 7.07 GiB (`W` components `N` / `L`) | 4.67 GiB (`KeyM`), 4.29 / 4.23 GiB (`KeyWN` / `KeyWL`), the other eight 2.80-3.73 GiB |
| CPU time (user, sum) | 445.5 s | 399.7 s (−10%) |
| elapsed, one file after the other (sum) | 540.3 s | 556.8 s (+3%; eleven import loads instead of four) |
| elapsed, all files in parallel (bound: longest file) | 244 s (`b4`), resident memory summed 62 GiB | 97 s (`KeyM`), resident memory summed 39 GiB |
| exit / errors | 0 / 0 | 0 / 0 |

- **Tradeoff.** The largest process falls by a factor of six (27.88 → 4.67 GiB), CPU time by 10%, and the
  longest single file by a factor of 2.5 (244 → 97 s), so a parallel build is about 2.5 times shorter. Sequential
  elapsed time is about the same. In the lane's 5 GiB cgroup on the workstation the same eleven files pass with
  at most 3.18 GiB resident (memory pressure reclaims mapped `.olean` pages; 500 s CPU). M213's `a4` and `b4`
  cannot run there. The optional 4 GiB target is met under that pressure, but not by the unconstrained peaks of
  `KeyM`, `KeyWN`, `KeyWL` (4.2-4.7 GiB); a hard 4 GiB cap was not tested. The literals checked are M213's, but
  only at the keys that `C₄₃` reads (§2, departure).
- **Peaks of the batch, separately.** The job's batch step peaked at 33,865,376 KiB = 32.30 GiB (`sacct` MaxRSS,
  K = KiB). The same job also ran M213's replays (`b4` 27.88 GiB, M213's whole route 28.00 GiB), which set this
  peak; the batch peak of the keyed route alone is not in this job (§3).
- **Ordinary build.** `check.sh` on the cluster (same job, 8 threads, pre-quartic cache): PASS, 5:24 elapsed,
  835 s user, 273% CPU, largest process 4.41 GiB (`lake build` mode). On the workstation (5 GiB cgroup, one thread):
  exit 0 three times (11:29, 11:56, and 12:24 on the final head).
- **Pinned revisions.** Testing `cdbaf61` (both routes in `QS/`); integrated `33d6edf` (`c43_input` by the keyed
  route; M213's heavy modules as replays outside `QS/`); integration diff `swarm/M220/integration.patch`
  (= `git diff cdbaf61 33d6edf -- lean-pressure`). Commits after `33d6edf` change only `swarm/M220/`.

## 1. Statements

| statement | status |
|---|---|
| `QS.PressureInput.c43_input` (`PressureInputIdentification.lean`; proof term replaced, statement kept) | **proved**, via `QS.PressureQuartic.c43_identified_keys` (integrated revision); axioms `[propext, Classical.choice, Quot.sound]` (`cert/M220/Axioms.lean`, cluster job 33071365 and workstation; `check.sh` step 4 audits every declaration outside `QS/Tests`) |
| `inputIdentification`, `physical_reduced_identified` (M205, unchanged) | proved, through `c43_input`; axioms `[propext, Classical.choice, Quot.sound]` |
| `QS.PressureQuartic.c43_of_keys` (`QS/Lib/PressureQuarticKeySound.lean`: every link of the keyed route) | proved |
| `c43_identified_keys` (`QS/Lib/PressureQuarticKeyChecks.lean`: `c43_input`'s statement) | proved from `c43_of_keys`, the keyed checks and M213's eleven light checks |
| keyed checks `xl{N,L,T}_check`, `pa{N,L,T}{0..3}_check`, `aKey{0..3}_check`, `aEmpty_check`, `mn{0,1,2}_check`, `bKey{0,1,2}_check`, `bEmpty_check`, `w{N,L}_check` (`QS/Lib/PressureQuarticKey{XN,XL,XT,PN,PL,PT,A,M,B,WN,WL}.lean`) | proved by `decide +kernel` (workstation and cluster; per-file figures in §3) |
| M213's `a4_check`, `b4_check`, `pvWN_check`, `pvWL_check` and `c43_identified` (replays `cert/M213/Stage*.lean`, `cert/M220/RouteM213.lean`, outside `QS/`) | replayed on the cluster, exit 0; `M213Replay.c43_identified` has the same three axioms |

There are no open lemmas. The frozen statements and their hashes are unchanged (109 frozen rows of
`STATEMENTS.md`, identical; `check.sh` step 1). The proof computations generated for the keyed route sit behind them,
in `QS/Lib` and `QS/Data`, with `draft M220` register rows.

## 2. The keyed route

**Idea.** `C₄₃` reads `F = beforeFree d 4 (shape d 3)` only modulo `u³` (M213's `five_C43`, `RepU`), and `W d F`
only modulo `u²`. M213 nevertheless checks the corrections `a4`, `b4` as whole tables (`a4_check`: `eqvO aStage a4L`,
`b4_check`: `eqvO (bStage a4L) b4L`) and the components `N`, `L` of `W d F` modulo `u²` as whole tables
(`pvWN_check`, `pvWL_check`), each in one kernel evaluation that forces every entry through the gcd (`mulR`, `DR`):
20.1 and 27.9 GiB for `a4` and `b4`, 7.0 and 7.1 GiB for the two components of `W` (§3.1). The keyed route checks the same literals (`a4L`, `b4L`, `wvNL`, `wvLL`, unchanged) only where `C₄₃` reads
them, **one coefficient `u^i v^j` per comparison** (`keyChk t t' K`: `eqvO (coeffO i j t) (coeffO i j t')` for each
key of `K`), with lazy operations (`XlL`: `XlO` with `DO`, `mulO` instead of `DR`, `mulR`), so that a key forces only
the products that land in it:

- `a4` modulo `u⁴` (keys `i ≤ 3`, all of degree 4: `aKey i` against `coeffO i (4 - i) a4L`, and `a4L` empty at every
  other key `i ≤ 3`, `i + j ≤ 5`); `b4` modulo `u³` (keys `i ≤ 2`, likewise); hence `F` modulo `u³` (`repUT_F`);
- `W d F` modulo `u²`, components `N`, `L`: `wFK c` (`Xl` of `F` modulo `u²` plus `speed · R` of `F` modulo `u³`)
  against `wvNL`, `wvLL` at every key of `keysU 1 4`.

Three kinds of generated literal checkpoints (`QS/Data/PressureQuarticKeyData*.lean`, 0.36-1.36 MB each) cut the
recomputation into pieces of at most about 40k monomial products:

- `xlYT`: `Xl d Y` modulo `u⁴`, `Y = (X3.N, X3.L, X3.T - tt4)`: the only arclength derivatives of the stages `a`, `b`;
  checked key by key against `XlL 4 quarticIns Yt` (`xl{N,L,T}_check`);
- `paL c i = [u^i v^(4-i)] (W(Y)_c · Xl(Y)_c)`, `c ∈ {N, L, T}`, `i ≤ 3` (12 pieces, `pa*_check`), with
  `W(Y)_c = xlY_c + speed · R(Y_c)`; then `aKey i = (2k)⁻¹ (Σ_c paL c i − [u^i v^(4-i)] density · longitudinal)`
  (`aKey*_check`);
- `mnL c`: the `2 × 2` minors of `(∂u Z, ∂v Z)` modulo `u³` through degree 3, `Z = Zt a4L` (`mn*_check`); then
  `bKey i = k · [u^i v^(3-i)] jacResidual d Z / (4 - i)` from `mnL` and `xlYT` (`bKey*_check`).

**Soundness, all in Lean** (`QS/Lib/PressureQuarticKeySound.lean`, `QS/Lib/PressureQuarticKeyLemmas.lean`):
`repU_of_keyChk` (a table that represents `f` modulo `u^(a+1)` and agrees key by key, `keysU a n`, with a literal
makes the literal represent `f` modulo `u^(a+1)`), `repU_of_hom` (a homogeneous `f` from its keys and an emptiness
check), `rep_scaleO`, `DegEq` (coefficientwise equality through a total degree, kept by `D`, sums and products with
no smoothness: `Pressure.D` is not additive in general), `degEq_xlZ` (through degree 3 `Xl d Z` has the coefficients
of `Xl d Y`, since `Z - Y = (a, 0, 0)` with `a` homogeneous of degree 4; so `xlYT` serves for `Xl d Z` in `b`),
`axial_coeff_aP`, `coeff_bP`, `coeff_jac` (the coefficient identities of `a`, `b`, `jacResidual`), and the chain
`repU_xlY` → `repU_wY` → `repU_a` → `repUT_Z` → `repU_minor` → `repU_b` → `repUT_F` → `repU_wF`, closed by M213's
split of the two entries (`rep_pu_splitU`, `rep_pv_splitU`: M213's `rep_pu_split'`, `rep_pv_split'` with `F`
modulo `u³` instead of exactly) and `c43_of_reps`. `c43_of_keys` takes the keyed checks and M213's eleven light
checks (`pu{N,L,T,D}_check`, `pv{N,L,T,D}_check`, `puSum_check`, `pvSum_check`, `c43_final`, unchanged, on the same
literals) and gives `c43_input`'s statement.

**Departure from M213 (not from the source).** The keyed route proves less about the literals than M213's
checks: `a4L` is checked modulo `u⁴` (its keys `(4, 0)` are not compared), `b4L` modulo `u³`, `wvNL`, `wvLL` only
at the keys `keysU 1 4` (M213: the whole tables, `eqvO`). This is exactly what `C₄₃` uses (`RepU` throughout), and
the statement proved is the same. M213's whole-table statements remain proved on the cluster
(`cert/M213/Stage*.lean`, `cert/M220/RouteM213.lean`, both replayed in job 33071365).

## 3. Measurements

Units: GNU time and `sacct` report KiB; all memory figures here are in GiB (KiB / 2²⁰). "Process" means the maximum
resident set of one `lean` process (GNU time); "batch" or "job" means everything in the job at once. The raw logs are
in `swarm/M220/scratch/matched/` (cluster, from ORCH) and `scratch/M220/` (workstation); neither is committed.

### 3.1 Cluster, one node, both routes (job 33071365, node2409, 11:38-12:17)

`swarm/M220/bench/run_matched.sh` at `98bc418` (`lean-pressure/` = `33d6edf`), `LEAN_NUM_THREADS=1`. First the
common imports were built once (`lake build QS.Lib.PressureQuarticKeyDefs QS.Lib.PressureQuarticKeySound
QS.Lib.PressureQuarticTables` from the pre-quartic cache of job 33058341: 5:34.5, 2.27 GiB). Then each file was
elaborated alone by `lake env lean <file>` (no `.olean` written), one after the other, M213's four first:

| route | file | checks | elapsed | user | process peak |
|---|---|---|---|---|---|
| M213 | `cert/M213/StageA.lean` | `a4_check` | 191.5 s | 149.7 s | 21,034,424 KiB = **20.06 GiB** |
| M213 | `cert/M213/StageB.lean` | `b4_check` | 244.5 s | 224.5 s | 29,237,732 KiB = **27.88 GiB** |
| M213 | `cert/M213/StagePvWN.lean` | `pvWN_check` | 52.4 s | 35.6 s | 7,358,444 KiB = 7.02 GiB |
| M213 | `cert/M213/StagePvWL.lean` | `pvWL_check` | 51.9 s | 35.7 s | 7,415,720 KiB = 7.07 GiB |
| | **M213, sum / max** | 4 evaluations | **540.3 s** | **445.5 s** | **27.88 GiB** |
| M220 | `KeyXN` | `xlN_check` | 32.1 s | 18.1 s | 3.73 GiB |
| M220 | `KeyXL` | `xlL_check` | 25.3 s | 12.5 s | 3.04 GiB |
| M220 | `KeyXT` | `xlT_check{1,2,3}` | 42.3 s | 29.4 s | 3.03 GiB |
| M220 | `KeyPN` | `paN{0..3}_check` | 50.1 s | 37.0 s | 3.37 GiB |
| M220 | `KeyPL` | `paL{0..3}_check` | 56.3 s | 42.0 s | 3.66 GiB |
| M220 | `KeyPT` | `paT{0..3}_check` | 57.6 s | 40.8 s | 3.26 GiB |
| M220 | `KeyA` | `aKey{0..3}_check`, `aEmpty_check` | 40.8 s | 25.5 s | 2.80 GiB |
| M220 | `KeyM` | `mn0_check`, `mn1_check`, `mn2_check{1,2,3}` | 97.2 s | 81.3 s | 4,896,032 KiB = **4.67 GiB** |
| M220 | `KeyB` | `bKey{0,1,2}_check`, `bEmpty_check` | 41.5 s | 27.1 s | 3.13 GiB |
| M220 | `KeyWN` | `wN_check{1,2,3}` | 58.2 s | 44.4 s | 4.29 GiB |
| M220 | `KeyWL` | `wL_check{1,2,3}` | 55.6 s | 41.8 s | 4.23 GiB |
| | **M220, sum / max** | 37 evaluations | **556.8 s** | **399.7 s** | **4.67 GiB** |

Every file exit 0, no `error:` line. Which M220 module replaces which M213 check: `KeyX*` serve `a4` and `b4`,
`KeyP*` and `KeyA` replace `a4_check`, `KeyM` and `KeyB` replace `b4_check`, `KeyWN` replaces `pvWN_check` and
`KeyWL` replaces `pvWL_check`. By pairs: `a4` 149.7 s and 20.06 GiB against `KeyX*`, `KeyP*`, `KeyA` 205.2 s and
3.73 GiB; `b4` 224.5 s and 27.88 GiB against `KeyM`, `KeyB` 108.3 s and 4.67 GiB (plus the shared `KeyX*`); `W`
71.3 s and 7.07 GiB against 86.2 s and 4.29 GiB. The `W` checks were the cheap ones (the brief's "21-29 GB each"
holds for `a4` and `b4` only; `pvWN_check` and `pvWL_check` had never been run alone). The keyed route saves
most where M213 was heavy.

In the same job (after the files):

- **`check.sh`**, 8 Lean threads, from the pre-quartic cache: **PASS**, 5:24.2 elapsed, 835.5 s user, 51.6 s system,
  273% CPU, largest process 4,620,084 KiB = 4.41 GiB (`lake build` mode). Register: 146 rows, 109 frozen;
  forbidden constructs: 0; axioms: 7094 declarations checked, only the allowed ones.
- **M213's whole route** `cert/M220/RouteM213.lean` (four heavy checks and `c43_identified` through the unchanged
  `c43_of_checksS`): exit 0, 8:25.4 elapsed, 473.1 s user, process peak 29,358,744 KiB = 28.00 GiB;
  `M213Replay.c43_identified` depends on `[propext, Classical.choice, Quot.sound]`.
- **Axioms** `cert/M220/Axioms.lean`: exit 0; `c43_input`, `inputIdentification`, `physical_reduced_identified`,
  `c43_identified_keys`, `c43_of_keys` depend on `[propext, Classical.choice, Quot.sound]`, the keyed checks on a
  subset of these.
- **Batch peak** (`sacct`, batch step): 38:47 elapsed, 41:47 total CPU, MaxRSS 33,865,376 KiB = **32.30 GiB**. It
  belongs to the whole job and is set by M213's replays (`b4` 27.88 GiB, whole route 28.00 GiB, plus lake and the
  rest at that moment). The script's per-file job sampler had no cgroup to read on the node (`job_peak_bytes=na`),
  so the batch peak of the keyed route or of `check.sh` alone is not measured. For comparison, M213's ordinary
  build (job 33064148, its four checks inside `check.sh`, 8 threads) had a largest process of 27.5 GB and batch
  MaxRSS 44.5 GB; the keyed `check.sh` has a largest process of 4.41 GiB, so its batch peak is at most 8 × 4.41 =
  35.3 GiB at 8 threads and in practice far lower (273% average CPU, so few modules overlap).

### 3.2 Workstation (lane cgroup with a hard cap of 5 GiB, cores 12-13)

Same script, the eleven keyed files only (M213's `a4`, `b4` cannot run under 5 GiB; M213's notes: killed after
about 50 s). The job figure is the maximum of the cgroup's `memory.current` sampled every 0.5 s; it includes the page
cache.

| file | elapsed | user | process peak | job peak (cgroup) |
|---|---|---|---|---|
| `KeyXN` | 39 s | 22.0 s | 3.18 GiB | 3.84 GiB |
| `KeyXL` | 25 s | 14.9 s | 2.90 GiB | 3.98 GiB |
| `KeyXT` | 42 s | 34.0 s | 2.79 GiB | 3.49 GiB |
| `KeyPN` | 59 s | 44.0 s | 2.60 GiB | 3.06 GiB |
| `KeyPL` | 65 s | 49.6 s | 2.89 GiB | 4.08 GiB |
| `KeyPT` | 82 s | 51.1 s | 1.79 GiB | 2.78 GiB |
| `KeyA` | 74 s | 32.5 s | 1.33 GiB | 1.96 GiB |
| `KeyM` | 234 s | 115.3 s | 3.16 GiB | 3.51 GiB |
| `KeyB` | 82 s | 33.6 s | 1.85 GiB | 2.32 GiB |
| `KeyWN` | 75 s | 53.7 s | 3.04 GiB | 3.62 GiB |
| `KeyWL` | 70 s | 49.3 s | 3.02 GiB | 3.39 GiB |
| **sum / max** | 847 s | **500 s** | **3.18 GiB** | 4.08 GiB |

Built as modules (`lake build <module>`, one at a time, `scratch/M220/meas.sh`; user / process peak): `KeyXN`
25.5 s / 2.27 GiB, `KeyXL` 20.0 / 1.57, `KeyXT` 40.1 / 1.79, `KeyPN` 50.0 / 1.91, `KeyPL` 55.5 / 2.20, `KeyPT`
57.6 / 1.80, `KeyA` 33.7 / 1.59, `KeyM` 105.9 / 3.16, `KeyB` 38.1 / 1.75, `KeyWN` 65.1 / 2.79, `KeyWL` 57.1 / 2.73
(sum 548 s, max 3.16 GiB); `KeyChecks` 4.5 / 1.26; the rejection tests `QS/Tests/PressureQuarticKeyControls.lean`
44.5 / 1.45.

`check.sh`, one Lean thread: exit 0 at 11:29 (incremental after the integration; largest process 3.12 GiB, cgroup
3.74 GiB), at 11:56 and on the final commit (nothing rebuilt; largest process 3.79 GiB, probably the axiom audit,
which loads every module of `QS/`; the cgroup reached its 5 GiB cap with page cache, without an out-of-memory kill).

### 3.3 Parallelism

- **Within one file.** Each check is one kernel evaluation and runs on one thread; `LEAN_NUM_THREADS` does not
  speed it up. The keyed route has 37 evaluations in 11 modules instead of 4, and the modules depend only on the
  common imports (`PressureQuarticKeyDefs`). So they can build at the same time; M213's four could too, but `b4`
  alone takes 244 s.
- **Elapsed time with p workers** (cluster figures): the keyed route takes about max(97 s, 557 s / p): 557 s for
  p = 1, about 140 s for p = 4, and 97 s (`KeyM`) from p = 6 on. M213's takes max(244 s, 540 s / p): 540 s, 270 s
  for p = 2, and 244 s from p = 3 on (ideal bounds; real scheduling is no better). With 8 workers the keyed route is about 2.5 times faster.
- **Memory with p workers.** The keyed route needs about p × 4.7 GiB at most (summed process peaks: 39 GiB for all
  eleven at once). M213's needs 20 + 28 = 48 GiB as soon as `a4` and `b4` overlap. These sums overstate: every
  process counts the same mapped `.olean` pages. In a 5 GiB budget only p = 1 is safe for the keyed route. Two
  large keyed modules together may exceed 5 GiB; I did not test it, because an out-of-memory kill would stop the
  lane's whole scope. M213's route does not fit 5 GiB at all.
- **`check.sh` on the cluster** reached 273% CPU with 8 threads. The dependency chain (data, then tables, then the
  definitions, then the checks) leaves at most about eleven independent modules, so p beyond about 8 buys little.

### 3.4 Limitations of the timings

- One run per file and one node (node2409); no repetitions, so there are no error bars. Across jobs M213's checks
  varied by 18-36% (`a4` 127 s user in job 33061312 against 149.7 s here, `b4` 165 s in 33062416 against 224.5 s),
  so the 10% CPU difference between the routes is within cross-job noise. The order and the node are the same for
  both routes, so the comparison within this job is the fair one.
- `cert_StageA` ran first, with a cold page cache (27,849 major page faults, 80% CPU); every keyed file ran warm
  (no major faults). This favours the keyed route's elapsed time, by at most the difference between 191.5 s elapsed
  and 153.7 s user + system for `a4`.
- Elapsed exceeds user + system by 10-40 s per file: lake start, `.olean` mapping, waits. Eleven keyed files pay
  this eleven times and M213's four times, so the sequential elapsed sum (557 s against 540 s) penalises the keyed
  route. User time is the comparable CPU figure.
- `lake env lean` (the matched protocol) and `lake build` differ in resident memory for the same file (cluster
  `KeyM`: 4.67 GiB alone against at most 4.41 GiB in the whole `check.sh`; workstation `KeyXN` 3.18 against 2.27 GiB).
- Process peaks include mapped `.olean` pages, which are shared and reclaimable. Under the workstation's 5 GiB cap
  the same files peak at 1.3-3.2 GiB, against 2.8-4.7 GiB on the cluster without pressure. A peak is therefore not a
  hard requirement. Whether `KeyM` passes under a hard 4 GiB cap is untested.
- The cluster's `check.sh` (835 s user) cannot be compared with M213's job 33064148 (611 s): the trees differ (this
  branch carries ORCH's later integrations, and the keyed modules, their data and the rejection tests are built
  here), and job 33064148 is a different node and day.
- The workstation's elapsed times are inflated by I/O under the cgroup cap: an import-only file takes 44 s elapsed,
  2 s user and 8.5 s system.

## 4. Integration: exact diff and dependency audit

Two commits on branch `M220`:

- **Testing revision** `cdbaf61` (pure addition): the keyed route in `QS/` next to M213's; `c43_input` unchanged
  (M213's `c43_identified`). Both routes build; M213's four heavy modules come from the cached cluster build.
- **Integrated revision** `33d6edf` (the last commit under `lean-pressure/`): `git diff cdbaf61 33d6edf --
  lean-pressure`, saved as `swarm/M220/integration.patch` (47 kB; 26 files, 172 insertions, 226 deletions). It
  - switches `c43_input` (`QS/Lib/PressureInputIdentification.lean`) to `QS.PressureQuartic.c43_identified_keys` and
    imports `QS.Lib.PressureQuarticKeyChecks` instead of `QS.Lib.PressureQuarticChecks` (statement unchanged);
  - removes from `QS/` M213's `PressureQuarticChecks.lean` (the assembly `c43_identified`) and
    `PressureQuarticStage{A,B,PvWN,PvWL}.lean` (the four whole-table checks); the same statements stay provable as the
    cluster replays `cert/M213/Stage{A,B,PvWN,PvWL}.lean` (now importing `QS.Lib.PressureQuarticTables` and stating
    the type verbatim instead of `type_of% @…`) and the whole route `cert/M220/RouteM213.lean` (M213's four checks
    and `c43_identified` through the unchanged `c43_of_checksS`);
  - updates the module comments that named the removed modules (`PressureInputIdentification`, `PressureQuarticChain`,
    the eight light stage modules `PressureQuarticStagePu{N,L,T,D}`, `…Pv{N,L,T,D}`, `PressureQuarticKeyChecks`), the
    register rows of M213's data `A1`, `A2`, `B1`, `B2`, `WvN`, `WvL` (now checked by the keyed checks), and
    `cert/M213/Axioms.lean` (its `c43_identified` line becomes `c43_identified_keys`); adds `cert/M220/Axioms.lean`.
- Unchanged: every statement, M213's literals and generator, M205's modules, the light checks of M213, the guards
  (`eqvO` modulo the guards, as before), and the applications `inputIdentification`, `physical_reduced_identified`.

**How to integrate and what to run.**

- *Merge:* take branch `M220` at `33d6edf`, or apply `swarm/M220/integration.patch` to `cdbaf61`. Later commits
  touch only `swarm/M220/`.
- *Ordinary build:* `lean-pressure/check.sh`. In a 5 GiB budget set `LEAN_NUM_THREADS=1`; any core count works on a
  node with about 5 GiB per thread.
- *Replay option 1, M213's four checks alone:* from `lean-pressure/`, after `lake build QS.Lib.PressureQuarticTables`,
  run `/usr/bin/time -v lake env lean cert/M213/Stage{A,B,PvWN,PvWL}.lean`, one at a time. Measured 3:11, 4:04,
  0:52, 0:52 and 20.1, 27.9, 7.0, 7.1 GiB. Request at least 32 GiB.
- *Replay option 2, M213's whole route:* `/usr/bin/time -v lake env lean cert/M220/RouteM213.lean`, which runs the
  four checks and `c43_identified` through `c43_of_checksS`. Measured 8:25 and 28.0 GiB. Request at least 32 GiB;
  48 GiB covers a batch with both options, whose step peaked at 32.3 GiB.
- *Both routes, measured:* `swarm/M220/cluster/README.md`, request `matched` (8 cores, 128 GiB, 4 h; it used 39 min).

Dependency audit (`swarm/M220/explore/imports.py`, transitive `import` closure of the integrated revision):
`QS.Lib.PressureInputIdentification` imports 116 modules of `QS/`, 49 of degree 4: M213's nine data modules and
`PressureQuartic{Vars,Sources,Pilot,U,Trunc,Chain,ChainU,Split,Tables,Final}`, M213's eight light stage modules
`PressureQuarticStagePu{N,L,T,D}`, `…Pv{N,L,T,D}`, and M220's seven data and fifteen `PressureQuarticKey*` modules.
None of `PressureQuarticStage{A,B,PvWN,PvWL}`, `PressureQuarticChecks` is in it (no file of `QS/` refers to them).
Nothing outside degree 4 changed: M205's chain of row 3 (13 modules `PressureInputRow3*`) enters unchanged through
M213's `rep_x3`. **M205 intermediates used** (ORCH's question, INBOX 10:31): the literals `x2L`, `aL`, `bL`, `ttL`
(so `bf3T`), `pu3L`, `pv3L`, `wxL`, `puxL`, `pvxL` with their checks `x2_check`, `a_check`, `b_check`, `tt_check`,
`pu3_check`, `pv3_check`, `wx_check`, `pux_check`, `pvx_check` (all in `rep_x3`), and the computed
`x3T = advTOf (pilotIns 3) 3 bf3T (termOf 3 pu3L pv3L 3)` with `tt4` from `puxL`, `pvxL`; the keyed checks evaluate
`x3T` and `tt4` inside their own kernel reductions (M213's checks did the same). A literal `x3` from M209's
degree-3 route could replace the computed `x3T` here without other changes (one more keyed check of `x3` against
`advTOf`, or M209's check, and `rep_x3` from it).

## 5. Scope of the independent checks

- **Lean kernel** (trusted): every keyed comparison is `decide +kernel` (kernel reduction of a closed Boolean, no
  native code, no `ofReduceBool`); every link from the comparisons to `c43_input` is a Lean proof
  (`c43_of_keys`). The literals are not trusted: each is recomputed from the frozen operations at the keys it is
  used at.
- **Rejection tests** (`QS/Tests/PressureQuarticKeyControls.lean`, in the ordinary build, 44.5 s user, 1.45 GiB): eight
  corruptions, one per kind of check (a literal's scale doubled for `Xl d Y`, `a4`, `b4`; a wrong component for
  `Xl d Y` and for `W d F`; a wrong piece; a wrong minor; the emptiness check of `a4L` at degree 3 instead of 4), each
  proved to evaluate to `false` by the same `decide +kernel`.
- **Python mirror** (`gen/pressure_quartic_keys.py --check`): recomputes every keyed comparison with M205's and M213's
  table operations (imported unchanged, so it is a mirror of the same algorithm, not an independent derivation) and
  rejects five corrupted inputs; it also checks that `Xl(Z)` agrees with `xlY` through degree 3 (the content of
  `degEq_xlZ`) and that `wvN`, `wvL` have no entry outside `u ≤ 1`, degree `≤ 4`.
- **M213's whole-table checks** remain a second, stronger kernel verification of the same literals (whole tables,
  not only the keys `C₄₃` reads): cluster replays `cert/M213/Stage*.lean` and `cert/M220/RouteM213.lean`, both
  passed in job 33071365 at the integrated revision (§3.1).
- **Not done here**: replays by other kernels (lean4lean, nanoda; ORCH's comparator runs). The keyed route should
  make them much cheaper: the largest declaration evaluates a few tens of thousands of monomial products instead of
  about 150k forced through the gcd.

## 6. Proposed changes to frozen statements

None.

## 7. Observations

- A literal checkpoint at the only derivatives (`xlYT`) is what made the split possible: `DR`, `mulR` force whole
  tables through the gcd, so every check that recomputes `Xl d Y` inside `a`, `b` or `W` pays for all of it. With
  `xlYT` checked once, key by key, every later piece is a lazy product of literals.
- The kernel's caches are per declaration, so one declaration per heavy key bounds a module by its largest key.
  The flip side is that every declaration recomputes what it shares with the others (`x3T`, `tt4`, `Yt`), so the
  keyed route saves memory far more than CPU time. Measured (`lake env lean`, one thread, `scratch/M220/TY*.lean`):
  the imports alone 2.0 s user; `Yt` forced once 5.5 s user and no more memory (1.03 GiB). So the 28 keyed
  declarations that read `Yt` spend about 100 s of the 548 s on it. A literal `Y` (modulo `u⁵` through degree 5,
  compared once per component with `Yt`) would save about 16% CPU and no memory, at the price of three more data
  files and a second generator. I drafted it but did not apply it (a possible follow-up; with M209's literal degree-3
  shape in place of the computed `x3T` the saving would shrink further).
- Resident memory is a soft figure for these checks. The same file peaks at 2.8-4.7 GiB on an unconstrained node
  and at 1.3-3.2 GiB under a 5 GiB cap, because mapped `.olean` pages are shared and reclaimable. Only a run under
  a hard cap shows the need.
- M213's `pvWN_check` and `pvWL_check` are 7 GiB checks, not 21-29 GB: measured alone for the first time in job
  33071365. Of M213's cost, `a4` and `b4` are what mattered.
- M213's generated data files `QS/Data/PressureQuarticData*.lean` still name `QS/Lib/PressureQuarticChecks.lean` in
  their headers (written by M213's generator, which I left unchanged, so the hashes stay valid). If ORCH integrates,
  the generator's comment string could be updated and the data re-emitted (tables unchanged).
- Elaboration pitfall (cost me two builds): `show`/anonymous constructors that compare `⟨x3T.N, x3T.L, …⟩` with a
  computed table make the elaborator try structure eta `⟨…⟩ =?= x3T`, which evaluates `x3T` ("maximum recursion
  depth"). Lemmas over a free table `t`, instantiated with `t := x3T` (M213's `rep_bf4` pattern), avoid it
  (`repT_Ymk`, `repUT_Zmk`, `repUT_Fmk`).
- Lemmas worth reusing: `keyChk` with `repU_of_keyChk` and `keyChk_of_subset` (split any `RepU` comparison by keys
  into separate declarations), `repU_of_hom`, `DegEq` (coefficients through a degree under `D` without
  differentiability), `rep_scaleO`.

## 8. Cluster run, open points, ideas not pursued

- **Cluster request `matched` is done** (job 33071365, COMPLETED 0:0, 38:47). Every expected answer came back:
  every file exit 0 with no error; M213's `a4`, `b4` at 20.1 and 27.9 GiB; the keyed files at 2.8-4.7 GiB;
  `check.sh` PASS; M213's whole route replayed; the axioms standard. The integrated revision `33d6edf` can be merged
  as it is. Nothing emerged that needs another long cluster run.
- **Open measurement points.** These would be short jobs, not requested: ORCH keeps the jobs register.
  - The batch peak of the keyed route's ordinary build alone: a job running only `check.sh` with 8 threads,
    then `sacct` MaxRSS (about 6 min).
  - Whether `KeyM`, `KeyWN`, `KeyWL` pass under a hard 4 GiB cap: e.g. `lake env lean QS/Lib/PressureQuarticKeyM.lean`
    in a job with `--mem=4G` (about 2 min each).
  - If not, `KeyM` can be split further. Its largest declaration is the single key `(2, 1)` of the minor `N L − L N`.
    The two products could each get a literal.
- **Not pursued.**
  - The literal `Y` (§7): about −16% CPU, no memory change. Draft in `scratch/M220/Y2/`, not committed.
  - A literal `x3` from M209's degree-3 route in place of the computed `x3T`. It would also shorten `rep_x3`'s
    dependency on M205's chain.
  - Replays of the keyed checks by other kernels (lean4lean, nanoda). Each declaration is small, so these should
    now be cheap: a few minutes and a few GiB each.
