Last updated 2026-11-23 19:26 by M84 (Claude Opus 5.5)

# M84 notes

Status: started 18:00; budget until 21:00. Report: `rounds/R10/algorithms/INFRA.md` (draft, being filled).
Jobs: `cluster/JOBS.md`.

## Results so far (details and evidence words in INFRA.md)
- Task 1: master 0ae16f24 built (znver4/spr/v3). Same answers, 4-6x faster on the two known-[1] lines (EPYC 7513 v3
  build and Xeon Platinum 8580 spr build), symbolic preprocessing about 20x faster, memory +30-38 %. Pitfall table
  on master (`runs/pitfalls_master.txt`): 20 of 30 silent misreadings now refused; still silent: like terms, zero
  coefficient not first, coefficients >= 2^31 / 2^63 (10 rows); new silent: `0*x` not first in char 0.
  `msolve -V` of master prints 0.11.0. `--elim-drl` is ON by default for -e runs with >= as many equations as
  variables and > 1 eliminated variable.
- Task 2: DMTCP v4.2.0 in ~/opt; driver `cluster/msolve_ckpt.sbatch`; images every 300 s (1.2-1.9 GB, 2-5 s);
  scontrol requeue 18:35:27; restored on node1375 (same CPU model) 18:51:07, finished 18:58:35 with [1] and the
  reference's exact F4 statistics. Lesson: --ckptdir must be given to dmtcp_launch (else images land in the
  checkout). Continuation past a time limit (A killed at 7 min, B resubmitted with afternotok): running.
- Task 3: plane jobs pending on priority: 30259526 (0.11.0, -m 0, DMTCP every 2 h; replaced 30255295) and master
  -m 300 at 65521 / 65519 (30256470 / 30256472, lowered to 250G / 24 h).
- Task 4: Groebner.jl 0.10.11: plain 72 s / 2.0-2.2 GB (msolve 0.11.0 146-185 s); learn 472-482 s; apply at the
  learn prime 123-127 s (slower than plain); apply at 65519, 65497, 65479, 2^31-1 fails at once (flag false);
  65449 has a different support. Trace drops 79 % of the S-pair rows (zero reductions) but rebuilds all 785k
  reducer rows. Learn at 65519: same failures. Learn at 2^31-1, apply at 2147483629: replays, [1], 181-187 s, but
  a plain run there takes 109 s. msolve 0.11.0 here: 170 / 175 s at 65521 / 65519, same F4 statistics.
- Task 5: scoping done (sub-agent, key claims re-checked): F_p tracer off by construction (f4.c 375-387); (b) is
  already in master.

## Next
- DMTCP restored run: compare answer with the reference (1634 s, [1]); finish INFRA.md; result.md; commit.
