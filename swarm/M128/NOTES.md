STATUS 08:20 | now: done (request JOBS written and registered; nothing submitted) | since last: stage-1 script tested end to end, exact-mode smoke, guard weights 1/4/16 compared, result.md | next: wait for the user's approval and the orchestrator's submission

# M128 notes

Start 07:26 (2 Dec). Limit about 1 h, stop by 08:56. Ended 08:20.

## Done (details and commands: result.md)
- `gen_jobS.py` (referee's sym_fix.py reduction; r4_mod imported read-only, sha256 checked; integer constants, same
  point at both primes; qslib write_input + lint; kinds main/rab/ctl/kill + tests ctlrab/kill3rab; guard weight 4).
- New: sign group of order 4 on V_sigma; quotient chart X = k^2, B = bet^2, Z = k gam bet (`--chart xbz`).
- `readout.py`, `cluster/jobS_prep.sh`, `cluster/SHA256SUMS.txt` (32 inputs), `cluster/README.md` JOBS.
- Positive control OK at 8 of 8 TAGs; read-out known-answer tests pass; smoke runs past parsing in both charts.
- Guard weight: g1 out of memory in 5 s; g4 374 s to 5 GB; g16 3.8 GB at 150 s (not decided vs g4).

## Pending
- Cluster request JOBS (registered with `swarm/sw ask M128 JOBS`); not submitted (the user approves).

## Dead ends
- Neither chart finishes on the workstation within 5 GB (collapse phase of F4, basis and pairs grow).
