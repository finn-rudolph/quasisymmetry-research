# Orchestrator state and handoff (16 Nov 2026, ~23:30 workstation time)

Written by the workstation orchestrator (Claude Code, Opus 5.5) for a fresh orchestrator session on the same
workstation (`/home/<user>/Code/mhd`, branch `swarm`). Start here. Then read, in this order:
1. `reports/guide.tex` (PDF: `latexmk -pdf` in `reports/`; 31 pp): the readable account of the problem, of every
   result with its status, of jets and the finite statements, and of the open questions (Sec. 7). It replaces the
   long research-state summaries that used to be in this note.
2. `SEARCH_INSTRUCTIONS.md` (the goal), `swarm/README.md` (protocol, roster, `swarm/sw`; newest sections "Round 5",
   "Round 6").
3. The last ~200 lines of `swarm/ORCH/referee_round3.md` (referee notes, newest at the end) and the last ~30 rows of
   `swarm/ORCH/cluster/JOBS.md` (every cluster job).
The orchestrator's memory files (`qs-swarm-resume.md`, `cluster-access.md`) hold the history and resume IDs.

## 0. First steps in a fresh session

1. `git log --oneline -15` and `tail -20 swarm/BULLETIN.md`. No lanes are running (all ended and refereed).
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. At 23:25 on 16 Nov the SSH master connection had
   lapsed ("Permission denied (publickey,keyboard-interactive)"): ask the user to run `ssh engaging true` in their own
   terminal (Duo) and wait. Then sweep everything that finished since the last JOBS.md row (16 Nov 22:37):
   `sacct -S 2026-11-16T22:30 -X -n -o JobID,JobName%42,State,Elapsed,End`, log each outcome.
3. Start the watcher (section 6) as a background task. No old watcher is running.

## 1. The role

The goal: an exact magnetohydrostatic equilibrium on a solid torus, quasisymmetric, nested toroidal flux surfaces, |B|
not constant on them, no continuous Euclidean symmetry; or a proof that none exists. Neither is found. The user's aim
(16 Nov): "not to forcefully prove some rigorous statement, but to understand the structure of the problem". The
orchestrator:
- launches lanes on open problems (brief `swarm/<ID>/MISSION.md`, written and committed by the orchestrator; register
  new IDs and cores in `swarm/sw`),
- runs the lanes' heavy computations on the MIT Engaging cluster when they post `ASK` lines; logs every job in
  `swarm/ORCH/cluster/JOBS.md`; posts results as `ORCH` bulletin lines,
- when a lane ends, launches an Opus xhigh agent with fresh context to referee  its results (rerun key scripts on a scratch copy, read the proofs, grade ACCEPTED / accepted in
  outline / CLAIM / rejected; section in `swarm/ORCH/referee_round3.md`),
- merges results into `reports/quasisymmetry.tex` AND the guide's evidence table (`reports/guide.tex`, Sec. 6.4,
  Table 5, the single place for the state of the finite statements; `reports/guide.tex` is the master copy,
  `swarm/M29/guide.tex` is the lane's frozen final), updates the roster in `swarm/README.md`, commits, pushes,
- reports to the user in short plain messages.

## 2. The user's standing rules

- **At most 4 lanes running concurrently** (all kinds together; user, 17 Nov). A new lane starts only when one has
  ended. Default model for Claude lanes: Fable, effort max; Opus at effort max is the accepted fallback.
- **Cluster jobs that cannot run (maintenance, outage):** if a lane ASKs for a job whose result its next steps depend
  on significantly, PAUSE the lane (SendMessage: no new runs, NOTES.md with RESUME HERE, sync, return) instead of
  letting it spend tokens on insufficient information; submit the job as soon as the cluster is back and resume the
  lane when the result is in (or earlier if it can do useful work meanwhile). If the job is not crucial, let the lane
  go on (user, 17 Nov).
- Codex lanes (`swarm/ORCH/codex_lane.sh`, `CODEX_MODEL=gpt-6-astra CODEX_EFFORT=ultra`) on the user's `codex` CLI.
- "you have my permission to always push when necessary."
- Cluster: the orchestrator may submit jobs and start agents there itself. AWS: the user offered $25k of AWS credits;
  **AWS is an option in general** (see section 5 for when it is worth it). Ask the user before the first AWS spend.
- Commit trailer `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` (your own model name).

## 3. Research state in five lines (details and statuses: the guide)

- Stellarator-symmetric vacuum fields with nested tori about an elliptic axis do not exist, PROVIDED one pointwise
  finite statement (AX) at the axis crossing of a symmetry line holds (M27 Lemma F + Theorem A; implication proved in
  outline, because M25's line ODEs are accepted in outline). Degenerate axis: five finite statements (P_G), (U), (S),
  (S0), (R*) (M26 Theorem B). (AX) part (ii-b) is decided mod two primes for all parameters; parts (i), (ii-a) only on
  samples; the parametric runs are on the cluster.
- M22's B(9) (a piece of (S)) at the second jet (1,1,1,1,-1): exact over Q for every k3v0 (two parameter certificates,
  gcd of targets = c (4 k3v0 - 13)^4; certificate files on the cluster only).
- Near symmetry: proved rigidity (X15, X18; global versions X25, X26). Far from symmetry: open (stage 10 on U).
- All proofs are AI-written and AI-refereed; no human has checked anything.

## 4. Lanes

**17 Nov ~07:45: Round 7 running** (Fable max; README "Round 7"; resume IDs in the memory file `qs-swarm-resume.md`):
M31 (AX) exactly over Q + homotopy-continuation map (cores 0-5), M32 (AX)(i)/(ii-a) by structure (6-9), M34 Lemma F at a
W = 0 crossing (10-12), M35 pressure line system + its Lemma F (13-15). Referee each when it ends (Opus xhigh, fresh
context). Before 17 Nov: none running.
17 Nov ~10:15: M32 ended (referee running); M36 launched in its place (general vacuum case: components of M32's
stage-9 axis-type variety; cores 6-9). M35 PAUSED until its cluster jobs (29430051-58) report; resume it with the results.
Lane cluster jobs queued during maintenance: M34 29430035-40, M32 29430041-49, M35 29430051-58 (JOBS.md).
17 Nov ~13:20: M36, M37 ended and refereed ((AXG'_9) false; Theorem G needs L >= 10; Theorem G*); M38 launched (real
stage-10 search at generic points of U, cores 6-9; user's choice; 4th slot left empty by the user). 17 Nov ~15:35: M38
ended (no zero found, numerical; referee running); its cluster search MS10a/b/u/w (29456727-30) queued.
18 Nov 07:25: M35 RESUMED (its jobs AXPi, AXPi2, AXPiia reported `[1]`; AXPiia2 / AXPiibS still on the cluster). Running
now: M35 (cores 13-15). Three slots free: ask the user before launching.
Planned (agreed with the user 17 Nov 08:10, amended 08:20): launch a dedicated algebraic-geometry lane M36 only
AFTER one of the four lanes has ended (4-lane cap), using M31's / M32's findings so far, with ONE concrete question neither lane covers (normal cone of the (AX) variety along the
symmetric component, tropical weights / contracting C*-action, components of the stage-9 variety at an axis-type point,
or a real positivity lemma).
Rounds 5 and 6 ended 16 Nov: M26 (audit document), M27 (Lemma F, (AX)), M28 (Theorems Q, K2), M29 (the
guide; drafts 2-3 on Opus), M30 (test reader). Roster: `swarm/README.md`. Cores: lanes use blocks of 4 of the 20;
orchestrator reruns `taskset -c 16-19`; ~7 GB RAM free for lanes (cap 2-3 GB each).

## 5. Cluster jobs (state at 16 Nov 22:37 cluster time = US Eastern; swept 17 Nov 08:50, see JOBS.md)

Maintenance reservation 17 Nov 00:00-21:00: nothing runs in it; every queued job starts after it.
- Running at 22:37: only M27 AXP2 at 65521 (29363569; (AX) part (ii-a) with (h0, g0) free; 96G, 8.5 h limit, target
  nr2 since ~15:20); it will end by ~23:40 (time limit or out of memory): check its targets' answers, and if
  undecided resubmit with `swarm/ORCH/cluster/m27_axp_job2.sh` (380G, 24 h, `MS_EXTRA="-m 2000"`, see JOBS.md 19:50).
- Queued, top priority, (AX): 29399632-46 (AXP1 and AXP2b at both primes, AXh0 / AXm2h guard loci at both primes,
  AXP2 at 32009, M25's AX at 65521) and 29415900-01 (AXP2h, both primes); all 32 cores / 380G / 24 h / pair cap
  `-m 2000` on mit_preemptable. The AX generator at 32009 (29369932) ran before maintenance; check that its msolve job
  exists.
- Queued, lower priority (Nice 1000; degenerate-axis statements): M24 (R*) phi and xxy, four and three parameters
  (29385702-03, 29386898, 29389544, 29422714-15; 380G, 30-36 h, `-m 2000`).
- Queued since before: M22 parametric B (S), M25 G1 / G2 (P_G), Z1 / ZE / ZU / Z3b (S), U3 (U), M26 S0 J1 / J2 (S0),
  X32 beta = 0, X33 L = 0. Many have 64-128G and will run out of memory like the (AX) runs did: when
  they fail, resubmit with 380G and `MSOLVE_EXTRA="-m 2000"` (msolve_job.sbatch) or `MS_EXTRA` (v2 drivers).
- Not resubmitted on purpose: X29 generic-s line and a = 0 plane (24 h timeouts; superseded by (AX) / only for P_G).
- When (AX) results arrive: if every part is `[1]` at both primes (AXP1 and M25's AX for part (i); AXP2 + AXP2h +
  AXP2b for (ii-a); AXh0 / AXm2h guard loci), then (AX) holds mod p and Theorem 1 holds mod p: update the guide's
  Table 5, the report, a referee addendum to M27, the bulletin, and tell the user. Then plan the exact (Q) proof.

**Plan for the computations (agreed with the user, 16 Nov):**

1. Let the 380 GB (AX) runs go after maintenance.
2. Move anything that fails there to the cluster's 1.5 TB nodes.
3. Use AWS only for a run whose logs show it is close.

Cheap and structural, worth doing next (Fable lanes; Fable is available again):
- an exact proof of (AX) part (ii-b) over Q;
- a structural attack on (AX) part (i), the strain vanishing where the axis crosses the symmetry line.

A third option is homotopy continuation, which needs a Julia or Bertini install. It is light on memory and
parallelises well, and could map the components of the (AX) system as evidence, but its results are hard to certify
rigorously.

On AWS in general: it buys single machines with more memory than the cluster's largest nodes (about 1.5 TB, and those
only on the preemptable partition, where msolve cannot checkpoint), run without interruption, queue or maintenance;
machines with several TB cost very roughly $10-30 per hour on demand. Gröbner runs fail unpredictably (matrices grew
about threefold per degree in the failed runs), so spend only after extrapolating a run's F4 log (degree reached,
matrix sizes, memory per round) shows it would finish.

Cluster facts:
- Access: `ssh engaging` (ControlMaster, ControlPersist 24 h; a new login needs Duo, only the user can answer). Always
  `ssh -o BatchMode=yes` with a `timeout`. `ssh engaging` lands on login009. During the monthly maintenance the
  login may hang for a while; once it answers, slurm commands work (jobs wait for the end of the reservation).
- Orchestrator checkout: `~/orcd/scratch/orch/mhd` (branch swarm; `git pull -q --ff-only origin swarm` before
  submitting); inputs `~/orcd/scratch/orch/in`, outputs `~/orcd/scratch/orch/out/<lane>/`. Run lane scripts from the
  repository root. Never edit a driver script that running jobs execute (bash reads scripts lazily): copy to a new name.
- Scripts in `swarm/ORCH/cluster/` (usage at the top of each): `msolve_job.sbatch` (G=1|2, MSOLVE_EXTRA),
  `shell_job.sbatch`, `m27_axp_job2.sh` / `axguard_job2.sh` ((AX) drivers; MS_EXTRA, TARGETS, MS_TIMEOUT),
  `gen_then_solve.sbatch`, `singular_cert.sbatch`, `x34_gcd.py`, others. Conda env `qs`, msolve builds in `~/opt`.
- Partitions: mit_normal (96 cores / 386G / 12 h per user, not preempted), mit_preemptable (1024 cores / 4T per user,
  48 h, preempted jobs restart from scratch). Exclude node1305.
- msolve: no parentheses; reduce coefficients mod p (the first-written coefficient of a polynomial >= 2^31 is truncated
  mod p and gave a wrong `[1]`, found by M31; >= 2^63 misread anywhere); every numeric coefficient must be the FIRST
  factor of its monomial (`z*16*x` is silently read as `z*x`; found by M35, 17 Nov; all 482 repo and 641 cluster inputs scanned clean); char-0 mode is evidence, not a certificate;
  never under `ulimit -v`; `-m <pairs>` caps the pairs per F4 matrix (same basis, less memory per round; a `[1]` with
  `-m` is as sound as without, checked in msolve's source). Without a cap, exact runs were OOM-killed at 380G in
  the symbolic preprocessing of the first round of a new degree (often >90% of all pairs at once, mostly on one core).
  `-l 44` (probabilistic linear algebra) is silently replaced by `-l 2` for p < 2^15 (32003, 32009); a `[1]` from
  `-l 44` at p in (2^15, 2^16) is sound, a non-unit output is not. Unit mod p at two primes = CLAIM; a verified Q
  identity or a proof = ACCEPTED.

## 6. Watcher

`swarm/ORCH/watch_cluster_local.sh` (from the repo root, Bash `run_in_background`): exits when one of the
orchestrator's jobs leaves the queue or a new ASK appears on the bulletin. On every wake: read its output,
inspect the job outputs, log the outcome in JOBS.md, post decisive results, update guide / report / referee notes when
something is decided, restart the watcher. It silently retries while SSH is down.

## 7. Open directions and how to attack the finite systems

The guide's Section 7 is the canonical list of open questions (each with what is known, why the method stops, and
the smallest next step). The orchestrator's view on top of it:

**Structure before compute.** In this project structure has repeatedly beaten memory: Lemma F replaced three
statements (one with four parameters at stage 11) by one with three parameters at one point; in (AX) part (ii-b) linear
elimination left one unknown dividing every condition (11 conditions, at most 535 terms in (h, g)). And compute alone
gives evidence mod p, not proofs: exact certificates are far larger (B(9) on one slice: 13 GB). Levers for structural
proofs of the finite statements:
- each level is linear in its own unknowns, and every condition is linear in the strain (strain form); elimination can
  be done fraction-free over the parameters, guards recorded (M27's `ax9_post.py` is the model);
- the symmetric jets form an explicit linear component, at sample points reduced and isolated (the stage-10 ideal at
  (h, g) = (1, 6) is exactly the linear ideal of the symmetric jets), and Lemma F's indicial exponents are universal:
  this calls for "isolated and reduced locally (cheap, tangent space / implicit function) + a global argument excluding
  other real components" (a contracting torus action with positive weights on the non-symmetric coordinates, a rank
  condition on the linear strain operator, or a positivity / Positivstellensatz argument);
- real versus complex: the known complex exceptions lie on loci without real points (4h^2 + k^2 = 0 and similar);
  saturating by those guards turns each statement into a complex one, where Gröbner / Nullstellensatz certificates
  apply; exact Q certificates by parameter lifts plus the gcd trick (as for B(9)) are the tested route;
- a result on an OPEN set of axis parameters would already give Theorem 1 for an open class of fields;
- homotopy continuation as cheap evidence and component map (see the plan above).

**Next structural targets**, in order: (1) (AX) (ii-b) exactly over Q (small); (2) a geometric reason for (AX) (i),
the strain vanishing at the axis crossing (nothing in the current argument explains it); (3) the analogue of Lemma F at
a crossing with W = 0 (simple zero of g at x0): it would replace the five statements of the degenerate axis by one
pointwise statement, as Lemma F did for the elliptic axis; (4) the pressure line system and its Lemma F (would reduce
X36's conditional statement to one pointwise statement); (5) the general case: the guide's Q5 entry points (the family
of 3-jets reaching stage 9; a uniqueness argument for the linear strain equation that must use ~10 derivatives and
reality; curves that exist without symmetry, where M28 found the obvious ones lead back to the same algebra).

## 8. Pending orchestrator tasks

- Act on (AX) results (section 5): still running 18 Nov 07:25 are M25 AX 65521 and M27 AXP1/AXP2/AXm2h/AXP2h/AXh0 v2;
  M27 AXP2b (8h0 + g0 = 0) has nr2, nr3 `[1]` at both primes, its ni2 target (nr2, nr3 appended) is 29530687-88.
- Referee round-7 lanes as they end (M31, M32, M34, M36, M37, M38 done); M35 resumed 18 Nov 07:25 (referee it when it
  ends). Ask the user before filling the free slots. (AX0)(i) (simple zero, s != 0) is open with (h, s) symbolic
  (timeouts at stages 9 and 10; referee addendum 3 to M34): a candidate task for a lane.
- M38's cluster search: MS10a, CALa, CALp analysed 18 Nov (referee_round3.md, cluster addendum to M38: no zero,
  coverage 40 %, 5 of 17 planted isolated zeros never hit). Still running: MS10u/w (29456729-30), CALb (29462094): when they end, run the analysis in `swarm/M38/cluster/README.md` (zeros; `cover.py ... --match
  swarm/M38/cluster/plants.json` for coverage; `cal_report.py out/M38/CAL` for the hit rate on planted zeros); any `zero`
  with W0, G0 != 0 is a candidate: refine10.py, then certify. Reading: isolated zeros are excluded only if N x rate >> 3.
- M31's LD: lift B passed `lineD_verify.py` (D_B of degree 427, not a power of h0); lift A timed out. Orders C/D/E
  (29530689-91, `swarm/ORCH/cluster/m31_ld_order.sh`) print the gcd with D_B; `GCD_IS_H0_POWER` closes the line. It certifies only the final identity over five polynomials; the reduction from the raw
  stage-10 conditions (`swarm/M31/cluster/lineD_gen.py`) still needs a straight-line certificate checked by both of M31's
  checkers before (AX)(ii-b) on the line 16h + g = 0 counts as exact (referee M31).
- Workstation-only, not the orchestrator's: modified run outputs in `swarm/M18`, `swarm/M5`, `swarm/M7`, `swarm/X3` and
  the untracked `swarm/ORCH/lead1/` predate these sessions. Leave them.
