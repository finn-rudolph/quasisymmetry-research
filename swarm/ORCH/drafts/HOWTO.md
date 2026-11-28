# Orchestrator: how to

Commands only; the why is in `rules/ORCH.md`. The orchestrator keeps this file correct when a tool changes.
Marked (new): scripts the new process needs and that do not exist yet.

## Agents

Every agent: effort xhigh unless the user chose otherwise. Before launching a lane, write its cores into
`swarm/.state/<ID>.cores`.

- **Brief writer:** Agent tool, opus, in the background. Prompt: the few lines agreed with the user, then "You are
  the brief writer for lane <ID>. Read `rules/BRIEF_WRITER.md`. Setup: <where it runs, results to include or
  withhold, angle, cluster, model, cores, memory, time limit>. Cores <a-b>."
- **Lane in the repository, Claude:** Agent tool, model fable or opus, in the background. Prompt: "You are lane <ID>
  of the quasisymmetry swarm (`~/Code/mhd`, branch `swarm`). Read `rules/LANE.md`. Cores <a-b>." For a lane that
  edits shared code, add `isolation: "worktree"`. Write the agent's ID into `swarm/.state/<ID>.agent`.
- **Lane in the repository, Codex:** `setsid nohup swarm/ORCH/codex_lane.sh <ID> <a-b> >/dev/null 2>&1 & disown`.
  Logs: `swarm/.state/codex_<ID>.{log,jsonl}`, `<ID>.thread`, `<ID>.last.md`.
- **Independent lane (new):** `swarm/ORCH/independent_lane.sh <ID> codex|claude <a-b> <memory MB> <hours>`. It
  creates `~/Code/lanes/<ID>/` with `BRIEF.md` (from `swarm/<ID>/BRIEF.md`), `RULES.md` (from
  `rules/INDEPENDENT_LANE.md`), empty `NOTES.md` and `INBOX.md`; starts the agent (Codex: `codex exec --search`;
  Claude: `claude -p`) under `systemd-run --user --scope -p MemoryMax=<n>M -p MemorySwapMax=0 -p OOMPolicy=continue
  taskset -c <a-b>`; stops it at the time limit plus 15 minutes and gives it one short turn to finish `PROOF.md`.
  At the end, `swarm/ORCH/independent_lane.sh --collect <ID>` copies the directory into `swarm/<ID>/lane/` with
  `SHA256SUMS.txt`.
- **Referee:** Agent tool, opus. Prompt: "You are the referee of lane <ID>. Read `rules/REFEREE.md`. Cores <a-b>.
  Running beside you: <IDs>." Add any decision already taken. A cluster result: the same, naming the request.
- **Round close:** Agent tool, opus; the prompts in `rules/close/`, with the round number and cores filled in.

## Watching lanes

- Status lines: `head -1 swarm/<ID>/NOTES.md` (independent lanes: `head -1 ~/Code/lanes/<ID>/NOTES.md`).
- A message to a running lane: append it to its `INBOX.md` (the lane reads it at its next status update).
- Urgent: interrupt and resume with the message. Codex: kill the `codex exec` process, then
  `codex exec resume <thread> "<message>"` (or `codex queue --thread <thread> --message ...`, delivered at the next
  resume). Claude in the repository: SendMessage to the ID in `swarm/.state/<ID>.agent`. Claude independent:
  `claude --resume <session> -p "<message>"`.
- Resuming a paused Codex lane: rename `swarm/<ID>/result.md` to `result_<n>.md` if it exists; check
  `pgrep -f "^codex exec resume $(cat swarm/.state/<ID>.thread)"` prints nothing; then
  `CODEX_THREAD=$(cat swarm/.state/<ID>.thread) CODEX_RESUME_MSG=<file> setsid nohup swarm/ORCH/codex_lane.sh <ID>
  <a-b> >/dev/null 2>&1 & disown`.
- Usage for `LANES.md`: Claude from the agent's completion notice; Codex from the `turn.completed` lines of its
  JSONL log.

## Watcher

A background Bash task, restarted after every exit:
`WATCH_IGNORE='<patterns of old jobs>' bash swarm/ORCH/watch_cluster_local.sh` (current patterns in
`WORKING_MEM.md`). (new) It watches `REQ` rows in `JOBS.md` and `REQUESTS.md` of independent lanes instead of the
bulletin. At a round's opening delete `swarm/.state/watch_*.txt` first.

## Cluster

Details and limits: `rules/CLUSTER.md`.
1. Check access: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. On "Permission denied" ask the user to
   run `! ssh engaging true` (Duo).
2. Push, then update the cluster checkout:
   `timeout 90 ssh -o BatchMode=yes engaging 'cd ~/orcd/scratch/orch/mhd && git pull -q --ff-only origin swarm'`.
3. Submit from that checkout:
   `mkdir -p ../out/<lane>/<REQ> && sbatch -p mit_preemptable -c <n> --mem=<m>G -t <hh:mm:ss> -J <lane>-<req>
   -o ../out/<lane>/<REQ>/slurm-%j.out swarm/ORCH/cluster/shell_job.sbatch <lane> '<the request's command>'`.
   The job runs in the conda env `qs` (Singular, python-flint; FLINT headers: `export CPATH=$CONDA_PREFIX/include
   LIBRARY_PATH=$CONDA_PREFIX/lib LD_LIBRARY_PATH=$CONDA_PREFIX/lib` in the command).
4. Record it: a `SUB` row in `JOBS.md`: `| MM-DD HH:MM | <lane>/<REQ> | SUB | <job IDs> | what, resources |`.
5. When it ends: `swarm/ORCH/cluster_out.py <lane>/<REQ> <job IDs> [-o <dir under out/>]` drafts the `OUT` row and
   copies the stripped logs; check the draft, then rerun it with `--meaning "<what it means>" --append`. For an
   independent lane, also write the answer into its `ANSWERS.md`. Resume the lane if it was waiting.
6. Cancel or requeue: `swarm/ORCH/cancel.sh [--requeue | --nice <n>] <job IDs>`, then a row in `JOBS.md`. Delete on
   the cluster only with `swarm/ORCH/cluster_rm.sh`.

## Committing

`git add <named paths>` (never `-a`), commit with the session's trailers, `git push -q origin swarm`. A change to the
graph only after `swarm/sw facts check` passes.
