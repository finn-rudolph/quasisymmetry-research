Last updated 2026-11-30 19:58 by the orchestrator (M125 dropped, M126 launched)

# Round 13: lanes

Last merge commit: `7f3423a1152aa4a20fec79ed7c17059042361656` (2026-11-27 17:03, "[ORCH] round 11 closed; round 12 opened (LANES, JOBS with NOTE rows for six running jobs, BULLETIN, IDEAS by X57; CURREN...").

Status: opened 28 Nov 21:02, the first round of the new process. Round 12 was not closed (the user: little happened
in it); its reviews go to this round's close, which merges everything since the last merge commit above. Aim (29 Nov): settle
(AX)(ii-a) at every real (h0, g0), then (i) by the same method (`STRATEGY.md`).

## Open items carried over

- Decisions waiting for the user: `swarm/ORCH/WORKING_MEM.md`, "Waiting for the user".
- For this round's graph merge: the reviews since the last merge commit (R12's M93, M107-M112, M115 among them), M115's
  optional side facts and the results M117 found outside the graph (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`); the user
  agreed (28 Nov). M112 goes in: its cluster-result check of M112/AXREPRO passed (28 Nov, 29caeb2; referee 185k tokens, 29 min).

## Next lanes

At most three lines, each removed when its lane is launched or dropped (`rules/ORCH.md`, A lane's life).

- Held: theory of the cokernel at infinity (assessment D5)

## Lanes

Next free IDs: M127 (Claude), X59 (Codex). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| M119 | Is the user's astra-ultra-AX experiment ((AX), outside the repository, 28 Nov) sound, and is anything in it new? | The experiment's directory collected into `swarm/M119/lane/`; referee Opus xhigh (`rules/REFEREE.md`), cores 0-7, cluster by request | 28 Nov 21:18, no limit set | ENDED 28 Nov 22:52: sound (two engines); (i) at stage 10 known [fc3ae9bc]; new: four exact points incl. h0 = 0, explicit surface containing Z, planes, J_8 nonempty; `swarm/M119/REVIEW.md`. Referee 389k tokens, 93 min |
| M120 | The (ii-a) first target of (AX) at finite stages, at every real (h0, g0): exact certificates with explicit, decided exceptional sets; h0 = 0; a second exporter of the stage-15 equations | In the repository, cluster; Fable xhigh; cores 0-7, 6 GB; brief by an Opus brief writer (279k tokens, 38 min) | 29 Nov 07:20, 10 h (until 17:20); extended to 21:00 (the user: the workstation is suspended for 4 h from about 15:10); extended to 23:30 (the user, 19:47) | ENDED 29 Nov 22:05 (wrapped up early at the user's word): (a) exact; exact lines g0 = -2 h0, 8 h0; whole plane for jets with all t_k1 = 0; (i) exact on two lines of h0 = 0; (b) open (mod p: no universal form at 18, none at 19 parity 1); ten cluster jobs pending (LUPROBE21B -> CERT21B decisive); `swarm/M120/result.md`. Third agent (19:40-22:05): 603k tokens, 134 min. Referee (Opus xhigh, 22:07-23:03): 378k tokens, 62 min; `swarm/M120/REVIEW.md`: E1-E8 ACCEPTED, ILINE7 and MODELCERT ACCEPTED after REFCHK1 (23:10), P1-P5 CLAIM |
| M122 | Make M120's mod-p probe survive preemption (checkpoint and resume within the cluster's storage), and replace LUCERT20B | In the repository, cluster; Opus xhigh; cores 8-11, 3 GB; brief by the orchestrator (a tooling task) | 29 Nov 23:56, 3 h (until 02:56) | ENDED 30 Nov 01:01: resumable probe (chunked elimination, append-only echelon checkpoint, 30% of the block; memory about halved) and an LU file for the certificate step; T1-T11 bit-identical to M120's runs; CERT21D replaced CERT21B; `swarm/M122/result.md`. 350k tokens, 65 min. Referee (Opus xhigh): 266k tokens, 36 min; `swarm/M122/REVIEW.md`: R1, R2, R4, R5 ACCEPTED, R3 CLAIM; fix before default use: RESULT lines reused across questions in one directory (use a fresh directory per question) |
| M121 | (AX)(i) by M120's pure-degree certificates on M119's raw stage-10/11 Cauchy system (assessment D1) | Planned: repo, cluster, Opus max, cores 0-7, 5 GB, 12 h | not launched | DROPPED 30 Nov 00:26 before launch: the brief writer's first test tripped the agreed stop rule (no pure line identity up to degree 22 at stages 10, 11, mod p; universal sizes 256 GB+ at 22); `swarm/M121/BRIEF_NOTES.md`. Brief writer 242k tokens, 31 min |
| M123 | (AX)(i) at stage 10 on whole lines by family certificates with an explicit exceptional set (M119's degree-18 matrix; assessment D2): exact line certificates, their price, then a plane | In the repository, cluster; Opus max; cores 0-7, 5 GB; brief by an Opus brief writer (417k tokens, 67 min; first test: line annihilator guard-only on six lines, mod p; part (b) taken out) | 30 Nov 01:40, 12 h (until 13:40) | ENDED 30 Nov 08:55 at the user's request (context near its 1M limit): exact certificates for (i) at stage 10 on the whole lines (3, 6, s), (3, -12, s), (3, -7, s) (cluster) and on eight rays (workstation), two lane checkers each; mod p [1] on the planes h0 = s0 and (1, g0, s0), 100 random rays, six coordinate lines; a hidden grading (eps of weight 2); the line (1, -2, s) resumable at 8000 lifting steps; pending cluster jobs read in `swarm/M123/result.md` §8. Context about 950k tokens at the end, 7 h 23 min, 500 tool calls. Referee 09:26-10:17 (Opus xhigh, 389k tokens, 51 min, 122 tool calls; `swarm/M123/REVIEW.md`): rays, lines, points, grading ACCEPTED; plane runs CLAIM; REFCHK passed |
| M124 | Fix the four defects M122's referee found (RESULT reuse across questions, E.bin leftover, LU-file checks, a message) and, if time allows, a resumable LU for the certificate step | In the repository, cluster; Opus xhigh; cores 8-11, 3 GB; brief by the orchestrator (tooling follow-up recommended by M122's referee) | 30 Nov 01:45, 3 h (until 04:45) | ENDED 30 Nov 02:45: items 1-4 fixed (question key in probe logs; status 4 on refused checkpoints; E.bin cleanup; LU file hash and checks), byte-identical to M122 on its suites; resumable LU (`--lu-chunk`, opt-in) with kill tests; CERT21E conditional (switch only if CERT21D is preempted before its LU file); `swarm/M124/result.md`. 349k tokens, 65 min. Referee (Opus xhigh): 349k tokens, 48 min; `swarm/M124/REVIEW.md`: switch safe (steps there), R2-R6, R8 ACCEPTED, R1 with two holes for old logs under --reuse-probe |
| M125 | Why does (AX)(i) hold? A readable argument for (i-formal) over C, an open-set result, a mechanism, or a negative result with its scope; angles A-E incl. astra's torsion identity | In the repository, workstation only, no cluster; Fable max; cores 0-7, 6 GB; not under `rules/LANE.md` (the user: ignore lane rules); brief `swarm/M125/BRIEF.md` written by the orchestrator, no brief writer (the user) | 30 Nov 19:47, no time limit | DROPPED 30 Nov about 19:55 at the user's word, after about 10 minutes (it had only read its pointers; no result, so no referee): the user moves from the Taylor route to a geometric one (no big Taylor expansions); follow-up: an independent geometric lane |
| M126 | Exactly quasisymmetric vacuum fields near a closed elliptic axis, by geometric and global arguments, without big Taylor expansions: (N), (N_sigma), a reduction, or a negative result; the flat-metric form in astra's tube coordinates | Independent (`~/Code/lanes/M126/`), no cluster; Fable max; cores 0-7, 6 GB; brief by the orchestrator, no brief writer (the user); includes astra-no-taylor's three notes, finite type, the local order-10 count, the low-order negative | 30 Nov 19:58, 12 h | running: started 30 Nov 19:58 |
