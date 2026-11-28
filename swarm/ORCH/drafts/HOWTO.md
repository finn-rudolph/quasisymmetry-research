# Orchestrator: how to

Commands only; the why is in `rules/ORCH.md`. The orchestrator keeps this file correct when a tool changes.

## Fresh session

1. `git log --oneline -30`; read `swarm/ORCH/WORKING_MEM.md`, the round's `LANES.md`, the tails of `JOBS.md` and
   `BULLETIN.md`.
2. Check the cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. On "Permission denied" ask the user
   to run `! ssh engaging true` (Duo).
3. Start the watcher (below).

## Agents

Every agent: effort xhigh, in the background. Before launching a lane, write its cores into `swarm/.state/<ID>.cores`.

- **Claude lane:** Agent tool, model fable or opus. Prompt: "You are lane <ID> of the quasisymmetry swarm
  (`~/Code/mhd`, branch `swarm`). Read `rules/LANE.md`. Cores <a-b>. Running beside you: <IDs>." For a lane that
  edits shared code, add `isolation: "worktree"`. Write the agent's ID into `swarm/.state/<ID>.agent`.
- **Codex lane:** `setsid nohup swarm/ORCH/codex_lane.sh <ID> <a-b> >/dev/null 2>&1 & disown` (Astra, xhigh). Logs:
  `swarm/.state/codex_<ID>.{log,jsonl}`, `<ID>.thread`, `<ID>.last.md`.
- **Prior-art check:** Agent tool, opus. Prompt: the few-line question, then "You are the prior-art check for <ID>.
  Read `rules/PRIOR_ART.md`. Cores <a-b>."
- **Referee:** Agent tool, opus. Prompt: "You are the referee of lane <ID>. Read `rules/REFEREE.md`. Cores <a-b>.
  Running beside you: <IDs>." Add any decision already taken. A cluster-result check: the same, naming the request.
- **Round-close agents:** the prompts in `rules/close/`, with the round number filled in.

## Resuming

- **Claude lane:** SendMessage to the ID in `swarm/.state/<ID>.agent`, with the answers or the focused message.
  If the session that launched it is gone, launch a fresh lane on the same `MISSION.md`; it continues from `NOTES.md`.
- **Codex lane:** rename `swarm/<ID>/result.md` to `result_<n>.md` if it exists. Check that no turn is open:
  `pgrep -f "^codex exec resume $(cat swarm/.state/<ID>.thread)"` prints nothing. Write the message to a file, then
  `CODEX_THREAD=$(cat swarm/.state/<ID>.thread) CODEX_RESUME_MSG=<file> setsid nohup swarm/ORCH/codex_lane.sh <ID>
  <a-b> >/dev/null 2>&1 & disown`.
- A paused lane reads nothing: post the answers (JOBS.md rows) first, then resume it.

## Usage for `LANES.md`

Claude: tokens, tool calls and duration from the agent's completion notice. Codex: the `turn.completed` usage lines in
`swarm/.state/codex_<ID>.jsonl`.

## Watcher

A background Bash task:
`WATCH_IGNORE='<patterns of old jobs>' bash swarm/ORCH/watch_cluster_local.sh` (the current patterns are in
`WORKING_MEM.md`). It exits on every event: read its output, act, restart it. At a round's opening delete
`swarm/.state/watch_*.txt` first.

## Cluster

Details and limits: `rules/CLUSTER.md`.
1. Push, then update the cluster checkout:
   `timeout 90 ssh -o BatchMode=yes engaging 'cd ~/orcd/scratch/orch/mhd && git pull -q --ff-only origin swarm'`.
2. Submit from that checkout:
   `mkdir -p ../out/<lane>/<REQ> && sbatch -p mit_preemptable -c <n> --mem=<m>G -t <hh:mm:ss> -J <lane>-<req>
   -o ../out/<lane>/<REQ>/slurm-%j.out swarm/ORCH/cluster/shell_job.sbatch <lane> '<the request's command>'`.
   The job runs in the conda env `qs` (Singular, python-flint, FLINT headers under `$CONDA_PREFIX`).
3. Record it: a `SUB` row in `JOBS.md` (`| MM-DD HH:MM | <lane>/<REQ> | SUB | <job IDs> | what, resources |`) and an
   `ORCH | INFO` line on the bulletin.
4. When it ends: `swarm/ORCH/cluster_out.py <lane>/<REQ> <job IDs>` drafts the `OUT` row and copies the stripped logs.
   Check the draft, then rerun it with `--meaning "<what it means>" --append`. Resume the lane if it was waiting.
5. Cancel or requeue: `swarm/ORCH/cancel.sh [--requeue | --nice <n>] <job IDs>`, then a row in `JOBS.md`.
   Delete on the cluster only with `swarm/ORCH/cluster_rm.sh`.

## Running something outside the launcher

A Codex agent with a memory cap: `systemd-run --user --scope -p MemoryMax=<n>G -p MemorySwapMax=0 -p
OOMPolicy=continue taskset -c <cores> codex exec ...`. Without `OOMPolicy=continue` one child killed for memory stops
the agent.

## Committing

`git add <named paths>` (never `-a`), commit with the trailers of the session, `git push -q origin swarm`. A change to
the knowledge graph only after `swarm/sw facts check` passes.
