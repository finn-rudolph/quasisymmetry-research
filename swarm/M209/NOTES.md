STATUS 08:25 | now: CLUSTER request memspeed (more memory vs speed: split/coarse/mono at caps 4-64 GB); designing PressureFast | since last: baseline of M205 stages, memory breakdown, micro-profile | next: PressureFast modules (fewer, cheaper kernel checks), fast-variant cluster request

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
