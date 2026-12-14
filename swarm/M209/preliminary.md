# M209 result: time and memory of the degree-three input checks (C₃₂, Q₃)

**State: PAUSED for the cluster requests `fastcmp` and `fastone` (the fast route on the node of the matched
comparison). Everything below that is not marked pending has finished.**

## Statements

| statement | file | status |
|---|---|---|
| `QS.PressureInput.c32_input_fast` (same statement as M205's `c32_input`) | `lean-pressure/QS/Lib/PressureFastRow3.lean` | **proved**, no `sorry`; axioms `propext`, `Classical.choice`, `Quot.sound` |
| `QS.PressureInput.q3_input_fast` (same statement as M205's `q3_input`) | same | **proved**, same axioms |
| keyed-coefficient library: `rep_mulAt`, `rep_PuAtOf`, `rep_PvAtOf`, `coeff_terminal`, `rep_termAt`, `rep_freeAt`, `rep_advAt`, `rep_eulerLow`, `rep_bf_splitE`, `Rep.differentiableAt`, `rep_WaddL` | `lean-pressure/QS/Lib/PressureFastKey.lean` | proved |
| `rep_fastBF3`, `rep_w3L`, `rep_tcL`, `rep_fastX3`, `rep_fastWX`, `rep_fastC32`, `rep_fastQ3` | `PressureFast{BF,TC,Row3}.lean` | proved |
| `c32_fastone`, `q3_fastone` (benchmark, not in the package): the fast route in one kernel check, no literal | `swarm/M209/bench/lean/FastOne.lean` | glue proved with the check as a hypothesis (compiled, exit 0); the evaluation `one_check` **pending** (cluster `fastone`) |
| `c32_mono`, `q3_mono` (benchmark): M205's algorithm unsplit | `swarm/M209/bench/lean/Mono.lean` | compiled on the cluster (ORCH runs `mem2`, `paired`: exit 0, 16.7 GB) |

No GAP. No new `sorry`. No change to frozen statements proposed. No departure from the source: the identities are
M205's; the route reads the same frozen recursion (`coeff_terminal` proves the single-coefficient formula of the
terminal polynomial; `rep_WaddL` proves `W d ⟨N, L + G, T⟩ = W d ⟨N, L, T⟩ + ⟨-τ G, D G + s R G, 0⟩` where the
coefficients are differentiable, which `Rep` with a nonzero scale gives on the open `J`).

## The fast route (what changed in the algorithm)

M205 checks row 3 in nine heavy modules at literal checkpoints (X2, EU, LO, BF, PU, X3, PUX, T, TV, then the final
module), forming `Pu`, `Pv` of `beforeFree d 3` and of the shape of degree 3 as whole tables, and `W` three times.
M209 (after M205's X2):
1. `PressureFastBF`: the three corrections of `beforeFree d 3` in one check; the Euler residual's cubic part from
   `Pu`, `Pv` of the shape of degree 2 **through degree 2** (`eulerLowO`: `euler = u Pu + v Pv`).
2. `PressureFastTC`: `W` of `beforeFree d 3` once, compared with a literal `w3`; then only `[Pu]₁₂`, `[Pv]₂₁`, which
   give the coefficient `u v` of the terminal polynomial (the input of the free term), compared with `tc3`.
3. `PressureFastRow3`: the free term and the shape of degree 3; `W` of that shape **by update** from `w3` (the pivot
   adds `free · u³` to `L`, so `W` changes by `⟨-τG, DG + sRG, 0⟩`; no derivative of the old `L` again); only
   `[Pu]₀₃`, `[Pv]₁₂`, `[Pu]₂₁`, `[Pv]₃₀`, which give `[v²]` and `[u²]` of the terminal polynomial; both final checks.
Generator `lean-pressure/gen/pressure_fast_tables.py` (M205's mirror imported unchanged; `--check`: the pilot
passes Q₂, C₃₂, Q₃ from single coefficients, `[uv]` of the terminal polynomial of the shape of degree 3 is zero,
`I₂ → 2 I₂` breaks all three, a checkpoint changed by one is not equivalent). Data
`QS/Data/PressureFastRow3Data.lean` (745 kB, registered in `STATEMENTS.md`, sha256 `af66c6c6…cc4a1`). Lean controls
`QS/Tests/PressureFastControls.lean` (keyed Q₂ passes; a bumped jet and a doubled scale fail; row-3 C₃₂ with scale 48
fails; `#guard_msgs`).

## Measurements

Workstation: 5 GiB cgroup (`memory.max`, swap 0; it counts page cache, including mapped `.olean`), cores 2-3,
other lanes active (load 5-6), `lake env lean` per file with imports built (`swarm/M209/bench/`).

| | M205 split | M209 fast |
|---|---|---|
| files (heavy checks) | 10 (9) | 5: X2 (shared), Key (lemmas), BF, TC, Row3 (3) |
| sum of wall / user / sys per file | 183 / 139 / 44 s (`baseline_m205.log`) | 97 / 65 / 17 s (`local_fast/summary_fast.txt`) |
| peak RSS (anon) | 4.6 GB (3.85 GB) in PU; cgroup charge at the cap (reclaim) | 4.06 GB (3.24 GB) in TC; cgroup 4.7 GB |
| largest single check (file) | PU 32 s wall; X3 30 s, PUX 28 s | TC 26 s wall / 21 s user; Row3 33 s wall / 18 s user, BF 16 / 14 |
| generation | 1.4 s (M205 mirror) | 1.4 s (`--check --emit`, both) |
| export (data modules) | 3 modules, 19.7 s wall, ~1.1 GB each | `PressureFastRow3Data` 13.8 s wall / 9.0 user, 0.95 GB; plus M205's `PressureInputRow3Data` (x2, tt, a3, b3) 7.4 s |
| replay (`leanchecker`, per module, `fast.log`, `replay_m205.log`) | 154 s user, 401 s wall (loaded), RSS ≤ 4.8 GB | 61 s user (with X2), 122 s wall |
| fresh `lake build QS` of both chains in one 5 GiB share (2 modules side by side) | chain 219 s (+ data 43 s) | chain 122 s incl. controls 24 s (+ data 14 s); whole build 374 s wall, cgroup peak 4194 MB, exit 0 |
| `check.sh` | | PASS at 122ebcb (42 s wall, built) |

Cluster (ORCH's runs `mem2` and `paired`, GNU time; `memory.current` not available there):
- Same node (node1802, 32 GiB, two passes in opposite order): split 241-266 s wall / 131-137 s user, peak RSS
  5.03 GB (anon 3.71); coarse (3 checks, M205's literals) 154-158 / 107-111 s, 8.0 GB (6.67); mono (1 check, no
  literal) 122-124 / 107-110 s, 16.75 GB (15.42). Pass-to-pass variation ≤ 10%.
- Across nodes the same run varies 2× in user time (mono 91 s on node19xx, 182-204 s on node13xx/14xx): only same-node
  comparisons are valid.
- fast on that basis: **pending** (`fastcmp`, node2318: two rounds of fast, split, coarse, mono, data at 32 GiB; fast
  and split at 4 and 5 GiB). One-check fast route: **pending** (`fastone`, 16 and 32 GiB).

## When does more memory make the check faster?

- **Cap alone (same algorithm):** no. M205's split needs 3.7 GB anonymous memory at every cap from 4 to 64 GB; above
  ~6 GB nothing changes; at 4 GB the resident set is held at 3.77 GB by reclaiming the mapped `.olean` pages and the
  system time doubles (43 s vs 14-25 s), with no kill. The workstation's 5 GiB share behaves the same (cgroup charge at
  the cap in PU, page cache reclaimed).
- **More memory for a coarser decomposition:** yes, through fewer processes and checkpoints, not faster kernel work.
  On one node coarse (8 GB) and mono (16.7 GB) are 1.6× and 2.0× faster in wall than the split, but only 1.2× in user
  time: the saving is ten process starts that each map ~1.4 GB of `.olean` (10-30 s wall each on the cluster), literal
  comparisons and recomputation (`W` of `beforeFree d 3` formed twice).
- **A better algorithm at the same memory** gains more: the fast route halves the user time locally (65 s vs 139 s)
  with a lower peak (4.06 GB vs 4.6 GB RSS), in three heavy checks.
- **Resident memory vs address space:** Lean's VmSize is 11-48 GB at a resident 1.9-16.7 GB (every imported `.olean`
  is mapped). An address-space limit (`ulimit -v`) would stop it far below its need; the cap must be a cgroup limit
  (`memory.max`, Slurm `--mem`). The local cgroup counts page cache: a charge at the cap means reclaim, not a kill.

## Integration recommendation

1. In `QS/Lib/PressureInputIdentification.lean` (M205): import `QS.Lib.PressureFastRow3` instead of
   `QS.Lib.PressureInputRow3` and use `c32_input_fast`, `q3_input_fast` (identical statements) at line 37.
2. Then M205's `PressureInputRow3{EU,LO,BF,PU,X3,PUX,T,TV}`, `PressureInputRow3` and the data
   `PressureInputRow3Data{W,X}` are unused and can go (keep `PressureInputRow3X2` and `PressureInputRow3Data`: the fast
   route uses `x2L`, `tt`, `a3`, `b3`); drop the build-order import in `PressureFastBF` and the two register rows.
3. If M205's chain stays for comparison, keep the build-order import (`PressureFastBF` imports
   `QS.Lib.PressureInputRow3`): `swarm/sw lean-pressure` runs two modules side by side in a 5 GB share, and
   `PressureFastTC` (3.2 GB anon) next to `PressureInputRow3PU` (3.9 GB) would be killed.
Tests that support it: `check.sh` PASS; the fresh build of both chains in one 5 GiB share (peak 4.19 GB); the
controls; the axioms; the generator `--check`; same-node cluster timing (pending `fastcmp`).

## Degree four (C₄₃; M213 works on it)

- Reusable as is (generic in degree and key, need only `InsOk` at the degree, i.e. M213's `pilotIns_ok` at 4):
  `rep_mulAt`, `rep_PuAtOf`, `rep_PvAtOf` (any `i + j ≤ n`), `coeff_terminal` (`i + j + 1 = m`), `rep_termAt`,
  `rep_freeAt`, `rep_advAt` (any `m ≥ 2`), `rep_eulerLow` (any `n`), `rep_bf_splitE`, `rep_WaddL`.
- `C₄₃ = [v³]` of the terminal polynomial of the shape of degree 4: `coeff_terminal` with `m = 4, i = 0, j = 3`
  gives `5 [v³] = [Pv]₁₃ − 4 [Pu]₀₄`: two keyed coefficients (5 and 8 key pairs per product, against 70 key pairs for
  whole tables through degree 4). The referee's shortcut (the same two entries of `F = beforeFree d 4 (shape d 3)`)
  needs a divisibility lemma; with `rep_WaddL` one can instead update `W` of `F` to `W` of the shape by `G = free · u⁴`
  (the free term from `[Pu]₂₂`, `[Pv]₃₁` of `F`), with no new lemma and two more keyed coefficients.
- What does not carry over: `beforeFree d 4 (shape d 3)` needs whole tables of `Pu`, `Pv` of the shape of degree 3
  through degree 3 (the Euler correction at degree 4, via `eulerLowO 3`) and the long residual at degree 4; at
  degree 3 the fast route needed only four coefficients of them. The `W` of the shape of degree 3 (`fastWX`, by
  update) is reusable there. Expect per-check memory above 5 GB at degree 4: use the cluster, or one literal
  checkpoint per heavy table as here.

## What failed or was dropped (exact scope)

- One check for all of row 3 after `beforeFree` (W, tc, update, four coefficients): 4.73 GB anon, at the 5 GiB cap.
- TC with the `W` update compared with M205's literal `wx`: 31 s, 3.93 GB anon, cgroup at the cap; replaced by the
  `w3` checkpoint (TC 3.24 GB, Row3 2.42 GB).
- Row3 recomputing `W` of the shape: 33 s, 3.83 GB anon; replaced by the update.
- An exact structural comparison with the literal (`sameT`, the literal in the kernel's normal form) instead of
  `eqvT`: 23.7 s vs 24.3 s user, within noise; dropped (the cost is forcing `W` at the keys the coefficients never
  need, not the comparison).
- Transparent huge pages for malloc (`glibc.malloc.hugetlb=1`): no gain (35.3 s vs 31.5 s).

## Observations

- Lake's side-by-side builds are a memory hazard for any heavy module that branches off M205's chain (also M213's
  quartic modules): two heavy row-3 checks together exceed a 5 GB share. A build-order import avoids it.
- A non-module scratch file loads the complete `.olean` data (file RSS ~3 GB instead of 1.2 GB): measure inside the
  package.
- `leanchecker` replay costs about the compile's kernel time (it re-runs every `decide +kernel`).
- Kernel hash collisions of packed monomial codes (M173's pitfall) are mild here (mean bucket 2-5).
