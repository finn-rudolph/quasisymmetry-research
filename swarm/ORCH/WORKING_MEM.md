Last updated 2026-11-27 15:21 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`, `rules/COMMON.md`, `rules/REFEREE.md`. Files: `INDEX.md`. Current round:
`rounds/CURRENT` (R11). Lanes, planned lanes and open items: `rounds/R11/LANES.md`; ideas and the ledger:
`rounds/R11/IDEAS.md`; results: the knowledge graph (`swarm/sw facts render --index`, full `render`); lessons:
`knowledge/INDEX.md`; round 10's record: `rounds/R10/RESULTS.md` (refereed); history of round 10: its frozen files.

## Fresh session: first steps

1. `git log --oneline -30`; read this file, `rounds/R11/LANES.md`, `rounds/R11/IDEAS.md`, the tail of
   `rounds/R11/JOBS.md` and `rounds/R11/BULLETIN.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. If ssh says "Permission denied", ask the user
   for `! ssh engaging true` (Duo; the login expires about daily). Before every submission: `git push`, then on the
   cluster `cd ~/orcd/scratch/orch/mhd && git pull -q --ff-only origin swarm`; jobs whose code may change run from a
   pinned worktree (`rules/CLUSTER.md`). Outcomes: `swarm/ORCH/cluster_out.py <lane>/<request> <ids>` (sacct finds the
   log; `-o` only when it does not, with the .out/.txt log path under out/), then `--meaning "..." --append`.
3. Watcher, as a background Bash task; on each exit read its output, act, restart it:
   `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-' bash
   swarm/ORCH/watch_cluster_local.sh`. Its queue snapshot persists (`swarm/.state/watch_queue.txt`), so jobs that ended
   while the session was closed or ssh was down are reported at its first good poll.
4. Codex lanes are launched detached (`setsid nohup ... & disown`); a PAUSED Codex lane is resumed with CODEX_THREAD.

## Policies in force (details in the rules)

- Lanes: at most 4 at once; no time limit, no checkpoints, effort xhigh for every agent (max only on the user's go
  after repeated walls); a prior-art check and brief before a new lane (ORCH.md, A lane's life, 2); the referee at the
  end; an unfinished lane is resumed or followed up on the referee's word. Usage of every lane and referee into LANES.md.
- Cluster: free; lanes request freely and pause for the answers; submit their ASK lines at once (16-32 cores, up to
  380 GB, 48 h; msolve: rules/CLUSTER.md; DMTCP for long runs). Exclude node1305, node4802, node4803, node4100-c1, node5702-c1, node5800-c1 (the drivers do). A decisive OUT row
  gets its cluster-result check promptly (round 10's lesson: the chart AN plane waited 1.5 days). A script that ends
  without its answer exits 3 (COMMON.md); older pinned worktrees (e.g. mhd_m85a at 44f643d) still exit 0 on NO
  ANSWER: read the log, not the Slurm state.
- IDEAS: ideas only, never results or assessments; carried entries bear on the goals and have a concrete first test;
  an entry set aside gets a clear reason. Next free numbers in R11: I75, U32.
- The user values decisions taken and explained afterwards (rules/ORCH.md, Role); still ask for big rule
  changes, money (AWS only when asked), destructive actions. Cancelling cluster jobs: rules/CLUSTER.md (a good reason suffices).
- Privacy: never commit cluster user names, cluster home paths or e-mail addresses; strip every copied log with
  `sed -E 's#/home/[^ ]*#~#g; s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g; s#[a-z0-9]+@orcd-login#USER@orcd-login#g'`;
  `ls -l` on the cluster prints the user name as owner: use `ls -lgG`. `reports/notes.md` is the user's: never commit it.
- Times in files: always from `date`, never written by hand (several wrong times in round 10).

## Round 11: what we want to do now

Round 11 opened 24 Nov 17:24. Round 10's close, the clean-ups and M90 are DONE. The aim stays (AX)(i), the open core
(container theorem 30948700 ACCEPTED; E_T open); (ii-a)'s first target f55883cb is now decided mod p in every piece at
two primes (checked 25 Nov), missing only over Q. New fact 4fdfb117 (M89): Theorem 1 holds off pi(E_T(R)) u
(pi(E_A(R)) x {0}) with no open input, so the first target matters only over pi(E_A(R)) (E_A never computed: M92).
**Running (25 Nov):** (at 08:55 a global OOM on the workstation, 15 GB, stopped the session and all agents; all
five resumed by SendMessage at 09:10; fix d38977e: sw runs share swarm.slice, 9 GB in total; COMMON.md: every
computation through `swarm/sw run`. The cluster is at its per-user memory limit (about 4 TB running): 380G jobs wait
on QOSMaxMemoryPerUser; X41's six jobs cancelled on the user's go at 09:09, OUT rows written.)

1. **M86** ENDED and REFEREED (26 Nov 00:06, `swarm/M86/REVIEW.md`, committed): item 3 YES at CLAIM, 65521, h0 = 3
   included; new facts 0ccb5a02 (Lemma R with lengths), 0a191581 (Props. K, V), both ACCEPTED; 3bf648c8 stays open
   (other classes of the line, (c1)-(c3), the plane). FRECON2 nr3wt 30370912 still running: its cluster-result check
   per REVIEW Open ends 1 (a (G'3) failure at 65521 => recheck VERT/VERT2 in Singular alone). Grade-lifting jobs the
   referee proposes (Open ends 2: VERT/VERT2 and Z2's certificate in Singular, (B2) from RADP's cached basis in
   out/M85/RADP/scr_utP_65521, so keep out/M85) not submitted: for the next lane on this line (I81) to decide.
1b. **26 Nov checks for (i)** (the user: conceptual understanding; LANES.md): M94 ENDED and REFEREED (09:58, committed; next step I82: F1..F4 on (AX0)'s stage-9 jets, a finite test). Cores 8-11 free. M95 (I27) answered, no lane; short referee DONE and committed (36dd3176, K72, I27 closed). M96 ENDED and REFEREED (10:49, committed: 75e0c575, 6cde18ab, 2755f7f2; U2, U5 closed). Its I85 bears on M97 (test q + 4hs and Pi at M97's points); I86 on M93. M99 check done (U36 answered numerically) and M98 check done (U34 explained; the user: no lane). M97 ENDED 14:09 and REFEREED 14:47 (committed: 98b7cf3a Z_0 CLAIM cluster-checked, 319e2825, 13108f34, c4630cbc; K70). Keep swarm/M97/scratch/z0_65521.pkl (M103 reads it). Z0CEN running: 101, 107 done (no common zero); the watcher ignores M97-z0cen- since 14:41, COLLECTED 27 Nov 06:19 (OUT row: Z_0 empty at all 15 primes); was: collect the 13 others in one batch (squeue/sacct, grep 'all four: [1-9]', cluster_out.py with all IDs 30608615, 30608617-23, 30608630-34) when convenient, at the latest when the watcher next wakes after ~16:30. Earlier: its cluster jobs SUBMITTED 11:4x: Z0GEN 30604471/72, Z0P 30604473/74/93/94, Z0W 30604475/76/95/96 (ckpt dirs symlinked to gpool), Z0C L, F1 at 65521 30604498/99; the other four Z0C (L, F1 at 65519; V at both) after M93's gate. Z0 65521 OOM at 128G (degree 18, 26 min) -> 30607764 at 380G. M97's ranking for 380G slots (README 'Scheduling'): (1) Z0_w2 and Z0 at 65521, (2) the 65519 twin of the form that gets further, (3) F1F2 forms last; keep Z0C F1. On each further OOM resubmit in that order. A census request Z0CEN will follow. Batched short referee of M98 + M99 DONE and committed (71ee0c04, d6cc5cff; U31, U34, U36 closed). Cores 0-7, 12-15 free locally. Cores 0-3 and 4-7 free. M93: the user's go for the cluster gate (`swarm/M93/PRIOR_ART.md` Sec. 7: 3-4 unit runs, msolve master exact -g 2 -t 16, msolve_ckpt.sbatch, 128G then 380G, one segment; compare the input hashes in `swarm/M93/prior/runs/cluster_gate_inputs.txt`) SUBMITTED 17:0x after W11ALL 65519's [1] (30631645-49); a lane only after the gate answers.
1c. **Afternoon 26 Nov:** M100 ENDED 14:13 and REFEREED 14:48 (committed: f04ab334, 028c727c, K92; I89-I91). M103 check done: no lane; short referee DONE and committed (53994033; K45, K71, K91; I85, U37 closed; I92 new). Cores 0-3 free. M104 ENDED 16:50 and REFEREED 17:17 (committed: K70 rewritten, f254848b; I93, I94). Driver note: msolve_ckpt.sbatch's segment marker should start on a new line (f4prof.py missed a preempted segment); edit when no job uses the driver. P3 g8 30625352 and Q2L 30628081 still running: OUT rows when done; Q2L's result decides a weighted Q2PLANE request (M104 result.md Sec. 1.5). The orchestrator has 16-19 back; 4-7 is M88's (paused). M101 (face s = 0) and M102 (I86) checks: no lane (the user); batched short referee DONE and committed (634ee970; K45, K65; I84, I86, I87 closed; U39 new). Cores 12-15 free.
1d. **Evening 26 Nov:** Astra lane X43 RESUMED 27 Nov 00:04 (cores 8-11; message swarm/.state/X43.resume_msg_1.md: EDISC's factorization, nr2wt, the new cluster rules; work structurally on F488/F514 while PLANEBOUND queues; it may pause again). Earlier: PAUSED 19:06 for PLANEBOUND (Z2 done; nr2wt, nr3wt, Bs running; vtP, Z2P, Bn, utP, rtP, utT, vtT queued; a2vwt cancelled at its request), ECRIT (8 jobs), EDISC 30643227, A2FLAT 30646532. Resume when they answer: CODEX_THREAD=$(cat swarm/.state/X43.thread) CODEX_RESUME_MSG=<file> setsid nohup swarm/ORCH/codex_lane.sh X43 8-11 & disown. NOTE: the watcher shows only ASK lines of the bulletin; read X43's other lines (CLAIM, INFO) by hand. X42: no lane; short referee DONE and committed (I97 closed, I98 conditional on the gate's g0 edge). Cores 0-3 free. I95 CONFIRMED mod p (d8c90967, committed); controls I95CTL, I95SING on the cluster: a [1] from I95CTL stops d8c90967's use. After they answer: ask the user about cancelling ET0's three runs (stage-10 fact, no longer needed for Theorem 1's (i) mod p).
1e. **Guard weights (the user, 26 Nov 18:4x: use them more):** (a) M93's g0-edge twin at zg^4, 128G (30641769) beside the plain one at 380G; (b) a weighted Q2PLANE once Q2L (30628081) answers (M104 result.md Sec. 1.5, cal104.py --write); (c) ET0's three runs CANCELLED 22:54 with the user's approval (memory limit; stage-10 fact given up), checkpoints deleted (650 GB of gpool); (d) M105 ENDED 21:15, REFEREED 21:42, qslib committed (tool fact 4a7cd524). Update the cluster checkout so CALX43/CALM93-style jobs use qslib.calibrate. Rule ADOPTED by the user 21:47 (rules/CLUSTER.md 'Weights', rules/LANE.md item 1): the referee's two changes plus a higher weight (--guards 1,4,16; a plane when the line cannot rank) for runs that decide a statement. K70 points to it (22:03).
1h. **Pending resumes (27 Nov 02:33):** X47 RESUMED 06:19 (message 3: the local colon timed out at 7200 s; NF(h^3) = h^3; slurm back). X43 PAUSED 06:34 for nr3wt (30641380) and A2FLAT (30646532): resume when they answer; hold full Bn/Z2P. X47 RESUMED 07:50 (message 4: HREG4FLAT no reconstruction at 256 primes; HWALL2 raw flags). Slurm was down 02:20-05:50. I95CTL answered: the weighted controls are non-units at both primes (d8c90967 stands). I95SING: stage 11 at 65519 UNIT in Singular (12:29); its 65521 twin and the two controls still running; when all four have answered, a short check records them on d8c90967. X45 ENDED, referee running.
1i. **Q2PLANE DROPPED (the user, 27 Nov 07:51):** 65521 OOM at 380G (06:43), 65519 cancelled after 19 h 34; both checkpoints deleted (490 GB scratch, 357 GB pool). bb4140b9 stays open.
1k. **X48 RESUMED 12:57** (message 7: exact K0QF and its coefficient basis copied; lemma 029cccaf). A resume fails while an earlier turn is still open: check first with pgrep -f '^codex exec resume <thread>'.
1n. **R11 CLOSING (the user, 27 Nov 16:1x; rules/ORCH.md 'A round's life').** Running since 16:2x: X57 (Astra, cores 4-7; R11 IDEAS -> R12 IDEAS, radical sort + synthesis), record drafter (RESULTS.md), cleanup agents for knowledge base, graph, rules/INDEX/templates (all Opus). Next: when all done, the record's referee (Opus); then STATUS.md render, closing notes, process check (Opus), open R12. X43 paused, outlives the round. All referees of today's lanes are done and committed; I112 not launched (the user).
1m. **X51 ENDED 15:28, referee launched (cores 0-3; it also does 1l). Review lanes X54, X55 ENDED 15:17/15:15; their referees (Opus xhigh) launched 15:2x on cores 12-15 and 8-11.** On each report: review the diff, commit only its files, LANES usage, tell the user. X55 REFEREED 15:44 (own files committed 1166689); X54 REFEREED 15:45; both committed. X56's check runs on Sol (the user: fine); its lane on Astra (launcher fixed 9cbdc79). X49's continuation REFEREED 15:28 (committed cc2cb3f; the lift stops at the (h, s) corner; I112): the user decides on A0. Cores 4-7 free.
1l. **For X51's referee (decided by the orchestrator, 27 Nov 15:00):** restate 0d44ccda (b) and 319e2825 with h* s* kappa_6* != 0 in place of (N) and rank A_0 = 13 (X52's referee verified the latter automatic there: `swarm/X52/REVIEW.md` verdict 4, X45 rank.txt); keep their evidence and add the new entry.
1g. **Codex lanes and pauses (27 Nov 02:06):** a PAUSED Codex lane reads nothing; a bulletin post does not reach it. After posting a paused lane's answers, RESUME it (CODEX_THREAD=$(cat swarm/.state/<ID>.thread) CODEX_RESUME_MSG=<file> setsid nohup swarm/ORCH/codex_lane.sh <ID> <cores> & disown). On 27 Nov X47 (paused 00:36, answer 00:48) and X45 (paused 01:02, answers 01:09) sat idle about an hour, and X43's cancellation requests (00:09, 00:19, CLAIM lines) were missed for two hours. The watcher now also wakes on lane lines naming a cancellation or PAUSED (swarm/.state/watch_nask.txt counts those lines too). Check `tail -2 swarm/.state/codex_<ID>.log` for each Codex lane on every wake.
1f. **Strategy (X44, 21:04, rounds/R11/STRATEGY.md, unrefereed):** slots: X43 (resume on its answers), M106 (I96 check), M105 then M93 pricing, I83/I98 (Astra exploration: shear-chain chart at the g0-edge; first test hours). Its exact [checked] kappa_6 = 30 g'(x0) needs a short referee before it enters 68342c39. New idea to enter IDEAS: prune M93's h -> 0 boundary with d8c90967 (STRATEGY Sec. 5).
2. **M88** PAUSED (Opus): T1 plane h0 = 3 UNIT at both primes (both builds now suite-passed; cluster-result check
   due). T2: ET0 charts e24, e32 UNIT both primes; main2B UNIT 65521; running: full ET0 30476306/08, main2A 30478081
   (et0m cancelled 13:23, slowest). T3: W11ALL at 65521 (30482556) UNIT 11-26 03:30 (14 h 08, msolve 161 GiB, -l 44; OUT row; its gpool image deleted): (AX)(i) at stage 11 on all h0 g0 s0 != 0 mod 65521 (CLAIM); 65519 (30482562) RUNNING, about 2x slower per row (row 2328 of 2761 at 13:31), answer about 17:00; w11allp UNIT both
   primes; w11s2 at both primes UNIT. The DRL line et0_gl_drl 30476311 OOM at 190G (no answer, 23:06; not resubmitted, M88 decides). Tell M88 on resuming: M95's check reads (i) on h0 = 0 as a question on the closure of the 536-sheet cover over C0 (all sheets escape as h0 -> 0; `swarm/M95/PRIOR_ART.md` Sec. 2). M88 ENDED 17:05 and REFEREED 18:08 (committed: 0ff527cf). T2 pending: ET0 30476306/08, main2A 30478081 (read per M88 result.md Sec. 4). NEW: I95, the referee found h0 = 0 at stage 11 [1] at both primes locally by M60's pipeline: confirm on the cluster (M88 REVIEW Open ends 2) with a positive control; if it stands, (i) at stage 11 mod p holds on its whole domain.
3. M92 DONE (no lane): certified real E_A jet (5b284e96), K88.
4. **M91** DONE and merged (fdfca11): master the default of qslib and the drivers, fail-closed on the suite registry;
   OMP_WAIT_POLICY=PASSIVE; K89. Cluster checkout pulled. A rebuild of master or an update of the conda env qs's
   flint/gmp/mpfr needs a suite rerun (`python -m qslib.msolve suite`, about a minute per build).
5. Policies of 25 Nov: master trusted (CLUSTER.md); cancel/requeue/nice for a good reason without asking
   (`swarm/ORCH/cancel.sh`); every computation through `swarm/sw run` (COMMON.md; 9 GB shared cap).
6. **Storage plan since 25 Nov 20:10** (K90; rules/CLUSTER.md, Storage): each quota holds with every run at its
   memory peak. Scratch: only Q2PLANE 65519: 30543827 (-l 44) OOM at 380G after 14 h (11:41, 26 Nov); continuation
   30605491 RESTORED its 10:53 image (405G) on node4302 at 12:21 (740000M, CKPT_ONE=1);
   if it does not start within hours, or OOMs again, decide (another 1 TB node of the same CPU type, or give 65519 up). M97's
   Z0P/Z0W images are on gpool (symlinked z0p.ckpt/z0w.ckpt). Pool: only the 65521 continuation 30514006 (0.11.0, node5500-c1, restored from the
   pool image at 19:13, two images, every 2 h; the scratch copy deleted 19:02). gpool (the user's directory in the
   group's shared pool, 4.5 TB cap, nothing outside it is touched; the real path never in git): M88's five runs
   (30476306/08, 30478081, 30482556/62), their `<tag>.ckpt` symlinks to gpool since 19:48-20:10 (copy jobs
   30535941-50, the swaps by a script on the login node, scratch copies deleted). Background: scratch full at 15:30
   killed 65519's first run (30458361); 65521 (30273740, 41.6 h) cancelled and continued from pool on the user's go.
   Check the first writes on gpool (from about 20:24) and 65519's first image.

## Cluster jobs still running (20 jobs at 07:30 on 25 Nov; rows in `rounds/R11/JOBS.md`)

- **M61/IIA10W 30237132 COMPLETED 25 Nov 06:06: UNIT at 65519 with 0.11.0** (input 276258d6, 219-byte answer; OUT
  row 07:26). Its cluster-result check (Opus xhigh) is running (launched right after the OUT row): addendum to `swarm/M84/REVIEW.md`, b9112a7a's
  65519 entry -> 0.11.0, f55883cb's `missing`. Review its diff, commit; then M61's end and its referee.
- node5800-c1 kills jobs within 1 s (exit 0:53, no log): four 380G jobs died there on 24 Nov; excluded in the
  drivers and rules/CLUSTER.md (e711bee), the four resubmitted (b73f00e).
- **M77/Q2PLANE**: 65519 -l 44 (30543827) and the 65521 continuation (30514006) running (item 6). When a run answers: cluster-result check, then fact bb4140b9; delete the
  checkpoint images after.
- **M85's jobs for M86**: above. Resubmission recipe: `rounds/R11/JOBS.md` SUB row 11-25 (shell_job.sbatch from
  worktree mhd_m85a, `M85_SCRATCH=../out/M85/CERTP/<scr> swarm/M85/cluster/job.sh cert <p> <unit> 1 32 160000
  "<theta>"`, 380G, --requeue, --exclude with node5800-c1).
- **X41**: no jobs left (the last six cancelled on the user's go, 25 Nov 09:09).
- Cluster clean-up: mhd_m85a-d when their jobs are done. out/M83 (7.4 GB) and out/M85 (2.3 GB) kept until M86 says
  whether it reuses the families and bases there. Locally: `swarm/M90/scratch/` (git-ignored) can go.

## Next free IDs

M110, X57, S2 (X56: the I112 check (Astra, the user: Astra for the check and the lane), 27 Nov 15:3x, cores 4-7; its report: swarm/.state/X56.check.last.md; on approval launch the lane with codex_lane.sh X56 4-7 (MISSION.md present: lane mode); X54 and X55: review lanes (clusters 4 and 5), launched 27 Nov 15:03; M109: the Stacks mirror and search tool, 27 Nov 14:27; X52 and X53: review lanes (clusters 2 and 3), launched 27 Nov 14:16; X51: the I108 check, 27 Nov 14:09, running; X50: Astra lane, the lift principle (graph cluster 1), launched 27 Nov 12:19, cores 12-15; X49: Astra lane LAUNCHED 27 Nov 12:09 on cores 4-7 (I107, gated after stage A); the check ran from 11:02, running; M108: the I106 check, 27 Nov 09:50, running; X48: Astra structural lane LAUNCHED 27 Nov 09:05 on cores 0-3 (I105 then I104); the check ran from 07:55, running; X47: Astra target lane LAUNCHED 23:37, cores 4-7 ((AX0)(i) over Q; brief from M107), read its bulletin CLAIM/INFO lines by hand; X46: the I102 check (pressure Cramer rule), 26 Nov 23:15, running; X45: Astra exploration lane LAUNCHED 22:24, cores 0-3, read its bulletin CLAIM/INFO lines by hand; the user 23:13: X45 to think about structure, not giant jobs (bulletin), it says which of FIBRE, WALLPK, DOUBLE, HCORNER still matter and I cancel the rest; M107's brief to be aimed at an Astra lane (message sent); candidate lanes 1 (a pressure Cramer rule, I102 if wanted) and 2 (G's Prop. Z) not launched; M107: the I101 check, 26 Nov 22:09, running; X45: the I83/I98 check, 26 Nov 21:2x, running; M106 REFEREED 22:03: (AX0)(i) stage 10 CLAIM at two primes in model J, A0 waits on Q (I101); X44: the strategy assessor, 26 Nov 20:4x; M106: the I96 check, 26 Nov 20:4x; M105: guard-weight infrastructure check, 26 Nov 18:3x; X42, X43: checks for Astra lanes, 26 Nov 16:4x; M103: I85/U37, M104: U32, checks 26 Nov 13:4x; M100: U38, M101: the s = 0 face I84/I87, M102: I86, checks 26 Nov 12:4x; M98: U31/U34 check, M99: U36 check, 26 Nov 10:0x; M97: the I82 check, 26 Nov 10:0x; checks launched 26 Nov: M93 lifting (i)'s mod-p UNIT; M94 I56/U28 edges of E_T(R); M95 I27 full-jet closure; M96 U2/U5 why stage 10 is empty; M96 lane on 0-3, the orchestrator on 16-19).

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Git-ignored by explicit paths (`.gitignore`): M31's exports
`runs/i3_L10.json` (sha256 d098f96d...), `runs/iia_L10.json` (589e1d85...; both regenerated by qexp, hashes recorded in
M41 NOTES, M52 REVIEW, M57 `rerun.sh`) and eliminations `runs/i3_L10_elimA.txt` (08072f6e...), `runs/i_h0_L9_elimA_nr2.txt`
(95f4754d...); `runs/cert_iib_*.slp` (written by `verify_iib.sh` from the committed `cert/*.xz.part*`). X41's regular_plane Q answer
(`rounds/R10/cluster_out/X41_sigma11_regular_plane/regular11_p0.ms.answer.gz`, 0.6 GB; the 1.2 GB original in the cluster
checkout; regenerable by the 3 h job of `JOBS.md`).
