# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R14 (`rounds/R14/LANES.md`), opened 2 Dec 00:48 after R13's
close (ed99654). Aim (the user, 2 Dec): lanes from the strategy panel (`rounds/R14/strategy/`, the user's `critic.md`).

## Now (2 Dec 11:00)

- **Follow `rules/ORCH.md` literally** (the user, 2 Dec): briefs by a brief writer (its prompt: the agreed lines, the
  setup, its cores); show the briefs to the user and launch on their go; referee prompts name only the lane, cores,
  who runs beside and decisions taken; lanes on cores 0-15, the orchestrator's runs on 16-19; lanes in the repository
  always have the cluster; ideas lanes Fable or Astra, Opus for measurements, brief writers, referees.
- **X73 done and refereed** (632c75b): constant curvature => Killing at level 5 (ACCEPTED); (R5) iff curvature constant;
  proposed next: curvature poles and zeros at level 5. No lane running now except M132 (paused).
- **Paused:** M132 (Opus Agent, cores 4-7) after 1 h 53 of 4 h, waiting for C29t, C37/C37t, C41/C41t, C53/C53t, C61/C61t,
  R2 (then R3, R4 if R2 is quick). Resume it (SendMessage to its agent) when the answers are in, with 2 h 07 left; write
  each answer to `swarm/M132/INBOX.md`. Its referee runs now on cores 12-15 (the finished parts).
- **X72 done and refereed** (6cc23bb): vacuum neighbourhood rigidity near tori of revolution (in outline), axis theorem and
  J.B = 0 (ACCEPTED). M132's level-5 finding confirmed by a second referee (helical-axis germs are Killing at level 5).
- **Not to other lanes until checked:** M132's mod-13 candidate (the user).
- **X67 done and refereed** (3af23fe): (N) at level 4 is (R4) on periodic orbits; proposed next: (R4) near resonant
  helices (asked the user).
- **Settled today:** Job S ALL KILLING at seed 7, both primes (detector result; refereed, `swarm/M128/REVIEW_JOBS.md`).
  X68-X70 not launched (brief writer's first tests, their BRIEF_NOTES). (N_sigma) at CLAIM for all parameters via
  Theorem 1 (`swarm/ORCH/review_R14_composed_claim.md`). M129-M131, X66 dropped (orchestrator briefs).
- **For the next merge** (refereed after ed99654): X64, X65, M127, M128 (+ REVIEW_JOBS) reviews, M123's CONES
  addendum, the composed-claim note (R13 table rows; guide.tex Theorem 1 status paragraph out of date), X68's notes.
- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user). The beta = 1 grading only if CERT21D
  fails for resources.
- **For the user (rules are theirs):** `rules/CLUSTER.md` line 50 "-l 44 at primes in (2^15, 2^16)" excludes 65537
  (Job S's referee: harmless; "a prime above 2^15"); `rules/REFEREE.md`: referees run with `SW_CORES=<their cores>`.
- **Watcher:** restart after every exit (current background task in this session).
- Pushes: the orchestrator pushes after each commit (the user, 2 Dec).
- Next free IDs: M135, X75. Astra in the repo: `codex_lane.sh`.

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
