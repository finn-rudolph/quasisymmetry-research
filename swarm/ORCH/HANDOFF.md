# Orchestrator handoff, 16 Nov 2026 ~08:00

**Update 16 Nov ~08:40: the move was called off (cluster maintenance 17 Nov). The orchestrator stays on the
workstation; this file remains the current summary of rules, state and open directions.**

From the workstation orchestrator (Claude Code, Opus 5.5; 13-16 Nov) to the next orchestrator, which runs on MIT
Engaging. The user moved the role to the cluster because the workstation's SSH session to Engaging lapsed (new logins
need Duo) and the cluster is where the remaining work runs.

Read first, in this order: `SEARCH_INSTRUCTIONS.md` (the goal), this file, `swarm/README.md` (protocol, roster, `swarm/sw`),
the last ~300 lines of `swarm/ORCH/referee_round3.md` (referee notes, newest at the end), `swarm/ORCH/cluster/JOBS.md`
(every cluster job of the orchestrator), and sections `sec:round3` and `sec:round4` of `reports/quasisymmetry.tex`.

## 1. The role

The goal (SEARCH_INSTRUCTIONS.md): an exact magnetohydrostatic equilibrium on a solid torus, quasisymmetric, with
nested toroidal flux surfaces, |B| not constant on them and no continuous Euclidean symmetry, or a proof that none
exists. Neither has been found. The work is split into lanes (agents with a brief `swarm/<ID>/MISSION.md`, notes in
`swarm/<ID>/NOTES.md`, final `result.md`, bulletin lines in `swarm/BULLETIN.md` via `swarm/sw sync`).

The orchestrator:
- launches lanes on open problems (briefs written by the orchestrator, with the shared facts and the tool caveats below),
- runs the lanes' heavy computations on the cluster when they post `ASK` lines (log every job in `JOBS.md`),
- referees every lane when it ends: rerun its key scripts on a scratch copy, read the proofs, grade each result
  ACCEPTED / accepted in outline / CLAIM (exact mod p, numerics) / rejected, append a section to
  `swarm/ORCH/referee_round3.md`,
- merges refereed results into `reports/quasisymmetry.tex` (section `sec:round4` and its open list), updates the roster
  in `swarm/README.md`, commits (explicit paths only), pushes,
- reports to the user in short plain messages: what was proved, at which level, what is still open.

## 2. The user's standing rules

- "if agents come to an end, it is fine, don't restart them": a lane that ends is refereed, not relaunched. A lane cut
  off by an API error or a usage limit (not finished) may be resumed; ask the user if unsure.
- "let's not do the zero-parallel-current step": the J . B = 0 step left open by C2 and C6 is not pursued.
- Claude lanes: the earlier cap ("get the number of concurrent agents down to 3 long term", 14 Nov) was dropped by the
  user on 16 Nov ("we can drop the rule of at most 3 claude lanes"). Claude has no 5-hour limit any more; lanes run
  as model fable, effort max.
- Codex lanes (`swarm/ORCH/codex_lane.sh`, `CODEX_MODEL=gpt-6-astra CODEX_EFFORT=ultra`) run on the user's workstation
  with the user's ChatGPT-logged-in `codex` CLI. As far as I know it is not set up on the cluster: ask the user before
  planning Codex lanes there.
- "you have my permission to always push when necessary." Push `swarm` (and lane branches) whenever useful.
- "you can just let agents run on the cluster yourself when they need more memory ... You can also start new agents
  there, having simultaneously high reasoning and compute may be helpful."
- Privacy: never commit cluster usernames, home paths, e-mail addresses or other personal data (replace them, e.g. with
  `sed`, in any committed output). Never send the user's details to outside services.
- Commit trailer: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` (use your own model name); `swarm/sw` adds
  the trailers for lane commits.

## 3. State at handoff

- No lanes are running. The last ones, M25 (Claude) and X36 (Codex), ended and are refereed. All lanes M1-M25,
  X1-X36 are refereed and in the report.
- About 80 of the orchestrator's cluster jobs were queued or running at 07:00 (section 4). Their outputs are in
  `~/orcd/scratch/orch/out` (slurm logs next to them, names = job names); the orchestrator's checkout is the shallow
  clone `~/orcd/scratch/orch/mhd` (branch swarm), inputs in `~/orcd/scratch/orch/in`. Run `git pull` there first:
  this file and `watch_jobs.sh` are new. `git fetch --unshallow` once if a push from the shallow clone fails.
- The K1 lane (Claude Code, tmux session `mhd` on login009, checkout `~/mhd`, branch `cluster-K1`) runs its own
  jobs (X13's vacuum stage-10 models: phases 1a/1b, A63, M33). Its job names start with `K1-`. Drive it only
  non-interactively (`tmux send-keys`, `tmux capture-pane -p`), never while the user is attached, never with
  `tmux attach` from a non-interactive shell. Its last push to origin was 15 Nov 19:12 (1a in a degree-13 F4 round at
  245 GB, +78 GB/h, OOM risk at 380G).
- Maintenance: a reservation covers all nodes 17 Nov 00:00-21:00 and no job may overlap it (K1's NOTES). A job starts
  before it only if its time limit ends by 00:00: a 12 h job must start by 16 Nov 12:00, and the many pending
  preemptable jobs with 24 h limits will not start before 17 Nov 21:00. Resubmit urgent ones with a shorter `-t`.
- On the workstation (not on the cluster, not committed, not the orchestrator's): modified run outputs in `swarm/M18`,
  `swarm/M5`, `swarm/M7`, `swarm/X3` and the untracked `swarm/ORCH/lead1/` predate my session. Leave them.

## 4. Pending cluster jobs and what each would decide

Details, commands and job ids: `swarm/ORCH/cluster/JOBS.md` and the lanes' `swarm/<ID>/cluster/README.md`. A row with
an empty outcome column is still open. "Unit" = the ideal is `[1]` (no solution) mod p; that is a CLAIM, not a proof,
until a characteristic-zero certificate exists.

Stellarator-symmetric vacuum (M24's Theorems 1/2 need (P), (B), (R*); M25's Theorem L reduces (P) to (P_G) + (U) + (S)):
- M25 U3 (umbilic line, a0, g0, s0 symbolic, 32009 and 65521): unit would settle (U) mod p for all parameters. Top
  priority among M25's jobs; then AX (axis-type points), G1a-d / G2 (generic branch on lines and planes: evidence for
  (P_G)), Z1a-c / Z3 (zero strain = (B), Z3 with three parameters, generator resubmitted at 128G), ZU, ZE, UG.
- M24 (R*) A1 / A2 / A3 and (B) B1 / B2 parametric jobs (`swarm/M24/cluster/README.md`).
- M22 parametric B(9) / R(9): most OUT_OF_MEMORY at 96-128G around F4 degree 15-16; reruns at 360G (B_hw ux_101 and
  ux_110 at both primes) and 700G (B_ahw ux_110 at 32003). M25's line form (Z1 / Z3) is the smaller alternative.
- M22 exact-Q Singular lift of B(9) at (1,1,1,1,-1) (29267109, 20 h); X34's M22 parameter lift rerun from the repo root
  (29304555); X34's X29 / X27 slice lifts (third submission, through `memfd_shim.py`).
- X29 generic-s line and a = 0 plane (29262207-08, preemptable, 24 h).

Stellarator-symmetric with pressure:
- X36 B_p stage 10 chains (basic slice at 65521, generic slice (1,2,1,1,2,7,3), alpha line). The basic slice at 32003
  hit X36's own 9000 s limit; a longer limit needs editing X36's `solve.py` call (do it on a copy, note it in JOBS.md).
- X32 beta = 0 stage 12, full model at 32003 uncapped (preemptable, 320G, 24 h); X32 generic and r-line syzygy
  generators. The capped runs hit a pair explosion at degree 7.

Far from symmetry:
- X33 L = 0 branch (`reduced_zero_pressure`, `reduced_zero_low`, both primes, 256G). The off-L lift ran out of memory at
  256G in a degree-9 round with 99k pairs (same explosion as K1 and X32): not worth resubmitting larger without a new
  formulation.

## 5. Open directions, most promising first

1. **Close the stellarator-symmetric vacuum case.** It is reduced to finite algebraic statements at one point of a
   symmetry line: M24 Theorem 1 (definite Hessian): (P) + (B) => no such field; Theorem 2 (analytic): (P) + (B) + (R*).
   M25's Theorem L removes the strata a = 0 and h = 0 from (P): (P_G) + (U) + (S). Status: everything verified on
   samples (some exactly over Q), whole planes mod p with only complex exceptional points (4h^2 + k^2 = 0), X29's
   umbilic slice excluded for all W mod two primes (16 Nov). Still missing: parametric decisions for (P_G) (four
   parameters, stage 11; no parametric route yet), (B) for all real zero-strain second jets, (R*) parametric; then
   characteristic-zero certificates. A structural proof of (B) or (R*) (M22's Lemma 1 / Corollary 3, M24's Lemma S,
   M25's line ODE system) would beat brute force: a Claude lane (fable, max) on "prove (R*) or (B) by structure" is
   the natural next lane once U3 / Z3 / A1-A3 report.
2. **Stellarator symmetry with pressure.** X36's conditional theorem: P_p + B_p (with a definite transverse Hessian of
   p) imply axisymmetry. B_p is false through stage 8 (exact), so it must start at stage >= 9; the right weaker target
   for R*_p is "dG = 0 on the line => G = 0". X32's stage-12 pointwise statement P_p is undecided (pair explosion).
3. **Q certificates for modular unit ideals.** X30's generic all-eta mode-2 near-axis system: unit mod 32003 and 65521,
   reduced form unit, X35's toric form unit at both primes and msolve characteristic 0 returns [1]; Singular liftstd
   over Q timed out at 3 h (X35's cap). Options: a 12 h mit_normal run, modular lifting with CRT + rational
   reconstruction (X34's scripts, inconclusive at 882 bits for another system), or a smaller formulation.
4. **Far from symmetry (the general non-symmetric case).** Vacuum stage 10 and MHS stage 11 on U: brute-force Groebner
   bases explode (K1 phase 1a, X33 off-L, X32). Structural inputs exist: M20 (compatibility 2 kappa - Lap N / N = c),
   M21 (strain form = -lin Ric(B, B), finite type off umbilics), X24 / X33 (MHS strain form, rank stratification L).
   This needs a new idea, not more memory. AWS ($25k credits offered by the user, multi-TB nodes) only after an F4
   degree / matrix-growth extrapolation says a run would finish.
5. **Exceptional symmetric data:** the algebraic set E113 = 0 of tokamak-like equilibria (X26), higher contact at the
   hyperboloidal pressure exception (X20, X22), classification of exceptional axisymmetric profiles.
6. **Strata outside the near-symmetry theorems:** C(0) = 0, dp(0) = 0, G(0) = 0, the rank-one stratum.

Near-axis about 3D closed axes (M23, X31): closed axes pass 3rd order with pressure (zero-quadrupole class), 4th order
iff F4 = D4 = 0, M23's class fails 5th order over Q. Treated as finished unless a new idea comes up.

## 6. How things are done here

Cluster:
- Partitions: mit_normal (non-preemptable, 96 cores / 386G / 12 h per user), mit_preemptable (1024 cores / 4T,
  48 h; PreemptMode=REQUEUE: several of my jobs were preempted after ~2 h and restarted from scratch). Partition
  details: `swarm/K1/NOTES.md` on branch cluster-K1. Exclude node1305 (bad node; all scripts do).
- Scripts in `swarm/ORCH/cluster/` (usage at the top of each): `msolve_job.sbatch` (one msolve input; env G=1|2,
  MSOLVE_EXTRA), `gen_then_solve.sbatch` (lane generator on a compute node, then one msolve job per exported file;
  EXPORT_FLAG), `gen_assemble_solve.sbatch` + `assemble_stream.py` (chunked inputs), `python_job.sbatch`,
  `shell_job.sbatch`, `singular_cert.sbatch`, `memfd_shim.py` (the conda Python lacks os.memfd_create; wrap lane scripts
  that need it), `reduce_ms.py`, `watch_jobs.sh` (watcher, below). Conda env `qs`; msolve builds in `~/opt` (by K1).
- Run lane scripts from the repository root (several write repo-root-relative paths; one result was lost by running
  from `swarm/X34/m22`).
- Negative values in `--pars` need `--pars=-3,...`. X32's and X34's scripts cap their own timeouts at 10800 s: passing
  more makes them exit at once.
- Watcher: run `swarm/ORCH/cluster/watch_jobs.sh` from the repo root as a background task; it exits when one of your
  (non-K1) jobs leaves the queue or a new ASK appears on the bulletin. Restart it after each wake-up. Then read the
  output, add the outcome to the JOBS.md row, and if it decides something, a referee addendum ("Cluster addendum to
  <lane>") and the report.
- Login nodes are shared: run computations through sbatch / srun, not on the login node. `swarm/sw run` pins the
  workstation's cores 0-19 with taskset and is meant for the workstation; for lanes on the cluster use sbatch or an
  `srun` allocation (adapt `swarm/sw` or tell the lane in its brief).

Tool caveats (put the relevant ones in every brief):
- msolve: no parentheses in input (expand everything); coefficients >= 2^63 are misread mod p (reduce with
  `reduce_ms.py`); `-l 44` is ignored for p < 2^15; characteristic-0 mode is multi-modular, i.e. evidence, not a
  certificate. Do not run msolve under `ulimit -v`. Primes used: 32003, 32009, 65521 (1 mod 4 where a lane needs i).
- A unit ideal mod p at two primes is a CLAIM. Only a verified Q Bezout identity (or an exact proof) is ACCEPTED.
- Python heredocs that write LaTeX must use raw strings (a non-raw `\ne` once broke the report).
- TeX: the report was compiled with `latexmk -pdf` on the workstation; if TeX is missing here, keep the edits small,
  check braces, and say in the commit that it was not compiled.

Lanes:
- IDs continue at M26 (Claude) and X37 (Codex). X37-X40 are already in `AGENTS` in `swarm/sw`; add M26 and later IDs
  there (and to its core cases if lanes use `swarm/sw run`).
- Claude lanes: the Agent tool with model fable, effort max (as the user set); the brief in `swarm/<ID>/MISSION.md`,
  committed before launch; tell the lane how to ASK for cluster jobs (a bulletin ASK line + a
  `swarm/<ID>/cluster/README.md` with exact commands and expected answers, as M22 / M24 / M25 did).
- Background facts for vacuum lanes: `swarm/ORCH/vacuum_U_background.md`; README section "Shared facts".
- Infrastructure hiccups seen: API 529 cut off a lane (resume it with SendMessage); the auto-mode classifier sometimes
  gives no verdict (do not burn retries, wait for the next event).
