# Round 8: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator). Request names are `<lane>/<request>`, the request itself is the section `<request>` of
`swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs submitted in rounds 1-7: `rounds/R1-R7/JOBS.md`
(their outcomes are logged here when they report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 11-18 10:16 | - | NOTE | - | Round 8 log opened. Still running or queued from round 7: see `swarm/ORCH/WORKING_MEM.md` |
| 11-18 11:25 | M27/AXm2h | OUT | 29399637, 29399644 | base at 65521 / 32009: msolve stopped by the driver's internal timeout (80000 s = 22 h 13 min), no answer. Job state COMPLETED, so Slurm cancelled the afternotok replacements 29532600-01 |
| 11-18 11:25 | M27/AXP2 | OUT | 29399645 | 32009: targets nr2, s1v, nr3 each stopped at the per-target timeout (7 h 47 min), no answer; replacement 29532602 cancelled (same reason) |
| 11-18 11:25 | M27/AXP1 | OUT | 29399641 | 32009: TIMEOUT at 24 h, no answer; its 48 h replacement 29532599 is pending (memory quota) |
| 11-18 11:25 | M27/AXm2h, M27/AXP2 | SUB | 29549114-16 | resubmitted by hand with 48 h: AXm2h 32009 (29549114) / 65521 (29549115), AXP2 32009 target nr2 (29549116); 32 cores, 380G, MS_TIMEOUT 170000, -m 2000 |
| 11-18 11:25 | M34/AX0P2 | OUT | 29430035 | 65521, stage 9: TIMEOUT at 11.5 h (superseded by the stage-10 result) |
| 11-18 11:25 | M35/S1 | OUT | 29533621-24, 29533627-29 | (AX_p)(i), stage 11, base `[1]` each: AXPi2b (-1,-6,2/3,1/5; s0=-2) at 32009; AXPi3 (2,10,1/3,-1,3/2), AXPi4 (-1/2,4,3/2,1/2,1/2; h^ = 0), AXPi5 (3/4,-16,-2,1/3,1/6; 16h^+g0 = 0) at 65521 and 32009 (generator ~19 min, msolve 1 min; AXPi4 ~1 h) |
| 11-18 11:25 | M35/S1 | OUT | 29533626, 29533632 | (AX_p)(ii-a), stage 11, AXPiia4 (3/4,-16,1/3,1/6; on 16h^+g0 = 0) at 65521 and 32009: nr2 `[1]`, ni2 `[1]`; base basis {ni2, nr3, nr2, s1} |
| 11-18 11:25 | M35/AXPiia2 | OUT | 29430055 | (AX_p)(ii-a), stage 11, (-1,-6,2/3,1/5) at 65521: nr2 `[1]`, ni2 `[1]` (2 h 27 min) |
| 11-18 11:25 | M35/S1 | NOTE | 29533625, 29533631, 29533633 | AXPiia3 (65521, 32009) and AXPiia2b (32009) still running |
| 11-18 11:25 | M35/S2, M35/S3 | NOTE | - | M35's ASK of 08:20 ((ii-b) at stage 10 with symbolic parameters; (i) with s0 symbolic) NOT submitted: M35 has ended; input to round-8 planning (its referee recommends S3 first) |
| 11-18 11:25 | M38/MS10u, M38/CAL | OUT | 29456729, 29462094 | MS10u (10 h 51 min) and CALb (9 h 30 min) finished; analysis job 29549122 (ana.py, cover.py on MS10u, cal_report.py on all CAL) queued |
| 11-18 11:25 | M25/Z1h0 | OUT | 29300402 | imaginary part: OUT_OF_MEMORY at 128G after 3 h 48 min; resubmitted as 29549125 (32 cores, 320G, 24 h); real part rerun 29532577 pending |
| 11-18 11:41 | M38/MS10u, M38/CAL | OUT | 29549122 | analysis: MS10u (umbilic variant) 120 569 runs, no `zero`, smallest f about 1e-6 (no run below 1e-6); coverage f1/n = 0.53, Chao1 3.3e5 minima; no plant reached (other landscape). Calibration complete (CALb: plants 17-19 hit at 1.6e-3 - 3.4e-3): isolated plants pooled 1.71e-3 per start over 20 plants, 5 of 20 never hit (rates < 2.2e-4); 3-planes 9.6e-3 |
| 11-18 11:46 | M25/AX | OUT | 29399646 | (AX)(i), 65521, (h0, g0, s0) symbolic: TIMEOUT at 24 h, still in F4 degree 21 (pair cap 2000; matrices about 1.07e6 x 3.66e6, about 2 h per step, 0.5 new pairs per 1000). The 48 h rerun 29532598 starts from scratch (pending, about to start) |
| 11-18 13:27 | M38/MS10w | OUT | 29456730 | finished (10 h 51 min, 256 chunks); analysis job 29559257 (ana.py, cover.py) queued |
| 11-18 13:42 | M38/MS10w | OUT | 29559257 | analysis: 109 618 runs (weaker walls, larger region), no `zero`; converged min f 2.5e-9; the lowest f (about 3e-10) are unconverged (nostep / maxit, relative gradient 5e-3 - 4e-2) and most lie near W0 = 0 (W0/H^3 about 2e-3 - 4e-3), as M38's near misses; coverage f1/n = 0.76, Chao1 6.6e5 |
| 11-18 15:13 | M35/S1 | OUT | 29533625 | AXPiia3 ((ii-a) on (-1/2,4,1/2,1/2), the slice with h^ = 0) at 65521: TIMEOUT at 6 h; generator 20 min, then target nr2 ran about 5.6 h without answer (other (ii-a) slices: 0.5-1.4 h per target). h^ = 0 is a guard value of M35's lines: the system there is harder, not decided. 32009 (29533631) still running |
| 11-18 15:51 | M27/AXP2h | OUT | 29415900 | guard locus h0 = 0 of (AX)(ii-a) (one parameter g0), 65521: nr2, s1v, nr3 each stopped by the per-target timeout (7 h 47 min), no answer |
| 11-18 15:51 | M27/AXP2h | SUB | 29570940, 29570941 | 32009 run 29415901 cancelled after 4 h 51 min (same per-target timeout would have repeated); both primes resubmitted with TARGETS=nr2, MS_TIMEOUT=170000, 48 h, 32 cores, 380G, -m 2000 |
| 11-18 16:18 | M39/gen_solve-test | SUB | 29573095, 29573096 | cluster test of `swarm/M39/qslib/cluster/gen_solve.sh` (M39 result.md Sec. 6): A with a missing target (expected exit 1, job FAILED), B without (expected exit 0); 2 cores, 4G, 15 min |
| 11-18 16:27 | M39/gen_solve-test | OUT | 29573095, 29573096 | gen_solve.sh works on the cluster: A (missing target) printed UNIT / BASIS / NO ANSWER correctly and exited 1, B exited 0. But both jobs show COMPLETED: `shell_job.sbatch` swallowed the exit status. Fixed: it now ends with `exit $rc` (sbatch copies scripts at submission, so queued jobs are unaffected); afternotok replacements now work with gen_solve.sh |
| 11-18 17:52 | M35/S1 | OUT | 29533631 | AXPiia3 (h^ = 0 slice) at 32009: TIMEOUT at 6 h, as at 65521 (generator 27 min, target nr2 without answer). The h^ = 0 slice of (AX_p)(ii-a) stays undecided; AXPiia2b (29533633) still running |
| 11-18 20:54 | M31/LD | OUT | 29530689-91 | lifts over Q(h0) of the line 16 h0 + g0 = 0 in orders C, D, E: C and E gave nothing in 11.5 h; D finished (PARAMETER_LIFT_DONE, 10 h 39 min, 7.6 GB) but its verify and gcd steps were cut by the time limit |
| 11-18 20:54 | M31/LD | SUB | 29596214 | `lineD_verify.py D` + gcd of the targets D_D and D_B (`lineD_gcd_DB.py`, a copy with read('D'), untracked on the cluster); 2 cores, 64G, 6 h. `GCD_IS_H0_POWER` closes (AX)(ii-b) on the line over Q (up to the reduction certificate, referee M31) |
| 11-18 20:54 | M35/S1 | OUT | 29533633 | AXPiia2b ((ii-a) on (-1,-6,2/3,1/5)) at 32009: nr2 `[1]`, ni2 `[1]`, base basis {ni2, nr3, nr2}: this slice now at both primes |
| 11-18 20:54 | M25/ZU, M25/ZE | OUT | 29302645-46, 29302841 | old M25 (S)-type line runs: ZU real and imaginary parts `[1]`, ZE real part `[1]` (11-71 min) |
| 11-18 20:54 | M25/G1, M25/Z1a0 | OUT | 29300413, 29300659, 29301386 | G1g0, G1h0 ((P_G), superseded by (AX) via Lemma F) and Z1a0.re: OUT_OF_MEMORY at 128G; not resubmitted (superseded or low priority) |
| 11-18 21:05 | M25/AX, M27/AXP1, AXP2, AXP2h, AXm2h, AXh0 | NOTE | 29399632, 29399643, 29460128, 29532598-99, 29549114-16, 29570940-41 | all 48 h (AX) Gröbner runs cancelled at the user's decision (round-8 plan: locate the exceptional set first; the runs held the memory quota). Left to finish: AXP2 65521 (29430034) and AXh0 65521 (29399636), 24 h limits ending within hours |
| 11-18 22:14 | M41/CEN1 | REQ | - | census of (ii-a) over F_p^2 at 19 primes 67-157 and of (i) over F_p^3 at 37-61, stage 10 (about 123 core-h in 1-core 3G array tasks of ~40 min, restart-safe). Next steps do not wait for it. (swarm/M41/cluster/README.md) |
| 11-18 22:14 | M41/CEN2 | REQ | - | census of (ii-a) at stage 10 on the special lines h0=0, 16h0+g0=0, g0=h0, g0=3h0 at the 32 primes 211-397 (about 40 core-h, 1-core 3G array tasks, restart-safe). Next steps do not wait for it. (swarm/M41/cluster/README.md) |
| 11-18 22:16 | M41/CEN1 | SUB | 29601857-82 (26 arrays, 195 tasks), sentinel 29601883 | as requested: (ii-a) over F_P^2 at 19 primes 67-157, (i) over F_P^3 at 37-61; 1 core, 3G, 3 h, mit_preemptable; outputs ~/orcd/scratch/orch/out/M41/cen1/; the sentinel M41-CEN1-done ends when all arrays are done (the watcher ignores the array tasks) |
| 11-18 22:16 | M41/CEN2 | SUB | 29601884-89 (partial) | only the line h0 = 0 at the six primes 211-239 went in: the cluster caps a user at 256 queued jobs, array tasks counted (QOSMaxSubmitJobPerUserLimit). The rest of CEN2 (h0 = 0 at 241-397; the lines 16h0+g0=0, g0=h0, g0=3h0 at all 32 primes) is submitted when CEN1 drains |
