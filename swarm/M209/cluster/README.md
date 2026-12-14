# M209 cluster requests

## Request `memspeed`: does more memory make the row-3 input check faster?

**Question.** M205's check of the row-3 input identities (`C₃₂`, `Q₃`) is split into nine kernel checks at literal
checkpoints only to fit 4 GB. Does a larger memory cap make the same check faster (a change of the cap only), and how
much faster are a coarser split (3 checks) and the original unsplit evaluation (1 check), which need more memory (a
change of the decomposition)? Workstation numbers (5 GiB cgroup cap, 2 cores): `swarm/M209/bench/baseline_m205.log`,
`memory.log`, `micro.log`.

**Commit.** Branch `M209`, the commit that adds this section (or any later commit of the branch). Nothing outside
`swarm/M209/` and M205's modules is used; the three variants are elaborated, never written to `.olean`.

**Setup (once, a node with ≥ 32 GB):** the matched toolchain (`lean-pressure/lean-toolchain`, Lean v4.36.0) and
cached Mathlib, then build every import:

    mkdir -p ../out/M209/memspeed && cd lean-pressure && lake exe cache get && \
      /usr/bin/time -v lake build QS.Lib.PressureInputRow3 QS.Lib.PressureFastRow3 QS.Lib.CertUnit QS.Lib.CertSum > ../../out/M209/memspeed/setup_build.log 2>&1

(explicit targets: every import of every variant; M205's chain, M209's fast chain after it; the log is a data point, keep it).

**Jobs.** One job per (variant, cap), each `--cpus-per-task=2 --mem=<cap>G`, time limit 1 h, run from the repository
root, **no other job of this request on the same node at the same time if possible** (memory bandwidth); if that is
not possible, say so. `<cap>` in `4 5 6 8 12 16 32 64` for `split`; `4 8 16 32 64` for `coarse`; `8 16 32 64` for `mono`
(22 jobs, each 1-10 min):

    export LEAN_NUM_THREADS=2
    swarm/M209/bench/run_variant.sh <variant> ../out/M209/memspeed/<variant>_<cap>G

Then once more, as a noise check, `split` at 16 G and `mono` at 32 G (2 jobs). The cap must be a cgroup limit on
resident memory (slurm's `--mem`), **not** `ulimit -v`: Lean maps every imported `.olean` (VmSize 13-24 GB here at a
resident 1.4-4.8 GB), so an address-space cap fails far below the resident need.

**Tested on the workstation** (5 GiB cgroup, cores 2-3): `LEANCMD="../swarm/sw lean-pressure M209 lake env lean"
swarm/M209/bench/run_variant.sh data swarm/M209/bench/local_data env` (the three literal data modules, 6-7 s each, exit 0);
`CoarseFinal.lean` compiled (exit 0, the proof glue of the coarse split: `c32_of`, `q3_of` from the three checks); the
split variant is `bench/baseline_m205.log` (all ten modules exit 0, 183 s wall in total, peak RSS 4.6 GB in
`Row3PU`). Not run locally: `CoarseA/B/C` and `Mono` (expected above the 5 GiB share; the brief asks to avoid large
local runs).

**Expected answers.**

| variant | files | expected at a large cap | where it should fail |
|---|---|---|---|
| `split` | M205's 9 stage modules + `PressureInputRow3` | ~180 s in total (workstation), peak 4.5-5 GB in `Row3PU`/`Row3X3` | 4 G: slower (page-cache reclaim of the `.olean` maps) or killed |
| `coarse` | `CoarseA` (4 stages), `CoarseB` (`Pu`,`Pv` of `beforeFree`, shared `W`), `CoarseC` (3 stages), `CoarseFinal` | ~120-140 s, peaks 5-8 GB | killed at 4 G, maybe 8 G |
| `mono` | `Mono.lean`: the whole recursion in one kernel check, no literals, complete proofs `c32_mono`, `q3_mono` | ~100-120 s, peak 10-16 GB | killed at 8 G, maybe 16 G |

What each answer means:
- **`split` faster at larger caps** (same algorithm): the cap itself costs time (reclaim of mapped `.olean` pages near
  the cap: at 5 GiB its peak cgroup charge reached 4.9-5.1 GB). Flat times: the cap does not matter above the peak.
- **`coarse`/`mono` faster than `split`** at a cap that fits them: more memory buys speed through fewer checks (no
  per-module import, ~4.5 s each; no literal comparisons, ~3 s each; no recomputation of shared tables such as `W`
  of `beforeFree d 3`, ~13 s). Slower: the kernel's per-step cost grows with its cache (then the split is also the
  faster route).
- **Killed (exit 137/143) at a cap:** the variant's resident need is above that cap; the summary's sampled peaks give
  the need at the next cap.
- **Any `error` line or exit 1** (not a kill): a bug; report the log.

**Return** `../out/M209/memspeed/` (the `summary_*.txt` and the per-file logs; strip user names and home paths).

## Request `fastcmp`: the preferred variant against the others, on one node

**Why.** `memspeed` (ORCH's `mem2` runs, `swarm/M209/scratch/mem2`) shows that the node class dominates: the same
`mono` run took 182-204 s CPU on node13xx/14xx and 90-91 s on node19xx; `split` took 177-228 s CPU on the slower
class and 110-151 s on the faster one. So the comparison of decompositions must be on one node. The new variant is
`fast` (M209's `PressureFast{Key,BF,TC,Row3}`, with M205's X2 stage, which it shares): two heavy kernel checks
reading single coefficients, peak anonymous memory 3.24 GB; on the workstation (5 GiB cgroup, cores 2-3) the five
files take 97 s wall, 65 s user (`swarm/M209/bench/local_fast/summary_fast.txt`) against `split` 183 s, 139 s user.

**Commit.** Branch `M209`, the commit that adds this section or any later one (build the explicit targets of the `memspeed` setup, which
include `QS.Lib.PressureFastRow3`).

**Setup** as for `memspeed`, output under `../out/M209/fastcmp/`.

**Job 1 (`same32`).** One job, `--cpus-per-task=2 --mem=32G`, time limit 1 h, on one node of the faster class
(node17xx/19xx) if possible, no other job of this request on that node meanwhile. From the repository root,
sequentially, two rounds in the same order (the second round checks drift):

    export LEAN_NUM_THREADS=2
    for r in 1 2; do for v in fast split coarse mono data fastdata; do
      swarm/M209/bench/run_variant.sh $v ../out/M209/fastcmp/same32/r$r; done; done

(about 10 min per round). Every variant runs at the same cap here: differences are the algorithm's.

**Jobs 2-5 (cap only).** On the same node as job 1 (`--nodelist`), after it, one job each:
`fast` at `--mem=4G` and `--mem=5G`, `split` at `--mem=4G` and `--mem=5G`:

    swarm/M209/bench/run_variant.sh <variant> ../out/M209/fastcmp/<variant>_<cap>G

Compared with job 1, these differ only in the cap.

**Expected.** `fast` well below `split` and `coarse` in user and wall time on the same node, near or below `mono`
(which needs 16 GB), peak RSS ≤ 4.1 GB (anon ≤ 3.3 GB). At 4 G, `fast` may lose some time to page-cache reclaim in
`PressureFastTC` (RSS 4.06 GB with the `.olean` maps); a kill there means its resident need is above 4 GB.
`summary_*.txt` and `host_*.txt` (node, CPU model) per directory. Strip user names and home paths.

## Request `fastone`: does more memory make the fast route faster too?

**Question.** `fast` (two heavy checks at literal checkpoints `w3`, `tc3`, plus M205's `x2` and BF literals) fits
4-5 GB. `swarm/M209/bench/lean/FastOne.lean` is the same algorithm in **one** kernel evaluation from `pilotIns 3`,
no literal at all (also the shape of degree 2 is recomputed), with complete glue `c32_fastone`, `q3_fastone`
(compiled locally with the check as a hypothesis, exit 0; the evaluation itself not run locally: expected 6-9 GB).

**Jobs.** If possible on the node of `fastcmp` job 1 (`--nodelist`), after it; else one node of the faster class for
all three: `fastone` at `--mem=16G` and `--mem=32G`, and `fastone` at `--mem=32G` again (noise), each
`--cpus-per-task=2`, time limit 30 min:

    export LEAN_NUM_THREADS=2
    swarm/M209/bench/run_variant.sh fastone ../out/M209/fastone/fastone_<cap>G[r]

**Meaning.** Compare with `fast` and `mono` of `fastcmp` job 1 (same node): `fastone` faster than `fast` means more
memory buys speed also for the fast algorithm (fewer imports, no literal comparisons, `W` shared in one cache);
slower or equal means the two-check split is the better use of memory. A kill at 16 G gives its resident need.
