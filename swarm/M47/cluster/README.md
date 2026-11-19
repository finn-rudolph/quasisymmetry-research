Last updated 2026-11-19 04:02 by M47 (Claude Opus 5.5)

# M47 cluster requests

All commands from the repository root of a checkout of branch `swarm` (project Python with python-flint; msolve on
PATH; `swarm/ORCH/cluster/shell_job.sbatch` sets both). Everything decided mod p is a CLAIM (rules/COMMON.md).

## G4

**What.** (AX_p) at stage 10 for ALL four parameters, as statements mod p off explicit guards: part (ii-b) (s0 = 0,
n2 = 0 => s1 = 0, n3 = 0) and the second target of (ii-a) by X37's chart B (s0 = nr2 = 0 => ni2 = 0). Parameters in
the coordinates (hh, g0, c0, p0), hh = h0 + (p0 + l0)/2, c0 = p0 + l0 (`swarm/M47/pcross2.py`, checked equal to
qslib's pcross: `swarm/M47/selftest_hc.py`).

**Why this way.** The four-symbol generator is the wall (PRIOR_ART: hours, unknown memory). Instead the raw stage-10
conditions (nr2 = 0; they serve (ii-b) by ni2 = 0 and chart B) are rebuilt by INTERPOLATION from numeric engine runs:
their total degree in the parameters is <= 11 (weights, M35 theorem.md Sec. 4; observed 11 on a line), so the 1365
nodes of the lower set |alpha| <= 11 of a tensor grid determine them; `interp.py check` compares the result with two
fresh direct runs at random points off the grid (a wrong degree bound fails there). Validated locally on stage-8
planes (identical to direct symbolic generation, both coordinate systems). Each node is one numeric generation:
227 s / 0.3 GB on the (loaded) workstation.

**Step 1 (arrays, both primes at once):** for P in 65521 and 32009: 24 tasks i = 0..23, each 1 core, 2 GB, 6 h
(about 57 nodes of 2-4 min), mit_preemptable is fine (restart-safe: existing point files
`swarm/M47/work/pts_*/pt_*.npz` are skipped; a task can also be rerun):

    bash swarm/M47/cluster/g4_points.sh P $i 24

**Step 2 (after all of step 1; one job, 32 cores, 128 GB, 12 h):**

    qslib/cluster/gen_solve.sh -g "bash swarm/M47/cluster/g4_solve.sh 65521 OUT" -G g2 -m 2000 -t 7200 -o OUT -- \
        OUT/G4_65521_b_s1.ms OUT/G4_65521_br_chart.ms OUT/G4_65521_bi_chart.ms OUT/G4_65521_B_chart.ms

(OUT = an output directory, e.g. `~/orcd/scratch/orch/out/M47/G4_65521`; the generator assembles the export (a few
minutes), runs the check (two direct engine runs, about 10 min; exit 1 on a mismatch) and writes the four inputs; its
stdout lists the guards of each input.) Please return gen_solve's log and the generator's stdout.

**Answers and meaning.**
- `G4_*_b_s1` `[1]`: s1 = 0 on (ii-b) jets off the printed guards. `_br_chart` `[1]`: no (ii-b) jet with s1 = 0 and
  nr3 != 0; `_bi_chart` `[1]`: none with s1 = nr3 = 0 and ni3 != 0. All three `[1]` = (ii-b) at stage 10 for all
  (h0, g0, p0, l0) off the guards (expected: g0, hh, 16 hh + g0, 32 hh + g0).
- `G4_*_B_chart` `[1]`: nr2 = 0 => ni2 = 0 for all parameters off its guards (chart B of (ii-a)).
- A non-unit answer: exceptional parameters at stage 10; keep the basis (it is the input of the next step).
- NO ANSWER (timeout): that formulation is too large; report the F4 degree reached.
Then step 2 at 32009 (with 32009 in place of 65521 everywhere; only for the targets that were `[1]` at 65521).

**Optional cross-check (one job, 65521, 1 core, 64 GB, 4 h):** the direct four-symbol generator
`python -B swarm/M47/pgen.py --coords hc --L 10 --p 65521 --hh sym --g0 sym --c0 sym --p0 sym --zero nr2 --genonly 1`
writes the same cache file name; run it in a SEPARATE checkout (or after step 2) and compare the two files with
`python -B swarm/M47/interp.py check ... --cache <file>` (or byte-compare the loaded polynomials). Not needed for the
claim (step 2 checks the interpolant against direct numeric runs); it measures the generator wall.

**Local evidence before this request (all mod 65521, stage 10):** slice (13/12, 6, 1/6, 1/2): chart B `[1]` 0.1 s;
(ii-b) pieces `[1]`. Lines c0, p0 through it: all `[1]` in <= 2.3 s, numeric pivots, no guard; Singular confirms
chart B on the p0-line from the raw system. PLANE (c0, p0) at (hh, g0) = (13/12, 6): chart B `[1]` in 27 s, (ii-b)
`[1]` in <= 0.1 s, no guard. Stage 8, four symbols: every pivot is a product of linear forms in (hh, g0) only.

**Priority:** high for this lane (its main deliverable). Expected cost: about 60 core-hours for step 1, step 2
unknown (local evidence: one-parameter lines of the same systems take 0.1-2 s).

## I11

**What.** Part (i) of (AX_p) (s0 != 0 is impossible) at stage 11 on lines and one special slice, through
(hh, g0, c0, p0) = (13/12, 6, 1/6, 1/2) (= (h0, g0, p0, l0) = (1, 6, 1/2, -1/3), M35's base slice):
- `I11s`: the s0-line in CHART form: s0 symbolic, every deviation scaled by s0, s0 inverted (a unit answer = no stage-11
  jet with s0 != 0 on the whole line, off the printed guards). M35's S3 asked the native form of the same line.
- `I11c`: the c0-line at s0 = 3/2 (native base system; [1] = no jet with that strain for any c0 off the guards).
- `AXPi6`: the slice s0 = -35/12 (on 16 hh + g0 + 8 s0 = 0, M35's AXPi6; local generator 42 min, msolve > 2 GB).
Stage 11 generators take 20-40 min with numbers; with one symbol locally about 3x more (not measured at stage 11).

**Commands** (one job each, 32 cores, 128 GB, 8 h; generator single-threaded):

    qslib/cluster/gen_solve.sh -g "python -B swarm/M47/pgen.py --coords hc --L 11 --p 65521 --s0 sym --chart s0 --tag I11s --out OUT" -G g2 -m 2000 -t 20000 -o OUT -- OUT/I11s_chart.ms
    qslib/cluster/gen_solve.sh -g "python -B swarm/M47/pgen.py --coords hc --L 11 --p 65521 --s0 3/2 --c0 sym --tag I11c --out OUT" -G g2 -m 2000 -t 20000 -o OUT -- OUT/I11c_base.ms
    qslib/cluster/gen_solve.sh -g "python -B swarm/M47/pgen.py --coords hc --L 11 --p 65521 --s0=-35/12 --tag AXPi6 --out OUT" -G g2 -m 2000 -t 20000 -o OUT -- OUT/AXPi6_base.ms

**Answers.** `[1]`: the statement holds there (CLAIM, one prime; 32009 next). Non-unit: candidate exceptional values
at stage 11; keep the basis. NO ANSWER: report the F4 degree. Priority: below G4.

## PB

**What.** Chart B of (ii-a) at stage 10 (nr2 = 0 => ni2 = 0; X37's b-variables, chart b1; the line file has one
inverse for b1 x guards, the plane file one inverse per guard) on the two pieces that the workstation cannot decide below 3 GB (SIGSEGV after 7-11 min):
- `swarm/M47/cluster/inputs/PB_hline_chartB.ms` (97 KB): the hh-line, (g0, c0, p0) = (6, 1/6, 1/2); 8 polys in 6
  unknowns + hh, degree 26; guards inverted: hh - t g0 for t = 5/4, 1/3, -1/4 and two values from p2.
- `swarm/M47/cluster/inputs/PB_plane_chartB.ms` (0.5 MB): the (hh, g0)-plane, (c0, p0) = (1/6, 1/2); 8 polys in 5
  unknowns + hh, g0, degree 26; guards hh, g0 and five lines hh = t g0.
Both are written by `pgen.py` (commands in NOTES.md) and pass the linter. The vacuum-limit hh-line in the same
formulation is `[1]` in 4 s locally; the (c0, p0)-plane at fixed (hh, g0) in 27 s.

**Command** (one job, 32 cores, 128 GB, 6 h, mit_preemptable):

    qslib/cluster/gen_solve.sh -S -G g2 -m 2000 -t 10000 -o OUT -- swarm/M47/cluster/inputs/PB_hline_chartB.ms swarm/M47/cluster/inputs/PB_plane_chartB.ms

**Answers.** `[1]`: chart B holds on that line / plane off the guards (CLAIM, 65521). Non-unit: please return the
basis (it carries the exceptional parameter values at stage 10). NO ANSWER: the F4 degree reached and peak memory
(it tells whether the four-parameter chart-B file of G4 has any chance). Priority: medium; it informs G4 step 2.

## G4G

**What.** After G4 step 2 at a prime P (same checkout, so the four-parameter cache
`swarm/M47/work/L10_p<P>_hhS_g0S_c0S_p0S_znr2.npz` exists): the guard loci of the four-parameter statements as
separate three-parameter statements: hh = 0, 16 hh + g0 = 0, 32 hh + g0 = 0 (g0 = 0 is excluded by the hypothesis
W != 0), and for chart B every non-structural guard hh = t g0 printed by step 2 (e.g. t = 5/4, 1/3, -1/4).

**Command** (one job per prime after G4 step 2 at that prime, same checkout; 32 cores, 128 GB, 8 h):

    qslib/cluster/gen_solve.sh -g "bash swarm/M47/cluster/guards.sh P OUT hh0 L16 L32" -G g2 -m 2000 -t 3000 -o OUT -- \
        OUT/G3_hh0_b_s1.ms OUT/G3_hh0_br_chart.ms OUT/G3_hh0_bi_chart.ms \
        OUT/G3_L16_b_s1.ms OUT/G3_L16_br_chart.ms OUT/G3_L16_bi_chart.ms \
        OUT/G3_L32_b_s1.ms OUT/G3_L32_br_chart.ms OUT/G3_L32_bi_chart.ms \
        OUT/G3_hh0_B_chart.ms OUT/G3_L16_B_chart.ms OUT/G3_L32_B_chart.ms

(the (ii-b) files first; the chart-B files last, they may time out). Non-structural chart-B guards (lines hh = t g0,
some t irrational over Q) are not part of this request.

**Answers.** As in G4 for each locus. Priority: after G4 step 2.
