# M209 result: time and memory of the degree-three input checks (C₃₂, Q₃)

No GAP. No new `sorry`. No change to frozen statements proposed. `check.sh` PASS on the final head (f15dad8 for
`lean-pressure`, the later commits touch only `swarm/M209/`). The first report (before the cluster results and
before M213's `c43_input`) is `preliminary.md`.

**Short answer.** A larger memory cap alone never made a check faster on the same node (4 to 32 GiB). More memory
helps only by allowing fewer, larger checks, which saves process starts and imports (~14 s wall, ~3 s user each),
not kernel work. The kernel work itself fell from ~85-89 s to ~36-39 s user (same node) by a different
algorithm (single coefficients, Euler residual from one degree lower, `W` by update) that peaks at 3.1 GiB anonymous
memory. But M213's `c43_input` now needs every stage of M205's degree-three chain, so the fast route cannot shrink
the default build without changing M205 or M213: the final head keeps only the cheap helper module
`PressureFastKey`; the tested fast route stays in history at 122ebcb with a restore recipe (`bench/README.md`).

## 1. Statements

| statement | where | status |
|---|---|---|
| `QS.PressureInput.c32_input_fast`, `q3_input_fast` (statements identical to M205's `c32_input`, `q3_input`) | `QS/Lib/PressureFastRow3.lean` at **122ebcb** (not in the final head) | **proved** at 122ebcb: no `sorry`, axioms `propext`, `Classical.choice`, `Quot.sound`; `check.sh` PASS there; restored onto f15dad8 they build again (recipe tested) |
| the helpers `rep_mulAt`, `rep_PuAtOf`, `rep_PvAtOf`, `coeff_terminal`, `rep_termAt`, `rep_freeAt`, `rep_advAt`, `rep_eulerLow`, `rep_bf_splitE`, `Rep.differentiableAt`, `rep_WaddL` | `QS/Lib/PressureFastKey.lean`, **final head** | proved (lemmas only, no kernel evaluation) |
| `rep_fastBF3`, `rep_w3L`, `rep_tcL`, `rep_fastX3`, `rep_fastWX`, `rep_fastC32`, `rep_fastQ3` | `PressureFast{BF,TC,Row3}` at 122ebcb | proved |
| `c32_fastone`, `q3_fastone` (benchmark: M209's algorithm in one check, no literal) | `swarm/M209/bench/lean/FastOne.lean`, against the final head | proved: the glue compiles locally with the check as a hypothesis; the whole file, with `one_check : oneCheck = true` by `decide +kernel`, compiled with exit 0 on node1911 (16 GiB) and node2437 (16, 32, 32 GiB). Axioms not printed for the benchmark files (no `sorry`, `axiom` or option in them) |
| `c32_mono`, `q3_mono` (benchmark: M205's algorithm unsplit) | `swarm/M209/bench/lean/Mono.lean` | compiled with exit 0 on the cluster (mem2, paired, fastcmp) |

M205's `c32_input`, `q3_input` remain the proofs used by `inputIdentification`; M205's and M213's files are
untouched.

## 2. Measurements (same node unless stated)

### 2.1 The variants on one node (node1911, AMD EPYC 9654, 2 CPUs, 32 GiB; job 33062437, two rounds)

| variant | checks / processes | user r1 / r2 | wall r1 / r2 | process peak RSS (anon + file) |
|---|---|---|---|---|
| `split` (M205, as in the package) | 9 / 10 | 119.1 / 116.5 s | 240.7 / 237.0 s | 5.01 GiB (3.69 + 1.33) |
| `coarse` (M205's algorithm, M205's literals) | 3 / 4 | 98.2 / 95.1 | 148.9 / 144.5 | 7.99 (6.66 + 1.34) |
| `mono` (M205's algorithm, no literal) | 1 / 1 | 93.9 / 90.2 | 108.3 / 104.3 | 16.75 (15.42 + 1.33) |
| `fast` (M209, X2 + Key + BF + TC + Row3) | 3 / 5 | 54.1 / 53.9 | 117.7 / 113.5 | 4.45 (3.12 + 1.33) |
| `fastone` (M209's algorithm, no literal; job 33062443, 16 GiB) | 1 / 1 | 38.6 | 53.3 | 7.78 (6.45 + 1.33) |
| M205's data modules (export) | 3 | 20.0 / 21.2 | 36.6 / 38.7 | 1.10 |
| `PressureFastRow3Data` (export; `fast` also uses M205's `PressureInputRow3Data`, 7.3 / 12.7) | 1 | 5.9 / 6.4 | 11.5 / 11.8 | 1.05 |

Largest single check: `split` PressureInputRow3PU 22.2 s user, 35.0 s wall; `fast` PressureFastTC 18.0 s user,
30.4 s wall; `coarse` CoarseC 40.9 s user; `mono` and `fastone` are one check each. Rounds agree within 4%.

### 2.2 Prebuilt imports, standalone proof, package

- **Prebuilt imports** (per Lean process, every import already built): the near-empty modules on node1911,
  `PressureFastKey` 13.7-13.9 s wall / 2.6-2.8 s user, M205's final `PressureInputRow3` 15.3-15.5 / 3.1-3.4,
  `CoarseFinal` 14.5 / 2.8: about **14 s wall and 3 s user per process** (an upper bound: they also elaborate small
  proofs), mapping 1.33 GiB of `.olean` (file-backed RSS).
- **Standalone proof** (file total minus that per process): M205's algorithm ~88 s user / ~99 s wall split,
  ~85 / ~91 coarse, ~89 / ~92 mono; M209's algorithm ~39 / ~46 fast, ~36 / ~39 fastone. The decomposition barely
  changes the kernel work; the algorithm halves it.
- **Package costs.** Export (data modules) as in 2.1. Generation: M205's mirror 1.4 s; M209's generator 1.4-2 s
  (`--check`). A fresh `lake build` on the workstation (5 GiB, 2 modules side by side; `bench/fast.log`, 122ebcb):
  M205's chain 219 s of module time plus 43 s data, the fast chain 122 s (Key 5.6, BF 30, TC 35, Row3 27, controls
  24) plus 14 s data; whole build 374 s wall, cgroup peak 4194 MB. Replay (`leanchecker`, per module, workstation):
  M205 154 s user, fast 61 s user (with X2). `check.sh`: 42-46 s wall when built.
- **Default build at the final head:** M205's and M213's modules unchanged, plus `PressureFastKey` only (5.6 s in
  the fresh build, no kernel evaluation).

### 2.3 Peak process RSS vs Slurm's accounting (GiB)

| job | node, cap | process peak RSS (anon) | Slurm batch `MaxRSS` | outcome |
|---|---|---|---|---|
| fast_4, fast_5 | node1911, 4 / 5 G | 4.45 (3.11) | 3.30, 3.28 | completed, no slowdown |
| split_4, split_5 | node1911, 4 / 5 G | 5.02 (3.70) | 3.87, 3.87 | completed, no slowdown |
| fastone_16 | node1911, 16 G | 7.78 (6.45) | 6.64 | completed |
| fastone_16b, _32, _32r | node2437, 16 / 32 / 32 G | 7.88-7.89 (6.44) | 6.62-6.64 | completed |
| same32 (all variants in one job) | node1911, 32 G | 16.75 (mono) | 19.48 | completed |
| split_16 … split_64 (mem2) | various, 12-64 G | 5.03 (3.70) | 6.05-6.08 | completed |
| split_4 (mem2) | node1365, 4 G | 3.77 (3.71) | 4.00 | completed, RSS held at the cap, sys 43 s |
| coarse_4 (mem2) | node1366, 4 G | 5.22 (3.90) | 4.00 | CoarseB, CoarseC killed (exit 137), OUT_OF_MEMORY |
| mono_8 (mem2) | node1381, 8 G | 7.85 (7.85) | 8.00 | killed after 16.6 min (sys 115 s), OUT_OF_MEMORY |
| mono_16 (mem2) | node1460, 16 G | 15.71 (15.42) | 16.00 | completed |

Process RSS = anonymous memory + file-backed pages (the mapped `.olean` of the imports, 1.33-1.44 GiB, shared page
cache). Slurm's `MaxRSS` is the job step's accounting, not the process's: on node1911/node2437 it stays about the
file-backed part below the process RSS (the shared `.olean` pages were not charged to the job), so a 4 GiB job ran a
4.45 GiB process without reclaim; on the mem2 nodes it exceeds the process peak by about 1 GiB (probably the step's
other processes and shared pages counted again), and it equals the cap where the cap was reached. The binding
quantity is the anonymous peak: runs whose anonymous need exceeded the cap were killed; every other run completed.

### 2.4 Does a larger cap make it faster? (within node only)

- node1911: `split` at 4 / 5 / 32 GiB: 113.3 / 109.9 / 116.5-119.1 s user, 242.8 / 230.3 / 237.0-240.7 s wall.
  `fast` at 4 / 5 / 32 GiB: 53.1 / 54.6 / 53.9-54.1 s user, 116.4 / 115.9 / 113.5-117.7 s wall. **No effect.**
- node2437: `fastone` at 16 / 32 / 32 GiB: 59.3 / 56.2 / 57.4 s user, 74.8 / 71.2 / 73.4 s wall. **No effect.**
- node1366 (mem2, not interleaved): `split` at 5 GiB (accounting at the cap) vs 6 GiB: 227.8 vs 221.3 s user,
  402.9 vs 345.1 s wall, 25.2 vs 20.6 s sys: possibly a reclaim cost at the cap, weak evidence (other jobs on the
  node at different times). `coarse` at 4 GiB on the same node: killed.
- Across nodes the same run differs up to 2× (`mono` 90-110 s user on node19xx/node1802/node1911, 182-204 on
  node13xx/14xx; `fastone` 38.6 s on node1911 vs 56-59 s on node2437, same CPU model), so no cross-node comparison
  is used here.

So: above the anonymous need, the cap does not matter; at the need the run is killed. More memory buys speed only
through a coarser decomposition (fewer processes and literal checkpoints): `mono` (16.8 GiB) takes 0.45× the wall
of `split` (5.0 GiB) at 0.78× the user; `fastone` (7.8 GiB) 0.46× the wall of `fast` (4.5 GiB) at 0.71× the user.
The algorithm gains more at less memory: `fast` takes 0.48× the wall and 0.46× the user of `split`, and about the
wall of `mono` at 27% of its memory.

## 3. Integration with M213 (audit) and the final head

**What still has to run.** M213's `c43_input` goes through `PressureQuarticChain.rep_x3`, which uses all nine of
M205's row-3 stage checks: `x2_check` (X2), `tt_check` (EU), `a_check` (LO), `b_check` (BF), `pu3_check` (PU),
`pv3_check` (X3), `wx_check` (PUX), `pux_check` (T), `pvx_check` (TV), with the literals `x2L`, `bf3T`, `x3T`,
`puxL`, `pvxL` (data `PressureInputRow3Data`, `…DataW`, `…DataX`), and it imports M205's final `PressureInputRow3`;
`PressureInputIdentification` uses `q2_input`, `c32_input`, `q3_input` (audited at 990b93e). So every module of
M205's degree-three chain, its final module, its three data modules and Q₂ stay in the default build (on node1911
117-119 s user, 237-241 s wall per file, plus 20-21 s user of data).

**Why the fast route cannot reduce it now.** It replaces none of those checks: it never forms `puxL`, `pvxL` (the
whole `Pu`, `Pv` of the shape of degree 3, which M213's degree-4 Euler correction needs), and its shape of degree 3
and `W` are other tables. Switching `c32_input`, `q3_input` to it would save only M205's final comparison (~1 s) and
add a second degree-three computation (~40 s user standalone, 4 more processes, a data module, controls). It would
also put `PressureFastTC` (3.2 GB anonymous) next to M205's or M213's heavy modules in a 5 GB share.

**Final head (f15dad8).** `lean-pressure` differs from the lane's base only by `QS/Lib/PressureFastKey.lean`
(cheap, reusable, no kernel evaluation); `PressureFast{BF,TC,Row3}`, `QS/Data/PressureFastRow3Data.lean` with its
register row, `gen/pressure_fast_tables.py` and `QS/Tests/PressureFastControls.lean` were removed. They stay at the
tested commit 122ebcb; `swarm/M209/bench/README.md` gives the recipe (worktree at 122ebcb, or restoring the six
files onto a later head: tested on f15dad8, generator `--check` PASS, build PASS, 163 s wall, cgroup peak 3.7 GB).
Benchmarks that run against the head: `FastOne.lean` (one check, ~8 GiB), `FastKeyControls.lean` (keyed Q₂ passes,
bumped jet and doubled scale fail; 12 s user, exit 0), `Mono.lean`, `Coarse*.lean`, `run_variant.sh`.

**Recommendation for a later reduction (needs changes in M205's or M213's files, not done).** A fast provider of
the same inputs: `PressureFastBF` for EU + LO + BF, `W` of `beforeFree d 3` with the keyed free-term coefficient
(`PressureFastTC`) for PU + X3, `W` of the shape by update (`rep_WaddL`) for PUX; T and TV (whole `Pu`, `Pv` of the
shape of degree 3) stay because M213 needs them. On node1911 the replaced stages cost 81.7 s user in 6 processes
(EU 9.3, LO 5.8, BF 8.1, PU 22.2, X3 18.5, PUX 17.8) against about 31 s in 2 processes for FastBF + FastTC plus a
small update: roughly 45-50 s user and 4 process starts (~55 s wall) per build, peaks at or below 4.7 GiB. It needs
`rep_x3` (M213) or the T/TV modules (M205) to take the shape and `W` from the new checks. Until then: keep the
default build as it is.

## 4. Departures from the source

None. The identities are M205's; the fast route reads the same frozen recursion (`coeff_terminal` proves the
single-coefficient formula of the terminal polynomial; `rep_WaddL` proves `W d ⟨N, L + G, T⟩ = W d ⟨N, L, T⟩ +
⟨-τG, DG + sRG, 0⟩` where the coefficients are differentiable, which `Rep` with a nonzero scale gives on open `J`).

## 5. Proposed changes to frozen statements

None.

## 6. What failed or was dropped

- One check for all of row 3 after `beforeFree`: 4.73 GB anonymous, at the 5 GiB cap (workstation).
- TC with the `W` update compared with M205's `wx` literal: 3.93 GB anonymous, cgroup at the cap; replaced by
  the `w3` checkpoint.
- An exact structural comparison (`sameT`) instead of `eqvT`: within noise (23.7 vs 24.3 s user); dropped.
- Transparent huge pages for malloc: no gain.
- Keeping the keyed controls in the package: 11-12 s user for helpers nothing in the package uses; moved to the
  benchmark.

## 7. Observations

- Lemmas worth reusing (`PressureFastKey`): `rep_mulAt` (one coefficient of a product, only the key pairs that land
  there: 5 and 8 pairs for `[·]₀₄`, `[·]₁₃` against 70 for whole tables through degree 4; M213's lazy pieces
  `coeffO i j (mulO …)` are the same idea), `coeff_terminal`/`rep_termAt`, `rep_WaddL` (W after a change of `L`,
  no new derivative of the old component), `rep_eulerLow` (Euler residual from `Pu`, `Pv` one degree lower),
  `Rep.differentiableAt`.
- M213's heaviest checks (`a4`, `b4`, `pvWN`, `pvWL`, 21-29 GB) are whole-table stages (long residual, Jacobian,
  `W` components) at degree 4, not products read at one key, so these helpers do not cut them directly.
- `lake` builds two modules side by side in a 5 GB share: any two heavy degree-three or degree-four checks that do
  not depend on each other can be killed together; a build-order import avoids it (used at 122ebcb).
- Measure inside the package: a non-module scratch file loads complete `.olean` data (file RSS ~3 GB vs 1.3).
- `leanchecker` replay costs about the compile's kernel time (it re-runs every `decide +kernel`).
