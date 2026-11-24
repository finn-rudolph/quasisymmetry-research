Last updated 2026-11-24 17:00 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`, `rules/COMMON.md`, `rules/REFEREE.md`. Files: `INDEX.md`. Current round:
`rounds/CURRENT` (R10). Lanes and open items: `rounds/R10/LANES.md`; ideas and the ledger of unexplained regularities:
`rounds/R10/IDEAS.md`; results: the knowledge graph (`swarm/sw facts render --index`, full `render`); lessons:
`knowledge/INDEX.md`; round 9's record: `rounds/R9/RESULTS.md`.

## Fresh session: first steps

1. `git log --oneline -30`; read this file, `rounds/R10/LANES.md`, `rounds/R10/IDEAS.md`, `swarm/sw facts render`
   (full), the tail of `rounds/R10/JOBS.md` and `rounds/R10/BULLETIN.md` (X41's ASK lines), `IDEAS.md` Sec. 2.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. The login drops often (then: ask the user for
   `! ssh engaging true`). Before every submission: `git push`, then on the cluster `cd ~/orcd/scratch/orch/mhd &&
   git pull -q --ff-only origin swarm`. Outcomes: `swarm/ORCH/cluster_out.py <lane>/<request> <ids> [-o <dir under
   ~/orcd/scratch/orch/out/>]` drafts the OUT row; then `--meaning "..." --append`. Answer files that a lane needs:
   scp them into `rounds/R10/cluster_out/<lane>_<request>/` and post an ORCH INFO line (`swarm/sw post ORCH INFO ...`).
   ssh commands that take long: give them `timeout 200` and wait; never start a second copy of a submission.
3. Watching: run the cluster watcher as a background Bash task (`run_in_background`; no time limit; it exits on an
   event, then read its output, act, restart it): `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-|
   M67-cenq-[0-9]| m75leaf_| S1-' bash swarm/ORCH/watch_cluster_local.sh`. (Lanes have no budget timers since 11-23 21:47.) (The exit-144 deaths of 22 Nov came from the user's laptop
   changing networks, the user 11-23; not a reason to use the 30-min Monitor.) A detached lane: `while kill -0 <PID>;
   do sleep 60; done` (never `pgrep -f`: it matches the watcher's own command line).
4. Codex lanes are launched detached (`setsid nohup ... & disown`), because the harness kills long background tasks.

## State (11-22 23:35 EST)

- Round 10 runs (opened 22 Nov). Theorem 1 is ACCEPTED as an implication (M71). Open for it: (AX)(i) on Z inside
  D_ell (container E_T: dd5bb762; E_T components of degree >= 126 mod p: 29d8475f), the (ii-a) first target (CLAIM mod
  65521 on the whole plane; 65519 running), everything over Q. The user's aim: understanding first, aimed at (i).
- **X41** ended 11-23 01:07, refereed (`swarm/X41/REVIEW.md`, committed f651a22): foundation ACCEPTED; Gamma11
  finite and the 1612-pair orbit accepted in outline. Open ends there: X41's four Q source identities rerun on the
  cluster 02:22, all certified (OUT row; cluster-result check pending, batch it with X41's other outcomes); replay of the T-branch and W47 models; an Opus pipeline lane for the non-constructed
  Gamma11 points (I47) after X41/sigma11_plane_dp answers. X41's jobs still at SUB: `JOBS.md`; outcomes need the
  cluster-result check. Copy outputs with `ssh engaging 'cd .../swarm/X41/runs && tar cf - <files>' | tar xf - -C
  rounds/R10/cluster_out/X41_<request>/` (scp does not expand braces), scan for user names, commit.
- X41's 615 MB in git: the user (11-23) does not want to deal with it now. Rules from K76 approved and in (c9262a4).
- **M75** ended at its checkpoint 03:46; refereed (`swarm/M75/REVIEW.md`, committed): Prop. 2 ACCEPTED (f835a25f),
  stage 9 alone fails (a2ecf21b, CLAIM); K77, K78; IDEAS I49-I52. M75/LEAVES: all 20 UNIT (05:10; the whole chart in
  3-4 min at both primes). Cluster-result check done and committed (ce9107b): 5dcb6653 CLAIM for every (h0, g0), g0 != 0
  (two primes); new b1f6d4ba (J10's half, partial); X41 Verdict 4 ACCEPTED, 812095de ACCEPTED. The user (07:20): prior-art checks for all three
  follow-ups (Opus xhigh). **M76** (launched 08:26) ENDED 09:42 inside its budget: Part A (five lines) exact from qexp's J;
  Part B exact off a finite set F of (r, z), F not located. Refereed (faceb01): Part A ACCEPTED exact (eae5508f), chart exact off a
  finite set F (b10530d6; 5dcb6653 open only at F). **M80** (locate F) ENDED 12:43: Theorem C (every point of F passes; exact, not
  refereed; mod-l reduction + Newton-polygon integrality). Refereed (cf086de): Theorem C ACCEPTED, 5dcb6653 PROVED.
  M76/CHARTELIM cancelled 13:42 (not needed).
  M76/CHARTELIM submitted 09:57 (30201959, 30201960; from its next steps; `swarm/M76/cluster/README.md`). M77 (I48): census answer, no zero of
  the class on 68214 sheets (CLAIM); M77/Q2PLANE runs on the cluster; launch the lane (`swarm/M77/MISSION.md`) only if
  the plane run does not settle it. M78 (I52): not launched (Lemma D; CLAIM). Batch referee of the checks without a lane done
  and committed (c25044e, `rounds/R10/CHECKS_REVIEW.md`): facts 049269e1, bb4140b9 (M77/Q2PLANE's answer goes
  there), edcba67e (Lemma D, ACCEPTED); K78 rewritten.
- **S1** (the user, 11-23 09:20; Opus xhigh, cores 12-15, LAUNCHED 09:25, budget to 11:55): the user's physics
  question (can the structural findings of the (AX) systems be explained physically; is (AX) just mathematics; would
  a physics perspective help). Special rules (the user): no prior-art check, no bulletin posts (`swarm/sw commit`
  only), submits its own cluster jobs (names `S1-*`, outputs out/S1/, log `swarm/S1/cluster/JOBS.md`; may `git push`).
  ENDED 10:02 (result.md, commit 158f4b6; no cluster jobs). Refereed (faceb01): dictionary 2126543d ACCEPTED (mostly M32's, now
  exact per jet), 5cedd853 in outline. The user (10:40): P1 = I53 set aside; dictionary added to guide.tex (Table
  tab:dictionary, committed 11-23 ~10:55).
- **Lane policy (the user, 11-23 21:45):** NO time limit and NO checkpoints; no review while a lane runs; the referee
  at the end; an unfinished lane is resumed or followed up on the referee's word (ask the user when unsure); record
  each lane's and referee's usage (tokens, tool calls, duration) in LANES.md; prior-art findings stay in PRIOR_ART.md,
  not in IDEAS.md. `rules/ORCH.md` "A lane's life", `rules/LANE.md` item 7, K74; IDEAS G1.
- **M74** (prior-art check of I42, 11-23): answered negatively, no lane (`swarm/M74/PRIOR_ART.md`; CLAIM mod p). Its
  findings and the panel filter's Hensel checks need the short referee for checks without a lane (batch them).
- **M79** (I44: D_h of E_T's component through M65's real jet over h = 1, numerical monodromy): check done (09:41,
  committed 422291d; >= 45 fibre points, no size yet). The user (09:45): launch with the cluster early, HC.jl as second
  engine. LAUNCHED 09:50 (Opus max, cores 8-11, budget to 12:20; checkpoint by SendMessage if no result.md). ENDED 12:06: D_h >= 183889 (numerical),
  estimate 2.3e5-2.5e5; route 1 priced out. Referee RUNNING (Opus xhigh, cores 8-11, from 12:10). M79/ORBIT
  (30203976-79) still running: when they END (not before: a copy during a write gave zero rows), copy bfs_s<seed>/ into
  swarm/M79/scratch/cl/, run `swarm/M79/final.sh` and `verify_all.py`. P31 CANCELLED 13:03 (the user). Refereed (final, 14:40): 902f1626 PROVED
  (> 10^4 exact), edc3b52d (numerical), b86eef18 (434 certified real points in D_ell). ORBIT s11, s12, s14 still
  running: when they end, copy bfs_s<seed>/ incl. edges.jsonl into swarm/M79/scratch/cl/final/, OUT row (optional
  merge + re-verify: bound ~2.35e5). The user (15:30): I56 -> **M81** LAUNCHED 15:33
  (Opus max, cores 8-11, budget 18:05); not I47; a **strategy assessor** (Fable max, cores 4-7, ~2 h, writes
  rounds/R10/STRATEGY_i.md, no commit) on 'what settles (i) from here'. 14:48: four jobs cancelled by another uid;
  resubmitted (the user): 30237130-33. Strategy assessment done (rounds/R10/STRATEGY_i.md, committed): no route to
  (i) within reach; the user (17:10) chose three: prior-art check M82 ((ii-a) stage-11 certificate gate, Opus xhigh,
  cores 4-7), prior-art check M83 ((ii-a) mod-p UNIT -> proof, structural lane on Fable, cores 12-15), and a short
  referee for the (i) container theorem (route A; rounds/R10/container_theorem.md, cores 0-3). All three RUNNING (17:12);
  show the checks to the user, then launch. M81/ARCS 30244094 running. ORBIT s11, s13, s14 copied; s12 pending.
  Algorithms assessor (the user, 17:20; Opus xhigh, cores 16-19, ~2 h): own msolve / specialised algorithms vs the
  state of the art; writes rounds/R10/algorithms/README.md; no commit. Container referee done (30948700, committed). M81 ENDED
  17:30 (stage 10 excludes all 1127 points; exact, unrefereed); its referee RUNNING (Opus xhigh, cores 8-11).
  Algorithms assessment done (rounds/R10/algorithms/README.md, committed): no own msolve; the user (17:55) chose all
  four infra steps -> **M84** LAUNCHED 18:00 (Opus max, cores 16-19, budget 21:00; own cluster jobs M84-*, may install
  Groebner.jl; also scopes a msolve fork, the user's idea). M77/Q2PLANE resubmissions died on node4802/4803 in 1 s;
  resubmitted 30253034/35 excluding them.
  M82 check done (committed): stage-11 certificate degree ~1500 (ratio 0.57-0.67), ~3e4 core-h: do not launch now;
  launch phase 1 only if M83's route is blocked and the user wants exactness, or a weighting <= ~1200 appears.
  `swarm/sw run` now caps RESIDENT memory by a cgroup (systemd user scope; M82: ulimit -v killed FLINT builds at
  0.8-1.3 GB RSS). To do: have the next referee record this tool pitfall in knowledge/ (and check whether K63's
  'no plane fits in 3 GB' and M72's 'stage-11 core over Q does not fit' were ulimit artefacts).
  M83 check done (committed); the user (18:24): LAUNCH -> **M83** LAUNCHED 18:25 (Fable max, cores 12-15, budget
  20:55; send the checkpoint by SendMessage). Watcher ignores ' M84-' (M84 tends its own jobs).
  M83 STOPPED 20:27 (partial; (ii-a) not proved); checkpoint review RUNNING (Opus xhigh, cores 12-15); then decide
  continue / fresh lane / end with the user. sw run: scope is stopped after each run (no orphaned msolve).
  X41 guard lines g/h = -16, 2: OOM at 16G, resubmitted with 64G (30262799, 30266837).
  M84 STOPPED ~20:40 (INFRA.md committed): master 4-6x faster; DMTCP works; no fork. Its jobs are now mine (watcher
  no longer ignores M84-): 30256470 M84-mplane-65521 (master, IIA10W plane; compare 23 h/111 GB), 30256472
  M84-mplane-65519 (master, the open 65519 plane: CLAIM from an unreleased engine; cross-check with 30237132),
  30259526 M84-pcapck-65521 (-m 0, checkpointed). When they end: OUT rows, delete out/M84/*/*.ckpt/ckpt_*.dmtcp.
  The user (21:15) adopted all four: master for new long runs (CLAIM, cross-checked with 0.11.0) and the checkpoint
  driver are in rules/CLUSTER.md; M84 referee DONE 21:26 (REVIEW.md committed; driver Errors 2-4 + cmd binding: orchestrator fixes).
  M83 RESUMED 21:20 (same session; result_cp1.md kept); its 23:20 stop LIFTED 21:46 (new policy): runs until closed
  or stuck, then result.md and its referee.
- **11-24 07:00** (workstation slept ~22:10-06:55): M84's jobs DONE (OUT rows): master UNIT on the IIA10W plane at 65521
  (7.4 h) and at **65519** (6.1 h; CLAIM until 0.11.0's 30237132 ends, ~14 h of ~23 h at 07:00; then ONE cluster-result
  check for M84/MPLANE + PCAPCK + M61/IIA10W 65519d -> fact f55883cb); -m 0 plane UNIT 6.4 h; images deleted. Driver
  fix tested (ORCH/ckfix: all four cases pass). M81/ARCS checked 08:34 (committed): 1464 certified
  points, all excluded (9afce359, b439afee); idea: split E_T(R) in D_ell into away-from-g=0 (uniform bound) + g->0 asymptotics. X41: 4 certificate runs unfinished (84000 s / OOM 64G), NOT resubmitted
  (need another route, not more time). Still running: M77/Q2PLANE 65521 (30273740) and 65519 (30253035), X41's
  others. M77/Q2PLANE 65521: requeue died on node4100-c1;
  resubmitted 30273740 with the checkpoint driver (out/M77/Q2PLANE_65521_r4/); 65519 30253035 running. The user declined for now: the edges-of-Z lane, moving P31 to mit_normal.
- **11-24 10:04** M83 (Fable) auto-compacted its context at 09:07 (968k -> 76k tokens; it re-read its files and went on).
  The user (~10:00): M83 may submit cluster jobs freely and use the workstation RAM available (`swarm/sw`
  SW_MEM_GB cap = available RAM less 1 GB, at least 6: 38edadb); if computations feasible on the cluster finish the
  proof on the line g0 = 6, it does exactly those, waits for them, writes result.md and stops (message sent). Submit
  its ASK lines at once (16-32 cores, 64-380 GB, mit_preemptable; pull the checkout first).
  10:16 M83's 4 requests SUBMITTED (20 jobs, pinned worktree ~/orcd/scratch/orch/mhd_m83 at 765ee61, scratch per
  job): T1HIGH 30349424/26/28/29, BSU 30349430/50, Z2U 30349452/55/57/59/61/62 + recon 30349463, QTT 30349464-70
  (recon 30349470). On each end: OUT row + cluster_out/M83_<req>/, message M83 (it waits for my messages).
  After all: remove the worktrees (`git -C mhd worktree remove ../mhd_m83`, also `../mhd_m83b`) and out/M83/*/scr_*.
  10:57 RECON72 Bn FAILED at 72 primes (1116 bits): RECON400 Bn 30353966 (m83_recon_more.sh, 400 primes, worktree
  mhd_m83b at 78d3fd1, reuses scr_Bn). If Bs/utT fail at 72 too: same wrapper on their RECON72 scratch.
- **13:04 rules cleanup DONE** (068acae; report swarm/ORCH/rules_cleanup_2026-11-24.md): the user accepted A-D and E
  with changes (E1 one hour, E5 reading needs no approval, E7 drivers fixed instead, E8 (c) AWS only when the user asks,
  E13 dropped). Outside rules/: codex_lane.sh honours PAUSED; sw reminds at 30 min; drivers exit with the command's
  status and exclude all four bad nodes; rounds/template/LANES.md. Cluster checkout pulled. Effort xhigh for every
  agent (ORCH.md). M85 jobs: CERTP 30365374-81 (rtP done, D = 1 at both primes), FRECON 30367045-50 (worktrees
  mhd_m85a, mhd_m85b; remove after). M83's kept jobs: RECON72 utT 30350455, T1HIGH 30349424, QTT cert 30349464.
- **CLOSING ROUND 10** (the user, 24 Nov). DONE: record draft (2865b46), knowledge + graph cleanups (2d3f12f; new part
  fact 3bf648c8 = the line g0 = 6), radical IDEAS cleanup (9091f1b; R10 331 lines, R11/IDEAS.md 161 lines, top-level
  proposal swarm/ORCH/IDEAS_toplevel_proposal.md for the user), ORCH.md step 5 repaired (da4157b). RUNNING since 17:00:
  the record's referee (RESULTS_REVIEW.md; grade doubts on 30948700, 902f1626/9afce359/b439afee, 812095de). Then: apply
  its RESULTS corrections, STATUS.md render, closing notes, process check vs R9 (incl. G1; the agents' process-lesson
  candidates: stale 'pending' after OUT rows, prior-art checks missing from attempts.md, LEMMA before proof), open R11
  (LANES.md: carried items = M61's end + 30237132, M77/Q2PLANE -> bb4140b9, M85's jobs for M86, X41's running jobs;
  JOBS NOTE rows; CURRENT; watcher). After the referee: the cluster-result check of the (ii-a) chart AN plane
  (M61/IIA10W 65521, M84/MPLANE, M84/PCAPCK; 65519 0.11.0 30237132 as an addendum). Usage of the close agents:
  drafter 435k/103/15 min, knowledge 412k/102/14 min, graph 391k/117/15 min, IDEAS 334k/71/15 min.
  Open for the user: top-level IDEAS proposal; standing IDEAS rule; regularities set aside by the goal filter; Route C
  (I67); K63's weighted-order CORE10 plane for (i) on the cluster; I47 set aside; M72/M82 only in attempts.md.
- **M85** (Fable xhigh, launched 11:46 on the user's go; follow-up of M83 on g0 = 6): STOPPED 15:31 (context; result.md
  Sec. 6 = how to put the pending answers in). Referee DONE 16:36 (883e74d; REVIEW.md Open ends 1-2). Then (ask the
  user): a follow-up agent puts in CERTP, RADP, FRECON nr2wt, FRECON2, FRECON3 (30380457) and decides item 3 (t = 3).
  Worktrees mhd_m83, m83b, m83c, m85a-e on the cluster: remove when their jobs are done. X41/sigma11_ratio_Q full: OOM
  at 32G after 42 h, not resubmitted (for the I43 follow-up to decide). Next free IDs: M86, X42, S2.
  **For the M85 follow-up brief (the user, 24 Nov: remember): the D_ell idea.** On g0 = 6 (t = h0, g0/h0 = 6/t) the
  genuine special values 3, 6, 27/5 give g0/h0 = 2, 1, 10/9: OUTSIDE D_ell (g0 (g0 - 4h0) > 0, i.e. g0/h0 > 4 or < 0,
  the only region Theorem 1 needs); only t = 2/3 (g0 = 9h0) is inside. The mod-p route still must close the class
  t = 3 mod v (it holds rationals deep in D_ell: p-adic closeness ignores the real geometry), so t = 3 is a proof
  artefact, not physics. Question for the follow-up: is there a characteristic-0 way (generic statement over
  Q(h0, g0), or a real/complex specialisation argument) under which only the special loci meeting D_ell need work?
  Then special lines with 0 < g0/h0 < 4 drop out of the plane program. Put into rounds/R10/IDEAS.md once M85's
  referee is done. DONE: I69, verdict: does not work within a one-prime method (circular); the cure is the family form.
- **Idea panel on (i)** (`rounds/R10/panel/`): dossier (64f252e); answers of Astra (073a490: certified real atlas of
  E_T with obstruction zeros; elliptic Positivstellensatz) and Opus (9a8dc75: one plane section of E_T, lifted along h
  by Newton, decides every plane mod p; certified real arcs of E_T; (R) one stage up as an identity). **Fable**: answer PARTIAL,
  committed (`answer_fable.md`, marked so; routes: exactness by reduction mod p (integrality lemma); an explicit curve
  containing Z (pair locus, irreducibility of {F1 = 0} by cycle types; first test unfinished); Galois orbits of one
  triple-zero scheme; its Sec. 7 lists what it still meant to do). Fable's agent belonged to the previous session
  and cannot be resumed. The filter's shortlist is in `rounds/R10/panel/SHORTLIST.md` (ideas I42-I46): #1 the odd
  stage-10 block (I42), #2 X41's real Gamma11 pairs at s0 -> 0 (I43), #3 E_T's plane section, gated on P31 (I44),
  #4 edges of Z (I45). The user (23:45): #1 and #2.
  #1: M74's prior-art check running (Opus xhigh, cores 4-7, started 23:46; `swarm/M74/PRIOR_ART.md`, `MISSION.md`);
  show the user, launch on the go. #2: after X41's referee, a NEW agent with fresh context (the user, 23:58; not X41
  resumed) takes I43's two questions (orbit membership of the four elliptic pairs; second-order obstruction there). #3 waits for P31; #4 later.
- **Cluster, M70** (lane ended and refereed): ET_LINES L43, L31; ET_PLANES P31; ET_H0 65521, 65519, control run.
  P43 OUT OF MEMORY at 398 GB (21:05, OUT row). Outcomes need a cluster-result check (Opus xhigh) before the graph
  changes; ET_H0 `[1]` would give (AX)(i) on h0 = 0 via M40 Thm 2. When ET_PLANES P31 answers: launch the short lane
  from `swarm/M73/MISSION.md` (the user's go: stage-10 test at P31's E_T points; update the brief's inputs first).
- **Cluster, M61**: IIA10W 65519 hit the 84000 s cap at F4 degree 30 (11-23 00:54, no answer; 65521 was UNIT in
  22 h 59); resubmitted 02:59 as 30166170 (48 h, cap 168000 s; 30165641 failed on my quoting). When it answers: OUT row, then resume M61 (fresh lane
  from `swarm/M61/NOTES.md` RESUME HERE, with a budget; logs to `rounds/R10/cluster_out/M61_IIA10W/`), then its referee.
- **M70/ET_PLANES P31** preempted 4 times (restart from scratch each time; current start 11-23 02:00).
- Round 10 decisions so far (the user): M68, M69, M72, M73 not launched (their checks answered or walled the
  questions; batch referee of M68, M69, M73 committed 7ea68cb); X41 launched and resumed; M70, M71 run and refereed;
  no second-plane campaign; I25(c) closed; I41 dropped; rule edits (26fa508); the patience rule for lanes (5523f11;
  K74); Q2 kept as stated.
- Housekeeping noted: `rounds/R10/IDEAS.md` I3 says "being tried by X41"; K67 could name X38's h-degree wall (optional).
- Next free IDs: M80, X42 (`swarm/ORCH/codex_lane.sh` accepts X1..X50).
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Git-ignored by explicit paths (`.gitignore`): M31's exports
`runs/i3_L10.json` (sha256 d098f96d...), `runs/iia_L10.json` (589e1d85...; both regenerated by qexp, hashes recorded in
M41 NOTES, M52 REVIEW, M57 `rerun.sh`) and eliminations `runs/i3_L10_elimA.txt` (08072f6e...), `runs/i_h0_L9_elimA_nr2.txt`
(95f4754d...); `runs/cert_iib_*.slp` (written by `verify_iib.sh` from the committed `cert/*.xz.part*`). X41's regular_plane Q answer
(`rounds/R10/cluster_out/X41_sigma11_regular_plane/regular11_p0.ms.answer.gz`, 0.6 GB; the 1.2 GB original in the cluster
checkout; regenerable by the 3 h job of `JOBS.md`). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
