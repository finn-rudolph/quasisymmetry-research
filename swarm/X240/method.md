# Method and coverage

This is a comparison of **Lean checking from archived source**. The original X209 generator would overwrite two X225 proof tails if run in place. No timing includes re-derivation in Python, a project audit, export replay, comparison of kernels or a complete build. No pressure sources, generators, shared build products or register of statements changed. The [decision record](result.md) explains what remains useful after subsequent work on the proof.

## Reproduction

Use the original request names, which are case sensitive. The [cluster instructions](cluster/README.md) give the two archive steps, CPU and memory settings and the command submitted through ORCH. Each [log](../../rounds/R24/cluster_out/) begins with the command and pins the source, driver and cache job. Use the **driver from that log**. The table below gives the initial driver for each experiment. [sources.json](sources.json) gives each full revision and the SHA-256 of each exact private Lean input, including appended audit commands. A listed test in this file is a specification. Only the [measured records](measured.json) show execution.

| Driver | Modes | Pressure sources |
|---|---|---|
| `027ce04` | Bound, Full, Half | X240 base `4bcb1c6` |
| `027ce04` | half | X225 `5483043` |
| `00578b6` | columns, algebra | base |
| `00578b6` | slices | X227 `be732a7` |
| `00578b6` | longU, longV | X225 `5483043` |
| `2803dff` | pilot | base plus the original M209 Mono |
| `f32f1a6` | repilot | same pilot archive, corrected private harness |
| `cb34c76` | before | base |
| `40ec95c` | profiles | base |
| `c229a90` | clip, stack | base with the bounded input correction or a larger Lean thread stack |

Lean is pinned to 4.36.0. The driver checks the project metadata against the successful integrated cache (job 33126660, `e24390a`), takes a private copy, and lets Lake perform freshness checks. From inside that private `lean-pressure` tree the exact preparation and measurement are equivalent to

```bash
# program=run.py for 027ce04, extra.py otherwise. m is the request name.
export LEAN_NUM_THREADS="$SLURM_CPUS_PER_TASK" X_THREADS="$SLURM_CPUS_PER_TASK"
if [[ "$m" == stack ]]; then export X_STACK_RETRY=1; fi
read -ra deps <<<"$(python3 ../swarm/X240/"$program" "$m" --deps)"
lake build "${deps[@]}"
lake env python3 ../swarm/X240/"$program" "$m"
```

The wrapper runs `lean -DautoImplicit=false -DrelaxedAutoImplicit=false -DmaxHeartbeats=32000000 -s65536 -jJ -R DIR -o DIR/M.olean DIR/M.lean`, with J substituted and the fresh DIR prepended to LEAN_PATH. Only the `stack` retry replaces `-s65536` with `-s524288`. See [meter.py](meter.py). Source-local options override defaults, with finite increases on large combined identities. Every process checks a newly written file and emits its own olean. The modules have fresh paths even when names recur. A multi-file arm imports its own earlier results. Only the common dependencies and, where specified, the paid common input are prebuilt. Identical proof modules can already exist under production names in the cache. The measurement uses new module names to force fresh checks. No benchmarking by touching the shared tree.

Recreate the census, the private inputs' expected hashes and the reports from the repository root. The first two commands read Git objects and do no Lean work. The two reporting commands read the checked-in evidence. The log collection command was `swarm/sw run X240 swarm/X240/analyze.py --collect 637310168bbd6b6cccbbfbb4be23373d311445f3` on 16 December. This also regenerates `measured.json` from the 19 archived attempts and the two batch CPU exports. It checks each recorded node and restart against Slurm except for the cancelled pilot, which supplied no pair.

```bash
swarm/sw run X240 swarm/X240/inventory.py > swarm/X240/scratch/inventory.txt
cmp swarm/X240/{scratch/,}inventory.txt
swarm/sw run X240 swarm/X240/sources.py > swarm/X240/scratch/sources.json
cmp swarm/X240/{scratch/,}sources.json
swarm/sw run X240 swarm/X240/analyze.py > swarm/X240/scratch/timings.md
cmp swarm/X240/{scratch/,}timings.md
swarm/sw run X240 swarm/X240/paired.py > swarm/X240/scratch/paired.md
cmp swarm/X240/{scratch/,}paired.md
```

To inspect any exact Lean file in the recorded experiments, run for example
`X240_EXTRACT=clip/Bound-one-8-0 swarm/sw run X240 swarm/X240/sources.py > swarm/X240/scratch/sources.json`.
This writes the files of the specified arm to the unique scratch directory printed on stderr. Substitute any mode and label from the tables. The direct corrected Bench0.lean has SHA-256 `f44dcc26c3b7b087d0df071bda040fffffec9fb37020c0f92f7c60c24febcdae`. For transfer arms the common XInputs must be compiled first.

The `targets` digests in sources.json cover the whitespace-normalized theorem header after its name and before the proof. Paired arms are required to match, normalizing the M209 root names. For the split endpoints the union of U and V is compared. The coarse script instead checks its common wrapper statements while constructing them. Equal header hashes do not check imported definitions or section variables. The proof links and specific changes below explain the common inputs. The Lean commands check the actual declarations at each use.

## Interpreting the evidence

* One allocation per mode, one node per allocation. Use pairs from the same attempt. The Lean processes in each arm are sequential. J controls Lean's own workers. Lake uses up to the requested allocation during prebuild. J=8 uses eight workers within one Lean process at a time. The CPU model, allowed CPUs, job number, Lean version, thread settings and any readable cgroup limit are in the setup event.
* The process rows give seconds of wall time through exit (polled every 100 ms), user and system CPU, and peak RSS in KiB from Linux wait4. Each sum row uses wall time from before writing the first module to after auditing the last output, sum of process CPU, and maximum single-process RSS. Monitor CPU is separate. Largest RSS and sampled job charge are maxima, never sums. An interrupted row counts resources to the interruption. A failed command, missing audit, partial chain, timeout or killed process gives no completed timing.
* The experiment includes Python setup, transformation of the existing sources, all timed arms and common measured inputs. The separate prebuild and experiment records are GNU time wall, user, system and largest process RSS. Job wall includes scratch setup, cache copies and output. Slurm reports batch MaxRSS and [initial](batch16.txt) and [final](batch16b.txt) batch TotalCPU. These exports supersede the all-zero [first query](cpu16.txt). They cover the last attempt for each job with a batch record. GNU time and sacct measure different intervals. All cluster cgroup counters returned −1. The sampled guards were inactive and the only job memory figure is Slurm batch MaxRSS. There is no measured simultaneous total RSS for each arm. KiB ÷ 1,048,576 gives GiB.
* Bare import controls cover the first table of each range family and the raw half-speed header. They include launching Lean and writing a trivial olean. They do not measure imports of later large dependencies. No fixed cost is subtracted. Order rotates for the range trials, with reverse-order J=8 repeats of one case per family and the transfer. The column, algebra, slice, profile, correction and pilot modes try the simple version first. Cold loads, CPU model, shared filesystems and the absence of repeated trials all matter, especially for short measurements. The overlapping tests cannot be summed to predict a package build.
* The drivers reject admissions in measured bodies. Each target is queried with `#print axioms`. Success requires a zero exit, emitted olean, all requested names present, only propext, Classical.choice and Quot.sound or no axioms at those roots, and no admission diagnostic. Auxiliary files without roots are checked by Lean and feed the audited root. The audit here is limited to the requested applications. The first driver hashes normalized output, including warnings, in `audit`. Later drivers hash just the normalized axiom lines. The analyzer checks the **input** SHA-256, reported root count, order, thread count, process totals and peak consistency. The scripts give the target names and proofs. Equal axiom lists alone do not show equal statements.
* Data generation and imports can dominate small computations. The earlier [M209 report](../M209/result.md) quotes about 1.4 s for M205's generator, and [M213](../M213/result.md) records 54 s for its Python quartic check. Those are historical observations. Python producer time is excluded equally here. Production-specific data modules are compiled inside the relevant split arm. The use of prebuilt external helpers means these are marginal checks at the stated boundaries. Reimplementing or deleting unused helpers would require a new project profile.

## What the paired proofs check

**23, X209.** The [source inventory](inventory.txt) matches all 322 manifest entries. [cases.py](cases.py) finds 31 proofs of an `eqvO` by `cover (Tables.join ...)`, 11 bounded, 15 full-speed and 5 half-speed. The last range is in the final module. `files` checks the production chain with renamed imports. `joined` keeps every predicate, piece check and recombination in scoped sections of a single file. `one` keeps the same operation, literal and final equality, replacing the piece proofs and coverage by one kernel reduction. This isolates changing evaluation from changing file boundaries.

[before.py](before.py) includes the independent derivative tables of HalfLongPart0–2, the longitudinal and Jacobian calculations after the degree-four Euler term at half speed and bounded T, and the degree-five full-speed path after Top5. Existing splits have 9, 31 and 39 modules respectively. The first direct driver uses X209's existing `rep_beforeP`, as at degree four at full speed, with one reduction for the normal correction and one for the binormal correction. Both literal outputs are retained. It removes intervening derivative, minor and residual certificates. Both prove the same RepT of the shape before the free displacement. At degree four the shared InsOk, input shape and Euler representations are parameters, as in the original assembly. At degree five both prove `Full.before_rep` with its original conic hypothesis.

The bounded degree-four trial requires one change. The normal correction already has terms in slot 11, outside [jetRates and fixedConstants](../../lean-pressure/QS/Proofs/QuarticRigidityJets.lean#L37). [bound_support.py](bound_support.py) finds both in ba4 by inspecting the base-256 digit. The arclength derivative [DO](../../lean-pressure/QS/Lib/PressureInputTable.lean#L152) checks support of **all** entries. An unsupported input yields none, and [eqvO](../../lean-pressure/QS/Lib/PressureInputEqv.lean#L29) then returns false. [Support.lean](Support.lean) checks that the normal derivative gives none on bz4 and some on clip 3 bz4. The production [bdl3_check](../../lean-pressure/QS/Proofs/QuarticRigidityBoundClip.lean) already uses this truncation. For a cubic Jacobian, keep degree four when differentiating in u or v, which lowers degree. Use only degree three for Xl, which preserves degree. The `clip` retry uses `jacOf 3 (jetIns 4) benchZ (xlP 3 (jetIns 4) (clip 3 benchZ))`, and `rep_clip` proves that this retains the required representation. The same two output tables, ordinary input, original 31 split files and target are used. [Diagnostic evidence](diagnosis.txt) was obtained with

```bash
swarm/sw run X240 swarm/X240/bound_support.py
SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=100 swarm/sw lean-pressure X240 lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false -DmaxHeartbeats=32000000 -s65536 -j1 ../swarm/X240/Support.lean
SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=75 swarm/sw lean-pressure X240 lake env python3 ../swarm/X240/extra.py cliplink
```

The last command checks only the implication with the reductions supplied as hypotheses. The cluster trial evaluates both reductions.

[other.py](other.py) also covers the 14 separate component products followed by an entry, from the checked W and shape through the same Rep. Direct takes the one coefficient of puP or pvP using rep_coeff. The four bounded cases have the same added generic representation wrapper. For FullPU41, the original N calculation precedes the wind correction. Import Ready5 on both sides, rename the split N declarations to avoid the original import and check that component afresh. Only L changed in wdone, so the N source from wx and the N source from wdone agree by definition. Prebuilding the old N indirectly does not discharge the new proof.

**23, X225.** Use the original unprojected targets. `inputs` builds the two literal endpoint tables without endpoint proofs, plus JetC52 and QuotC52, and verifies jetC52_check and transferGuard. Each transfer arm imports that fresh input. It proves transferRemainder and transferC52, using the five blocks separately, joined, or a direct reduction of the identical remainder. The common input is charged once. For the raw endpoints, check both pu23_check and pu23_rep and both pv32_check and pv32_rep, preserving rawBf5 and each literal. Direct removes the split imports and the Eq.trans detour. V does not need U. The existing chain checks 75 modules including both endpoints and all shared work once. A valid aggregate comparison requires both direct processes and the entire split chain. HalfLong5Part0's saved table and partial claim have no coverage proof here. HalfDirect uses its operation. That module is upstream on **both** sides.

The [source reconstruction](sources.py) compares the union of the U and V targets with the split proof, the exact short and long inputs for each letter, both C43 arms across retries and the original bounded chain in both jobs. The flags and time limits are separate from the Lean file hashes. For the unprojected half-speed targets see also [ORCH job 33144386](../../rounds/R24/cluster_out/ORCH_targetsX225/targetsX225_33144386.txt). Its build scope differs. The projection in `61b343a:swarm/X250/REVIEW.md` §5 addresses exclusion via the difference of the entries. It does not check the two full entry equalities.

The `coarse` and `detpair` specifications were never run. [old.py](old.py) records the historical X225 tangential minor and wind component changes at `f7ebdfd` and `42729be`. No timing evidence selects an individual subdivision within the verified endpoint construction. The corrected pilot already includes both determinants.

**13 and 14.** In [other.py](other.py), X190's eqR42 combines high42 and the remaining terms using the sum of Laurent cofactors. X201's regular and slow row expansions use the actual chunks, inlining their sum proofs and normalizing the final expression. X226's Early.readN uses the four original inputs and one final change of expression. For X204, the five profile-partitioned raw solves N13, L22, N31, N22 and R43 include all nested sub-blocks. The direct proof uses the union of the original substitution rules and the sum of the multipliers of the same unit identity. [profiles.py](profiles.py) does the analogous comparison on the corrected N identity, ordinary weight, signed top and homogeneity, and scaled pole value. It also inlines the three X201 simultaneous-pole proofs for r31, r42 and r43. It retains small map lemmas needed to type or transport the polynomials. These normalizations retain the differential and algebraic hypotheses.

X227 has 37 Slice modules at `be732a7`. The 31 with multiple weights have a pair for the same Survey.main conclusion (Trim), using the original weight identities or a single normalization with their summed cofactor. Both omit individual boundpiece proofs and subsequent uses of the bounds. In particular, timing the main conclusion alone cannot justify deleting the data required by later estimates.

**Lib and Data.** [pilot.py](pilot.py) compares the two M197 determinants with `detI 8` Laplace reductions on their respective full and leading matrices. Keep the same soundness conclusions det_rowMatrix and topCheck_truncated. Both paths already import the general minor library via AngularEightJets. Driver f32f1a6 keeps it common and compiles each split table and its application afresh. For M205's C32 and Q3, use [M209's original direct proof](../M209/bench/lean/Mono.lean) and the 13 production modules. For the quartic C43 compare the 42-module keyed proof with [one finalCheck](C43.lean) on the same x3T, using rep_bf, rep_Pu, rep_Pv, rep_coeff and c43_of_reps to prove the literal c43_identified_keys statement. PressureQuarticChainU is common. The earlier [matched trials](../../rounds/R24/formalization/benchmarks.md) cover intermediate chunk sizes and different algorithms. Their machine and check boundaries differ.

**Cubic audit exception.** M209 Mono uses a module without a public section. Job 33146956 returned rc=0 for its direct arm. The meter expected the public names and recorded `axioms` because both names have the private prefix `_private.Bench0.0.`. Its saved output contains both full lines and exactly propext, Classical.choice and Quot.sound. The analyzer accepts only this exact pair, SHA-256 and zero exit, marks it `ok (private)`, and preserves the raw flag in measured.json. The two private statements have the same binders and conclusions as c32_input and q3_input. To use the result in another module the declarations must be exposed or applied in the defining module. The separate C43 process actually aborted with a stack overflow. A larger stack changes its resource envelope and leaves the source hashes for both arms unchanged.

## Scope and exclusions

The [inventory](inventory.txt) counts 540 generated Proofs modules across X209, X190, X201, X204, X226 and X222 at `4bcb1c6`, three M245 outputs and three mixed sources, all 38 Data modules, 20 attributed Lib modules and 26 files in gen. X225 adds 69 generated and five handwritten HalfSplit files. X227 has 142 generated outputs. This census may miss pasted expressions without attribution. For the historical writers see [X252](../X252/result.md).

There is no whole-family comparison for distinct jet steps, lower rows, bases, pivots, X199 bands, M245 lower coefficients, X222 eliminations, M212/M233 fragments, or X227 Layers, Force and Slow estimates. These have separate mathematical uses or already unfold chunks in one proof. Literal storage boundaries and the unmerged degree-four M245 trial were outside the tests. RowLift has 14 Data and eight Lib modules for distinct jets and one Laurent sum per row.

Four early jobs stopped at the file quota during prebuild. The first pilot had invalid comment placement and a duplicate import before preemption. The corrected pilot used common imports. The paired table excludes these attempts, the untruncated bounded trial and the stack abort. Only the corrected bounded pair from 33273070 and both larger-stack arms from 33273073 contribute to those two comparisons. One to eight Lean workers reduced direct wall time by 8–15% in four cases. Order reversed, so the trial cannot separate thread effects from cache warming.

## Downstream use

* At `3af5bb3`, `QS.Lib.PressureQuarticChain` uses the M205 shape, wind and both pressure checks in `rep_x3` and `rep_tt4`. `ClockCurveExclusionFourth` and `IndependentClockExclusionRows` use `PressureInput.c43_input`. The expanded projection computes `c43_identity` for `PlaceProjectionResidual` with the same quartic tables and projection differences. See the [X262 grouping](../X262/result.md#grouping-and-reuse). The one-step C43 measurement starts from the shared cubic shape. It proves only the pilot statement.
* The [eight-row trial](../../rounds/R24/formalization/benchmarks.md#the-angular-determinant) checks a specified input jet. At `6373101`, the only imports of these modules outside their own family in the pressure package are two negative controls. Check the boundary with `git grep -n AngularEight 6373101 -- 'lean-pressure/QS/*.lean' ':!lean-pressure/QS/Lib/AngularEight*' ':!lean-pressure/QS/Data/AngularEight*'`. The four registered data files and M197's separate replay may still be useful as an example. No evidence here requires retaining them for a companion.
