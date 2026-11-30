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

Priority: high for `1g1` (closes M119's PARAMETER_LINE: stage 10 on the whole line (1, g0, 1), g0 != 0, exact) and
`1m2s` (makes the graph's CLAIM fact [0ffe66e9] exact); medium for the other four coordinate lines of the graph
([7773d0ac]: (3, 6, s0), (3, -12, s0); [1de2d8ff]: (3, g0, 2), (3, -7, s0)). Exact (a certificate checked by two
programs in the job).

What it does (`lane/auto_cert.sh`, `lane/affcert.py`, `lane/certcheck.py`): on the line, the ten stage-10 numerators
are polynomials in the jets w = (A, B, C, Y, Z) and the line parameter t; the numerators' factors t (they carry
monomial factors in h, g, s, NOTES item 7) are divided out, which is legitimate off the guard t = 0. For D = DMIN,
DMIN+1, ..: the Macaulay matrix of all products m * F_j of weighted degree <= D (weights below) with the columns
t^0..t^24 last; a probe mod p (M120's `dixon_abcd.c`, 32-bit dense block) decides whether some t^k lies in the row
span. At the first such D: the exact certificate DEN * t^k = sum NUM * m * F_j over Z by Dixon lifting, checked by
affcert.py (python-flint) and by certcheck.py (standard library only, recomputing the generators from the residual
file). Hence J_10 is empty, complex jets included, at every point of the line with t != 0 (h0 g0 s0 != 0).

Measured on the workstation (mod 2^31-1): the eps-line (a ray) needs D = 22 (weights 4,3,2,2,1 | 1): 18513 rows,
certificate in about 30 min. On (1, g, 1) no t^k (k <= 16) at D = 24, 25, 26 (divided; cokernel 4682, 4316, 3745):
expected D about 29-31, i.e. 80-130k rows, 60-100k columns.

Command per line (TAG, family, weights; one job each):

```bash
mkdir -p ../out/M123/LINES/TAG && bash swarm/M123/lane/gen_residuals.sh ../out/M123/LINES/TAG/res && bash swarm/M123/lane/auto_cert.sh ../out/M123/LINES/TAG TAG DMIN DMAX ../out/M123/LINES/TAG/res/full_residuals.txt "FAMILY" --weights WEIGHTS --tvar t --tmax 24 --guard-target t --divide-guards t --threads 32 --batch 1000
```
