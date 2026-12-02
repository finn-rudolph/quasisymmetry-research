# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R13 (`rounds/R13/LANES.md`), opened 28 Nov 21:02. **Closing
since 1 Dec 21:30** (the user chose the graph merge, 1 Dec): it merges everything since 7f3423a (R12 was never closed,
so R12 and R13 together; 20 review files incl. `swarm/X59/REVIEW_2.md`).

## Now (1 Dec 21:35)

- **Direction (the user, 30 Nov-1 Dec):** off the Taylor/jet route for (AX)(i); geometric and global arguments,
  "geometry and beauty", no patchwork. Lanes at most about 4 h (memory: lane-time-limit). Independent astra-ultra lanes
  with short briefs; referees start at once without asking; lanes only with the user.
- **Round close in progress** (`rules/ORCH.md`, A round's life): graph-merge agent (Opus xhigh, cores 12-13; given the
  "For R13's close" notes below by message) and record agent (`rounds/R13/RESULTS.md`, cores 14-15), side by side.
  Next: the record's referee (`rules/close/RECORD_REFEREE.md`), then the drafter applies its corrections; review diffs
  (`swarm/sw facts check`), commit; push needs the user (auto-mode denies pushes); then
  `swarm/ORCH/open_round.sh 14`, which carries X64, X65 and the cluster jobs over.
- **Write-up agent** (Opus xhigh, cores 16-19): `reports/geometric.tex`, the geometric partial results (M126, X59-X63)
  with referee grades; guide.tex untouched.
- **Running lanes:** X64 (cores 0-7, until 23:28; M126's (R4): finite type of levels <= 4 at W != 0, mod p, 1-h gate)
  and X65 (cores 8-11, until 23:28; where positivity enters). Briefs by the orchestrator. On each end: collect, referee.
- **The geometric route so far (1 Dec):** degenerate-axis route closed by all referees (X59, X62 solved a_F = a_G = 0;
  stellarator corner open and not reachable; X63: the limit mechanics does not exist at W != 0). Best new partial
  result for (N): X60's sign theorem near non-circular spherical curves (no field bounds).
- **Cluster** (ssh back 1 Dec 21:4x; watcher restarted by this session as a background task, restart after every
  exit): CERT21D 31130767 RUNNING (25 h 52 of 48 h at 21:45). UNIVPURE7 timed out (no answer), CONES 65521 = 65519
  (9/10 UNIT, M60 OOM): OUT rows 21:49; referee addendum done (88a1b9d: nine planes UNIT at two primes, CLAIM;
  for the next merge). Optional resubmission (the user decides; the referee does not recommend it): cone_M60 in the
  chart h = 41, two jobs (one per prime), 32 cores, 380G, 12 h; one line in gen_cones.sh (addendum Section 4).
- Tooling: `swarm/sw run` takes SW_CORES and SW_THREADS (42c5f71). Suggest to the user a line in `rules/REFEREE.md`
  (theirs): referees run with `SW_CORES=<their cores>`.
- M127 (Opus xhigh Agent, cores 16-19, about 2 h, from 21:5x; the user): M120's weights vs M123's grading; on its end: a
  referee.
- Next free IDs: M128, X66.

## Cluster jobs of M120 and M123 (from 30 Nov; still to read)

- **CERT21D** (31130767, resubmitted 30 Nov 19:41; exact certificate for LUPROBE21B, part (b) at every (h0, g0) with
  g0 != 0, CLAIM): on CERTIFICATE OK **tell the user first**; then the two-checker run (`swarm/M120/review/refcheck.py`,
  about 3x the certificate's size in memory), a referee, and PROOF_B.md.
- UNIVPURE7 (30972319): second engine for degree 19; ranks must match LUCERT18/19. A referee addendum is due for
  ILINE6 (REFCHK2 passed): batch with CERT21D.
- CONES 65521 (31055221): when it ends, an OUT row, then one referee addendum for both CONES jobs.
- FAILED and not resubmitted (the user decides; low value off the jet route): FAMILIES chart_h1 (needs about 1.5 TB),
  five LINES, PLANE2. The local checkpoint
  `swarm/M123/scratch/lane/cert/1m2s_D46.cert.work/` (1.4 GB) is superseded; deleting it needs the user.

## For R13's close (sent to the merge agent)

- The batched short referee of 27 Nov (31c0dfc: M93, M107, M108, X43's check, M109) already made its graph changes.
  M112 and M115 only propose graph changes (old format). X47's review change in 50c48bc is wording only. By the
  user's decision: M115's three optional side facts, M117's list (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`), M112
  (AXREPRO checked), M119's review. M120, M122, M123 (changes to [7773d0ac], [0ffe66e9], [1de2d8ff], [73f54d5f] and
  two new facts), M124. X59's REVIEW_2 fact 13 is superseded by X62.

## Waiting for the user

- Push (all commits since aba0f89 are local): `! git push origin swarm`, or allow pushes.
- Older, from 30 Nov, probably overtaken by the move to the geometric route: follow-up lanes A-C on (AX), cancelling
  lineA, the rule wording against patchwork, the REFEREE.md "Do not commit" vs `sw ask` problem, the held next lane
  (theory of the cokernel at infinity, D5), X58's parked lanes.

## Outside the repository

- `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint). The experiments of
  27-28 Nov: `~/Code/astra-AX`, `astra-AX0`, `astra-ultra-AX` (copied into the swarm).
