Last updated 2026-11-23 20:42 by M84 (Claude Opus 5.5)

# M84 notes

Status: stopped at the budget (21:00). Tasks done except the plane-size measurements, which run on the cluster
since 19:43-19:49 (trends in INFRA.md Sec. 3). Report:
`rounds/R10/algorithms/INFRA.md`; result: `result.md`; jobs: `cluster/JOBS.md`.

## Results (details and evidence words in INFRA.md)
- Task 1: master 0ae16f24 built (znver4/spr/v3); same answers, 4.2-6.1x faster on two known-[1] lines on two node
  types, symbolic preprocessing 20-25x faster, memory +30-38 %; make check 97/97 x 3 builds; pitfall table on
  master: 20 of 30 silent rows refused, 10 still silent, 1 new. `-V` prints 0.11.0; `--elim-drl` on by default.
- Task 2: DMTCP v4.2.0 in ~/opt; `cluster/msolve_ckpt.sbatch`; requeue + restore on another node (same CPU model)
  and continuation by resubmission after a TIMEOUT both gave the reference's answer and F4 statistics.
- Task 3: plane jobs running since 19:43-19:49 (master -m 300 at 65521 and 65519; 0.11.0 -m 0 checkpointed). The
  -m 0 run had processed 2.25x the reference's pairs after 50 min (12.1 GB). Line data: -m 0 gain 1.27x (h0 = 1,
  assessment) and 1.06x (l1, this lane).
- Task 4: Groebner.jl 0.10.11; plain 72 s (msolve 0.11.0 170-175 s on the same cores); learn 6.6x plain; apply at
  the learned prime slower than plain; traces from 16-bit primes replay nowhere else (8/8 pairs fail), 31-bit to
  31-bit replays (181-187 s vs plain 109 s).
- Task 5: no fork; (b) in master; (a) 1.5-2.5 person-days minimal, 13-17 full; only with 31-bit primes.

## Dead ends
- Groebner.jl traces for second primes at 16-bit primes (fail; scope: this line, Groebner.jl 0.10.11; 31-bit works
  but is slower than a plain run there).

## Next
- See result.md, Next steps (the three plane runs, master on znver4 / E_T lines, the qslib pin).
