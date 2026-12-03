STATUS 20:50 | now: ending; result.md written | since last: CERT21F requested (sw ask); beta = 1 assessed (not cheaper); LIFTTIME5003 (31410055) still pending on node5003 | next: none (CERT21F is the orchestrator's; LIFTTIME5003 optional)

# M135 notes

The brief: diagnose CERT21D's slow lifting and fix it, or use the beta = 1 route. Final report: `result.md`.

## Done

- **Diagnosis (exact).** M122's lifting opens one OpenMP region per row of the LU in each of the two triangular
  sweeps, about 424000 regions per step. The cluster wrappers export OMP_WAIT_POLICY=PASSIVE, so the workers sleep and
  are woken (futex) at every region: 26 s per step on node4900, 255 s on node5003, one core busy.
  - On node3609, M122's own sweeps: 17.5 s per step under PASSIVE, 4.95 s under ACTIVE.
  - M135's blocked sweeps: 1.27 s (bound), 1.47-1.72 s (unbound), 1.74 s (PASSIVE).
  - Node read bandwidth: 226 GB/s.
  - Evidence: `cluster/lifttime_31409367.log.txt` and the table in `cluster/README.md`.
- **Fix:** `lane/dixon_abcd.c`, `lane/maccert.py` (and copies of lucert_auto.py and luprobe.py).
  - Tests `tests/run_tests.sh` -> `tests/results.txt`: S1-S6, all PASS, bit-identical certificates and digits.
  - On the real LU: digits identical to CERT21D's for steps 501-532.
- **CERT21F** requested (`cluster/README.md`; `swarm/sw ask`).
  - Continues CERT21D from its 1000-step checkpoint with M135's code.
  - Resources: 32 cores, 1000 GB, 48 h; pinned worktree at 1817fbb or later.
  - Expected time: 16-32 h.
- **Steps needed** (heuristic): 31000-51000 (DEN 480k-790k bits). Basis: bits per unknown of the earlier certificates.
- **beta = 1** (heuristic): the lifting would take 0.25-0.4x as long, about 4-8 h. But it needs a weight search,
  probes, new code, a universal probe, a new LU and a new proof transport, and its degree prediction may be wrong.
  Not cheaper overall than finishing D = 21 now. Not pursued.

## Cluster jobs (all in `cluster/README.md`)

- LIFTTIME 31409081: cancelled after 19 s (resubmitted with more variants).
- LIFTTIME 31409367: done 20:31-20:39, node3609.
- LIFTTIME5003 31410055: pending; pinned to node5003 (to measure the 255 s node). Optional.
- CERT21F: requested, not submitted by M135 (it writes in CERT21D's directory, so it goes through the orchestrator).

## Dead ends

- None. The variant E of LIFTTIME (M122's sequential reduction) was added after the submission and did not run. The
  parallel reduction takes 6-8 ms per step, so E is not needed.

## If continued

- Read CERT21F's `TIMES per step` lines and `abcd: N lifting steps` lines in `../out/M120/LUPROBE21B/cert21.log`.
- If CERT21F is preempted often: NUMA-aware column ownership in the sweeps, or 64 cores over both sockets (result.md,
  Section 8).
