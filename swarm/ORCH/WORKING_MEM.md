# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R13 (`rounds/R13/LANES.md`), opened 28 Nov 21:02; aim:
(AX)(ii-a) at every real (h0, g0), then (i) by the same method (`rounds/R13/STRATEGY.md`). R13's close merges
everything since 7f3423a (named at the top of R13's `LANES.md`).

## Now (30 Nov 09:35)

- **No lane running; M123's referee running.** The overnight mandate of 30 Nov 00:00 has lapsed (the user, 09:4x):
  lanes start only with the user; referees always start at once, without asking. Never without the user: closing
  the round, graph changes, rules.
- Lane time limit: at most 5 h (the user, 30 Nov). Workstation memory: one 9 GB cap for all agents' runs.
- Watcher: started 09:2x by this session (background Bash; restart after every exit):
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`.
  The ssh ControlMaster was renewed 30 Nov 08:2x (24 h); after a drop the watcher stays alive but silent.
- Next free IDs: M125, X59, S2.

## M123 ((i) at stage 10 by family certificates): ENDED 08:55, referee running

- **Referee started 09:4x** (Opus xhigh, cores 0-7, 6 GB; ID in `swarm/.state/M123.referee`). It reviews what is in;
  its cluster requests (refcheck on the LINES certificates, kept on the cluster) come as `swarm/M123/cluster/README.md`
  sections, which I submit; later results of M123's jobs go to it as addenda. REFCHK (31074269): all four line
  certificates pass its refcheck (10:16, relayed). Final `swarm/M123/result.md`
  (a315064). `pgrep -f` pitfall (result.md §12): wording for COMMON.md proposed to the user (09:4x).
- Exact by the lane's two checkers (cluster, `rounds/R13/JOBS.md`): LINES 36s, 3m12s, 3m7s (08:29), **1m2s (09:19:
  CERTIFICATE OK, sha256 d50c7dcd..)**. So M123's local checkpoint `swarm/M123/scratch/lane/cert/1m2s_D46.cert.work/`
  (1.4 GB) is no longer needed (result.md §7); deleting it was refused by the permission check: the user decides.
- Its cluster jobs still out, how to read them and which to cancel: result.md §8. In short:
  - FAMILIES chart_h1 at 65521 (31049913) and 65519 (31049914), 760G each, running since 02:54: decisive.
  - LINES running: 1g1 (31054940, preempted, restarted from scratch 09:10), 3g2 (31054946, lifting), hm72
    (31054957, D = 53, lifting), M60gen (31054958, D = 55, lifting; runs from bd5099c, target < 2^63, kept), lineA
    (31054959, D = 55, lifting; first to cancel if memory is short).
  - Waiting for memory (QOSMaxMemoryPerUser): CONES 31055221/31055222 (cancel if both chart_h1 are `[1]`), PLANE2
    31060928 (cancel if chart_h1 at 65519 is `[1]`).
  - Each end: OUT row (`cluster_out.py`, logs as `rounds/R13/cluster_out/M123_<REQ>/<TAG>_<job>.txt`), relay to the
    user; the check goes to M123's referee.

## M120 ((ii-a) at finite stages): refereed; cluster jobs still out

- Review `swarm/M120/REVIEW.md` (c8d6c99 and the addendum 898582c): E1-E8 ACCEPTED, ILINE7 and MODELCERT ACCEPTED
  after REFCHK1; P1-P5 CLAIM. Every later CERTIFICATE OK of M120's jobs needs the same two-checker run (README
  REFCHK1, `review/refcheck.py`) and a referee. Follow-up lanes proposed to the user (29 Nov 22:00), not agreed.
- **CERT21D (31040320, M122's code, 1000G, 48 h from 02:10)**: the exact certificate for LUPROBE21B's mod-p result
  (kappa^2 g^17 r2 in the universal stage-17 ideal at degree 21: part (b) at every (h0, g0) with g0 != 0, CLAIM).
  LU done 04:36 (`abcd.out.lu`); lifting 500 steps by 08:22 (about 26 s per step; checkpoint `abcd.ckpt`); a
  preemption restarts the same job from the LU file and the checkpoint (CERT21E no longer needed). On CERTIFICATE
  OK: **tell the user first**; then the two-checker run (refcheck.py needs about 3 x the certificate's size in
  memory), a referee, and PROOF_B.md (M120's conditional write-up) to be completed.
- UNIVPURE7 (30972319, Singular, running since 29 Nov 13:45): second engine for degree 19; its ranks must match
  LUCERT18/19. A referee addendum is due for ILINE6 (REFCHK2 passed 02:41): batch both with CERT21D.
- The Singular route (UNIVPURE7B, UNIVCERT7B) duplicates the LUCERT jobs: cancel only if it blocks more urgent jobs
  (the user, 29 Nov).
- Tools: M122's resumable probe and LU file, with M124's fixes (`swarm/M122/REVIEW.md`, `swarm/M124/REVIEW.md`):
  for long jobs at risk of preemption, not a default (the user). M124's small open fixes (old logs under
  --reuse-probe: compare the whole header incl. --newvars, require a header, hash the commit record) are due before
  --reuse-probe is used on M120/M122 logs.

## Waiting for the user

1. Follow-up lanes proposed to the user (30 Nov 09:4x; M120's of 29 Nov 22:00 folded in), not agreed. Next lanes
   in R13's `LANES.md`: theory of the cokernel at infinity (assessment D5, `rounds/R13/astra_ultra_assessment.md`),
   held.
2. Parked: X58's four lanes (STRATEGY.md: none serves (i) or (ii-a) directly); exact Q-models as tool facts.

## For R13's close

- The graph merge reads every review changed since 7f3423a. The batched short referee of 27 Nov (31c0dfc: M93,
  M107, M108, X43's check, M109) worked under the old rules and already made its graph changes: tell the merge not
  to repeat them. M112 and M115 changed nothing; their `REVIEW.md` only propose graph changes (old format). The
  change to `swarm/X47/REVIEW.md` in 50c48bc is wording only. On top, by the user's decision: M115's three optional
  side facts, M117's list (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`), M112 (AXREPRO checked), M119's review. Also M120's
  review with its proposed fact texts, M122's and M124's reviews, M123's once refereed.

## Outside the repository

- The experiments of 27-28 Nov: `~/Code/astra-AX`, `astra-AX0` (copied into `swarm/M112/astra/`,
  `swarm/M115/astra/`), `astra-ultra-AX` (copied into `swarm/M119/lane/`).
