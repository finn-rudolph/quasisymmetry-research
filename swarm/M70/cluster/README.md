Last updated 2026-11-22 13:44 by lane M70 (Claude Opus 5.5)

# M70 cluster requests

All targets are written on the cluster by `swarm/M70/cluster/gen_targets.sh OUT TARGET...` (run from the repository
root, conda env `qs`: python-flint, sympy, numpy). It first builds the exact cores from git (Q-model by CRT over 16
primes, odd core, even core EC9, composed odd core N; about 3 minutes with 4 processes; files under `OUT/tmp`, about
120 MB), then writes the msolve inputs (strict format, `qslib.msolve.write_input`). Tested locally: all four targets
lint clean; local sha256 (the cluster build must reproduce them; `gen_targets.sh` prints them):
L43 875a304b..., L31 61732ae3..., P43 ce8593c0..., P31 5ec5e1a6....

The system (the "kernel form", `swarm/M70/et_line2.py --variant ker`): unknowns z (guard), w0..w3 (kernel coordinates
of the odd core's C' columns), the even core (e4_4, e4_2, e3_2, e3_1, e3_3) and the line/plane parameters (t; or u, t);
equations: EC9 (5), N [w; v] = 0 (6; v = (-2 e3_3, 2 e3_3 + g s)), z * (product of the non-constant guards among
h, g, s) - 1. A solution is an invariant stage-9 jet with v in Pi (a point of E_T) over the line/plane, where
rank C' = 4 (`swarm/M70/NOTES.md`, item 1; exact cores, cross-checked against M40's full M, M16's Jacobian, CORE10).

## ET_LINES

Gate (a) of the brief on the cluster: the kernel form on a line through a known E_T point, and on a generic line.
Locally (3 GB, 2 threads) the line L43 died at F4 degree 13 (matrices 80k x 270k at degree 12; 7 min CPU), the
chart form at degree 14 (`runs/etl_ker_23_26_t_p43.txt`, `runs/etl_chart_23_26_t_p43.txt`): the formulation starts.

    OUT=~/orcd/scratch/orch/out/M70/ET_LINES
    qslib/cluster/gen_solve.sh -g "bash swarm/M70/cluster/gen_targets.sh $OUT L43 L31" -t 80000 -j 16 -m 2000 \
        -G solve -o $OUT -- $OUT/L43.ms $OUT/L31.ms

Resources: 16 cores, 380 GB, 48 h, mit_preemptable (one job, both targets in sequence; or two jobs, one target each).
Expected answers and meaning:
- L43 (s-line (23, 26, t) mod 43): zero-dimensional, the solutions' t include **t = 11** (the E_T point of the prior
  check, T3): the formulation is validated (gate (a)); further roots are further E_T points on this line. Empty
  ([-1]) would mean a writer or guard error (stop and report); positive-dimensional: a piece with rank C' < 4 on the
  line (a rank guard is needed).
- L31 (generic s-line (3, 7, t) mod 2147483647): expected empty (a curve misses a generic line). Non-empty: report
  the t-values (I test them pointwise).
- The time and peak memory of both say whether ET_PLANES can finish.
Priority: high (gates items 2-3). My next steps do not wait for it.

## ET_PLANES

E_T on a plane (item 2 (b)); submit together with ET_LINES (the cluster is free; the plane's meaning rests on L43's
control). Locally the plane P43 (12 equations in 12 unknowns, up to 19243 terms, degree <= 21) is measured in
`runs/etp_ker_h23_p43.txt`; the prior check's reduce_ff form of the plane died at 6 GB after 671 s.
Independent evidence on the size (`runs/etnewton_p43_23_26_11.txt`, `runs/etnewton_p53_1_3_39.txt`): the component
of E_T through each known point has degree >= 126 (no relation of total degree <= 125 on its Newton branch), so a
general plane meets E_T in >= 126 points: d is large.

    OUT=~/orcd/scratch/orch/out/M70/ET_PLANES
    # job 1: the plane h = 23 mod 43, eliminated to (u, t) = (s, g): its E_T points' (g, s); control (26, 11)
    qslib/cluster/gen_solve.sh -g "bash swarm/M70/cluster/gen_targets.sh $OUT P43" -t 160000 -j 32 -m 2000 \
        -G g2 -e 10 -o $OUT -- $OUT/P43.ms
    # job 2: the plane h = 1 mod 2147483647, all E_T points (parametrisation)
    qslib/cluster/gen_solve.sh -g "bash swarm/M70/cluster/gen_targets.sh $OUT P31" -t 160000 -j 32 -m 2000 \
        -G solve -o $OUT -- $OUT/P31.ms

Resources: two jobs, 32 cores, 380 GB, 48 h each, mit_preemptable (no checkpoint: a preempted job restarts).
Expected answers and meaning:
- P43: a zero-dimensional elimination ideal in (u, t) whose zeros include **(u, t) = (11, 26)**; its vdim is the
  number of (g, s)-points of E_T on h = 23 mod 43 (>= 126 expected). Control failed (no (11, 26)): the result does not
  count.
- P31: the number d of E_T jets over h = 1 (with multiplicity), the eliminant's factor degrees and the jets. I then
  test stage 10 at every point (M40's pointwise test, swarm/M40/m40_ext10.py, at each Galois orbit): if none extends,
  (i) holds on the plane h = 1 mod 2147483647 off the guards g s = 0 (h = 1 is not a guard): the first plane decided
  at stage 10 mod p (K63). Needed back: `P31.answer` (msolve's parametrisation; maybe tens of MB: copy it to a
  place I can read, or tell me its size).
- No answer at 48 h: the plane wall at cluster scale for this formulation (record F4 degree and memory from the log).
Priority: medium-high.

## ET_H0

The guard plane h0 = 0 through M40 Theorem 2 (no hypothesis on h): if no invariant stage-9 jet over (0, g, s) with
g s != 0 has v in Pi, there is no invariant stage-10 jet there: (AX)(i) on h0 = 0 (fact 344bb284, open). At h = 0 the
exact chart (`h0_chart.py`, `runs/h0_chart.txt`; pivots integer x g^a s^b, bad primes {2, 3, 5, 7}) gives the even
core (11 equations in 10 unknowns: the jets exist only over a curve C0 of the (g, s)-plane) and a 12 x 11 odd core N0;
the free coordinate e7_5 enters N0 at h = 0. Targets (written by `gen_targets.sh OUT H0_65521 H0_65519`, all lint
clean): `h0_ET0_p<p>.ms` (E_T at h = 0: 24 equations in 23 unknowns, expected inconsistent),
`h0_chartA_p<p>.ms`, `h0_chartB_p<p>.ms` (Pi != 0 at all: 24 in 24 and 24 in 22; chartA expected finite, chartB
expected inconsistent), `h0_control_p<p>.ms` (the even core alone: must be consistent, positive-dimensional).
Locally: the h = 0 even core on one line of the (g, s)-plane mod 101 did not finish in 300 s; ET0 mod 65521 is
measured in `runs/h0_ET0_p65521.txt`.

    OUT=~/orcd/scratch/orch/out/M70/ET_H0
    qslib/cluster/gen_solve.sh -g "bash swarm/M70/cluster/gen_targets.sh $OUT H0_65521 H0_65519" -t 80000 -j 16 \
        -m 2000 -G g1 -o $OUT -- $OUT/h0_ET0_p65521.ms $OUT/h0_ET0_p65519.ms $OUT/h0_control_p65521.ms

Resources: 16 cores, 380 GB, 48 h, mit_preemptable (or three jobs, one target each, in parallel).
Expected answers and meaning:
- ET0 at both primes `[1]` and the control not `[1]`: no invariant stage-9 jet over h0 = 0 (g s != 0) has v in Pi,
  so (AX)(i) holds on h0 = 0 at stage 10 (CLAIM, two primes; a decisive claim: the orchestrator's cluster-result check
  and a second engine before any fact changes). ET0 not `[1]`: E_T meets h0 = 0; its points (I compute them from the
  basis) must then be tested at stage 10. Control `[1]`: writer or guard error, nothing counts.
- No answer: the h = 0 wall at cluster scale (F4 degree and memory from the log).
Priority: high (a candidate decision of an open guard locus of (i) that Theorem 1 needs inside D_ell).
