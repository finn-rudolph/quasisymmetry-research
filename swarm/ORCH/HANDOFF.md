# Orchestrator state and handoff (16 Nov 2026, ~10:00 workstation time)

Written by the workstation orchestrator (Claude Code, Opus 5.5) for a fresh orchestrator session on the same
workstation (`/home/<user>/Code/mhd`, branch `swarm`). Start here, then read, in this order: `SEARCH_INSTRUCTIONS.md`
(the goal), `swarm/README.md` (protocol, roster, `swarm/sw`; newest section "Round 5"), the last ~300 lines of
`swarm/ORCH/referee_round3.md` (referee notes, newest at the end), `swarm/ORCH/cluster/JOBS.md` (every cluster job),
sections `sec:round3` and `sec:round4` of `reports/quasisymmetry.tex`. The orchestrator's memory files
(`qs-swarm-resume.md`, `cluster-access.md`) hold the history and the lanes' resume IDs.

## 0. First steps in a fresh session

1. `git log --oneline -15` and `tail -30 swarm/BULLETIN.md`: what the lanes did since this note.
2. Lanes M26, M27, M28 (section 4): finished iff `swarm/<ID>/result.md` exists and a final bulletin line says so;
   `swarm/sw status` shows each lane's last line; each `NOTES.md` has a status line and RESUME HERE. They were launched
   by the previous session, so their completion notices may not reach a new one: check the files.
3. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. If it fails with "Permission denied
   (publickey,keyboard-interactive)", the user's SSH master connection has lapsed: ask the user to run
   `ssh engaging true` in their own terminal (Duo) and wait. Then sweep finished jobs:
   `sacct -S <time of the last JOBS.md entry> -X -n -o JobID,JobName%42,State,Elapsed,End | grep -v " K1-"`.
4. Start the watcher (section 6) as a background task.
5. Glance at K1 (section 7).

## 1. The role

The goal (SEARCH_INSTRUCTIONS.md): an exact magnetohydrostatic equilibrium on a solid torus, quasisymmetric, nested
toroidal flux surfaces, |B| not constant on them, no continuous Euclidean symmetry; or a proof that none exists.
Neither is found. The orchestrator:
- launches lanes on open problems (brief `swarm/<ID>/MISSION.md`, written and committed by the orchestrator),
- runs the lanes' heavy computations on the MIT Engaging cluster when they post `ASK` lines; logs every job in
  `swarm/ORCH/cluster/JOBS.md`; posts results as `ORCH` bulletin lines (`swarm/sw post ORCH <TAG> "<line>"`, then
  commit `swarm/BULLETIN.md`),
- referees every lane when it ends: rerun its key scripts on a scratch copy, read the proofs, grade each result
  ACCEPTED / accepted in outline / CLAIM (exact mod p, numerics) / rejected; append a section to
  `swarm/ORCH/referee_round3.md`,
- merges refereed results into `reports/quasisymmetry.tex` (compile with `latexmk -pdf` in `reports/`), updates the
  roster in `swarm/README.md`, commits with explicit paths, pushes,
- reports to the user in short plain messages: what was proved, at which level, what is open.

## 2. The user's standing rules

- "if agents come to an end, it is fine, don't restart them": a lane that ends is refereed, not relaunched. A lane cut
  off by an API error, a usage limit or a session change (not finished) may be resumed (SendMessage with its resume
  ID, or a fresh lane from its NOTES.md RESUME HERE); ask the user if unsure.
- "let's not do the zero-parallel-current step": the J . B = 0 step left open by C2 and C6 (a shell of flux surfaces,
  NLS-type equation on each surface) is not pursued.
- Claude lanes: no cap any more (user, 16 Nov: "we can drop the rule of at most 3 claude lanes"); model fable, effort
  max. New lanes on the user's request or when a lane ends and a clear next step exists (propose first if unsure).
- Codex lanes (`swarm/ORCH/codex_lane.sh`, `CODEX_MODEL=gpt-6-astra CODEX_EFFORT=ultra`) use the user's
  ChatGPT-logged-in `codex` CLI on this workstation; Codex usage was last reset 15 Nov.
- "you have my permission to always push when necessary." Push `swarm` whenever useful.
- Cluster: "you can just let agents run on the cluster yourself when they need more memory ... You can also start new
  agents there". The orchestrator stays on the workstation (16 Nov: a move to the cluster was called off because of
  the maintenance window).
- Privacy: never commit cluster usernames, home paths, e-mail addresses or other personal data (strip them from any
  committed output); never send the user's details to outside services.
- Commit trailer `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` (your own model name); `swarm/sw` adds the
  trailers for lane commits.

## 3. Research state (all AI-produced and AI-refereed; many items "accepted in outline"; no human check yet)

- **Near symmetry (proved, refereed):** QS equilibria jet-close to regular axisymmetric or helical ones are symmetric
  (X15, X18); globally for the Solov'ev family and generic tokamak-like equilibria (X25, X26); exceptional symmetric
  data lie in a thin algebraic set (E113 = 0).
- **Strata:** rank-one stratum excluded on nested QS tori (X10); class (b) is the whole non-symmetric problem (M8).
- **Stellarator-symmetric vacuum:** M24 Theorems 1/2 and M25 Theorem L: no analytic stellarator-symmetric vacuum QS
  field with nested flux tori about a closed axis, PROVIDED four finite statements at one point of a symmetry line:
  (P_G) generic branch, stage 11, four parameters; (U) umbilic line; (S) = M24's (B) zero strain; (R*) W = 0 line.
  Evidence: samples (some exact over Q), whole planes mod p with complex-only exceptions (4h^2 + k^2 = 0), X29's
  umbilic slice for all W mod two primes, M24 A2 (R*) xxy on h = 0 unit mod two primes (16 Nov), X34's Q(k3v0)
  certificate of B(9) at the slice (1,1,1,1,-1) valid away from ~100 real roots of a degree-1338 factor F (section 5).
- **Stellarator symmetry with pressure:** conditional on P_p, B_p the conclusion is axisymmetry (X36); B_p false
  through stage 8, stage 10 runs time out.
- **Near-axis:** X30's all-eta mode-2 obstruction (generic part unit mod two primes, char-0 msolve [1]; no Q
  certificate); M23 / X31 3D closed axes: 4th order iff F4 = D4 = 0, M23's class fails 5th order over Q.
- **General case far from symmetry:** open. Jet counts suggest rigidity; every exact decision exploded in memory
  (K1 at 380 GB, X33 at 256 GB, X32).

## 4. Lanes running (launched 16 Nov ~09:50; Claude, Fable, effort max; resume IDs in memory `qs-swarm-resume.md`)

| ID | Topic | Cores | Brief |
|---|---|---|---|
| M26 | ENDED 16 Nov ~11:50, refereed: `swarm/M26/stellarator_vacuum.tex`; Theorem A (elliptic axis) needs (P_G), (U), (S); Theorem B also (S0), (R*); report section `sec:round5` | 0-3 | `swarm/M26/result.md` |
| M27 | ENDED 16 Nov ~15:47, refereed: Lemma F + Theorem A: elliptic-axis case needs only (AX) at the axis crossing; (AX) jobs AXP2, AXP1, M25 AX and guard loci on the cluster | 4-11 | `swarm/M27/result.md` |
| M28 | ENDED 16 Nov ~15:00, refereed: Newton form; Theorem Q (orbits in parallel planes / on concentric spheres => axisymmetric); Theorem K2 (trigonometric degree <= 2 => axisymmetric); general case open | 12-15 | `swarm/M28/result.md` |

| M29 | Round 6, from 16 Nov ~19:00: human-readable guide for the owner (`swarm/M29/guide.tex`); returns after DRAFT 1 | 0-3 | `swarm/M29/MISSION.md` |
| M30 | Round 6: test reader (reads only the draft, `refs/`, `SEARCH_INSTRUCTIONS.md`); questions.md, then review_<n>.md per draft; orchestrator commits its files | 4-5 | `swarm/M30/MISSION.md` |

Cores 16-19 are free (orchestrator reruns: `taskset -c 16-19`). Memory: ~7 GB free; lanes capped at 2-3 GB.
When a lane ends: referee it (section 1), report section "Round 5" in `reports/quasisymmetry.tex` (new section after
`sec:round4`; not yet written), roster line in `swarm/README.md` (Round 5 table), tell the user.

**Update 16 Nov 12:00:** M27's Lemma F reduces Theorem A (elliptic axis) to ONE pointwise statement (AX) at the axis
crossing of the symmetry line (a = 0): M25's job AX (s0 != 0; 65521 pending, 32009 being generated) and M27's AXA
(s0 = 0; 29338931-32). These are now the top-priority cluster jobs; AX's guard loci 2h0 + s0 = 0 and h0 = 0 are not
covered by AX. M26's (S0) jobs: 29337732-35.

**Update 16 Nov 19:50 (AX jobs):** every (AX) msolve target at 64G ran out of memory (AXP2b, AXP2h nr2). All pending (AX)
jobs were resubmitted at 380G / 24 h / `-m 2000` on mit_preemptable (29399632-46, drivers `*_job2.sh`); they start after
the maintenance window (17 Nov 21:00). Still running: AXP2 at 65521 (96G, target nr2 since ~15:20), AXP2h at both
primes (64G, on target s1v after nr2 OOM). When they end: resubmit failed targets with `TARGETS=... m27_axp_job2.sh`.

## 5. Cluster jobs (16 Nov 09:49 cluster time = US Eastern)

Maintenance reservation 17 Nov 00:00-21:00 (cluster time): no job may overlap it; jobs with 24 h limits wait until
17 Nov 21:00. Before it, I moved / shortened the priority jobs:
- Running: X29 generic-s line and a = 0 plane (29262207-08, 24 h, since ~22:00 15 Nov); M22 exact-Q Singular lift of
  B(9) at (1,1,1,1,-1) (29267109, 20 h limit, ends ~19:00); M24 (R*) A1 (ahsw, phi / xxy, both primes) and A2 phi
  (h0_asw, both primes) with 13 h limits; M25 generators Z3b (128G) and UG.
- Pending on mit_normal (12 h, must start by 12:00 or they wait): M25 U3 at 32009 and 65521 (umbilic line, all
  parameters: would settle (U) mod p), M25 AX (axis-type points). Pending on preemptable with 13 h: M25 G1 (4), G2,
  ZE (2), ZU (2), Z1 (6). Pending, after maintenance: M22 parametric B (96-700G), M24 A3 (8), X32 beta = 0 full,
  X33 L = 0 (4).
- **29322537 (ORCH-x34-paramrev): DONE 17:20, `GCD_IS_H_POWER`:** B(9) at the slice (1,1,1,1,-1) is exact over Q
  for every k3v0 (referee addendum, report, bulletin written 17:30).
- Results already in (logged): M25 UP unit at two primes (X29's umbilic slice, all W); M24 A2 xxy unit at two primes;
  X34 parameter certificate (exact, away from F = 0; F has ~100 real roots, `out/X34/denroots/`); X36 six B_p stage-10
  runs and X34 ten slice lifts: timeouts (no decision); M22 B parametric runs: several OUT_OF_MEMORY at 96-128G.
- **After maintenance:** resubmit the OUT_OF_MEMORY M22 parametric B / R runs (and consider X33 off-L, X32 beta = 0)
  with msolve's pair cap `-m 500` via `MSOLVE_EXTRA="-m 500"`: K1 showed on X27's unit slice that `-m 500` gives the
  byte-identical basis with far less memory per round (16 Nov). Only decisive results matter: `[1]` is `[1]`.

Cluster facts:
- Access: `ssh engaging` (alias in `~/.ssh/config`, ControlMaster with ControlPersist 24 h; a new login needs Duo,
  which only the user can answer). Always `ssh -o BatchMode=yes` with a `timeout`. From a login node, `ssh login009`
  reaches K1's node.
- The orchestrator's checkout: shallow clone `~/orcd/scratch/orch/mhd` (branch swarm; `git pull -q origin swarm`
  before submitting anything new); inputs `~/orcd/scratch/orch/in`, outputs `~/orcd/scratch/orch/out/<lane>/` (slurm
  logs named after the jobs). Run every lane script from the repository root.
- Scripts in `swarm/ORCH/cluster/` (usage at the top of each): `msolve_job.sbatch` (G=1|2, MSOLVE_EXTRA),
  `gen_then_solve.sbatch` (EXPORT_FLAG), `gen_assemble_solve.sbatch` + `assemble_stream.py`, `python_job.sbatch`,
  `shell_job.sbatch`, `singular_cert.sbatch`, `memfd_shim.py` (conda Python lacks os.memfd_create), `reduce_ms.py`,
  `x34_denominator_roots.py`, `x34_gcd.py`, `watch_jobs.sh` (a watcher to run ON the cluster, unused). Conda env `qs`
  (`module load miniforge; eval "$(conda shell.bash hook)"; conda activate qs`), msolve builds in `~/opt` (by K1).
- Partitions: mit_normal (non-preemptable, 96 cores / 386G / 12 h per user), mit_preemptable (1024 cores / 4T, 48 h;
  jobs get preempted and restart from scratch). Exclude node1305. Negative `--pars` need `--pars=-3,...`. X32's and
  X34's scripts cap their own timeouts at 10800 s; X36's solve.py at the value passed (9000 so far).
- msolve: no parentheses; reduce coefficients mod p (>= 2^63 misread); `-l 44` ignored for p < 2^15; char-0 mode is
  evidence, not a certificate; never under `ulimit -v`. Unit mod p at two primes = CLAIM; a verified Q Bezout identity
  or a proof = ACCEPTED.

## 6. Watcher

`swarm/ORCH/watch_cluster_local.sh` (run from the repo root with Bash `run_in_background`): exits when one of the
orchestrator's (non-K1) jobs leaves the queue (normally completed generators excluded) or a new ASK line appears on
the bulletin. On every wake: read its output, inspect the job outputs, add the outcome to the JOBS.md row (or a new
row), post decisive results as ORCH bulletin lines, write a referee addendum ("Cluster addendum to <lane>") and update
the report when something is decided; then restart the watcher. It silently retries while SSH is down. If an old
watcher from the previous session is still running (`pgrep -af watch_cluster`), kill it first.

## 7. K1 (cluster lane)

Claude Code session in tmux session `mhd` on login009, checkout `~/mhd`, branch `cluster-K1` (pushes to origin);
job names start with `K1-`. The user is often attached: then only read (`ssh engaging 'ssh login009 "tmux capture-pane
-p -t mhd -S -60"'`), never send keys; never `tmux attach` from a non-interactive shell. State at 09:30: all exact 380G
runs (M33_sat, M33_sat_asc, A63_sat at 32003; Phase 1a) OOM-killed in one huge F4 round (no decision); `-m 500`
verified on X27's slice; per the user's choice K1 resubmitted A63_sat / M33_sat_asc with a pair cap (job names
`K1-A63_sat-m20000`, `K1-M33_sat_asc-m20000`, i.e. probably `-m 20000`; pending); 1a copy and Phase 1b to be resubmitted after maintenance.
K1's own NOTES: `git show origin/cluster-K1:swarm/K1/NOTES.md` (after `git fetch origin cluster-K1`).

## 8. Open directions (most promising first)

1. Stellarator-symmetric vacuum case: M26 (write-up / audit) and M27 (structure) are on it; cluster jobs above.
2. Stellarator symmetry with pressure: P_p (X32 stage 12) and B_p (stage >= 9) undecided; weaker target for R*_p:
   "dG = 0 on the line => G = 0".
3. Q certificates for modular unit ideals (X30 all-eta mode 2 / X35 toric form: Singular liftstd timed out at 3 h).
4. General case far from symmetry: M28; needs a new idea, not more memory. AWS ($25k credits offered by the user)
   only after an F4 growth extrapolation says a run would finish.
5. Exceptional symmetric data (E113 = 0, hyperboloidal pressure exception), strata C(0) = 0, dp(0) = 0, G(0) = 0.

## 9. Pending orchestrator tasks

- Report: add to `sec:round4` (or a new round-5 section) the 16 Nov cluster results: M24 A2 xxy unit; X34 parameter
  certificate (and the gcd result when in); later M26-M28.
- Workstation-only, not the orchestrator's: modified run outputs in `swarm/M18`, `swarm/M5`, `swarm/M7`, `swarm/X3` and
  the untracked `swarm/ORCH/lead1/` predate these sessions. Leave them.
