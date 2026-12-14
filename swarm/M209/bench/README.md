# M209 benchmarks: the degree-three input checks (C₃₂, Q₃)

Nothing here is part of the default `lean-pressure` build. Results and interpretation: `../result.md`.

## Variants (`run_variant.sh <variant> <outdir>`, from the repository root, imports built)

| variant | files | needs | process peak (anon) | node1911, user / wall |
|---|---|---|---|---|
| `split` | M205's `PressureInputRow3{X2,EU,LO,BF,PU,X3,PUX,T,TV}` and `PressureInputRow3` (in the package) | head | 5.0 GiB (3.7) | 117-119 / 237-241 s |
| `coarse` | `lean/Coarse{A,B,C,Final}.lean` (M205's algorithm, 3 checks, M205's literals) | head | 8.0 GiB (6.7) | 95-98 / 145-149 s |
| `mono` | `lean/Mono.lean` (M205's algorithm, 1 check, no literal; `c32_mono`, `q3_mono`) | head | 16.8 GiB (15.4) | 90-94 / 104-108 s |
| `fast` | M205's X2, then `PressureFast{Key,BF,TC,Row3}` (M209's algorithm, 2 heavy checks, literals `w3`, `tc3`) | restore (below) | 4.5 GiB (3.1) | 54 / 114-118 s |
| `fastone` | `lean/FastOne.lean` (M209's algorithm, 1 check, no literal; `c32_fastone`, `q3_fastone`) | head (`PressureFastKey`) | 7.8 GiB (6.4) | 39 / 53 s |
| `data`, `fastdata` | M205's three data modules; `PressureFastRow3Data` | head; restore | 1.1 GiB | 20-21 / 37-39 s; 6 / 12 s |

`lean/FastKeyControls.lean` (head, ~12 s user, exit 0 with no output): keyed Q₂ passes, a bumped jet and a doubled
scale fail (`#guard_msgs`). Compile any `lean/*.lean` from `lean-pressure/` with
`lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false ../swarm/M209/bench/lean/<file>`
(on the workstation through `swarm/sw lean-pressure <ID>`; `Mono`, `CoarseB/C` and `FastOne` need more than 5 GB).

Prerequisite for every variant: `cd lean-pressure && lake build QS.Lib.PressureInputRow3 QS.Lib.PressureFastKey
QS.Lib.CertUnit QS.Lib.CertSum` (add `QS.Lib.PressureFastRow3` after a restore).

## The two-check fast route (`fast`): restore from the tested commit

The modules `PressureFast{BF,TC,Row3}`, the data `QS/Data/PressureFastRow3Data.lean`, the generator
`gen/pressure_fast_tables.py` and the controls `QS/Tests/PressureFastControls.lean` left the head at f15dad8 (they
would add a second degree-three computation to the default build: `../result.md`). Tested commit: **122ebcb**
(`check.sh` PASS; a fresh build of M205's and the fast chain in one 5 GiB share PASS, cgroup peak 4.19 GB; the
cluster runs `fastcmp` used 9e8f2b5, the same checks without the build-order import and the controls).

Either check out the tested commit (`git worktree add <dir> 122ebcb`), or restore the six files onto a later head
(tested on f15dad8: generator `--check` PASS, build PASS, 163 s wall, 99 s user, cgroup peak 3.7 GB):

    F="lean-pressure/QS/Lib/PressureFastBF.lean lean-pressure/QS/Lib/PressureFastTC.lean
       lean-pressure/QS/Lib/PressureFastRow3.lean lean-pressure/QS/Data/PressureFastRow3Data.lean
       lean-pressure/QS/Tests/PressureFastControls.lean lean-pressure/gen/pressure_fast_tables.py"
    git checkout 122ebcb -- $F
    swarm/sw run <ID> lean-pressure/gen/pressure_fast_tables.py --check        # mirror controls, ~2 s
    swarm/sw lean-pressure <ID> lake build QS.Lib.PressureFastRow3 QS.Tests.PressureFastControls
    swarm/M209/bench/run_variant.sh fast <outdir>                              # per-file timing
    git reset -q HEAD -- $F && rm $F                                           # back to the head

`--emit` regenerates the data file; on a head whose `PressureFastKey.lean` differs from 122ebcb (here: a docstring)
its source-hash header, hence its sha256, differs from the registered `af66c6c6…cc4a1` of 122ebcb; the tables
are the same.

## Logs

`baseline_m205.log`, `memory.log`, `micro.log` (M205's stages on the workstation), `local_fast/`, `local_data/`,
`fast.log` (every local fast-route run, including the fresh build and the restore test), `replay_m205.log` and the
`leanchecker` lines of `fast.log` (replay). Cluster logs: `../scratch/{mem2,paired,fastcmp,fastone}`.
