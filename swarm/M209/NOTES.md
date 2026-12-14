STATUS 10:42 | now: resumed; head trimmed (f15dad8: only PressureFastKey stays in lean-pressure; fast BF/TC/Row3+data+generator+controls in history at 122ebcb), check.sh PASS | since last: fastcmp/fastone read (node1911 same-node: fast 54 s user vs split 117-119, mono 90-94, fastone 39), M213 audit (rep_x3 uses all 9 M205 stages) | next: verify restore recipe + bench at head, result.md

## RESUME HERE (paused 09:27 for `fastcmp` 33061534-38 and `fastone` 33061750-52, node2318)
- Lean work is complete and committed (cc4fb5c, 122ebcb); check.sh PASS at 122ebcb. result.md is written with the
  fast-route cluster numbers marked **pending**.
- When the results arrive (ORCH posts to swarm/M209/scratch/fastcmp, scratch/fastone, or rounds/R24/cluster_out):
  aggregate with the awk one-liner used for mem2/paired (sum wall/user/sys, max RSS/anon per directory; rounds r1, r2),
  check `host_*.txt` (one node, same CPU model).
- What each answer changes:
  - fast < split, coarse in user and wall on the node (expected ~0.5x split user): confirms the replacement
    recommendation; fill the numbers into result.md "Measurements" and "When does more memory...".
  - fast ≈ or < mono (16.7 GB) in wall: the better algorithm beats more memory; state it as the main answer.
  - fastone < fast: more memory also buys speed for the fast route (fewer imports, no literal compares) -> recommend
    fastone-style single check where ≥ 16 GB is available (cluster), keep the 2-check route for 5 GB workstations.
    fastone ≥ fast: the 2-check split is the better use of memory.
  - fast at 4 G slower than at 5/32 G: page-cache reclaim (cap effect); killed: resident need > 4 GB (TC 4.06 GB RSS).
- Then: update result.md (remove "PAUSED"/"pending"), check.sh on the last commit, sync, return.

## Setup facts
- Cap: the agent runs inside a cgroup scope of swarm.slice, memory.max = 5 GiB, memory.swap.max = 0 (resident
  memory + page cache, not address space). `ulimit -v` unlimited. swarm/sw lean-pressure has no user bus here,
  so it runs inside this scope (SW_MEM_GB does not apply). Cores 2-3 (affinity mask 0xc), pass SW_CORES=2-3.
- Local Mono run (unsplit, expected > 5 GiB) was refused by the permission system: unsplit/coarse only on the cluster.

## Measurements (workstation, 5 GiB cgroup, 2 cores; `lake lean` per file, imports built)
- `bench/baseline_m205.log`: Q2 7.6 s; Row3 X2 10.1, EU 13.4, LO 9.8, BF 11.2, PU 32.2, X3 30.5, PUX 28.0, T 25.9,
  TV 16.6, final 4.8 s. Row-3 total 183 s wall (139 s user, 44 s sys). Peak RSS 1.7-4.6 GB.
- `bench/memory.log`: PU stage peak RssAnon 3.85 GB + RssFile 1.25 GB (mapped .olean), VmSize 16-24 GB; the cgroup
  charge reaches the 5 GiB cap (page cache reclaimed). glibc.malloc.hugetlb=1: no gain (35 s vs 31.5 s).
- `bench/micro.log` (PU stage parts, import baseline ~4.5 s): sources 0, bf3T assembly 0, D of bf3 (3 tables) ~6 s,
  W(bf3) ~13 s / 1.8 GB anon, Pu(bf3) ~27 s / 3.5 GB anon, eqvO pu3L pu3L ~3 s.
  W(bf3) is recomputed in the X3 stage (Pv): ~13 s duplicated.
- Data modules (export): 6-7 s, 1.1 GB each (`bench/local_data/summary_data.txt`).
- Kernel hash pitfall (M173): codes' low 64 bits = digits of vars 0-7; distinct codes per low-64 value: mean 2-5,
  max 9-103 per table (`$TMPDIR/hashstat.py` idea) -> mild, not the main cost.

## Cost model (Python mirror, `costmodel.py` idea): term-multiplications per stage
X2 16k, EU 20k, LO 11k, BF 12k, PU 43k (W 19k + dot 24k), X3 35k, PUX(W) 26k, T 28k, TV 16k; derivatives
|p| x 24 rate terms: W(bf3) 48k, W(x3) 64k. In W.Xu almost all work lands at degree 3.

## Ideas for PressureFast (ranked)
1. Euler correction of bf3 from Pu, Pv at degree 2 (shiftU/shiftV), not degree 3: degree-3 parts of Pu(X2) wasted.
2. W(bf3) shared by Pu and Pv (one check, or a W literal).
3. Only needed keys: terminal(bf3) used only at (1,1) (free term) [and (0,2) for C32]; terminal(shape3) at (0,2), (2,0).
4. Math: last pivot adds f u^3 to L; dPu, dPv divisible by u^2 -> [v^2] of terminal unchanged: C32 from bf3.

## Fast route (commit cc4fb5c), workstation, `bench/local_fast/summary_fast.txt`
- Files: X2 (M205, shared) 17.3 s wall / 7.4 user; FastKey 4.1 / 4.0 (lemmas only); FastBF 16.5 / 13.8, anon 2.17 GB;
  FastTC 25.9 / 21.2, anon 3.24 GB, RSS 4.06 GB (largest single kernel cost); FastRow3 33.2 / 18.4, anon 2.42 GB.
  Total 97 s wall, 65 s user, 17 s sys. Data module (export) 13.8 s wall / 9.0 user, 0.95 GB.
  M205 split on the same machine: 183 s wall, 139 s user, peak 4.6 GB RSS (3.85 GB anon, at the cap).
- Design: FastBF = EU+LO+BF in one check (Euler residual from Pu, Pv through degree 2: `eulerLowO`);
  FastTC = W(beforeFree 3) against literal w3 (eqvT) + [Pu]12, [Pv]21 only -> [uv] terminal coefficient (eqvO tc3);
  FastRow3 = free term, shape 3, W(shape 3) = w3 + update by G = free*u^3 (`rep_WaddL`, no new derivative of L),
  [Pu]03, [Pv]12, [Pu]21, [Pv]30 only, both finalChecks.
- Tried and dropped: one check for TC+W-update+compare to M205's wx (31 s, 3.93 GB anon, cgroup at the cap);
  FastRow3 recomputing W(x3) (33 s, 3.83 GB anon, at cap); exact structural comparison `sameT` instead of eqvT
  (literal in the kernel's normal form): 23.7 s vs 24.3 s user, within noise -> not worth a module. Cost of the
  W-literal comparison is mostly forcing the keys of W that the single coefficients never need (~7 s user).
- Axioms of c32_input_fast, q3_input_fast: propext, Classical.choice, Quot.sound.
- Scratch non-module files load full .olean data (file RSS ~3 GB): measure inside the package only.

## Cluster (ORCH runs `mem2`, `scratch/mem2`; GNU time; memory.current unavailable there)
| run | node | sum wall | sum user | sum sys | peak RSS | peak anon |
|---|---|---|---|---|---|---|
| split 4G | node1365 | 448 | 198 | 43 | 3.77 | 3.71 |
| split 5G | node1366 | 403 | 228 | 25 | 4.43 | 3.69 |
| split 12G | node1383 | 436 | 177 | 17 | 5.02 | 3.70 |
| split 16G | node1363 | 426 | 208 | 20 | 5.03 | 3.70 |
| split 16G r | node1900 | 335 | 151 | 17 | 5.03 | 3.70 |
| split 32G | node1709 | 246 | 110 | 14 | 5.04 | 3.72 |
| split 64G | node1904 | 275 | 119 | 15 | 5.03 | 3.70 |
| coarse 16G | node1366 | 237 | 184 | 12 | 7.99 | 6.67 |
| coarse 32G | node1908 | 146 | 94 | 7 | 8.00 | 6.67 |
| coarse 64G | node1909 | 186 | 101 | 8 | 8.00 | 6.67 |
| mono 16G | node1460 | 259 | 204 | 13 | 15.71 | 15.42 |
| mono 32G | node1394 | 234 | 182 | 10 | 16.66 | 15.41 |
| mono 32G r | node1908 | 138 | 91 | 4 | 16.68 | 15.42 |
| mono 64G | node1913 | 145 | 90 | 4 | 16.67 | 15.41 |
- Node class dominates (2x in user). Cap only: split anon is 3.7 GB at every cap; at 4 G the RSS is held to 3.77 GB
  (file pages reclaimed) and sys time doubles (43 s vs 14-25 s). Above ~6 G no further effect visible.
- Algorithm: mono (1 check) needs 15.4 GB anon; on the fast class 90 s user / 138-145 s wall vs split 110-151 user /
  246-335 wall: more memory buys speed only through fewer checks (per-module import, recomputation, literal I/O).
- Cluster wall >> user: per-file startup/olean loading dominates there (X2 wall 50-59 s at user 6-14 s).
