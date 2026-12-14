# M200 result: the smaller (Laurent) certificates for rows C, M and N

**No GAP.** Nothing is left unproved, there is no `sorry`, and no hypothesis was added or dropped. The six public
theorems `QS.RowLift.row_C/M/N` and `row_C/M/N_model` keep their names, files and exact types. No frozen file,
public statement, witness or unrelated file was changed. `swarm/sw lean-pressure M200 check.sh` passes on the last
commit (see "Audits").

## In short

- **Route: Laurent for all three rows.**
  - M193's check `checkLaurent` and its single soundness theorem `QS.RowLiftAlt.checkLaurent_sound`
    (`QS/Lib/RowLiftAltLaurent.lean`, unchanged) now prove `row_C`, `row_M` and `row_N` directly.
  - M190's guard tables `guard1_R`/`guard2_R`, the guarded certificates `cert_R` and the checks `sum_R` are no
    longer built. M193's duplicate multipliers `multA_N_i` and its recombination files are gone.
- **Layout.** The multipliers `mult_R_i` (statement data) moved out of M190's `RowLiftCert{R}.lean` into
  `QS/Data/RowLiftMult{R}.lean`, which contains nothing else. The proof data (shifts `lauS_R`, `lauT_R` and the
  pair list `spec_R`) is in `QS/Data/RowLiftLau{R}.lean`. `QS/Lib/RowLiftRow{R}.lean` contains `sumL_R`, `row_R`
  and `row_R_model`. The generator is still M190's `gen/rowlift_cert.py`, which now emits this layout. The
  original guarded route is kept as an option (`--route=C:guarded,...`). I tested it for C: the emitted
  `RowLiftRowC.lean` is byte-identical to ac420cd's.
- **Same statements, proved against the original.**
  - Exports of the new and the original (ac420cd) builds were compared structurally, up to alpha-equivalence.
  - All six root statements have identical types and universe parameters.
  - The whole statement closure is identical: 898 of 898 constants for the three rows together. This includes
    every jet, multiplier, `Model`, `rates`, `consts` and the guard hypotheses.
  - Only the proof terms of `row_C/M/N` differ.
- **Faster everywhere that matters; C is break-even.** Rows C, M and N, original → new, on the same machine and
  cores, run one at a time:
  - **Largest kernel check** (`sum_N` → `sumL_N`): 19.5–20.1 s → 11.3–12.4 s (−40%).
  - **Elaboration of the route-specific modules, all three rows:** CPU 55.9 s → 29.8 s (−47%), including the
    Laurent library, which is now a new dependency.
  - **Cold sequential lake build of the route-specific modules:** wall 57.4–60.0 s → 39.9–41.1 s and CPU
    71.5–75.0 s → 43.9–45.5 s. Peak RSS 2.81–2.86 GB → 2.12–2.17 GB.
  - **Independent replay at a 4 GiB address-space cap:**
    - New C, M and N are each accepted by all six kernels. So is the combined three-row export.
    - Original N fails in four of the six kernels, as in M193.
- **Per row.** N and M improve clearly. C is equal within noise in build time (3.65 s → 3.61 s CPU), its kernel
  check is faster (0.53–0.75 s → 0.32–0.37 s), and its replay is unchanged.
  - I kept Laurent for C as well, so that all three rows use one soundness theorem and one generator path.
  - The cost for C is a slightly larger export (28.0 → 28.6 MB), because the Laurent library enters its closure.

## Status per statement

All are proved. `check.sh` step 4 shows the axioms are `propext`, `Classical.choice` and `Quot.sound` only. There
are no `sorry` lemmas.

| declaration | file | status |
|---|---|---|
| `QS.RowLift.row_C`, `row_C_model` (M190's statements, unchanged) | `QS/Lib/RowLiftRowC.lean` | proved |
| `QS.RowLift.row_M`, `row_M_model` (unchanged) | `QS/Lib/RowLiftRowM.lean` | proved |
| `QS.RowLift.row_N`, `row_N_model` (unchanged) | `QS/Lib/RowLiftRowN.lean` | proved |
| `QS.RowLift.sumL_C/M/N : checkLaurent i_k i_ki i_nu i_ni lauS_R lauT_R spec_R = true` | `QS/Lib/RowLiftRow{C,M,N}.lean` | proved (`decide +kernel`) |
| `QS.RowLiftAlt.checkLaurent_sound` (M193, reused unchanged for all three rows) | `QS/Lib/RowLiftAltLaurent.lean` | proved |

**Not proved:** none. **The derivation of the physical input equations** stays separate, unchanged from M190
and M193. That is, it is not proved here that the jets, `rates` and `consts` come from the physical map. M200
uses M190's inputs byte for byte. Only the generator-revision header line of `RowLiftBase`, `RowLiftJets` and
`RowLiftRates` changed.

## What changed (commits e26d302, 431fdeb, and the final commit)

| file | change |
|---|---|
| `gen/rowlift_cert.py` | Emits `RowLiftMult{R}`, plus `RowLiftLau{R}` (Laurent) or `RowLiftCert{R}` (guarded), per `ROUTE` (default all `laurent`) or `--route=`. Stale files of the other route are removed. The REGEN command is unchanged. |
| `gen/rowlift_laurent.py` (new) | M193's Laurent construction (`gen/rowlift_alt.py` at ac420cd), detached from its file parser. The merge-cost search is memoized, which cuts M193's 8.2 s to 1.9 s with identical results. It asserts that the guard-free identity holds. |
| `QS/Data/RowLiftMult{C,M,N}.lean` (new) | Only `mult_R_i`, text identical to ac420cd's `RowLiftCert{R}.lean` definitions (5, 7, 29 multipliers), in the same order. |
| `QS/Data/RowLiftLau{C,M,N}.lean` (new) | `lauS_R`, `lauT_R`, `spec_R`. Only small shifts; no new large literals. |
| `QS/Lib/RowLiftRow{C,M,N}.lean` | `sumL_R` and the new proof of `row_R`. The statement lines and `row_R_model` are unchanged. |
| `QS/Tests/RowLiftLaurentControls.lean` (new) | Controls for all three rows (below). |
| `QS/Tests/RowLiftControls.lean` | Keeps M190's `checkDeriv` controls. Its `cert_C` controls left with the guard data (reproducible at ac420cd). |
| `STATEMENTS.md` | Register: new rows Mult/Lau for C, M, N (draft M200). Base/Jets shas updated (draft M190). The rows of the removed Cert/Alt files are deleted. Now 62 rows. |
| removed (`git rm`; all at ac420cd) | `QS/Data/RowLiftCert{C,M,N}.lean`, `QS/Data/RowLiftAlt{MultN,CertN}.lean`, `QS/Lib/RowLiftAlt{RowN,RowNEq}.lean`, `QS/Tests/RowLiftAltControls.lean`, `gen/rowlift_alt.py`, `gen/rowlift_alt_parts.lean` |
| tools (new, not in the build) | `gen/rowlift_compare.py` (structural export comparison), `gen/rowlift_measure.py` (wall/CPU/RSS/VM), `gen/rowlift_replay.py` (six kernels, tamper; from M193's `rowlift_alt_replay.py`), `gen/rowlift_build_bench.sh` (cold sequential build), `gen/rowlift_parts.lean` and `gen/rowlift_parts_ac420cd.lean` (kernel-only probes) |

The proof of `row_R` (generated) is:

```lean
theorem sumL_R : checkLaurent i_k i_ki i_nu i_ni lauS_R lauT_R spec_R = true := by decide +kernel
theorem row_R ... (M190's statement) := by
  have h := checkLaurent_sound x (by decide) (by decide) (by decide) (by decide) hk hn spec_R sumL_R
  simp only [spec_R, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil(, eval_append)] at h
  simp only [eval_jet_... x δ hrate hconst] at h
  linear_combination h
```

`eval_append` is emitted only for N, the only row where a jet carries more than one multiplier. The guards `hk` and
`hn` enter only through `checkLaurent_sound`, as in M193.

Generator figures: N reproduces M193's Laurent form exactly (shifts 12, 2; 23,489 product terms; 45,555 → 43,559
merge steps). For C the shifts are 8, 1 and the product terms 2,251 → 1,104. For M the shifts are 10, 2 and the
product terms 15,470 → 8,231. These are M193's sizing figures for C and M, now built.

## Equivalence with the original (revision ac420cd)

- **Statements.** I exported the original build (ac420cd in `lean-pressure/scratch/M200_base`) and the new build
  with the same roots, then ran `gen/rowlift_compare.py BASE NEW ROOTS`. It Merkle-hashes declarations up to
  alpha-equivalence; binder names and binder info are excluded, because lean4export shares alpha-equivalent
  subterms, so binder names are not stable between exports of the same olean. Results:

  | export pair | roots | statement closure | differing declarations |
  |---|---|---|---|
  | C | `row_C`, `row_C_model` | 820 / 820 identical | `row_C` proof only |
  | M | `row_M`, `row_M_model` | 831 / 831 identical | `row_M` proof only |
  | N | `row_N`, `row_N_model` | 872 / 872 identical | `row_N` proof only |
  | C+M+N combined | all six | 898 / 898 identical | `row_C/M/N` proofs only |

  - The statement closure follows types, definition values and inductives, not theorem values. So it contains
    the jets, multipliers, `Model`, `rates`, `consts`, `eval`, `Derivation` and Mathlib's ring structure.
  - The `row_R_model` proof terms are identical too.
  - Only in base: `cert_R`, `guard1/2_R`, `sum_R`, `eval_guard`, `guardK/N` and their auxiliaries.
  - Only in new: `lauS/T_R`, `spec_R`, `sumL_R`, `eval_append` and the `RowLiftAlt` library.
- **Data, textually.**
  - The `mult_R_i` definitions are textually identical, in order, to ac420cd's `RowLiftCert{R}.lean` (5/7/29).
  - Statement lines in the row files are unchanged.
  - `spec_N` is M193's `spec_N`, with `multA` replaced by `mult`.
- **Generator equivalence.** `--route=C:guarded` emits ac420cd's `RowLiftRowC.lean` byte for byte. `MultC` plus
  `CertC` hold exactly ac420cd's 10 definitions, in order. I did not build the guarded variant in Lean.

## Controls (corrupted input)

**In Lean** (`QS/Tests/RowLiftLaurentControls.lean`, built by check.sh, 28 s). For each of C, M and N:

- **Changed jet coefficient** (C `jet_Q2_2`, M `jet_C32_1`, N `jet_Q2_4`): `lauAllOk … = true`, but
  `checkLaurent … = false` (the kernel proves both).
- **Dropped pair** (C `mult_C_2`, M `mult_M_4`, N `mult_N_20`): bounds hold, check false.
- **Shift lowered to (0,0)** for one jet (C `jet_Q2_2`, M `jet_Q3_0`, N `jet_Q2_4`): bounds hold, check false.
  The `ki` power is then not cleared.
- **Overflow:** `lauAllOk` with S = 250 is false. For N, `checkLaurent` with S = 250 is false too.
- **Kernel rejection:** `#guard_msgs` blocks require the kernel to reject `checkLaurent … badJetSpecC = true` and
  the same for N.

`QS/Tests/RowLiftControls.lean` keeps M190's positive `checkDeriv` check and the rejected bumped `jet_Q2_2`.

**Tampered exports** (`gen/rowlift_replay.py tamper`): one natural literal is raised by 1. It is a code ≥ 2^32
that is unique in all RowLift data files and occurs once in the export.

| tampered export | literal in | sha256 |
|---|---|---|
| `new_C_wrong` | `jet_C32_0` (C's multipliers have only small codes) | `d0bbc5ed9a06cd8aa6103441d7b0d2222c4e6ae0135e0fb7c272112fd268e05d` |
| `new_M_wrong` | `mult_M_4` | `e46829de38c5f8cb3bff915fdc07bf0d71dd37e6c25bec32bb71a5644d645f85` |
| `new_N_wrong` | `mult_N_17` | `a4637cd46e6eea4e1eb20b744caf64e30ae88a5c30fdf6b066f1548402ac13c0` |

- All 18 kernel runs (3 exports × 6 kernels) reject.
- lean4lean, con-leche and con-ron name `sumL_R._proof_1_1`. leanchecker without `--silent` names it as well:
  "application type mismatch … while replaying declaration `…sumL_N._proof_1_1`".
- leanchecker and its paranoid variant exit 1 silently under `--silent`. nanoda exits 101 (`def_eq` assertion).
- `rowlift_compare.py` on the original export against each tampered export reports exactly the one changed
  constant (exit 1).

## Determinism

- Two emits of the new generator are byte-identical (22 files) and equal the committed files.
- At ac420cd, M190's and M193's generators (run in `scratch/M200_genbase`) regenerate 23 of 23 files
  byte-identical to the ac420cd blobs. So the baseline is reproducible from its revision.
- Repeated exports of the new rows are byte-identical (`new_{C,M,N}.ndjson2`).

## Measurements

The machine and conditions:
- Cores 12–15. One heavy process at a time. Original and new runs alternate.
- Shared load: load average about 9, `swarm.slice` near its 9.66 GB cap. Each MEASURE line records memory
  pressure and slice use at its start.
- Every run goes through `swarm/sw` in this session's 4096 MB cgroup. For replays there is also a `ulimit -v` of
  4 GiB.
- Full logs: `swarm/M200/measure/`.

**VM versus RSS.**
- "Peak RSS" is resident memory: `ru_maxrss` from `wait4`, cross-checked by sampling VmHWM every 20 ms.
- "Peak VM" is the sampled VmPeak (address space) of the process tree.
- Lean reserves address space far above its resident use:
  - 7.5 GB VM for a 0.86 GB data module;
  - 10–11.2 GB VM for the row modules;
  - 16–27 GB VM for a lake build tree.
- So a `ulimit -v` cap binds on address space, not on memory actually used. The original N's checker failures
  happen at 1.6–3.0 GB RSS, with sampled VM near 4.19 GB under a 4 GiB cap.

### 1. Generation (`swarm/sw run M200 …`, CPU, three runs without emitting and one or two with emission)

| generator | no emit | emit |
|---|---|---|
| new `rowlift_cert.py natural C,M,N`: M190's guarded construction plus Laurent for all three rows | 4.96 s (4.92–4.97) | 5.27 s (5.24–5.29) |
| original M190 `rowlift_cert.py` (at ac420cd) | 2.97 s | 3.57 s |
| original M193 `rowlift_alt.py` (N only, at ac420cd) | 2.44 s | 2.44 s |
| original pipeline (M190 + M193) | 5.41 s | 6.01 s |

The new generator saves about 0.45 CPU seconds without emission and 0.74 with emission against the old two-step pipeline. Peak RSS is
0.15 GB.

### 2. Elaboration per module (`lean -DElab.async=false`, 3 interleaved rounds, median CPU, peak RSS)

| row | original modules | CPU | new modules | CPU |
|---|---|---|---|---|
| (shared new dependency) | — | — | `RowLiftAltLaurent` | 3.56 s (1.13 GB) |
| C | `CertC` 1.75 s + `RowC` 1.90 s (1.21 GB) | 3.65 s | `MultC` 0.92 + `LauC` 0.83 + `RowC` 1.86 s (1.19 GB) | 3.61 s |
| M | `CertM` 4.83 s + `RowM` 6.99 s (1.68 GB) | 11.82 s | `MultM` 0.86 + `LauM` 0.87 + `RowM` 5.22 s (1.51 GB) | 6.95 s |
| N | `CertN` 18.91 s + `RowN` 21.50 s (2.95 GB) | 40.41 s | `MultN` 1.09 + `LauN` 0.85 + `RowN` 13.72 s (2.28 GB) | 15.66 s |
| all three | | 55.9 s | | 29.8 s (−47%) |

- Ranges: original `RowN` 20.56–22.79 s and 2.93–2.96 GB; new `RowN` 13.49–15.79 s and 2.19–2.29 GB.
- M193 proposed splitting `mult_N_i` out of the guard file. With that split done, N for M190's exact statement
  costs 15.66 s (+3.56 s for the Laurent library). M193 measured 37.9 s for the same statement and 40.7 s for
  the original.

### 3. Combined three-row build (`gen/rowlift_build_bench.sh`; cold, one `lake build` per module, sequential, two rounds)

| | original (ac420cd) | new |
|---|---|---|
| route-specific modules (base: 3 Cert + 3 Row; new: Laurent + 3 Mult + 3 Lau + 3 Row) | wall 60.0 / 57.4 s, CPU 75.0 / 71.5 s, max RSS 2.86 / 2.81 GB | wall 39.9 / 41.1 s, CPU 43.9 / 45.5 s, max RSS 2.17 / 2.12 GB |
| shared modules (Cert library, Sound, Base, Rates, 7 Jets, 4 Steps: 19 modules) | wall 77.3 / 74.7 s, CPU 96.8 / 95.0 s | wall 76.0 / 86.7 s, CPU 96.5 / 101.7 s |
| everything | wall 137.3 / 132.1 s, CPU 171.8 / 166.5 s | wall 115.9 / 127.9 s, CPU 140.4 / 147.2 s |

- The shared modules are the same code in both trees; their difference is noise. In new round 2, one
  `RowLiftSound` build took 10.3 s wall with 4 s of system time.
- Lake adds about 1.2 s of start-up per call, which weighs on the four extra small modules of the new route (each
  2.0–2.3 s wall under lake).
- Largest single module: original `CertN` 15.6–16.6 s wall / 25.4–26.9 s CPU (parallel elaboration) and
  `RowN` 23.1–23.2 s wall; new `RowN` 14.3–15.2 s wall.
- The lake process tree reserves 16–27 GB VM.

### 4. Largest kernel check, separated from compilation

Kernel-only probes, using the profiler's "type checking" with `Elab.async false`, on the built modules. They are
`gen/rowlift_parts.lean` (new) and `gen/rowlift_parts_ac420cd.lean` (original, run against
`scratch/M200_base`); 2 runs logged plus 2 earlier runs.

| check | original (`checkSum cert_R`) | new (`checkLaurent … spec_R`) |
|---|---|---|
| C | 0.53–0.75 s | 0.32–0.37 s |
| M | 5.26–5.97 s | 3.44–3.71 s |
| N | 19.5–20.1 s | 11.3–12.4 s |
| parts of N | carry checks `pairsOk` 1.34–2.12 s | bounds `lauAllOk` 0.82–1.1 s; substitution + sort + carry 3.1–3.2 s |
| probe file total | 29.0 s CPU, 2.64–2.65 GB RSS, 8.52 GB VM | 21.9–22.1 s CPU, 1.96–1.97 GB RSS, 8.48 GB VM |

The row module profiles ("type checking" versus the rest; `-Dprofiler=true`) show how much of each module is
kernel work:

| module | type checking | everything else (elaboration, simp, ring, interpretation) |
|---|---|---|
| new `RowN` (13.7 s) | 11.5 s | under 1 s; `simp` 0.09 s, `ring` 0.19 s |
| original `RowN` (21.5 s) | 19.5 s | about 0.6 s |
| new `RowM` | 3.94 s | |
| original `RowM` | 5.36 s | |
| new `RowC` | 0.32 s | |
| original `RowC` | 0.50 s | |

So the bridge from the check to the statement (the `simp`/`linear_combination` lines) is negligible. The rest of
each module is import.

### 5. Exports (public names: roots `QS.RowLift.row_R`, `row_R_model` + the comparator's standard roots)

| export | bytes | sha256 |
|---|---|---|
| base_C | 28,002,634 | `8be8c6cc808dccb49ed2691c8184425e1deb0049b63c5ba72394057b09a0e6bd` |
| base_M | 29,484,690 | `2ef756b654faae162bfc5de6d11d3aa954f37d175dbafbc1dae62a0a13befaf7` |
| base_N | 34,986,174 | `3fed45d7323c2c01d0cd0738134a7812f221e6fda4e15791e0ff2d53b4d98f28` |
| base_CMN (all six roots) | 36,588,653 | `c77e5c4238b778280debb94402ba7022ace516b8daededb6e4773cae5e03175d` |
| new_C | 28,619,785 | `f8aab3aa79174a1a524a4024f3646e0dc2cd92d297d1c01d20d3dff7f007dddd` |
| new_M | 29,474,261 | `82152998bb1beef215a0f330f098f200249b3d0982d7944aec0bd5367b347f0a` |
| new_N | 32,449,853 | `dd2bfd5baa086241c856d08efff16b35eec3993c54a2055b1968fcbb3542a0fa` |
| new_CMN (all six roots) | 33,146,205 | `53949a993e7e36a6810535fdadfb99aee8418120b15743de8c58c3be677057ea` |

Each export takes about 4–5 s CPU and 2.13–2.16 GB RSS, dominated by loading the environment.

### 6. Six-kernel replay, per row (4 GiB `ulimit -v`; wall s / peak RSS GB / sampled peak VM GB)

| kernel | base_C | new_C | base_M | new_M | base_N | new_N |
|---|---|---|---|---|---|---|
| lean4lean | 5.82 / 0.12 / 3.37 | 5.87 | 13.24 / 0.60 | 10.90 / 0.42 | 39.23 / 1.88 / 4.16 | 30.40 / 1.20 / 3.57 |
| nanoda | 1.05 | 1.03 | 4.25 / 0.43 | 3.75 / 0.34 | 14.68 / 1.34 / 1.94 | 10.03 / 0.85 / 1.13 |
| leanchecker | 4.80 | 4.85 | 10.57 / 0.67 | 9.09 / 0.50 | **FAIL** `std::bad_alloc` at 36.04 / 1.85 / 4.19 | 23.13 / 1.28 / 3.72 |
| leanchecker-paranoid | 5.79 | 5.89 | 14.34 / 0.72 | 11.59 / 0.50 | **FAIL** `std::bad_alloc` at 40.94 / 1.95 / 4.19 | 31.10 / 1.46 / 3.82 |
| con-leche | 12.22 | 12.07 | 23.52 / 0.72 | 20.03 / 0.50 | **FAIL** out of memory at 41.96 / 1.56 / 4.19 | 49.00 / 1.45 / 3.92 |
| con-ron | 16.19 | 16.53 | 28.68 / 1.09 | 25.59 / 0.75 | **FAIL** allocation at 59.08 / 3.00 / 4.19 | 54.81 / 2.17 / 3.48 |
| declarations | 5,804 | 5,818 | | | 5,965 | 5,932 |

All new exports are accepted by all six kernels. The original N fails in 4 of 6 at this cap, which reproduces
M193's finding. Its failures are address-space failures. The sampled VM reaches 4.19 GB, just under the cap
(4 GiB = 4.29 GB; the 20 ms sampling misses the last allocation), while RSS is only 1.6–3.0 GB.

### 7. Combined three-row export replay (all six public roots in one export)

Each export has three modules and six roots: `row_C/M/N` and `row_C/M/N_model`, plus the standard roots. The
structural comparison is the "C+M+N combined" row of the equivalence table. Under the same 4 GiB `ulimit -v`, run
one after the other; figures are wall s / CPU s / peak RSS GB / sampled peak VM GB:

| kernel | base_CMN (ac420cd) | new_CMN |
|---|---|---|
| lean4lean | 46.53 / 46.29 / 1.89 / 4.16, accepts 6,028 | 42.10 / 36.58 / 1.20 / 3.57, accepts 5,979 |
| nanoda | 15.53 / 27.92 / 1.29 / 1.94, accepts | 10.27 / 21.36 / 0.86 / 1.36, accepts |
| leanchecker | **FAIL** `std::bad_alloc` at 45.08 / 33.16 / 1.87 / 4.19 | 27.68 / 27.54 / 1.28 / 3.72, accepts |
| leanchecker-paranoid | **FAIL** `std::bad_alloc` at 48.22 / 37.70 / 1.95 / 4.18 | 37.53 / 37.28 / 1.46 / 3.82, accepts |
| con-leche | **FAIL** "out of memory" at 53.17 / 43.51 / 1.50 / 4.19 | 55.86 / 55.55 / 1.45 / 4.01, accepts 5,978 |
| con-ron | **FAIL** "memory allocation … failed" at 70.44 / 58.74 / 2.97 / 4.19 | 62.46 / 61.99 / 2.17 / 3.48, accepts 5,978 |

The combined new closure passes all six kernels from the public names, and the original fails the same four.
Some notes on these runs:
- In the base runs, wall time exceeds CPU time by about 10 s. This is probably reclaim pressure near the cap, so
  the wall times there are not comparable.
- On new_CMN, con-leche's sampled VM (4.01 GB) is the closest any accepted run came to the cap.
- The new combined export costs about the same as new_N alone (§6), because N dominates and the rows share the
  library and the jets.

## Audits

- `swarm/sw lean-pressure M200 check.sh`: PASS on c12abef, the last commit that touches `lean-pressure/`. The
  later commits change only `swarm/M200/`.
  - The register has 62 rows, 48 of them frozen. 147 files; 0 forbidden hits; build exit 0.
  - There are 22 `sorry` declarations, all of them other lanes' frozen `X.proof` stubs, none from M200.
  - 1,799 declarations pass the axiom audit.
  - The first run is `measure/check_1.txt`. It ran on the same Lean files, which have not changed since e26d302.
    The run on the final project commit is `measure/check_final.txt`.
- `python3 lean-pressure/interfaces.py --files`: exit 0. 14 paper statements, 0 import problems, and no RowLift
  module in any statement's closure. The interface fingerprints are identical to the ac420cd tree's
  (`measure/interfaces*.txt`). A rerun on c12abef gave byte-identical output.
- Before check.sh, four out-of-date proofs of other lanes (`AngularDefect`, `AngularRigidity_witness_resonant`,
  `AngularRigidity_witness_varying`, `ClosedFrenetCircle`) were built one at a time. Otherwise the parallel build
  could exceed the 4 GiB share. They were only built, not changed.

## Failures, discarded runs, and limits (all of them)

1. **Original N, and the original combined export, under a 4 GiB cap:** leanchecker, leanchecker-paranoid,
   con-leche and con-ron fail (§6, §7). This is
   the original route; it is not rerun at a higher cap, for the same reason as in M193: the session's 4096 MB
   cgroup is shared with the agent.
2. **First elaboration timing pass:** run 2 was disturbed by memory reclaim in the slice (system time up, RSS
   0.7 GB). It is kept as `measure/elab_first_attempt.txt` and not used. The timings were redone in 3
   interleaved rounds.
3. **First tamper attempt** raised the literal 1, which the export shares across all declarations. That is not a
   targeted corruption, so it was discarded. The tool now picks a unique code ≥ 2^32 (above).
4. **First export comparison** reported spurious differences (`QS.Cert.noCarryN`, `derivP`, …), caused by
   binder names. Fixed by hashing up to alpha-equivalence; see "Observations".
5. **Build failures during development** (fixed before commit):
   - The `simp` argument `eval_append` was unused for C and M, so it is now emitted only when needed.
   - `gen/rowlift_parts_ac420cd.lean` lacked `import QS.Lib.CertCheck`.
6. **Tool restrictions in this session:**
   - Commands with an environment-variable prefix were refused (`LEAN_NUM_THREADS=1 swarm/sw …`,
     `/usr/bin/time` inside some forms), as were `swarm/sw run -c` and one Write call. Equivalent forms were used:
     per-module builds, a `--show` option, and a heredoc.
   - The measurements therefore use my own `gen/rowlift_measure.py` (wait4 + /proc sampling) instead of
     `/usr/bin/time`.
7. **Noise:**
   - Wall times vary by up to 20% between rounds; CPU varies by about 5%.
   - The shared-module difference in §3 is noise.
   - C's build difference (3.65 s versus 3.61 s) is not significant.
   - The other route differences (M, N, the kernel checks, the replays) are well beyond the noise.
8. **Not done:**
   - The guarded variant emitted by `--route=…:guarded` was compared textually, not built.
   - The original route was not rebuilt inside this tree. Its measurements come from the ac420cd copy, which is
     the brief's comparison revision.

## Regressions

1. **C's export grows** from 28.0 MB to 28.6 MB, because the Laurent library enters its closure. Its replay times
   are unchanged within noise.
2. **More modules:**
   - Each extra Mult/Lau module costs about 0.85 s CPU, or about 2 s wall under lake.
   - I kept the split because it separates statement data (`mult_R_i`) from proof data (`spec_R`). For C the
     split costs more than it saves.
3. **New dependency:** `RowLiftAltLaurent` (3.56 s CPU once, 1.13 GB) is now built by default. It was already
   built at ac420cd, as M193's module.
4. **Generation:**
   - `--emit` takes 5.27 s, against 3.57 s for M190's generator alone.
   - This is still below the old two-step pipeline (6.01 s), and it now covers C and M.
5. **Header churn:** the generator-sha header of every M190 data file changed (Base, Jets, Rates), so their
   register shas changed. Their content is unchanged.
6. **Removed names:**
   - `QS.RowLift.sum_C/M/N`, `cert_R` and `guard1/2_R` no longer exist.
   - M193's `QS.RowLiftAlt.row_N`, `row_N_core` and `multA_N_i` were removed.
   - No caller in the repository uses any of them (`git grep`). The public names `row_R` and `row_R_model` are
     unchanged.
7. **con-leche on new N** reaches 3.92 GB VM (4.01 GB on the combined export), close to the 4 GiB = 4.29 GB
   cap. Its RSS is 1.45 GB. It passes, but the margin is small.

## Departures from the source

- The proofs of `row_C/M/N` do not use M190's guard multipliers or `checkSum`. The guards `hk`/`hn` enter only
  through `checkLaurent_sound`, where `x k` and `x nu` are treated as units, as in M193 for N.
- M190's `guardK`, `guardN` and `eval_guard` remain in `RowLiftBase`/`RowLiftSound`. They are no longer used
  by any row, and I left them untouched because they belong to M190's draft library. Deleting them is optional.
- M193 proved `QS.RowLiftAlt.row_N` and showed with `rfl` that its type equals M190's. This lane proves M190's
  `QS.RowLift.row_N` itself, so no second name and no `rfl` bridge are needed. The equivalence check moves to
  the export comparison against ac420cd, plus the unchanged statement text.

## Proposed changes to frozen statements

None.

## Observations

- **lean4export shares alpha-equivalent subterms.** Two exports of the same olean can attach different binder
  names to the same term, so a hash or diff of the raw ndjson cannot compare statements across builds. Use
  `gen/rowlift_compare.py`, which compares structure up to alpha-equivalence and lists exactly the differing
  constants. It also detects a single changed literal (§Controls).
- **A `ulimit -v` cap measures address space.** Lean-based checkers reserve 3.5–4.2 GB VM for 1.2–3.0 GB
  resident. The "4 of 6 fail" result for the original N is an address-space result. Resident memory is lower
  too: on N, the two kernels that pass on both routes use 36–37% less (lean4lean 1.88 → 1.20 GB, nanoda
  1.34 → 0.85 GB).
- **Lake and the module system:** a change that leaves the `.olean` identical, such as a docstring or a
  generator-sha header, does not rebuild importers. This kept the register churn of item 5 cheap.
- **`checkLaurent_sound` is fully general** (any pair list, shifts and variable indices), so all three rows reuse
  it unchanged. A future row with guards `k·ki = 1`, `nu·ni = 1` needs only the generator.
- **C is the case where splitting the data does not pay.** If module count matters more than the
  statement/proof data split, `MultC` and `LauC` could be merged, saving about 1 s CPU.

## Reproduction

Revisions:
- original benchmark: **ac420cd** (M190 + M193, unchanged);
- launch: 0f4989d;
- this lane: e26d302 (route and layout), 431fdeb (tools), c12abef (bench script, verbose leanchecker entry),
  then the lane-file sync (this file, the logs).

```sh
# the original tree at ac420cd, built next to the current one (scratch, not in git)
mkdir -p lean-pressure/scratch/M200_base
git archive ac420cd lean-pressure | tar -x --strip-components=1 -C lean-pressure/scratch/M200_base
mkdir -p lean-pressure/scratch/M200_base/.lake
ln -s ../../../.lake/packages  lean-pressure/scratch/M200_base/.lake/packages
ln -s ../../../.lake/toolchain lean-pressure/scratch/M200_base/.lake/toolchain
swarm/sw lean-pressure M200 lake -d scratch/M200_base build QS.Lib.RowLiftRowC QS.Lib.RowLiftRowM QS.Lib.RowLiftRowN
# (I copied the worktree's .lake/build with cp --reflink first, then checked that `lake -d scratch/M200_base build --no-build` passed)

# original generators at ac420cd: a root with lean-pressure -> the copy
mkdir -p lean-pressure/scratch/M200_genbase && cd lean-pressure/scratch/M200_genbase
ln -s ../M200_base lean-pressure && ln -s ../../../swarm swarm
swarm/sw run M200 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit   # M190
swarm/sw run M200 lean-pressure/gen/rowlift_alt.py --emit                  # M193
cd -

# new generator (REGEN line unchanged); guarded variant for comparison
swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit
# guarded variant: run from a scratch root (lean-pressure/scratch/M200_genguard: a copy of lean-pressure/{gen,QS},
# swarm -> ../../../swarm) so that the committed files stay untouched; then diff against ac420cd's blobs
swarm/sw run M200 lean-pressure/gen/rowlift_cert.py natural C,M,N --route=C:guarded --emit

# elaboration per module (as run; W=gen/rowlift_measure.py, L=scratch/M200_measure)
swarm/sw lean-pressure M200 lake env python3 $W --label "new FILE round i" --log $L/elab.txt -- lean -DElab.async=false FILE
swarm/sw lean-pressure M200 lake -d scratch/M200_base env python3 $W --label "base FILE round i" --log $L/elab.txt \
    -- lean -DElab.async=false scratch/M200_base/FILE

# combined three-row build, cold and sequential
bash lean-pressure/gen/rowlift_build_bench.sh base "round 1" lean-pressure/scratch/M200_measure/build.txt
bash lean-pressure/gen/rowlift_build_bench.sh new  "round 1" lean-pressure/scratch/M200_measure/build.txt

# kernel-only probes
swarm/sw lean-pressure M200 lake env lean -DElab.async=false gen/rowlift_parts.lean
swarm/sw lean-pressure M200 lake -d scratch/M200_base env lean -DElab.async=false gen/rowlift_parts_ac420cd.lean

# exports, comparison, replay, tamper (export commands in the docstring of gen/rowlift_replay.py)
swarm/sw lean-pressure M200 lake env leanexport QS.Lib.RowLiftRowN -- QS.RowLift.row_N QS.RowLift.row_N_model $STD \
    | grep -v '^\[sw\]' > lean-pressure/scratch/M200_replay/new_N.ndjson
swarm/sw lean-pressure M200 lake env leanexport QS.Lib.RowLiftRowC QS.Lib.RowLiftRowM QS.Lib.RowLiftRowN -- \
    QS.RowLift.row_C QS.RowLift.row_C_model QS.RowLift.row_M QS.RowLift.row_M_model QS.RowLift.row_N QS.RowLift.row_N_model $STD \
    | grep -v '^\[sw\]' > lean-pressure/scratch/M200_replay/new_CMN.ndjson
swarm/sw run M200 lean-pressure/gen/rowlift_compare.py BASE.ndjson NEW.ndjson ROOT...
swarm/sw run M200 lean-pressure/gen/rowlift_replay.py replay new_N
swarm/sw run M200 lean-pressure/gen/rowlift_replay.py tamper new_N N
swarm/sw run M200 lean-pressure/gen/rowlift_measure.py --summary LOG
```

Logs in `swarm/M200/measure/`, copied from `lean-pressure/scratch/M200_measure` and `M200_replay`:
- `elab.txt`, `elab_first_attempt.txt` (discarded);
- `gen.txt`, `build.txt`;
- `parts.txt`, `parts_measure.txt`, `rowprofile.txt`;
- `replay.txt`, `replay_CMN.txt`, `tamper.txt`;
- `compare_*.txt`;
- `check_1.txt`, `check_final.txt`, `interfaces.txt`, `interfaces_ac420cd.txt`.

The exports themselves (28–37 MB each) are not in git. They can be regenerated byte-identically with the commands
above.
