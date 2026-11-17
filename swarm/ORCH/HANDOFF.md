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
   `sacct -S 2026-11-16T22:30 -X -n -o JobID,JobName%42,State,Elapsed,End | grep -v " K1-"`, log each outcome.
3. Start the watcher (section 6) as a background task. No old watcher is running.
4. Glance at K1 (section 7).

## 1. The role

The goal: an exact magnetohydrostatic equilibrium on a solid torus, quasisymmetric, nested toroidal flux surfaces, |B|
not constant on them, no continuous Euclidean symmetry; or a proof that none exists. Neither is found. The user's aim
(16 Nov): "not to forcefully prove some rigorous statement, but to understand the structure of the problem". The
orchestrator:
- launches lanes on open problems (brief `swarm/<ID>/MISSION.md`, written and committed by the orchestrator; register
  new IDs and cores in `swarm/sw`),
- runs the lanes' heavy computations on the MIT Engaging cluster when they post `ASK` lines; logs every job in
  `swarm/ORCH/cluster/JOBS.md`; posts results as `ORCH` bulletin lines,
- referees every lane when it ends (rerun key scripts on a scratch copy, read the proofs, grade ACCEPTED / accepted in
  outline / CLAIM / rejected; section in `swarm/ORCH/referee_round3.md`),
- merges results into `reports/quasisymmetry.tex` AND the guide's evidence table (`reports/guide.tex`, Sec. 6.4,
  Table 5, the single place for the state of the finite statements; `reports/guide.tex` is the master copy,
  `swarm/M29/guide.tex` is the lane's frozen final), updates the roster in `swarm/README.md`, commits, pushes,
- reports to the user in short plain messages.

## 2. The user's standing rules

- "if agents come to an end, it is fine, don't restart them": an ended lane is refereed, not relaunched. A lane cut off
  by an API error or usage limit may be resumed or continued by a fresh session from its NOTES.md; ask if unsure.
- "let's not do the zero-parallel-current step" (J . B = 0, C2 / C6): not pursued.
- Claude lanes: no cap. Default model Fable, effort max (Fable is available again: the user reset its usage limit on
  16 Nov after it ran out mid round 6; if a limit hits again, Opus at effort max is the accepted fallback).
- Codex lanes (`swarm/ORCH/codex_lane.sh`, `CODEX_MODEL=gpt-6-astra CODEX_EFFORT=ultra`) on the user's `codex` CLI.
- "you have my permission to always push when necessary."
- Cluster: the orchestrator may submit jobs and start agents there itself. AWS: the user offered $25k of AWS credits;
  **AWS is an option in general** (see section 8 for when it is worth it). Ask the user before the first AWS spend.
- Privacy: never commit cluster usernames, home paths, e-mail addresses or other personal data; strip them from
  committed outputs (cluster logs print absolute scratch paths). Workstation paths in old lane logs: user said 16 Nov
  "Don't worry about the paths". Never send the user's details to outside services.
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

None running. Rounds 5 and 6 ended 16 Nov: M26 (audit document), M27 (Lemma F, (AX)), M28 (Theorems Q, K2), M29 (the
guide; drafts 2-3 on Opus), M30 (test reader). Roster: `swarm/README.md`. Cores: lanes use blocks of 4 of the 20;
orchestrator reruns `taskset -c 16-19`; ~7 GB RAM free for lanes (cap 2-3 GB each).

## 5. Cluster jobs (state at 16 Nov 22:37 cluster time = US Eastern; nothing checked since)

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
  X32 beta = 0, X33 L = 0, K1's two jobs. Many have 64-128G and will run out of memory like the (AX) runs did: when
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
  `ssh -o BatchMode=yes` with a `timeout`. From a login node, `ssh login009` reaches K1's node.
- Orchestrator checkout: `~/orcd/scratch/orch/mhd` (branch swarm; `git pull -q --ff-only origin swarm` before
  submitting); inputs `~/orcd/scratch/orch/in`, outputs `~/orcd/scratch/orch/out/<lane>/`. Run lane scripts from the
  repository root. Never edit a driver script that running jobs execute (bash reads scripts lazily): copy to a new name.
- Scripts in `swarm/ORCH/cluster/` (usage at the top of each): `msolve_job.sbatch` (G=1|2, MSOLVE_EXTRA),
  `shell_job.sbatch`, `m27_axp_job2.sh` / `axguard_job2.sh` ((AX) drivers; MS_EXTRA, TARGETS, MS_TIMEOUT),
  `gen_then_solve.sbatch`, `singular_cert.sbatch`, `x34_gcd.py`, others. Conda env `qs`, msolve builds in `~/opt`.
- Partitions: mit_normal (96 cores / 386G / 12 h per user, not preempted), mit_preemptable (1024 cores / 4T per user,
  48 h, preempted jobs restart from scratch). Exclude node1305.
- msolve: no parentheses; reduce coefficients mod p (>= 2^63 misread); char-0 mode is evidence, not a certificate;
  never under `ulimit -v`; `-m <pairs>` caps the pairs per F4 matrix (same basis, less memory per round). Unit mod p at
  two primes = CLAIM; a verified Q identity or a proof = ACCEPTED.

## 6. Watcher

`swarm/ORCH/watch_cluster_local.sh` (from the repo root, Bash `run_in_background`): exits when one of the
orchestrator's (non-K1) jobs leaves the queue or a new ASK appears on the bulletin. On every wake: read its output,
inspect the job outputs, log the outcome in JOBS.md, post decisive results, update guide / report / referee notes when
something is decided, restart the watcher. It silently retries while SSH is down.

## 7. K1 (cluster lane, the user's)

Claude Code in tmux session `mhd` on login009, checkout `~/mhd`, branch `cluster-K1`; job names `K1-*`. The user is
often attached: only read (`ssh engaging 'ssh login009 "tmux capture-pane -p -t mhd -S -60"'`), never send keys, never
`tmux attach` non-interactively. Topic: the general vacuum case far from symmetry (X13's stage-10 models; M21's A63 /
M33). Last known (16 Nov 09:30): the exact 380G runs ran out of memory; pair-capped reruns `K1-A63_sat-m20000`,
`K1-M33_sat_asc-m20000` queued. Notes: `git show origin/cluster-K1:swarm/K1/NOTES.md`.

## 8. Open directions and how to attack the finite systems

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

**If the user wants an idea-generation round** (discussed 16 Nov): blind generators will mostly rediscover standard
routes; summaries lose qualifiers; most of our knowledge is "tried and stalled", which refutes nothing; filtering
selects vague ideas; iteration converges to the critic; repository agents read everything. Design that avoids this:
a graded ledger (proved with hypotheses / mod p / tried-and-stalled); generators differ by angle and model (Codex next
to Claude), not by random subsets; blind generation only for the general case (lanes on the finite statements get
full information); a fixed format per idea (claim, mechanism, how it passes each proved obstruction, cheapest decisive
test with predicted outcome); critics may reject only by citing a proved result, otherwise design the test; one file
per idea with a status; at most two revisions per idea; the orchestrator or the user picks which survivors get a lane.

## 9. Pending orchestrator tasks

- Sweep and log the cluster (section 0); act on (AX) results (section 5).
- After the (AX) runs (or now, if the user wants): propose the structural lanes of section 8 (Fable, effort max).
- Workstation-only, not the orchestrator's: modified run outputs in `swarm/M18`, `swarm/M5`, `swarm/M7`, `swarm/X3` and
  the untracked `swarm/ORCH/lead1/` predate these sessions. Leave them.
