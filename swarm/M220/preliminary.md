# M220 result

No GAP. `QS.PressureInput.c43_input` (statement unchanged) is **proved by a keyed route** whose every kernel check
fits the workstation: the largest process is 3.3 GB (3.1 GiB, imports included), against 21-29 GB for each of
M213's four whole-table checks. The links are all proved in Lean (`c43_of_keys`), no `sorry`, no new axiom, no
`native_decide`. M213's route stays available: in the testing revision both routes are in `QS/`; in the integrated
revision (the last commit under `lean-pressure/`) `c43_input` uses the keyed route, and M213's four heavy
modules left the ordinary build as cluster replays (`cert/M213/Stage*.lean`, the whole route `cert/M220/RouteM213.lean`).

- **Pinned revisions.** Testing `cdbaf61` (both routes); integrated `33d6edf` (`check.sh` exit 0 on the
  workstation in the lane's 5 GB cgroup, one Lean thread, at 11:29 and again on the head at 11:56);
  integration diff `swarm/M220/integration.patch` (= `git diff cdbaf61 33d6edf -- lean-pressure`).
- **Tradeoff.** Memory per process falls from 21-29 GB to at most 3.3 GB (3.1 GiB, under the optional 4 GiB);
  CPU time stays of the same order: 500 s user for the eleven keyed modules on the workstation (matched protocol,
  `lake env lean` per file; 548 s by `lake build`), spread over 37 small kernel evaluations in 11 modules that can
  build in parallel. For M213 on the cluster: `a4_check` 127 s, `b4_check` 165 s; `pvWN_check` and `pvWL_check` were never timed alone (the whole `Pv` entry that contained them
  took 98 s). Different machines, so only the cluster request below gives the matched comparison. The literals
  checked are M213's, only at the keys that `C₄₃` reads.
- **Cluster.** The matched comparison (M213's four checks and the eleven keyed modules on one node, `check.sh`, the
  axioms, M213's whole route as replay) is running (job 33071365, submitted by ORCH 11:36; REQ 11:35, `swarm/M220/cluster/README.md`, commit
  `98bc418`, `lean-pressure/` = `33d6edf`); this report is preliminary until its results are folded in (§8).

## 1. Statements

| statement | status |
|---|---|
| `QS.PressureInput.c43_input` (`PressureInputIdentification.lean`; proof term replaced, statement kept) | **proved**, via `QS.PressureQuartic.c43_identified_keys` (integrated revision); axioms `[propext, Classical.choice, Quot.sound]` (`cert/M220/Axioms.lean`, workstation; `check.sh` step 4 audits every declaration outside `QS/Tests`) |
| `inputIdentification`, `physical_reduced_identified` (M205, unchanged) | proved, through `c43_input`; axioms `[propext, Classical.choice, Quot.sound]` |
| `QS.PressureQuartic.c43_of_keys` (`QS/Lib/PressureQuarticKeySound.lean`: every link of the keyed route) | proved |
| `c43_identified_keys` (`QS/Lib/PressureQuarticKeyChecks.lean`: `c43_input`'s statement) | proved from `c43_of_keys`, the keyed checks and M213's eleven light checks |
| keyed checks `xl{N,L,T}_check`, `pa{N,L,T}{0..3}_check`, `aKey{0..3}_check`, `aEmpty_check`, `mn{0,1,2}_check`, `bKey{0,1,2}_check`, `bEmpty_check`, `w{N,L}_check` (`QS/Lib/PressureQuarticKey{XN,XL,XT,PN,PL,PT,A,M,B,WN,WL}.lean`) | proved by `decide +kernel` on the workstation, each module at most 3.3 GB (table in §3) |

There are no open lemmas.

## 2. The keyed route

**Idea.** `C₄₃` reads `F = beforeFree d 4 (shape d 3)` only modulo `u³` (M213's `five_C43`, `RepU`), and `W d F`
only modulo `u²`. M213 nevertheless checks the corrections `a4`, `b4` as whole tables (`a4_check`: `eqvO aStage a4L`,
`b4_check`: `eqvO (bStage a4L) b4L`) and the components `N`, `L` of `W d F` modulo `u²` as whole tables
(`pvWN_check`, `pvWL_check`), each in one kernel evaluation that forces every entry through the gcd (`mulR`, `DR`):
21-29 GB. The keyed route checks the same literals (`a4L`, `b4L`, `wvNL`, `wvLL`, unchanged) only where `C₄₃` reads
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
the statement proved is the same. M213's whole-table statements remain provable on the cluster
(`cert/M220/RouteM213.lean`).

## 3. Measurements

**Workstation, per process** (`lake build <module>`, one module at a time, `LEAN_NUM_THREADS` 2, cores 12-13, the
lane's 5 GB cgroup; GNU time: elapsed, user, maximum RSS of the largest child, i.e. the `lean` process; imports
already built; `scratch/M220/meas.sh`):

| module (declarations) | replaces | wall | user | max RSS |
|---|---|---|---|---|
| `KeyXN` (1) | part of `a4_check`, `b4_check` | 39 s | 26 s | 2.38 GB |
| `KeyXL` (1) | ″ | 61 s | 20 s | 1.64 GB |
| `KeyXT` (3 + assembly) | ″ | 63 s | 40 s | 1.87 GB |
| `KeyPN` (4) | `a4_check` | 77 s | 50 s | 2.00 GB |
| `KeyPL` (4) | ″ | 79 s | 55 s | 2.30 GB |
| `KeyPT` (4) | ″ | 94 s | 58 s | 1.89 GB |
| `KeyA` (5) | ″ | 53 s | 34 s | 1.67 GB |
| `KeyM` (5 + assembly) | `b4_check` | 135 s | 106 s | **3.31 GB** |
| `KeyB` (4) | ″ | 64 s | 38 s | 1.84 GB |
| `KeyWN` (3 + assembly) | `pvWN_check` | 132 s | 65 s | 2.93 GB |
| `KeyWL` (3 + assembly) | `pvWL_check` | 77 s | 57 s | 2.86 GB |
| `KeyChecks` (assembly, `c43_identified_keys`) | `PressureQuarticChecks` | 26 s | 4 s | 1.32 GB |
| **sum of the eleven check modules** | the four heavy checks | 874 s | 548 s | max 3.31 GB |

Each module's figure includes its imports (mapped `.olean` files: an import-only file shows 1.1-3.3 GB maximum RSS,
depending on what it touches); the kernel work of the largest declaration is the rest.

**Workstation, matched protocol** (`swarm/M220/bench/run_matched.sh`, the cluster request's script: each file
elaborated alone by `lake env lean`, `LEAN_NUM_THREADS=1`, one after the other, imports built; per-process figures
from GNU time, whole-job figure = maximum of the lane cgroup's `memory.current` sampled every 0.5 s, which includes
the page cache; 11:35-11:50, at `915bcba`, `lean-pressure/` = `33d6edf`):

| file | wall | user | max RSS (process) | cgroup peak (job) |
|---|---|---|---|---|
| `KeyXN` | 39 s | 22.0 s | 3.34 GB | 4.12 GB |
| `KeyXL` | 25 s | 14.9 s | 3.04 GB | 4.27 GB |
| `KeyXT` | 42 s | 34.0 s | 2.92 GB | 3.75 GB |
| `KeyPN` | 59 s | 44.0 s | 2.72 GB | 3.29 GB |
| `KeyPL` | 65 s | 49.6 s | 3.03 GB | 4.38 GB |
| `KeyPT` | 82 s | 51.1 s | 1.87 GB | 2.99 GB |
| `KeyA` | 74 s | 32.5 s | 1.39 GB | 2.11 GB |
| `KeyM` | 234 s | 115.3 s | 3.31 GB | 3.77 GB |
| `KeyB` | 82 s | 33.6 s | 1.94 GB | 2.49 GB |
| `KeyWN` | 75 s | 53.7 s | 3.18 GB | 3.89 GB |
| `KeyWL` | 70 s | 49.3 s | 3.16 GB | 3.64 GB |
| **sum / max** | 847 s | **500 s** | **max 3.34 GB** | max 4.38 GB |

All exit 0, no error. M213's four files cannot run here (killed at the 4-5 GB cap after about 50 s, M213's notes); the
same script runs them on the cluster (request `matched`, job 33071365).

**Whole job.** `check.sh` on the integrated revision, workstation, `LEAN_NUM_THREADS=1` (`scratch/M220/measjob.sh`):
exit 0, largest process 3.27 GB, cgroup peak 4.02 GB (the build was incremental: the keyed modules were already
built, M213's eight light stage modules and the modules downstream of the changed ones were rebuilt). Again on the
head at 11:51 (nothing to rebuild): exit 0, largest process 3.97 GB, probably the axiom audit, which loads every
module of `QS/`. The cgroup's `memory.current` reached the 5 GB cap: it counts the page cache of the `.olean`
files, so it saturates without an out-of-memory kill. On the workstation, `memory.current` is therefore an upper
bound for the job, not its need; the cluster's `sacct` `MaxRSS` is the comparable whole-job figure. In a 5 GB
budget, use one Lean thread: two keyed modules in parallel (e.g. `KeyM` and `KeyWN`, both about 3.2-3.3 GB of which
about 1-3 GB are shared `.olean` pages) may exceed 5 GB. I did not test two threads, because an out-of-memory kill would
stop the whole lane scope. On the cluster, `check.sh` with 8 threads gives the whole-job figure to compare with
M213's job 33064148 (7:31, 611 s user, 27.5 GB largest process, 44.5 GB `MaxRSS`).

**Rejection tests** (`QS/Tests/PressureQuarticKeyControls.lean`): 68 s wall, 45 s user, 1.52 GB (`lake build`).

## 4. Integration: exact diff and dependency audit

Two commits on branch `M220`:

- **Testing revision** `cdbaf61` (pure addition): the keyed route in `QS/` next to M213's; `c43_input` unchanged
  (M213's `c43_identified`). Both routes build; M213's four heavy modules come from the cached cluster build.
- **Integrated revision** `33d6edf` (the last commit under `lean-pressure/`): `git diff cdbaf61 33d6edf --
  lean-pressure`, saved as `swarm/M220/integration.patch` (47 kB; 26 files, 172 insertions, 226 deletions). It
  - switches `c43_input` (`QS/Lib/PressureInputIdentification.lean`) to `QS.PressureQuartic.c43_identified_keys` and
    imports `QS.Lib.PressureQuarticKeyChecks` instead of `QS.Lib.PressureQuarticChecks` (statement unchanged);
  - removes from `QS/` M213's `PressureQuarticChecks.lean` (the assembly `c43_identified`) and
    `PressureQuarticStage{A,B,PvWN,PvWL}.lean` (the four 21-29 GB checks); the same statements stay provable as the
    cluster replays `cert/M213/Stage{A,B,PvWN,PvWL}.lean` (now importing `QS.Lib.PressureQuarticTables` and stating
    the type verbatim instead of `type_of% @…`) and the whole route `cert/M220/RouteM213.lean` (M213's four checks
    and `c43_identified` through the unchanged `c43_of_checksS`);
  - updates the module comments that named the removed modules (`PressureInputIdentification`, `PressureQuarticChain`,
    the eight light stage modules `PressureQuarticStagePu{N,L,T,D}`, `…Pv{N,L,T,D}`, `PressureQuarticKeyChecks`), the
    register rows of M213's data `A1`, `A2`, `B1`, `B2`, `WvN`, `WvL` (now checked by the keyed checks), and
    `cert/M213/Axioms.lean` (its `c43_identified` line becomes `c43_identified_keys`); adds `cert/M220/Axioms.lean`.
- Unchanged: every statement, M213's literals and generator, M205's modules, the light checks of M213, the guards
  (`eqvO` modulo the guards, as before), and the applications `inputIdentification`, `physical_reduced_identified`.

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
- **Rejection tests** (`QS/Tests/PressureQuarticKeyControls.lean`, in the ordinary build, 68 s, 1.5 GB): eight
  corruptions, one per kind of check (a literal's scale doubled for `Xl d Y`, `a4`, `b4`; a wrong component for
  `Xl d Y` and for `W d F`; a wrong piece; a wrong minor; the emptiness check of `a4L` at degree 3 instead of 4), each
  proved to evaluate to `false` by the same `decide +kernel`.
- **Python mirror** (`gen/pressure_quartic_keys.py --check`): recomputes every keyed comparison with M205's and M213's
  table operations (imported unchanged, so it is a mirror of the same algorithm, not an independent derivation) and
  rejects five corrupted inputs; it also checks that `Xl(Z)` agrees with `xlY` through degree 3 (the content of
  `degEq_xlZ`) and that `wvN`, `wvL` have no entry outside `u ≤ 1`, degree `≤ 4`.
- **M213's whole-table checks** remain a second, stronger kernel verification of the same literals (whole tables,
  not only the keys `C₄₃` reads): cluster replays, `cert/M213/Stage*.lean`, `cert/M220/RouteM213.lean`.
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
  the imports alone 2.0 s user; `Yt` forced once 5.5 s user and no more memory (1.08 GB). So the 28 keyed
  declarations that read `Yt` spend about 100 s of the 548 s on it. A literal `Y` (modulo `u⁵` through degree 5,
  compared once per component with `Yt`) would save about 16% CPU and no memory, at the price of three more data
  files and a second generator. I drafted it but did not apply it (a possible follow-up; with M209's literal degree-3
  shape in place of the computed `x3T` the saving would shrink further).
- Workstation wall times are inflated by I/O in the 5 GB cgroup (the import-only file: 44 s wall, 2 s user, 8.5 s
  system); user times are the comparable figure.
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

## 8. Pending cluster run, ideas not pursued

- **Pending: request `matched`, job 33071365** (ORCH 11:36, at `98bc418`; one thread per measured file, then eight for
  `check.sh`). What each answer changes:
  - the eleven Key lines `rc=0` at about 3.5 GB or less, with M213's four lines at 21-29 GB: the tradeoff above, now
    on one node; the integrated revision `33d6edf` can be merged as it is;
  - the keyed route's user time well above M213's four checks together: apply the literal `Y` (about -16%, draft in
    `scratch/M220/Y2/`), and merge declarations that share `Yt` where memory allows;
  - an `error:` in a Key file: a keyed literal disagrees with the Lean recomputation on that machine (not expected:
    the same files pass on the workstation);
  - `cert_StageB` with `(kernel) deterministic timeout`: the replay lost M213's `maxHeartbeats` (it is in the file);
    `RouteM213.lean` failing: M213's route is not replayable as claimed; fix the replay, the keyed route is unaffected;
  - `check.sh` (8 threads) and `sacct`'s `MaxRSS`: the whole-job figures to compare with M213's job 33064148.
- **Not pursued.** The literal `Y` (above). A literal `x3` from M209's degree-3 route in place of the computed `x3T`
  (would also shorten `rep_x3`'s dependency on M205's chain). Replays of the keyed checks by other kernels
  (lean4lean, nanoda): each declaration is small, so these should now be cheap (a few minutes, a few GB each).
