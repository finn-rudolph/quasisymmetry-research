# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R14 (`rounds/R14/LANES.md`), opened 2 Dec 00:48 after R13's
close (ed99654). Its aim is not yet agreed with the user.

## Now (2 Dec 00:50)

- **Direction (the user, 30 Nov-1 Dec):** off the Taylor/jet route for (AX)(i); geometric and global arguments,
  "geometry and beauty", no patchwork. Lanes at most about 4 h (memory: lane-time-limit). Independent astra-ultra lanes
  with short briefs; referees start at once without asking; lanes only with the user.
- **No lanes running.** All of R13's lanes and referees ended (X59-X65, M127). The geometric route so far: the
  degenerate-axis route is closed (X59, X62, X63); bound-free (N) neighbourhoods near non-circular spherical curves (X60)
  and planar curves passing a closure-moment test (X65, stellarator-symmetric example); (R4) open (X64; the decisive
  W-free test is beyond a 1 TB node). The frontier: (N) with abs(W) bounded away from 0, which nothing touches yet.
- **For the next merge** (refereed after ed99654): X64, X65, M127 reviews, M123's CONES addendum (R14 LANES, open items).
- **Cluster decisions for the user:** Job S (X64 review: stellarator-symmetric (R4), msolve, 2 primes x 2 points,
  64-256 GB, <= 24 h); cone_M60 in the chart h = 41 (two jobs, 32 cores, 380G, 12 h; M123 CONES addendum Section 4).
  Do not submit PLINE or PUNIV (M127's referee). The beta = 1 grading (M127 review) only if CERT21D fails for resources.
- `reports/geometric.tex` (586a07e): the geometric partial results with referee grades; guide.tex untouched.
- **Watcher:** background task befsx3ty7 (restarted at R14's opening); restart after every exit.
- Tooling (2 Dec): `swarm/sw` refuses a non-integer SW_MEM_GB and warns about a "|" inside a LANES cell (it made R13's
  X63-X65 rows look live); the collect hint says git add -f for ignored evidence. Suggest to the user a line in
  `rules/REFEREE.md` (theirs): referees run with `SW_CORES=<their cores>`.
- Next free IDs: M128, X66.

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

- Push (all commits since aba0f89 are local): `! git push origin swarm`, or allow pushes.
- Older, from 30 Nov, probably overtaken by the move to the geometric route: follow-up lanes A-C on (AX), cancelling
  lineA, the rule wording against patchwork, the REFEREE.md "Do not commit" vs `sw ask` problem, the held next lane
  (theory of the cokernel at infinity, D5), X58's parked lanes.

## Outside the repository

- `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint). The experiments of
  27-28 Nov: `~/Code/astra-AX`, `astra-AX0`, `astra-ultra-AX` (copied into the swarm).
