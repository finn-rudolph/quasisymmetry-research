Last updated 2026-12-03 13:05 by M138 (Claude Opus 5.5)

# M138 cluster requests

All commands from the root of the orchestrator's checkout of branch `swarm`, in `shell_job.sbatch` (conda env `qs`,
msolve master on PATH); `../out/M138/...` is the lane's output directory. Every job first rebuilds its inputs
(`swarm/M138/cluster/gen.sh`: X69's stage-11 cores mod 65521 by exp60 + core60 `--order lin` + restrict, about 6 min
and 2 GB for the plane, 3 min for the h0 = 0 core) and stops with exit 1 if the raw export's sha256 or a core's
content hash (`swarm/M138/corehash.py`) differs from the workstation's. All runs mod 65521, one prime: these are
measurements for a go/no-go, not statements (CLAIM grade at most). The msolve inputs have no Rabinowitsch guards
(homogeneous eliminations), so no guard weight applies; every msolve run is `-g 2 -l 2 -e k --elim-drl 0` (exact
linear algebra, a non-unit answer is read; drl 0 because on the line (3,5,7) `--elim-drl 2` went over 1.9 GB where
drl 0 finished in 59 s and 1.51 GB). The driver for every job is

    REQ=<name>; OUT=../out/M138/$REQ; mkdir -p $OUT
    sbatch -p mit_preemptable -c <cores> --mem=<mem> -t <time> -J M138-$REQ -o $OUT/slurm.out \
      swarm/ORCH/cluster/shell_job.sbatch M138 "bash swarm/M138/cluster/job.sh $REQ $OUT"

`job.sh` reads the thread count from SLURM_CPUS_PER_TASK and caps msolve at the job's memory less 8 GB and at 42,000 s. Please keep
`$OUT/*.json` (K_D bases, elimination ideals) and send `slurm.out`.

Objects (`swarm/M138/BRIEF.md`): the kappa-homogenised ideal I^h of a core (Kummer weights s1v 3, nr2 2, nr3 4, ni2 3,
ni3 5 for the three-parameter core; level weights for the h0 = 0 core; parameters and kappa 1). Its **pure degree**
is the least D at which (I^h)_D holds a nonzero form in the parameters and kappa. Known: 36 on lines through the
origin of the three-parameter core (X69, exact mod 65521). The dense route to an exact (AX)(i) at stage 11 fits a
1.5 TB node only if the universal degree is 36 (X69 REVIEW verdict 6).

## PLANE36 (priority 1: decides (P)'s no-go)

Resources: 32 cores, 192G, 12 h. Command: the driver with `REQ=PLANE36`.

What: X69's dense probe (M120's `dixon_abcd.c` in probe mode, 32-bit storage, OMP_WAIT_POLICY=ACTIVE), through
`swarm/M138/probe.py` (= `swarm/X69/brief/probe_core.py` plus the output of K_D), on the generic plane
(h0, g0, s0) = (3t+u, 5t+2u, 7t+4u) of the three-parameter core at weighted degree 36, both kappa-parities. Sizes
(`swarm/M138/brief/FIRST_TEST.txt` 4): 227,275 columns, 240,864 rows, 4.5e8 nonzeros in all; per parity a sparse
file of about 5 GB and a dense block of at most 51 GB. Python builds the matrix (expect 15-40 min per parity), then
the elimination (expect under 2 h per parity on 32 cores; the line at D = 36 took 27 s on 4 cores here).
Expected end: `DONE D 36: K_D dimensions by parity {0: a, 1: b}`, then (if a + b > 0) the gcd and factors of K_D's
basis and `products L^a kappa^m in K_D: N; ...`.
- a = b = 0: **D_P >= 37, so the universal degree is >= 37 and the dense route is a no-go** (2.15 TB per parity at
  D = 37 against 1.5 TB nodes).
- a + b > 0: D_P = 36 (it is >= 36 by the lines). Then the `products` line says whether the restriction of a
  certificate form h0^a g0^b s0^c kappa^m lies in K_36 (N > 0) or only other forms do (N = 0). The universal probe at
  D = 36 becomes the remaining test.
- `probe failed`, a kill, or no DONE line: no answer; send the log.
- Every homogenised generator is even in kappa (`swarm/M138/kparity.py`, all four cores), so the kappa-odd block at
  D is kappa times the even block at D - 1. Here the odd block (b) tests K_35 = 0 on this plane (the premise
  D_P >= 36 from the lines); the decisive block is the even one (a).

## PLANE37 (priority 2: the gap)

Resources: 32 cores, 256G, 12 h. The driver with `REQ=PLANE37`. Same at D = 37, the even block only (its odd block
is kappa times PLANE36's even one); 264,823 columns and 307,732 rows over both blocks, dense block at most 76 GB. If PLANE36 has already found forms (a + b > 0), this job is
not needed and may be cancelled. Otherwise: K_37 != 0 gives D_P = 37 (gap 1 from line to plane); K_37 = 0 gives
D_P >= 38 (gap >= 2; M120's (ii-a) gap was 3).

## AFFW (priority 2: second engine for (P))

Resources: 16 cores, 128G, 12 h. The driver with `REQ=AFFW`.
What: `swarm/M138/elim.py` (the brief writer's `elim_probe.py` with `-l 2` named): msolve master `-e 5` on the Kummer
image of I^h restricted to the generic 2-dimensional subspace W: (t, u, kappa) = (m + 3l, 4m - 2l, 5m + 2l), which does
not contain the kappa axis (at kappa = 1 an affine line of the plane not through the origin). 7 variables, input
sha256 79efc962a1d9bf4d... (4.05 MB). Every pure form of the plane restricts to one of W, so D_W <= D_P.
On the workstation it went over 2 GB (all three settings tried).
Expected end: `RESULT ...: elimination ideal in ['m', 'l'] has N basis elements ...` and `PURE DEGREE D_W`.
- D_W >= 37: no-go, by a second engine (independent of the probe's linear algebra).
- D_W <= 36: no decision on (P); the forms of J_W go into the structure (where the plane's bad lines meet W).
- `NO ANSWER` (memory cap, timeout): send the log; the peak memory tells me whether 380G is worth a try.

## HLINE57, HLINE23 (priority 1: lower bound for (H))

Resources: 16 cores, 128G, 12 h each. The driver with `REQ=HLINE57` and `REQ=HLINE23`.
What: elim.py, msolve master `-e 14` on the h0 = 0 core (70 polynomials, 14 unknowns, level weights) restricted to the
lines through the origin (g0, s0) = x (5, 7) and x (2, -3), with kappa: 16 variables. Inputs sha256
b6e71b7c43a23130... and 47e7ffec99925223... (1.56 MB each). Went over 2 GB on the workstation.
Expected end: `PURE DEGREE L` and the elimination ideal J_line (printed up to L + 2; all of it in the json).
- L is a lower bound for D_H, the pure degree of the h0 = 0 core (its plane is its universal problem). The dense
  route on this core fits a 1.5 TB node only up to about D = 35 (1.09 M columns; 1.36 M at 36): **L >= 36 makes (H)
  a no-go**; L <= 35 leaves (H) open and sizes HELIM.

## HAFFW (priority 3)

Resources: 16 cores, 192G, 12 h. The driver with `REQ=HAFFW`. Like AFFW on the h0 = 0 core: W: (g0, s0, kappa) =
(m + 3l, 4m - 2l, 5m + 2l), 16 variables, input sha256 210a9d18bf79d8a0... (5.48 MB). D_W <= D_H: a second lower
bound for (H), from the generic affine line instead of a line through the origin.

## PLANEELIM, HELIM (priority 3: the whole elimination ideal, if msolve can)

Resources: 32 cores, 380G, 12 h each. The driver with `REQ=PLANEELIM` and `REQ=HELIM`.
PLANEELIM: msolve `-e 5` on the whole plane (8 variables, input e675cda28206ff9c..., 12.5 MB): J_plane, hence D_P and
every generator. HELIM: msolve `-e 14` on the whole h0 = 0 core (17 variables, input 3a881926079c608f..., 7.9 MB):
J_H, hence D_H. Cost unknown: the homogenised plane has as many variables as W11ALL's affine system (161 GiB to [1]).
msolve's timeout inside is 42,000 s (11.7 h), so no checkpointing is needed. A memory kill or timeout is a measurement
too (unfinished, not a result): send the log with the peak and the last degree msolve reached.

## HLPROBE (priority 2: (H)'s line degree by the dense probe, second engine for HLINE57)

Added 13:25. Resources: 32 cores, 380G, 24 h. The driver with `REQ=HLPROBE`.
What: the h0 = 0 core restricted to the line (g0, s0) = x (5, 7) (X69's restrict.py, content hash 23d9c529..), then
probe.py on the even kappa block at D = 27, 28, .., 40 until K_D != 0 (the odd block at D is kappa times the even
block at D - 1; see PLANE36). Already known on the workstation: K_D = 0 for D <= 26, both blocks
(`swarm/M138/runs/h0line57_probe_D18_26.txt`). Even-block dense sizes (32-bit): D 28 3.1 GB, 30 8.7 GB, 32 23.5 GB;
about x1.65 per degree, so about 175 GB at D = 36; the loop stops when the next block would exceed the job's memory
less 48 GB (about D = 37). A restart skips the degrees already done.
Expected end: `HLPROBE: LINE DEGREE L` (then the K_L basis and its gcd/factors in `HL_D<L>.log`, the basis in
`HL_K<L>.json`), or `HLPROBE: stopped at D d` (no form below d: L >= d).
- L as in HLINE57: a lower bound for D_H; L >= 36 makes (H) a no-go for the dense route.

## WSCAN (priority 3: does the route's fit depend on the weights?)

Added 13:50. Resources: 16 cores, 64G, 8 h. The driver with `REQ=WSCAN`.
What: the line (3,5,7) of the three-parameter core (restrict.py, content hash a787efd4..), its elimination ideal by
elim.py under ten weightings of (s1v, nr2, nr3, ni2, ni3) (parameters and kappa 1): the Kummer weights 3,2,4,3,5 as
the control (expected line degree 36, 59 s), then 1,1,1,1,1; 2,1,3,2,5; 2,1,3,2,4; 1,1,2,1,2; 2,2,2,2,2; 4,3,5,4,6;
3,3,3,3,3; 5,3,7,5,9; 6,4,8,6,10. For each: the line degree L(w) and the exact sizes of the universal core's
kappa-even block at L(w) .. L(w) + 3 under the same weights (`sizes_even.py`). On the workstation every non-Kummer
weighting went over 1.8 GB (18-125 s).
Expected: ten lines `WSCAN w=..: BASIS .. | line degree L`, each followed by four `D .. even block: ..` lines.
- A weighting whose universal even block at L(w) is far below the Kummer one at 36 (1.58 TB before the triangular
  part) would reopen the dense route under that weighting (its plane then needs a probe). If none is, the no-go
  (if PLANE36 says so) does not hinge on the weights.

## 3 Dec 13:55: PLANE37's answer, cancellations, PLANESEQ

PLANE37 (31490098): K_37 = 0 in both kappa-blocks, mod 65521. Its odd block (135,374 rows, 122,414 columns, 361
targets) is exactly kappa times PLANE36's even block at D = 36 (`runs/sizes_even.txt`: the plane's even block at 36
has 122,414 columns and 135,374 rows), so K_36 = 0 (even) is read directly; and a nonzero pure form phi at any
D <= 37 would give t^(37-D) phi != 0 in K_37. Hence **D_P >= 38**, the universal degree is >= 38, and the universal
even block there has 1.07 M columns and 0.95 M rows (3.8 TB at 32 bits): **(P) is a no-go for the dense route.**

Please cancel: **PLANE36** (31490094; fully contained in PLANE37), **PLANEELIM** (31490106; PLANESEQ measures D_P
directly, and an 8-variable elimination is likely over 380G), **HELIM** (31490107; decide after HLINE).
Still needed: HLINE57, HLINE23, HAFFW, HLPROBE ((H): an exact certificate on h0 = 0 alone would be worth having even
with (P) closed), AFFW (a second engine: D_W >= 38 would confirm the no-go independently), WSCAN.

### PLANESEQ (priority 2: the line-to-plane gap, M120's open question 2)

Resources: 32 cores, 380G, 12 h. The driver with `REQ=PLANESEQ` (job.sh at or after this commit).
The plane's even block at D = 38, 39, .. (the odd block at D is kappa times the even one at D - 1, already zero),
stopping at the first K_D != 0, or when the next block exceeds the job's memory less 48 GB. Sizes (even block, before
the triangular part): D 38 165,143 columns x 217,841 rows (134 GB bound; PLANE37's real block was 72 GB against a
91 GB bound), D 39 190,901 x 273,412 (194 GB), D 40 220,029 x 340,940 (279 GB). PLANE37's even block took 14 min.
Expected end: `PLANESEQ: PLANE DEGREE D_P` with the gcd/factors of K_D and the `products` line (restrictions of
h0^a g0^b s0^c kappa^m in K_D), or `PLANESEQ: stopped at D d` (D_P >= d).
Meaning: the line-to-plane gap D_P - 36 (M120's (ii-a) gap was 3). Measurement only; no route depends on it now.

## 3 Dec 14:30: AFFW and HLPROBE read; HPROBESEQ

- AFFW (31490097): PURE DEGREE D_W = 37 on the plane's generic affine line W (msolve elimination, 49.6 s, 2.97 GB;
  23 basis elements, 21 at degree 37). Since D_W <= D_P, this confirms **D_P >= 37 by a second engine** (elimination
  instead of the dense probe): the universal degree is >= 37 either way, and at 37 the universal even block is
  already 2.5 TB. The dense probes give D_P >= 38.
- HLPROBE (31491651): **line degree 30** on the h0 = 0 core's line (g0, s0) = x (5, 7); K_30 = t^14 k^6 (t^2, k^2)^5
  (six monomials t^14 k^16 .. t^24 k^6; no form with kappa power < 6 at 30). So D_H >= 30 (if the line is generic;
  HLINE23 checks a second line). At 30 the h0 core's even block is 190,189 columns x 286,350 rows: (H) is open and
  measurable.

### HPROBESEQ (priority 1: decides (H))

Resources: 32 cores, 1000G, 48 h. The driver with `REQ=HPROBESEQ` (job.sh at or after this commit).
What: the dense probe on the whole h0 = 0 core (two parameters t = g0, u = s0: its plane is its universal problem),
even kappa block, D = 30, 31, .., stopping at the first K_D != 0 or when the next block exceeds the job's memory less
88 GB. A restart skips degrees already done. Sizes of the even block (exact counts; the dense block is smaller by the
triangular part, about 10 %): D 30 190,189 columns x 286,350 rows (1.2e8 nonzeros; dense about 0.17 TB at 32 bits),
31 241,805 x 388,502 (about 0.3 TB), 32 306,109 x 523,326 (about 0.5 TB), 33 385,882 x 700,367 (about 0.9 TB);
34 (about 1.5 TB) will not fit. Time: PLANE37's 155 k x 125 k block took 7 min on 32 cores; expect about 25 min at
30, 1 h at 31, 3 h at 32, 6 h at 33, plus 10-30 min of Python per degree.
Expected end: `HPROBESEQ: PURE DEGREE D_H = D` followed by the log's `RESULT` line, whose list `pure monomials in
I_D: ..` are exactly the certificate targets g0^a s0^b kappa^m (none listed = only non-monomial forms), the gcd and
factors of K_D; or `HPROBESEQ: stopped at D d` (D_H >= d).
- D_H <= 33 with a monomial in K_D: **(H) is a go**: an exact certificate on h0 = 0 at that degree (LU of the rank
  part; the plane's rank was 40 % of the columns at D 37), the next job.
- No form up to 33: D_H >= 34, and (H) is beyond the probe as built (a rank-aware probe would be needed).

Also, if convenient: please copy AFFW's small result file `../out/M138/AFFW/AFFW/core_plane_W1.3.4.m2.5.2_e5_drl0.json`
(the elimination ideal with coefficients) into `rounds/R15/cluster_out/M138_AFFW/`: its degree-17 saturation gives
the multiplicities of the bad lines h0, g0, s0 = 0 on the plane.

14:40 addition to HPROBESEQ: please submit it from a checkout at or after 9677a60 (if not yet submitted): job.sh then
also writes the probe's pivot columns (`HS_cols_D<D>_p0.txt`, the input of maccert's `--cols`), so that a "go" can go
straight to the certificate. Please keep those files and the `HS_K<D>.json` files. If it was already submitted from
1f4fc9c, it runs unchanged (no pivot files) and the certificate job will rebuild them.

### For a "go" on (H) (not a request yet): CERTH
The exact h0 = 0 core exists with the same twelve pivots: `swarm/M138/core60q.py` (core60's elimination in
fmpq_mpoly) on raw_L11_0ss.json (f33e0798..) gives 70 integer polynomials, coefficients <= 69 bits, 267,716 terms,
equal to core60's core mod 65521 up to per-polynomial scalars (20 s, under 1 GB; `swarm/M138/runs/core_h0_exact.txt`).
`swarm/M138/maccert_core.py` runs M120's maccert.py (pivot columns, Dixon lifting with dixon_abcd.c, exact check on
all columns, certificate file) on that exact core (tested on a toy). The certificate job would be:
`python swarm/M138/core60q.py RAW 65521 - t u core_h0_exact.pkl --order lin --check core_h0_65521.pkl` then
`python swarm/M138/maccert_core.py core_h0_exact.pkl D_H "t^a*u^b*k^m" OUT --solver abcd --threads 32 --cols HS_cols_D<D_H>_p0.txt`.
