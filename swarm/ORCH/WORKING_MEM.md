# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R14 (`rounds/R14/LANES.md`), opened 2 Dec 00:48 after R13's
close (ed99654). Its aim is not yet agreed with the user.

## Now (2 Dec 00:50)

- **Direction (the user, 30 Nov-1 Dec):** off the Taylor/jet route for (AX)(i); geometric and global arguments,
  "geometry and beauty", no patchwork. Lanes at most about 4 h (memory: lane-time-limit). Independent astra-ultra lanes
  with short briefs; referees start at once without asking; lanes only with the user.
- **Running (2 Dec from 09:2x, 4 h each; the user chose all four panel lanes):** M129 closure at finite W (Opus max,
  cores 4-7), M130 rigidity at infinity (Fable xhigh, 8-11, gate 1 h), M131 stage-11 universal degree (Opus xhigh,
  12-19, measurement, job spec not registered), X66 foliation of tori with pressure (astra via codex_lane.sh, 0-3,
  CODEX_HOURS=4). On each end: LANES usage, a referee at once. Strategy panel: `rounds/R14/strategy/`; referee
  note on Opus's composed claim: `swarm/ORCH/review_R14_composed_claim.md` (CLAIM holds; for the next merge and the
  R13 table rows; guide.tex Theorem 1 status paragraph out of date).
- **Job S** (M128/JOBS, the user: one point): stage 1 31335058 OK (controls 8/8); rab runs 31335059, 31335060 queued
  (256G, 48 h, CKPT_ONE=1, worktree ../mhd_m128_jobs at 41d2b5a). On the end: OUT rows, readout.py (README Reading),
  delete ans/<TAG>_rab.ckpt/, then the worktree. A detector only (panel, referee).
- **For the next merge** (refereed after ed99654): X64, X65, M127, M128 reviews, M123's CONES addendum, the composed-claim note.
- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user). The beta = 1 grading (M127 review) only if CERT21D fails for resources.
- `reports/geometric.tex` (586a07e): the geometric partial results with referee grades; guide.tex untouched.
- **Watcher:** background task by3wfeyld (restarted 2 Dec 09:2x); restart after every exit.
- Pushes: the orchestrator pushes after each commit (the user, 2 Dec).
- Tooling (2 Dec): `swarm/sw` refuses a non-integer SW_MEM_GB and warns about a "|" inside a LANES cell (it made R13's
  X63-X65 rows look live); the collect hint says git add -f for ignored evidence. Suggest to the user a line in
  `rules/REFEREE.md` (theirs): referees run with `SW_CORES=<their cores>`.
- Next free IDs: M132, X67. Astra in the repo: `codex_lane.sh` (memory astra-via-script).

## Cluster jobs of M120 and M123

- **CERT21D** (31130767, resubmitted 30 Nov 19:41; RUNNING, 28 h 22 of 48 h at 2 Dec 00:18; exact certificate for LUPROBE21B, part (b) at every (h0, g0) with
  g0 != 0, CLAIM): on CERTIFICATE OK **tell the user first**; then the two-checker run (`swarm/M120/review/refcheck.py`,
  about 3x the certificate's size in memory), a referee, and PROOF_B.md.
- UNIVPURE7 (30972319): second engine for degree 19; ranks must match LUCERT18/19. A referee addendum is due for
  ILINE6 (REFCHK2 passed): batch with CERT21D.
- CONES 65521 (31055221): when it ends, an OUT row, then one referee addendum for both CONES jobs.
- FAILED and not resubmitted (the user decides; low value off the jet route): FAMILIES chart_h1 (needs about 1.5 TB),
  five LINES, PLANE2. The local checkpoint
  `swarm/M123/scratch/lane/cert/1m2s_D46.cert.work/` (1.4 GB) is superseded; deleting it needs the user.

## Waiting for the user

- Older, from 30 Nov, probably overtaken by the move to the geometric route: follow-up lanes A-C on (AX), cancelling
  lineA, the rule wording against patchwork, the REFEREE.md "Do not commit" vs `sw ask` problem, the held next lane
  (theory of the cokernel at infinity, D5), X58's parked lanes.

## Outside the repository

- `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint). The experiments of
  27-28 Nov: `~/Code/astra-AX`, `astra-AX0`, `astra-ultra-AX` (copied into the swarm).
