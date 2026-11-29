Last updated 2026-11-27 23:20 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md` (authoritative), `rules/CLUSTER.md`, `rules/COMMON.md`, `rules/REFEREE.md`. Files: `INDEX.md`.
Current round: `rounds/CURRENT` (R12). Lanes and open items: `rounds/R12/LANES.md`; ideas: `rounds/R12/IDEAS.md`;
round 11's record: `rounds/R11/RESULTS.md` (refereed); results: `swarm/sw facts render --index`.

## Fresh session: first steps

1. `git log --oneline -30`; read this file, `rounds/R12/LANES.md`, the tails of `rounds/R12/JOBS.md` and
   `rounds/R12/BULLETIN.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` (on "Permission denied" ask the user for
   `! ssh engaging true`). Submitting and outcomes: `rules/CLUSTER.md`; `swarm/ORCH/cluster_out.py <lane>/<request>
   <ids> --meaning "..." --append`.
3. Watcher, a background Bash task; on each exit read its output, act, restart it:
   `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`.
4. Codex agents: `setsid nohup swarm/ORCH/codex_lane.sh <ID> <cores> & disown` (Astra set by the launcher; its log
   names the model the session really used). A check: `swarm/<ID>/QUESTION.md` only. Resume: rename `result.md`
   first; check `pgrep -f '^codex exec resume <thread>'` (no open turn); then `CODEX_THREAD=<id>
   CODEX_RESUME_MSG=<file> ...`. A paused Codex lane reads nothing: resume it after posting its answers.

## Lessons for my own tools (27 Nov)

- Shell heredocs with backticks: always quote the delimiter (`<<'EOF'`), or the shell runs the backticked text.
- Python edits: read the file before opening it for writing (`open(p,'w').write(f(open(p).read()))` empties it).
- Never edit a running script in place: write a copy and `mv` it over.
- Keep technical content out of prompts: a few lines naming the task, its rule, cores and who runs beside it.

## Round 12 now

- Opened 27 Nov 17:03. The user's aim: step back and see what can crack (AX) or (AX0) on a large scale, not
  forgetting pressure and general vacuum. Programmes I119-I126 (`IDEAS.md`); X58's ranking and four proposed lanes
  (`swarm/X58/strategy.md`, "Four proposed lanes"): 1 A0 over Q on charts B/AN (Astra, target), 2 I116 (Fable,
  target), 3 pressure I124/U44 (Astra, target), 4 general vacuum I125 (Fable, exploration).
- Waiting for the user: which of X58's lanes get prior-art checks (the user, 27 Nov 21:40: go on with the swarm);
  whether exact Q-models become tool facts (the user decides later).
- Running: X43 paused (cores 8-11 kept), resume when X43/PLANEBOUND nr3wt answers (`CODEX_THREAD=$(cat
  swarm/.state/X43.thread)`, resume message pointing to the JOBS OUT rows). Free cores: 0-7, 12-15.
- Pending cluster: the I95SING controls, then OUT rows and a cluster-result
  check on d8c90967 (`JOBS.md` NOTE rows).
- The user's experiment outside the swarm (no lane, no referee unless the user asks): an Astra max-effort agent given
  only a statement of (AX) at finite stages, in `~/Code/astra-AX/`. Killed 27 Nov 20:53 by the 4 GB memory cap of
  its systemd scope (a child hit the cap and the scope stopped). It left `PROOF.md`; the user chose not to resume.
  Lesson: a capped scope needs `-p OOMPolicy=continue`, or one child's OOM kills the agent.
- Next free IDs: M119, X59, S2. Running: M118 (tools: watcher on status lines, open_round.sh; worktree).
- Governance: the new process is drafted in `swarm/ORCH/drafts/` (SHAPE, rules, HOWTO). M116's tools are merged
  (e3a9ab0). M117 replaced the knowledge base by `knowledge/LESSONS.md`; its 45 results not yet in the graph
  (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`) go to the next merge. Then the user moves the drafts
  into `rules/`, and I update INDEX.md and my memory pointer.
- The watcher is stopped (28 Nov: Claude Code reaped it when memory ran low). Restart it only when the user says so;
  until then check `squeue --me` by hand. Waiting on it: X43/PLANEBOUND nr3wt, the I95SING controls (`JOBS.md`).
- The user's experiments outside the swarm (no lanes, no referees unless the user asks): independent Astra agents
  (max effort, web search, no project context, 4 GB cap with `OOMPolicy=continue`), launched by
  `scratchpad/launch_exp.sh <dir> <cores> 4096` after a leak check of the writer's `STATEMENT.md`.
  - (AX0): `~/Code/astra-AX0/`, ended 01:22 after 52 min (3.8 GB peak): `PROOF.md` claims both parts at L = 9 off
    proper algebraic subsets, and on h = 0 part (ii) for all g1 and part (i) for s g1 >= 1/16. Short check M115
    (`swarm/M115/REVIEW.md`): all claims correct (ACCEPTED), little new; Theorem A0's open piece ((i) over Q on
    D(h, s) = 0) untouched. Three optional side facts proposed, for the user.
  - (AX_p): `~/Code/astra-AXp/`, ended 02:09 after 34 min (0.7 GB peak; thread in its log): `PROOF.md` claims (ii-b) at
    L = 7 on h^ = 0 and L = 9 off a proper algebraic subset; for (i), (ii-a) only that stage 6 is not enough. Unchecked;
    for the user: a short check, or resume the thread on (i) and (ii-a)?
  - When one ends: read its `PROOF.md`, report to the user; a short check (like M112) only on the user's go.
- M112 ended 23:12 (`swarm/M112/REVIEW.md`): the astra-AX experiment's (ii-a) first target, exact at L = 15 on an
  implicit Zariski-open set, is new; (i) and (ii-b) are not. Its rerun M112/AXREPRO (30779733) passed every step at 23:39 (`JOBS.md` OUT row).
  Decisions for the user:
  1. Graph changes (M112 only proposed them): a cluster-result check enters them (AXREPRO passed)?
  2. X43 (paused, same target at stage 10 mod p) is probably superseded: drop or redirect rather than resume.
  3. Candidate lane: make the exceptional set explicit, then settle h0 = 0 (closes the (ii-a) first target at finite
     stages and makes Theorem 1's container form unconditional).
- The user is on governance work (27 Nov): short rules drafts in `swarm/ORCH/ORCH_draft.md` and `swarm/ORCH/drafts/`; no new lanes meanwhile.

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
