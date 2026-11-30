Last updated 2026-11-30 02:50 by M123 (Claude Opus 5.5)

# M123 cluster requests

All commands run from the repository root of a checkout of branch `swarm` at a commit that contains this file, in
the conda env `qs` (python-flint, Singular on PATH; msolve master on PATH via `shell_job.sbatch`).

Background (`swarm/M123/NOTES.md`, items 1 and 4). M119's ten stage-10 residual numerators are the slice eps = 1 of
quasi-homogeneous polynomials P^_i(w; h, g, s, eps) (weights 5,4,3,3,2 on the jets A,B,C,Y,Z; 1 on h, g, s; 2 on
eps). So J_10 at a chart point (h, g, s) is the zero set at (lam h, lam g, lam s, lam^2) for any lam != 0. The chart
h = 1, (h, g, s, eps) = (1, a, b, c), covers every chart point with h != 0 (a = g/h, b = s/h, c = 1/h^2), and the
parameters enter there with low degree (a, b <= 14, c <= 9; h has degree up to 24). On a ray (the eps-line, one
parameter of degree <= 9) msolve decides the system in 1.4 s; on the line (1, g, 1) in 44 s and 1.3 GB; the plane
h = 1 (two parameters) and a general line ran out of 3-4 GB on the workstation.

## FAMILIES

Priority: high for chart_h1 (if [1]: (AX)(i) at stage 10 for EVERY (h0, g0, s0) with h0 g0 s0 != 0, mod p; M119's
open question 1); medium for the two planes. Mod p only (CLAIM level); an exact certificate would follow separately.

Generator (about 1 min, < 1 GB; regenerates M119's residuals with `swarm/M119/review/gen_full.py` and checks their
sha256 f75c7748..., then writes the msolve inputs with the guards at weight 1 and at weight 4, linted):

```bash
mkdir -p ../out/M123/FAMILIES && bash swarm/M123/lane/gen_cluster.sh ../out/M123/FAMILIES/in 65521 && bash swarm/M123/lane/gen_cluster.sh ../out/M123/FAMILIES/in 65519
```

Expected input hashes (workstation, 30 Nov; guard weight 4):
- `chart_h1_p65521_zg4.ms` 8dd282c014a1a34569e57aa229ce22425d2e4c2ce94a899e933107831f25517a
- `cone_hs_p65521_zg4.ms` cec7636e72cd9e4fb9e09bc3d7970d6ab499b2b5fdd53f7c74a39ce652a892ec
- `plane1gs_p65521_zg4.ms` 507371ee1ccf4c28213654fd01b5861f713267c50592f0fab95da2017150c046
(the 65519 inputs: printed by the generator).

Then one msolve job per input (expected answer [1]):

```bash
qslib/cluster/gen_solve.sh -g "bash swarm/M123/lane/gen_cluster.sh ../out/M123/FAMILIES/in 65521" -t 170000 -l 44 -o ../out/M123/FAMILIES/chart_h1_p65521 -- ../out/M123/FAMILIES/in/chart_h1_p65521_zg4.ms
```

and the same with `chart_h1_p65519`, `plane1gs_p65521`, `cone_hs_p65521` in place of `chart_h1_p65521` (input and
output names). Resources: 32 cores, 380 GB, 48 h each, `mit_preemptable` (chart_h1 may want more memory: if a node
has 1 TB, give it 1 TB). Four jobs: chart_h1 at both primes, the two planes at 65521.

Families (all with guards: a Rabinowitsch row z * G - 1 per guard G, at weight 4):
- `chart_h1`: (h, g, s, eps) = (1, a, b, c), guards a, b, c: every chart point with h0 g0 s0 != 0 (and h0 != 0).
- `plane1gs`: (1, a, b, 1), guards a, b: the plane h0 = 1 (the brief's example).
- `cone_hs`: (1, a, 1, c), guards a, c: the plane h0 = s0 through the origin.

Reading:
- `[1]`: modulo that prime, the ten numerators have no common zero with the family's guards non-zero: (AX)(i) at
  stage 10 on the whole family, complex jets included, relative to M119's presentation. CLAIM (mod p); two primes for
  chart_h1. Please send me the time, peak memory and the F4 profile line count (the log).
- any other basis under `-l 44`: not sound, no conclusion (rerun with `-l 2` if it matters).
- timeout or out of memory: no answer, not a result; tell me the peak memory and the last F4 degree in the log.

Guard weight: g = 4 by the default rule (two or more symbolic parameters). No line check was run: the calibration
lines of these families (general lines in (a, b, c)) already exceed the workstation's 4 GB (a general line of the
chart eps = 1 ran out of 4 GB). If you prefer a check first: `python -m qslib.calibrate <input> --par a,b,c --linalg 44
--print-cluster --lane M123 --cores 16 --mem 128 --hours 6`.

## LINES

Priority: high for `1g1` (closes M119's PARAMETER_LINE: stage 10 on the whole line (1, g0, 1), exact) and `1m2s`
(makes the graph's CLAIM fact [0ffe66e9] exact); then `36s`, `3m12s` ([7773d0ac]), `3g2`, `3m7s` ([1de2d8ff]);
lowest for the h-line `hm72` and the general lines `M60gen` ([1de2d8ff]) and `lineA` (a random line through
D_ell), which are the price measurement for general lines (they may not finish). Exact: a certificate checked by
two programs inside the job.

What it does (`lane/auto_cert.sh` -> `lane/affcert.py`, `lane/certcheck.py`; M120's `dixon_abcd.c` for the
probe, `lane/dixon_wide.c` for the solve when the coefficients have 78 bits or more): on the line, the ten
stage-10 numerators are polynomials in the jets w = (A, B, C, Y, Z) and the line parameter t; their factors that
are guard polynomials (h, g, s restricted to the line; NOTES item 7) are divided out, which is legitimate off the
guards. Weights (8,6,4,4,2) on w and 1 on t (half weight for t: NOTES item 11). For D = DMIN, DMIN+1, ..: the
Macaulay matrix of all m * F_j of weighted degree <= D with the columns t^0..t^30 last; a probe mod 2^31-1 finds
the lowest-degree d(t) in the row span. If d(t) is a product of guard factors (mod p), the exact certificate
DEN * d(t) = sum NUM * m * F_j over Z is computed by Dixon lifting and checked by affcert.py (python-flint) and by
certcheck.py (standard library only; recomputes the generators from the residual file). Then J_10 is empty,
complex jets included, at every point of the line where h0 g0 s0 != 0.

Measured on the workstation (mod 2^31-1): (1, g, 1) gives g^6 at D = 48 (47151 rows, rank 39360; probe 10 min,
3.3 GB at 32-bit); (1, -2, s) gives s^5 at D = 46 (36421 rows, rank 31361; probe 7 min). The exact solve of these
needs a dense LU of 4-6 GB (64-bit), beyond the workstation's share. The ray certificate (rank 15311) had
110 kbit entries and 410 MB; these will be larger (guess 200-400 kbit, 1-3 GB; lifting 10-20k steps).

Commands (one job each; TAG, DMIN, DMAX, family, guards in the table below):

```bash
mkdir -p ../out/M123/LINES/TAG && bash swarm/M123/lane/gen_residuals.sh ../out/M123/LINES/TAG/res && bash swarm/M123/lane/auto_cert.sh ../out/M123/LINES/TAG TAG DMIN DMAX ../out/M123/LINES/TAG/res/full_residuals.txt "FAMILY" --weights 8,6,4,4,2,1 --tvar t --tmax 30 --guard-target "GUARDS" --divide-guards "GUARDS" --threads 32 --batch 1000
```

| TAG | DMIN | DMAX | FAMILY ("params h g s eps") | GUARDS | memory, time |
|---|---|---|---|---|---|
| 1g1 | 48 | 52 | `t 1 t 1 1` | `t` | 96 GB, 24 h |
| 1m2s | 46 | 50 | `t 1 (-2) t 1` | `t` | 96 GB, 24 h |
| 36s | 45 | 52 | `t 3 6 t 1` | `t` | 96 GB, 24 h |
| 3m12s | 45 | 52 | `t 3 (-12) t 1` | `t` | 96 GB, 24 h |
| 3g2 | 47 | 54 | `t 3 t 2 1` | `t` | 96 GB, 24 h |
| 3m7s | 45 | 52 | `t 3 (-7) t 1` | `t` | 96 GB, 24 h |
| hm72 | 52 | 60 | `t t (-7) 2 1` | `t` | 256 GB, 48 h |
| M60gen | 54 | 62 | `t 3+5*t (-7)+2*t 2+11*t 1` | `3+5*t,(-7)+2*t,2+11*t` | 256 GB, 48 h |
| lineA | 54 | 62 | `t 1+2*t 3-t 2+3*t 1` | `1+2*t,3-t,2+3*t` | 256 GB, 48 h |

32 cores each, `mit_preemptable` (the scripts do not checkpoint: a preempted job starts again).

**Correction 04:25 (M123):** `M60gen` should run from a commit at or after this note (lane/dixon_wide.c now reads the
right-hand side in two limbs; at bd5099c a guard-product target with coefficients above 2^63, likely on M60's line
with multiplicities >= 7, would stop the job with an OverflowError after the probe). If 31054958 has not started,
please resubmit it from the current commit; the other eight are unaffected (their targets are t^k, or small).

Reading (the job's stdout; full logs in ../out/M123/LINES/TAG/):
- `== TAG: a target lies in the row span at D = ..`, then `RESULT: CERTIFICATE VERIFIED ..` (affcert.py) and
  `CERTIFICATE OK: sum NUM * m * F_j = DEN * (...)` (certcheck.py) and the sha256: exact; J_10 empty on the whole
  line off the guards. Please keep TAG_D<D>.cert (the evidence; GBs, not for git) and send me the sha256, the size,
  the `RESULT`/`EXACT` lines and the run times.
- `d(t) has a non-guard factor mod p`: the line has an exceptional point at this degree (or the degree is too low);
  the job then continues to the next D. Tell me the factors printed.
- `no target in the row span up to D = DMAX`: not decided; tell me the last rank lines.
- killed for memory or time: no answer; tell me the last D and step reached.

## CONES

Priority: high (cheap; each plane through the origin decided mod p is a 2-parameter (i) statement with no
exceptional set). Mod p, CLAIM level. Background: FAMILIES' cone_hs (the plane h0 = s0) came back `[1]` at 65521
in 226 s, 32 GB (job 31049916). A cone family (h, g, s, eps) = (linear forms in a, eps = c) with eps free covers a
whole plane through the origin (hidden grading, NOTES item 1).

Generator (`lane/gen_cones.sh`, about 1 min; residuals regenerated and sha256-checked), then msolve on ten planes,
cheapest first (one job per prime, targets run in sequence):

```bash
qslib/cluster/gen_solve.sh -g "bash swarm/M123/lane/gen_cones.sh ../out/M123/CONES/in_p65521 65521" -t 30000 -l 44 -o ../out/M123/CONES/p65521 -- ../out/M123/CONES/in_p65521/cone_hs_p65521_zg4.ms ../out/M123/CONES/in_p65521/cone_g2h_p65521_zg4.ms ../out/M123/CONES/in_p65521/cone_g2hp_p65521_zg4.ms ../out/M123/CONES/in_p65521/cone_g4h_p65521_zg4.ms ../out/M123/CONES/in_p65521/cone_3g7h_p65521_zg4.ms ../out/M123/CONES/in_p65521/cone_2h3s_p65521_zg4.ms ../out/M123/CONES/in_p65521/cone_s2h_p65521_zg4.ms ../out/M123/CONES/in_p65521/cone_v0_p65521_zg4.ms ../out/M123/CONES/in_p65521/cone_2g7s_p65521_zg4.ms ../out/M123/CONES/in_p65521/cone_M60_p65521_zg4.ms
```

and the same with 65519 in place of 65521 everywhere. Resources: 32 cores, 380 GB, 48 h each.
Input hashes at 65521 (workstation): cone_hs cec7636e.., cone_g2h aec7b1fc.., cone_g2hp 0b407fd8.., cone_g4h
beef5cab.., cone_3g7h 0bf7c692.., cone_2h3s 0028d7f9.., cone_s2h 01d3d41f.., cone_v0 6eca5d88.., cone_2g7s
30ed724e.., cone_M60 fe2a84ea.. (full hashes: the generator prints them).

The planes (`lane/gen_cones.sh` header): h = s; g = -2h ([0ffe66e9]'s line); g = 2h, g = -4h ([7773d0ac]); 3g = -7h,
2h = 3s, 2g = -7s and the plane of M60's general line ([1de2d8ff]); s = -2h (M119); v = g - 4h + 4s = 0 (the
boundary of D_ell, which Theorem 1's strict-extremum variant needs, [6394de0d]). Each contains the graph's line(s)
named, so `[1]` there also decides those lines mod p.

Reading: `[1]`: mod that prime no common zero on the plane with the guards non-zero (complex jets), relative to
M119's presentation. Anything else under `-l 44`: no conclusion. Timeout or memory: no answer; the later targets
still run.

## EPS0

Priority: low (structural). Mod p, CLAIM. The divisor eps = 0 of the weighted parameter space ("parameter
infinity": the top homogeneous parts of the numerators in h, g, s) for every direction (1, a, b), guards a, b.
On the workstation it ran out of 4 GB; at three single directions it is regular (NOTES item 2). If `[1]`: no
direction carries a stage-10 jet at parameter infinity, so every line's point at infinity is regular and the line
annihilators have no part there (which is what the line probes see).

```bash
qslib/cluster/gen_solve.sh -g "bash swarm/M123/lane/gen_residuals.sh ../out/M123/EPS0/in && python3 swarm/M123/lane/param_system.py ../out/M123/EPS0/in/full_residuals.txt a,b 1 a b 0 ../out/M123/EPS0/in/eps0_p65521.ms 65521 --guards a,b && python3 -B -m qslib.msolve reweight ../out/M123/EPS0/in/eps0_p65521.ms ../out/M123/EPS0/in/eps0_p65521_zg4.ms --guards 4" -t 80000 -l 44 -o ../out/M123/EPS0/p65521 -- ../out/M123/EPS0/in/eps0_p65521_zg4.ms
```

Resources: 32 cores, 380 GB, 24 h. Reading as in FAMILIES.

## PLANE2

Priority: medium. The second prime for FAMILIES' plane1gs (the brief's plane (1, g0, s0), `[1]` at 65521 in
3 h 07 with 386 GB, job 31049915). Mod p, CLAIM.

```bash
qslib/cluster/gen_solve.sh -g "bash swarm/M123/lane/gen_cluster.sh ../out/M123/PLANE2/in 65519" -t 170000 -l 44 -o ../out/M123/PLANE2/plane1gs_p65519 -- ../out/M123/PLANE2/in/plane1gs_p65519_zg4.ms
```

Resources: 32 cores, 500 GB (the 65521 run peaked at 386 GB), 48 h. Reading as in FAMILIES.

## REFCHK (M123's referee)

Priority: high (cheap). The referee's independent check of the exact LINES certificates kept on the cluster; it
upgrades the lines (3, 6, s0), (3, -12, s0), (3, -7, s0), (1, -2, s0) from "lane-checked" to refereed. Exact (no
prime): a pass is a proof, a failure is a finding.

What it does (`swarm/M123/review/refcheck_lines.sh` -> `swarm/M123/review/refcheck.py`, the referee's own code,
standard library only, no code shared with the lane): for each TAG, the certificate's sha256 against the logged one;
then the referee recomputes the ten generators from the residual file (sha256 pinned) on the family named in the
driver (not read from the certificate), checks that each listed generator times its divided guard power is a non-zero
constant multiple of the recomputed one, that the target is the given one up to a constant, and the identity
sum NUM * m * F_j = DEN * T coefficient by coefficient in Python integers. Tested on the workstation on all eight ray
certificates and both point certificates (all pass, 54-97 s, 0.5 GB each), on the lane's generators of all nine
LINES families (all match, guard powers included), and on corrupted inputs (all rejected).

Command (repository root of a checkout at a commit that contains `swarm/M123/review/`; any python3 >= 3.8, no
packages; it reads `../out/M123/LINES/TAG/TAG_D*.cert` and `../out/M123/LINES/TAG/res/full_residuals.txt`):

```bash
bash swarm/M123/review/refcheck_lines.sh 36s 0ec2a7a2802786dce00764db5123cfb540d4a24fddca159162674030b7260cd1 't^5' 3m12s 6f0b4c50c6407949318502ef5ce40619a5532b82d89f6128506ec0732aca81db 't^5' 3m7s c5ba1950aaa58ba3e6684237ac44dffabc76d657c2e3555d38185bf2f1b0c167 't^5' 1m2s d50c7dcd44060d5109921a99f6bfd3304d490fa1c8afc3f0a0b92c8d682d0ab2 't^5'
```

Resources: 2 cores, 32 GB, 3 h, `mit_preemptable` (a restart simply reruns it). Estimate: 10-25 min and 4-10 GB per
certificate (lines have about twice the rows, twice the generator terms and 2-3 times the bits of a ray).

Reading (the job's stdout):
- `REFCHECK OK: ...` and `== TAG: refcheck exit 0` for a TAG: the identity holds exactly with the referee's own
  generators; J_10 is empty on that whole line off t = 0, relative to M119's presentation (refereed). Please send me
  the four `REFCHECK OK` lines, the `time ..., max rss ...` lines and the final `exit` line.
- `SHA256 MISMATCH`: the file is not the logged certificate; nothing checked for that TAG.
- `REFCHECK FAILED: ...` (exit 3): the certificate does not prove the line as stated; send me the message.
- killed for time or memory: no answer; send me the last `[ .. s]` line.

Later certificates (LINES 1g1, 3g2, hm72, M60gen, lineA, when they end with `CERTIFICATE OK`): the same driver with
`TAG SHA256 TARGET` from the job's OUT row and its `target` line, e.g. `1g1 <sha256> 't^6'`, or `M60gen <sha256>
'(3+5*t)^5*((-7)+2*t)^6*(2+11*t)^5'` (the target is matched up to a constant). The driver knows all nine families. For
M60gen and lineA allow 64 GB and 6 h.
