Last updated 2026-11-26 22:21 by the prior-art checker of X45 (Claude Opus 5.5)

X45 prior-art check: scripts and logs (cores 0-3, every run through swarm/sw run X45; Singular through qslib.singular).

rank_a0.py           test A. A_0 = the 28 x 14 matrix of the non-free level-6..8 coordinates in M40's 28 even
                     stage-9 conditions at g = 0 (M56's Q-model swarm/M56/runs/qmodel.pkl; git-ignored, present on the
                     workstation), y_lo and (h, s) symbolic over Q; fraction-free elimination with pivots that are
                     P-units (constant prime to P times a monomial in h, s).
  command            swarm/sw run X45 swarm/X45/prior/rank_a0.py 65521        (0.1 s)
  log                rank_a0_65521.txt
  result             12 unit pivots (11 constants, one -4423680 s); the Schur complement on the columns (e6_2, e7_1)
                     is (c kappa_6 e_(9,(4,0,1)), 0), c a {2,3,5,7}-unit; every constant has prime factors in
                     {2, 3, 5, 7}; rows were divided by h, s, h s on the way (units only where h s != 0). Control at
                     g = 7/3: 14 unit pivots (rank 14). Exact over Q, one engine.
  h = 0              X45_H0=1 swarm/sw run X45 swarm/X45/prior/rank_a0.py 65521   -> rank_a0_h0_65521.txt: 9 unit
                     pivots; the columns e7_1 and e7_5 vanish in the Schur complement (rank <= 12 on h = 0).

chart_fibre.py       test B (X44's suggested probe, adapted). At (h, s) = (H, S) mod P, g symbolic: M70's even core EC9
                     (swarm/M79/scratch/tmp/evencore_q.pkl, git-ignored; generator swarm/M70/evencore_q.py), the
                     degree of the cover at a random g, and the special fibre at g = 0 of its closure (Singular sat)
                     in the core unknowns alone and with the level-5 coordinate e5_1 added.
  command            X45_RSS=2.8 SW_TIMEOUT=1800 swarm/sw run X45 swarm/X45/prior/chart_fibre.py 3 7 65521 1700
  log                chart_fibre_h3_s7_65521.txt

chart_fibre_ms.py    test B by msolve: sat(C, g) as the elimination ideal of C + (z g - 1) (`-e 1`), then Singular.
  command            SW_TIMEOUT=1800 swarm/sw run X45 swarm/X45/prior/chart_fibre_ms.py 3 7 65521 core 1200
  log                chart_fibre_ms_core_h3_s7_65521.txt: UNFINISHED (killed at the 2.6 GB cap after 20 s).
  cluster            X45_RSS=60 X45_THREADS=16 with the same command, 16 cores, 64 GB: the lane's
                     first request.

core_g0.py           test B': the five EC9 equations at g = 0 without saturation. If C + (g) is zero-dimensional, C is
                     finite and flat near g = 0 and vdim(C + (g)) counts the branches with bounded core unknowns.
  command            SW_TIMEOUT=1300 swarm/sw run X45 swarm/X45/prior/core_g0.py 3 7 65521
  log                core_g0_h3_s7_65521.txt: UNFINISHED. std(C + (g)) finished within the 1200 s limit, but `radical`
                     did not, and the script kept no log, so the values were lost (the checker's error; the script
                     now has primdec.lib; rerun it with a log, or drop the radical line).

chain_chart.py       test B'' (I83 as posed): the 28 even conditions reduced with g-free monomial pivots, keeping EC9's
                     core, e5_3 (no g-free pivot is left for it) and the chain e5_1, e6_2, e7_1; then the chart
                     E5 = g e5_1, E6 = g e6_2, E7 = g^2 e7_1 at (h, s) = (3, 7) mod 65521: 9 equations in 9 unknowns.
  command            X45_LOG=swarm/X45/scratch/chain_h3_s7.log SW_TIMEOUT=1000 swarm/sw run X45 \
                     swarm/X45/prior/chain_chart.py 3 7 65521 900
  log                chain_chart_h3_s7_65521.txt (the Singular values as they came: scratch/chain_h3_s7.log)

The first chart_fibre.py run (Singular sat) was stopped by the checker after 16 min, still in sat(C, g); its
script also lacked primdec.lib for `radical` (fixed since). Its log shows only the input line. The degree 536 at
(3, 12345, 7) comes from the same script's first step, read in a second, logged run (stopped as a duplicate).

test_b_values.txt     the Singular values of test B as logged (d_gen = 536 in EC9's core; vdim_gen = 536 in I83's chart),
                     copied from the git-ignored scratch logs.
