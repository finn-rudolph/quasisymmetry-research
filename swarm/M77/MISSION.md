Last updated 2026-11-23 08:03 by the prior-art checker of M77 (Claude Opus 5.5)

# M77: the stage-10 quadratic obstruction on the whole resonance cover, all (h0, g0) (I48, re-aimed)

You are lane M77 (Claude Opus, maximum effort). Rules: `rules/COMMON.md`, `rules/LANE.md`. Cores 8-11
(`swarm/.state/M77.cores`), 3 GB per process, `SW_MEM_GB` up to 6 for one run at a time. Kind: **computational lane**
(known tools, a pipeline), local plus the cluster request below. **Time budget: about 150 minutes**, ending at a
checkpoint (`rules/LANE.md` item 7): then finish the current step, start no new long run, write `result.md` with
"Next steps" and stop; the orchestrator decides what follows.

Read `PRIOR_ART.md` first: its test answered I48 as posed at census level (the class vanishes on no curve; at none of
68214 F_p-points), and this brief asks for the all-parameter statement the test points to. Do not redo the census.

## Working style

- Create `NOTES.md` at once, with a status line; record results (file, evidence word) and dead ends as they come. A
  successor must be able to continue from `MISSION.md` and `NOTES.md` alone. `swarm/sw sync M77 <TAG> "<one line>"`
  after each notable result. Regenerable outputs go to `scratch/` (git-ignored); commit the generator and the sha256.
- The steps below are a map; follow a better formulation if you find one and say why in `NOTES.md`.

## The question

Notation of `swarm/X41/REVIEW.md` verdict 1 and `PRIOR_ART.md`: L = the symmetric jets, background a = (a2, ..., a7);
J10(h0, g0, a) the linear part along L of qexp's raw conditions of stage <= 10 in the 19 normal variables x; Q the
quadratic part; Sigma10 the normalized resonances {J10 v = 0, v_s0 = 1} (fact 90646929: generically X41's nine
backgrounds F = G = 0, a7 a product coordinate). At a point y* of Sigma10 the obstruction is the class
kappa(y*) of Q(v, v) in coker [J10 | D_y J10 v], y = (h0, g0, a2..a6) moving.

**Prove, for all (h0, g0) on X41's chart D = h0 g0 (g0 + 8h0)(g0 + 16h0)(g0 - 2h0)(g0 - 8h0) != 0 with g0 + 6h0 != 0
(two symbolic parameters, mod two primes; exactly where feasible), that kappa has no zero on the full normalized
Sigma10, and that the hypotheses of X41's conditional lemma hold there; or locate the zeros.** Then the same on the
special lines g0/h0 = -6, 2, -8, -16, 8 and on h0 = 0 modulo the tail (column ni7 dropped; M64's identity makes
7 e_s6 - e_ni7 an exact symmetry there).

What is known (pointers, not to be redone): `PRIOR_ART.md` items 1-6 (census at six primes; component structure;
{F = G = 0} smooth over g0 (g0 + 6h0)(2h0 - g0) != 0 mod two primes; the full-fibre system [1] at six points;
special lines at 40 points each; full = constructed census at p = 101). X41's lemma (`swarm/X41/structural_analysis.md`
Sec. 1, ACCEPTED), turn 1 at (1, 6) (exact), stage 11 at the 1612 constructed points (fact 812095de). J10's v_s0 = 0
half on the chart: fact b1f6d4ba (CLAIM, two primes).

## What is wanted, in order

1. **Cluster request first** (ready; generator + targets, `rules/LANE.md` "Cluster requests"): request
   `M77/Q2PLANE`, the full-fibre second-order system of `prior/q2ms.py` with h0, g0 symbolic and the chart guard, one
   job per prime P in {65521, 65519}; from the repository root of the cluster checkout:

       qslib/cluster/gen_solve.sh -g "python -B swarm/M77/prior/q2build.py 10 OUT/q2_L10.pkl && NORUN=1 MSPATH=OUT/m77_q2_pP.ms python -B swarm/M77/prior/q2ms.py OUT/q2_L10.pkl P sym sym" -G g1 -t 80000 -o OUT -- OUT/m77_q2_pP.ms

   Target sha256: 591c2339b6f77ba2d079290686057ceffd23cddc141d0995b30859bf8ba35aa2 (65521),
   a487d11d7a5fab7eead780719c923d0a46d191d3b8bbee73291973767ea1ffb9 (65519); 51 unknowns, 111 equations, 3.06 MB, lint
   clean. Resources unknown (the line h0 = 1 alone died at 2.5 GB virtual after 130 s locally): ask for 16-32 cores,
   128-380 GB, 24 h on `mit_preemptable`. Answers: UNIT = no normalized stage-10 resonance over the chart (any
   background, any sheet, extra components included; a7 fixed, a product coordinate on h0 != 0) at which kappa
   vanishes, mod P (CLAIM); not unit = rerun with
   `-e` to eliminate to (h0, g0) and locate.
2. **A reduced formulation that runs locally** (the main work): eliminate the high normals of v AND of w with X41's
   chart-unit pivots (replay `swarm/X41/reduce.py` on [J | right-hand side], or the stage-wise a-free top columns),
   pass to the scaled chart variables of `swarm/X41/scaled_chart.md` (M75/LEAVES: SIGSEGV to [1] in 3-4 min this way),
   remove a4..a6 by X41's parameter-unit pivots; do not impose the low-normal relations (C) (their necessity is proved
   only over Q(h0, g0)). Calibrate on points and lines against `prior/q2ms.py` and `prior/q2census.py` (same answers;
   the control without Q must not be unit), then run the plane with (h0, g0) or (r, z) symbolic at 65521 and 65519.
   If it is still too large: lines r = r0 and z = z0 in a two-way census (as M75's line census), and say what the
   plane needs.
3. **The hypotheses of X41's lemma** on the chart: one normalized kernel (b1f6d4ba gives it mod p), and smoothness
   of the full Sigma10 of codimension 5 with rank D R = 5. The constructed surface is smooth (`prior/fgsing.txt`);
   what is missing is full = constructed scheme-theoretically at special (h0, g0) (X41 verdict 9; the vdim census of
   `prior/vdim_L10_p101.txt` found length 9 at all 9500 guarded F_101-points; X41's pending jobs
   sigma10_hzero_unit_certificates, stage10_Qc_full_source). Either
   a symbolic test (e.g. the normalized system with the (C)-deviations or a7-free directions made nonzero by a
   Rabinowitsch variable) or a direct smoothness test of the full Sigma10 mod p; say which is done and how.
4. **Special lines** (one symbolic parameter each, two primes): g0/h0 = -6 (one sheet escapes to infinity,
   `swarm/X41/guard_escape.md`), 2, -8, -16, 8; h0 = 0 modulo the tail. The constructed sheets there were obstructed at
   40 points each (`prior/special_lines_L10_p65521.txt`); the full fibre and the v_s0 = 0 half of J10 off the chart are
   untested at stage 10 (b1f6d4ba "Missing").
5. **Exact where cheap**: at rational points by X41's finite-algebra lifting (`structural_analysis.md` Sec. 8,
   `algebra_quadratic.py`, extended with the D_hg columns); on a line over Q if a reduced system is small; K75's
   pencils only if two components come out as explicit elements of the rank-9 algebra (`candidate_free_basis.md`).
6. **Consequences, with scope**: with kappa != 0 and the hypotheses on the chart (mod p) and b1f6d4ba, at every
   finite symmetric stage-10 jet over the chart no non-symmetric stage-10 jet is nearby; since stage-11 failures of (i)
   truncate to stage-10 ones (s0 != 0), the same holds at stage 11 at every finite point of L over the chart, the
   non-constructed points of Gamma11 (I47) included; M75's a7-lowest escape regime (verdict 11, Errors 2) is closed
   there. State what is NOT covered: neighbourhoods not uniform in a; escape with a2..a6 lowest (I52, the stage-9
   analogue); the interior of D_ell.

What we learn. If 1 or 2 gives [1] at two primes on the plane: the near-L picture at stage 10 is complete on the chart
(mod p), I47 becomes irrelevant for local questions near L, and the remaining near-L questions are escape with a2..a6
lowest and the exactness of the ingredients. If kappa has zeros: their (h0, g0) (elimination), whether each is a smooth
zero (X41 `structural_analysis.md` Sec. 6: then an actual branch of non-symmetric stage-10 jets leaves L there; check
it at stage 11), and whether it is real with g0 (g0 - 4h0) >= 0: the first explicit near-L failure of (i) at stage 10.

## Standards

- Evidence words of `rules/COMMON.md`. A census or a point mod p never speaks for all parameters (K20, K54); a
  statement "for all (h0, g0)" needs them symbolic, with every pivot and denominator a recorded guard (K19, K58). Two
  primes are the minimum for a [1]; lint every stored input (`python -m qslib.msolve lint`).
- A decisive claim needs a second engine on at least one slice: e50 (`swarm/X41/review/e50_fibre.py` shows how to get
  J independently of qexp; you need its 2-jet too) or an independent reduction; a planted control for every reduced
  system (drop Q(v, v): not unit; a point where the class is forced to vanish if you can make one).
- Random normalisations can miss solutions in their hyperplane (probability about degree / p): avoid them, or repeat.
- Tool pitfalls: `knowledge/INDEX.md` (msolve: `OMP_NUM_THREADS` under `ulimit -v`, the silent misreads; kill only
  your own processes, by PID). A run stopped by a local limit is unfinished, not a result.

## Limits

- One heavy process at a time on cores 8-11; 3 GB (6 GB for one run, say so in `NOTES.md`). Write only inside
  `swarm/M77/`; logs as `.txt`, nothing over 2 MB in git. One cluster request (item 1) is part of the brief; further
  requests only for the plane or lines of item 2 when a local run is shown to need more than 6 GB.
- Not in this lane: the stage-9 analogue (a6-lowest regime), the exact v_s0 = 0 half (I49, I50), locating
  Gamma11's non-constructed points (I47), escape with a2..a5 lowest (I52), re-deriving X41's graded results.
- Stop at the time budget, when items 1-4 are answered, or when your context is nearly used.

## Required reading

`PRIOR_ART.md` and `prior/` (scripts and logs); `swarm/X41/structural_analysis.md` Sec. 1, 2, 6-8;
`swarm/X41/result_turn1.md` Sec. 1-4; `swarm/X41/REVIEW.md` verdicts 2, 8-14 and Open ends;
`swarm/X41/parameter_structure.md` Sec. 1-3; `swarm/X41/candidate_free_basis.md`; `swarm/X41/scaled_chart.md`;
`swarm/X41/guard_escape.md`; `swarm/X41/guard_reductions.md` (the tail); scripts `swarm/X41/reduce.py`,
`affine_reduce.py`, `algebra_quadratic.py`, `prior/second.py`, `review/e50_fibre.py`. `swarm/M75/REVIEW.md` verdicts 1,
4-6, 11, Errors 2, Open ends 4 and the Addendum; `swarm/M75/m75lib.py`, `swarm/M75/review/leaf_gen.py`. Facts:
90646929, b1f6d4ba, a2ecf21b, 5dcb6653, f835a25f, 812095de, a43ac028, 892a2711. Knowledge: K19, K20, K54, K58, K72,
K75, K77, K78; `knowledge/attempts.md`, (AX)(i), the X41 and M75 lines. `rounds/R10/IDEAS.md`: I48, I43, I47, I49-I52.
