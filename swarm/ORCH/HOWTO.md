# Orchestrator: how to

Commands only; the why is in `rules/ORCH.md`. The orchestrator keeps this file correct when a tool changes.

## Agents

User update of 14 December 2026. Allow up to six parallel lanes. A reviewer
keeps the slot of the finished writer. Use nonoverlapping ranges within
0–15, for example 0–1, 2–3, 4–7, 8–11, 12–13, 14–15. Keep 16–19 for ORCH.
Both launchers call `swarm/ORCH/check_lane_slot.sh <ID> <cores>` under
the launch lock. Schedule larger tests on the cluster.

Every agent: effort xhigh unless the user chose otherwise. Before launching any agent that runs under a lane's ID
(the lane, its brief writer, its referee), write that agent's cores into `swarm/.state/<ID>.cores`; `swarm/sw run
<ID>` pins to that file. So a referee gets the ended lane's own block; a late referee (a cluster result, a second
referee) gets the file rewritten to its cores; a brief writer's first test gets the file before it starts. Never run a
lane and an agent under its ID on different cores at the same time: resume a paused lane after its referee, on the
cores its file names.

Workstation memory: all agents' runs share one cap, `swarm.slice` (the RAM less a reserve: 6 GB, so 9 GB, or the
number in `swarm/.state/slice_reserve_gb`; 3 from 20 Dec, when the user stopped running programs: 12 GB; 4 from 13:30 on 20 Dec (the user): 11 GB; a worktree
needs the file in its own `swarm/.state` and the current `swarm/sw`), independent lanes'
scopes included. When agents run side by side, give each a memory share in its prompt, sized by what is actually
free (`free -m`, available, less a margin for the desktop), not by a fixed 9 GB (the user, 10 Dec); the slice's cap
stays as the safety net (`swarm/sw` sets it again on every run; past it, a run is killed alone). `SW_MEM_GB` takes whole numbers (`3.5` skips `swarm/sw`'s check of
free memory). The orchestrator's own runs: `swarm/sw run ORCH` (cores in `swarm/.state/ORCH.cores`, 16-19).

- **Brief writer:** Agent tool, opus, in the background. Prompt: the few lines agreed with the user, then "You are
  the brief writer for lane <ID>. Read `rules/BRIEF_INDEPENDENT.md` (or `rules/BRIEF_REPO.md`). Setup: <for an
  independent lane the results to include; angle; model, cores, memory, time limit>. Cores <a-b>."
- **New research lane in the main checkout.** Assign cores, check the brief and commit the brief, brief notes
  and RUNNING row. Run `swarm/ORCH/launch_research.sh <ID>` on the host. The setup in the R21 row format is
  `repository, Astra xhigh, 8-11, 2 GB, cluster` for X lanes or `repository, Opus xhigh, 8-11, 2 GB, cluster`
  for M lanes (also Fable or Sonnet). Use `Fable 5.2 xhigh` to pin `claude-fable-5-2`.
  For user-requested maximum effort, use `Fable 5.2 max`. The referee remains Astra xhigh.
  Use `Astra persistent` for longer X lanes where authorized.
  Use the agreed values and time `YYYY-MM-DD HH:MM, 4 h`. The script
  saves the lane PID and queues one fresh Astra xhigh referee with the same cores and memory. Check both
  logs and the first status line. Never queue a second referee for that launch.
- **Standalone Claude Code lane.** For example, with a brief in `swarm/M178/BRIEF.md`, run
  `CLAUDE_HOURS=4 CLAUDE_MEM_GB=3 swarm/ORCH/claude_lane.sh M178 4-7 3`. This runs in the foreground.
  The last argument counts whole agent turns (default 1). The launcher uses the configured Claude login,
  an explicit model and effort (`CLAUDE_MODEL=opus CLAUDE_EFFORT=xhigh` by default), safe mode and sandboxed
  Bash. Use `CLAUDE_WORKTREE` for a linked checkout and `CLAUDE_RULES` for its alternative rules file.
  `CLAUDE_HOURS` also accepts minutes such as `90m`. Without it the brief supplies the deadline. The grace
  period and final write-up each default to 15 minutes (`CLAUDE_GRACE_MIN`, `CLAUDE_FINAL_MIN`).
  See `swarm/.state/claude_<ID>.{log,jsonl,err}`, `<ID>.pid`, `<ID>.thread` and `<ID>.last.md` in the
  launching checkout. Test offline with `bash swarm/ORCH/test_claude_lane.sh`.
- **Python for Claude in this checkout.** When the sandbox hides the uv interpreter behind
  `.venv/bin/python`, `swarm/sw run` uses a local copy with the same project packages. The
  interpreter is untracked. To prepare it on a new checkout using a uv-managed CPython
  installation, run the following once from the project root. Check the version and imports
  again when the project Python changes.

  ```bash
  (
    set -eu
    p=$(realpath .venv/bin/python)
    base=$(dirname "$(dirname "$p")")
    [[ $base == "$HOME"/.local/share/uv/python/cpython-* ]]
    dest="$PWD/swarm/.state/claude-python"
    mkdir "$dest"
    cp -a --reflink=auto "$base" "$dest/runtime"
    mkdir -p "$dest/venv/bin"
    ln -s "../../runtime/bin/$(basename "$p")" "$dest/venv/bin/python"
    ln -s "$PWD/.venv/lib" "$dest/venv/lib"
    sed "s|^home = .*|home = $dest/runtime/bin|" .venv/pyvenv.cfg > "$dest/venv/pyvenv.cfg"
  )
  ```
- **Other Codex launches and resumes:** `setsid nohup swarm/ORCH/codex_lane.sh <ID> <a-b> >/dev/null 2>&1 & disown`.
  Time limit: `CODEX_HOURS=<h>` (stop at the limit plus 15 minutes, then a final turn). Logs:
  `swarm/.state/codex_<ID>.{log,jsonl}`, `<ID>.thread`, `<ID>.last.md`.
- **Independent lane:** `swarm/ORCH/independent_lane.sh <ID> codex|claude <a-b> <memory MB> <hours>` (model and
  effort: `LANE_MODEL`, `LANE_EFFORT`; defaults gpt-6.3-astra or fable, xhigh). It creates `~/Code/lanes/<ID>/` with
  `BRIEF.md` (from `swarm/<ID>/BRIEF.md`, plus start time and limits), `RULES.md` (from `rules/INDEPENDENT_LANE.md`),
  `NOTES.md` and `INBOX.md`; runs the agent (`codex --search exec`, or `claude -p` in Claude Code's sandbox) in a
  capped systemd scope with `OOMPolicy=continue`, pinned to its cores; stops it at the limit plus 15 minutes and gives
  it one final turn to finish `result.md`. Other modes: `--message <ID> <file>`, `--stop <ID>`,
  `--resume <ID> <file> <hours>`, `--collect <ID>` (copies the directory into `swarm/<ID>/lane/` with
  `SHA256SUMS.txt`; run it before the referee). Logs: `swarm/.state/indep_<ID>.*`. Codex's sandbox limits writes
  only: the lane could read outside its directory, and only its rules tell it not to; when withholding matters, use
  Claude. Python for an independent Claude lane (the user, 6 Dec): the sandbox hides $HOME, so
  `~/Code/lanes/.venv` and the interpreter it links to are unreadable; if the lane needs Python packages, provide them
  as an environment inside its own directory (with an interpreter that does not live under $HOME's hidden parts). No
  opt-in sandbox setting.
- **Agents that are not lanes** (audits, checks): give each an ID of one capital letter and digits (`swarm/sw`'s
  pattern, e.g. `A1`) and write `swarm/.state/<ID>.cores`; IDs like `T1R` are refused by `swarm/sw run`. A Codex
  agent outside codex_lane.sh: `codex exec -C <repo> -c sandbox_mode=\"workspace-write\" -c model_reasoning_effort=...
  -c model=\"gpt-6.3-astra\" --json -o swarm/.state/<ID>.last.md "<prompt>"` as a background task (as in codex_lane.sh).
- **Referee:** fresh **Opus** by default (the user, 20 Dec; Astra xhigh from 12 Dec before that): Agent tool,
  general-purpose, model opus, in the background, with the prompt below; `launch_research.sh` no longer queues one
  (`REFEREE=astra` restores the automatic Astra referee). Earlier: fresh Astra xhigh (user, 12 Dec). Prompt: "You are the referee of lane <ID>. Read `rules/REFEREE.md`. Cores <a-b>.
  Running beside you: <IDs>." Add any decision already taken. A cluster result: the same, naming the request.
  For a main-checkout research lane launched by `codex_lane.sh` or `claude_lane.sh` with its PID saved in `swarm/.state/<ID>.pid`,
  if no review is already queued, queue a single fresh review on the same core block (default 3 GB,
  set `CODEX_MEM_GB` for another share):
  `setsid nohup swarm/ORCH/codex_referee.sh <ID> </dev/null >/dev/null 2>&1 &`.
  It waits up to six hours for the launcher's exit and a nonempty result, including across a pause. Check
  `swarm/.state/codex_referee_<ID>.log` and the PID in `.pid`. A missing result after a normal exit needs
  attention. An existing review or a nonempty referee event log prevents a second run. For a continuation,
  preserve the prior review and logs under numbered names before queuing a fresh review.
  Referee output uses the same prefix with `.err`, `.last.md` and `.jsonl`. Read the thread id from its
  `thread.started` event and use the last `total_token_usage` of that session for LANES. The cluster watcher
  sees the referee's exit. Read the verdict and check the files before committing.

### Agents on API credits

We have free API credits each month. The user says when an agent (a lane, brief writer or referee in the
repository) runs on them instead of the subscription. Such an agent is a separate `claude -p` process, not a
subagent: no SendMessage and no completion notice from the Agent tool.
- **Launch** from the repository root as a background Bash task (its exit notifies you), with the same short prompt
  as for the Agent tool and a fresh session id (`uuidgen`):
  ```bash
  ( for v in $(compgen -e | grep -E '^CLAUDE'); do unset "$v"; done
    ANTHROPIC_API_KEY="$(cat ~/.config/.anthropic_api_key)" claude -p "<prompt>" --model <claude-opus-5-5|claude-fable-5-2> \
      --effort xhigh --session-id <uuid> --output-format stream-json --verbose --permission-mode dontAsk \
      --allowedTools "Read Glob Grep Edit Write Bash" --max-budget-usd <cap> < /dev/null \
      >> swarm/.state/api_<ID>.jsonl 2>> swarm/.state/api_<ID>.err )
  ```
  Unsetting the caller's `CLAUDE*` variables detaches it from this session; the key makes it bill the API (it then
  warns that claude.ai connectors are off, which agents do not need). Write `api:<uuid>` into `swarm/.state/<ID>.agent`.
- **Message or resume:** the same command with `--resume <uuid>` instead of `--session-id` and the message as prompt.
- **Usage** for `LANES.md`: the last `"type":"result"` line of the JSONL (`num_turns`, `duration_ms`, `total_cost_usd`).
- The key (`~/.config/.anthropic_api_key`, outside the repository) is read only at launch: never print it, never pass
  it on the command line, never copy it into the repository. Tested 4 Dec with Haiku: works, about 0.001 USD.

## Watching lanes

- Status lines of all running lanes: `swarm/sw status`.
- A message to a running lane: append it to its `INBOX.md` (independent lanes: `independent_lane.sh --message`); the
  lane reads it at its next status update.
- Urgent: interrupt and resume with the message. Codex: kill the `codex exec` process, then
  `codex exec resume <thread> "<message>"` (or `codex queue --thread <thread> --message ...`, delivered at the next
  resume). For Claude Code use the lane's inbox or resume the stopped session as below. Independent lanes:
  `independent_lane.sh --stop <ID>`, then `--resume <ID> <file> <hours>` (never a raw `claude --resume`, which
  escapes the memory cap and the core pinning).
- Resuming a paused Codex lane: rename `swarm/<ID>/result.md` to `result_<n>.md` and `REVIEW.md` to `REVIEW_<n>.md`
  if they exist (`git mv`; n the session's number, the same for both: `rules/REFEREE.md`); check
  `pgrep -f "^codex exec resume $(cat swarm/.state/<ID>.thread)"` prints nothing; then
  `CODEX_THREAD=$(cat swarm/.state/<ID>.thread) CODEX_RESUME_MSG=<file> setsid nohup swarm/ORCH/codex_lane.sh <ID>
  <a-b> >/dev/null 2>&1 & disown`.
- **Claude Code pause and resume.** A first line beginning with `PAUSED` exits without requesting a write-up.
  A `swarm/.state/<ID>.stop` file pauses between turns. After the launcher exits, remove that file if present.
  Preserve earlier results and reviews as for Codex. Supply the remaining time and the original model, memory,
  cores, rules and checkout. For example, from the launch checkout with the message in `swarm/.state/M178.msg`,
  ```bash
  CLAUDE_THREAD=$(cat swarm/.state/M178.thread) CLAUDE_RESUME_MSG=swarm/.state/M178.msg \
    CLAUDE_HOURS=90m CLAUDE_MEM_GB=3 setsid nohup swarm/ORCH/claude_lane.sh M178 4-7 3 \
    </dev/null >>swarm/.state/M178.launcher.log 2>&1 &
  ```
  The queued referee keeps waiting across a cluster pause. Check its log if the wait approaches six hours.
- **Never edit a script in `swarm/ORCH/` in place while a copy of it runs** (a launcher or a queued referee):
  bash reads a script as it goes, so a running copy executes shifted fragments of the new text. On 20 Dec this
  killed two waiting referee scripts (X313 before its start, M273 after its review). Write the new version to a
  temporary file and `mv` it over the old one: running copies keep reading the old file.
- Usage for `LANES.md` comes from Claude's `result` events (summarized in the launcher log) or Codex's
  `turn.completed` events in the JSONL log.

## Watcher

Run `swarm/ORCH/watch_round.sh start` once per checkout. The transient user service runs on the ORCH
cores. It checks local events every minute and polls Slurm about every five minutes. It re-arms
`watch_cluster_local.sh` after each wake and queues the report under `swarm/.state/watcher/R<n>/`.
Events include launcher exits, cluster requests and departures, urgent notes and stale status lines.

1. Check `swarm/ORCH/watch_round.sh status`, `swarm/sw status`, referee logs and `JOBS.md`.
2. While monitoring, **keep the orchestrator turn open**. Block on `swarm/ORCH/watch_round.sh wait 1800`.
   Wait for the command to exit, including across tool timeouts. A local service alone cannot start a
   conversation turn. It continues to queue events while the orchestrator is away.
3. Process the event, then `swarm/ORCH/watch_round.sh ack event-<digits>` with the printed name.
   Repeat. A timed check-in has no event to acknowledge. On a failed health check inspect the service,
   the two snapshot timestamps and the cluster connection. Check launcher logs for all current IDs.
4. Use `swarm/ORCH/watch_round.sh stop` before a round change or watcher replacement, then start again.
   Test with `bash swarm/ORCH/test_watch_round.sh` on the workstation. This uses a disposable checkout,
   a fake queue and synthetic events. No model runs.

## Singular saturation

In workstation Singular 4.4.1 with `elim.lib`, use `ideal S=sat(I,J);` or
`ideal S=sat_with_exp(I,J)[1];`. Direct `sat(I,J)[1]` selects the first generator.
Assigning this to an ideal silently drops the others. Check the return type on the
machine doing the work. See [X152's test](../X152/satcheck.py) and [output](../X152/satcheck.txt).

ORCH checked the historical direct-index hits after X152's 13 Dec warning. No accepted
claim in the cases checked needs to be withdrawn.

- [M83](../M83/result.md#L231) had already discarded the bad dimensions.
  [M85](../M85/theorem.md#L194) dropped that implementation and the
  [review](../M85/REVIEW.md#L97) used msolve. [X41](../X41/REVIEW.md#L111)
  likewise used the msolve recount. Its Singular script timed out.
- [M146](../M146/lane/result.md#L731) lists the old file as unused.
  [M149](../M149/lane/result.md#L294) uses lin6 and lin10 for the identity.
  The [X83 review](../X83/REVIEW.md#L4) uses other wall scripts.
- Replaying [X50's examples](../X50/review/ref_examples.sing) with all three
  `[1]` suffixes removed gave the same three principal ideals.
  [R10 T3](../../rounds/R10/STRATEGY_i.md#L362) cites the unhomogenized calculation.
  Its T4 [script](../../rounds/R10/strategy/rel_sat.py#L13) first assigns the result
  to a list. On the local two-generator test this makes the *whole* ideal element one.
  Do not reuse the optional homogenization branch of `rel_iia.py` without correcting
  the ideal and exponent calls.

## Rounds

- Aim: before the opening, ask the user for the round's aim and write it, in their words, to `rounds/R<n>/aim.md`
  (the user, 7 Dec 2026). `open_round.sh` refuses without it. Agents in the repository read it through `COMMON.md`;
  independent lanes never get it. WORKING_MEM's aim section then only points to the file.
- Opening: `swarm/ORCH/open_round.sh [--dry-run] [--no-jobs] <n> [<merge commit>]` right after committing the
  close (the merge commit defaults to HEAD; `--no-jobs` without a session, then add the NOTE rows by hand). It
  prints what is left to fill in. `git add rounds/R<n> rounds/CURRENT`, commit, restart the watcher.
- Keep the first word of each State cell in `LANES.md` current: `sw status` and the watcher read it (PAUSED or
  WAITING: paused; ENDED or DROPPED: gone; anything else: running).
- Closing: the prompts in `rules/close/`, with the round number, the cores and the last merge commit (named at the
  top of the round's `LANES.md`) filled in.

## Cluster

Details and limits: `rules/CLUSTER.md`.
1. Check access: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. On "Permission denied" first run a plain
   `ssh engaging` (no command, no options) as a background task yourself (the user, 21 Dec 08:16): it logs in and
   opens the ControlMaster connection (ControlPersist 24 h), which later BatchMode calls reuse. Only if that fails,
   ask the user to run `! ssh engaging true`.
2. Push, then update the cluster checkout:
   `timeout 90 ssh -o BatchMode=yes engaging 'cd ~/orcd/scratch/orch/mhd && git pull -q --ff-only origin swarm &&
   git status --short -uno'`. The status must print nothing: a job that writes into tracked files dirties the
   checkout, and its logs no longer show which code ran. If it prints files, save them under
   `../out/ORCH/dirty_checkout_<date>/` (`git diff --binary HEAD`, a tar of the files), `git stash push -m '<why>'`, a
   `NOTE` row in `JOBS.md`; and have the lane's command write under `../out/<lane>/` instead.
   **Scratch has a limit of 1,000,000 files** besides its 1 TB (21 Dec: every job writing there failed with
   "Disk quota exceeded" at 330 GB). A private Lean build copy is about 74,000 files and a proof stage's copy of
   its jets project as many again. Check `cd ~/orcd/scratch && du -s --inodes .` before a batch of Lean builds;
   send some to pool (`out=$HOME/orcd/pool/orch/out/...` in a staged driver copy), and delete the copies of
   finished runs.
3. Submit from that checkout:
   `mkdir -p ../out/<lane>/<REQ> && sbatch -p mit_preemptable -c <n> --mem=<m>G -t <hh:mm:ss> -J <lane>-<req>
   -o ../out/<lane>/<REQ>/slurm-%j.out swarm/ORCH/cluster/shell_job.sbatch <lane> '<the request's command>'`.
   The job runs in the conda env `qs` (Singular, python-flint; FLINT headers: `export CPATH=$CONDA_PREFIX/include
   LIBRARY_PATH=$CONDA_PREFIX/lib LD_LIBRARY_PATH=$CONDA_PREFIX/lib` in the command). The wrapper sets
   `OMP_WAIT_POLICY=PASSIVE` (msolve needs it). Set the policy for every submission: a Dixon lifting job not run by
   M135's code (M120's, M122's or M124's `lucert_auto.py`/`maccert.py`; M123's `affcert.py`, `auto_cert.sh`,
   `chain_cert.sh`) starts its command with `export OMP_WAIT_POLICY=ACTIVE;` (5-50x faster: M135); if the same command
   also runs msolve, put the setting on the lifting step only (msolve inherits a caller's policy).
   A census runs under `qslib/cluster/run_slices.sh` (pinned, resumable; self-test `run_slices_test.sh`, passed 4 Dec
   on 32 workers). Other jobs that run many single-threaded workers under `xargs -P`: pin one worker per CPU with
   `swarm/ORCH/cluster/pin.sh` (`. swarm/ORCH/cluster/pin.sh`, then `xargs -P <n> --process-slot-var=PIN_SLOT -L 1
   swarm/ORCH/cluster/pin_run.sh <command>`): unpinned workers pile onto few CPUs on nodes with memoryless NUMA
   nodes (M141/C17b on node2016: 17 of 32 CPUs busy). Every `shell_job.sbatch` log names such nodes (`PIN WARNING`).
   Node test: `pin_test.sh` (tested 4 Dec: 19.9 of 20 CPU seconds per worker on two nodes).
4. Record it: a `SUB` row in `JOBS.md`: `| MM-DD HH:MM | <lane>/<REQ> | SUB | <job IDs> | what, resources |`.
5. When it ends: `swarm/ORCH/cluster_out.py <lane>/<REQ> <job IDs> [-o <dir under out/>]` drafts the `OUT` row and
   copies the stripped logs; check the draft, then rerun it with `--meaning "<what it means>" --append`. Resume the
   lane if it was waiting.
6. Cancel or requeue: `swarm/ORCH/cancel.sh [--requeue | --nice <n>] <job IDs>`, then a row in `JOBS.md`. Delete on
   the cluster only with `swarm/ORCH/cluster_rm.sh`.

### Archived certificates

Use `~/orcd/pool/orch/certs/<lane>/<filename>` for M55, M83, M85,
M120, M123 and X47. Keep the original filename when following old
scratch links. For example, `../out/M120/ILINE6/D20/cert_D20_s_20.cert`
is now `~/orcd/pool/orch/certs/M120/cert_D20_s_20.cert`.

The [file hashes](../../rounds/R24/certificates.sha256) are relative to
the archive root. Run `sha256sum -c SHA256SUMS` there on a compute node.
The [M55 and M123 log](../../rounds/R24/cluster_out/ORCH_certs/certs_33302478.txt)
also records M55's historical hashes of the mathematical content.
See the [M120 log](../../rounds/R24/cluster_out/ORCH_M120archive/M120archive_33300879.txt)
for the degree 18–21 certificates.

## Lean

- Installed 8 Dec (the user's go): elan 4.5.0 in `~/.elan`, without changes to shell startup files, so commands need
  `export PATH=$HOME/.elan/bin:$PATH` (`swarm/sw lean` sets it). Lean v4.36.0; Mathlib tag v4.36.0 (the latest
  stable on 8 Dec).
- Base project `~/Code/lean/mathlib_base` (outside the repository; `install_log.txt`). The Mathlib cache is in
  `~/.cache/mathlib`, so `lake exe cache get` in a project pinned to Mathlib v4.36.0 reuses it (a minute, no download).
- The project's Lean project is `lean/` (the user, 8 Dec): package `qs`, library `QS` (root `lean/QS.lean`), pinned
  to Mathlib v4.36.0 (`lake-manifest.json` as in the base project), `.lake/` and `scratch/` ignored. The lakefile
  turns `autoImplicit` and `relaxedAutoImplicit` off and builds every file under `QS/` (glob `QS.*`; tested 8 Dec with
  a file `QS.lean` does not import). Its `.lake/packages` is a btrfs reflink copy of the base project's (`cp -a
  --reflink=always`, no download); Mathlib counts as built there (`lake build --no-build <module>`). Layout,
  conventions, the register and the check: `lean/README.md`.
- **Running Lean:** `swarm/sw lean <ID> lake|lean|lean-beam|lean/check.sh [args]`, like `sw run`: a scope in
  `swarm.slice` with `SW_MEM_GB` (default 3), `SW_TIMEOUT` (default 900 s), pinned to the cores of
  `swarm/.state/<ID>.cores` (of the main checkout if the worktree has none) or `SW_CORES`, in the `lean/` of the
  checkout whose `swarm/sw` is called (a worktree's own). Exit 3 with a message when stopped by the cap or the
  timeout. Refuses a language server (`serve`, `--server`). `lake env <cmd>` runs any command inside it. Never
  `ulimit -v`: Lean maps every imported `.olean`, so an address-space cap stops it far below its resident memory.
- **Codex and Lean** (tested 8 Dec): Codex's sandbox (workspace-write, also with network access) blocks the user
  bus, so `sw lean` cannot open a scope there. It then runs Lean inside the scope the agent itself runs in, if that
  is a capped scope of `swarm.slice` (its cap is the whole share), and refuses otherwise. So launch a Codex agent
  that runs Lean inside one, e.g. for `codex exec`:
  ```bash
  systemd-run --user --scope --quiet --slice=swarm.slice -p MemoryMax=<share>G -p MemorySwapMax=0 \
    -p OOMPolicy=continue codex exec -C <repo or worktree> -c sandbox_mode=\"workspace-write\" ...
  ```
  `OOMPolicy=continue`: a Lean run above the share is killed (`sw lean` exits 3) and the agent goes on (tested with
  `codex sandbox` in such a scope).
- **Codex Lean lane** (X90, 8 Dec): write `swarm/.state/<ID>.cores`, make the worktree (below), then from the main
  checkout `CODEX_RULES=rules/lean/STATEMENT_LANE.md CODEX_WORKTREE=$HOME/Code/mhd_wt/<ID> CODEX_MEM_GB=<share>
  CODEX_HOURS=<h> setsid nohup swarm/ORCH/codex_lane.sh <ID> <a-b> 3 >/dev/null 2>&1 & disown`. Each turn runs in the
  worktree inside a capped scope of `swarm.slice` (Codex included: give about 1 GB above Lean's need); the logs stay
  in the main checkout's `swarm/.state`. The lane's NOTES.md is in the worktree, which `sw status` does not read.
- **Memory** (8 Dec, through `sw lean`, `/usr/bin/time -v` and the scope's `memory.stat`):
  - The imports of (N)'s definitions (`InnerProductSpace.PiL2`, `Calculus.FDeriv.Basic`, `Calculus.ContDiff.Basic`,
    `Calculus.Gradient.Basic`, `Calculus.VectorField`, `InnerProductSpace.Harmonic.Basic`,
    `InnerProductSpace.Laplacian`, `LinearAlgebra.CrossProduct`; `lean/scratch/` file, not kept): peak resident
    3.0 GB, of which 0.2 GB Lean's own memory and the rest mapped `.olean` pages; 1.5 s with the pages cached.
    Under a cap of 3 GB: 11 s; 2 GB: 63-88 s; 1 GB: 135 s (the kernel drops and rereads `.olean` pages).
  - `import Mathlib`: peak resident 6.8 GB (6.6 GB on the first measurement), of which 0.34 GB Lean's own. Under
    4 GB: 127 s (169k page faults with I/O). Under 3 GB: 12 s while the pages were still cached from the run
    before; with the pages evicted first (`posix_fadvise`), 8 min 45 s (818k page faults). Under 2 GB: unfinished
    after 10 min.
  - A cap counts only the pages its own run reads in: `.olean` pages that an earlier run left in the page cache
    (charged to `swarm.slice` once that run's scope has ended) are free for the next. So a lane's second build is fast
    under a small share, while the slice's 9 GB caps everyone's cache together.
  - So: a Lean lane on (N)'s definitions runs with a share of 2-3 GB; `import Mathlib` needs about 7 GB (or 4 GB,
    slowly).
- **Worktree for a Lean lane** (`git worktree add -b <ID> ~/Code/mhd_wt/<ID> HEAD`; tested 8 Dec in a fresh worktree without network, `unshare -rn`: `cache get` found
  every file, and a file importing `PiL2` built under 2 GB in 98 s, the new copies not yet in the page cache; `sw
  lean` there ran in the worktree's `lean/` on the cores of the main checkout's `.state` file): after `git worktree
  add` (or the Agent tool's worktree),
  ```bash
  mkdir -p <worktree>/lean/.lake && cp -a --reflink=always ~/Code/mhd/lean/.lake/packages <worktree>/lean/.lake/
  cp -a --reflink=always ~/Code/mhd/lean/.lake/build <worktree>/lean/.lake/   # built project modules (9 Dec): a fresh
                                  # check otherwise rebuilds QS.Proofs.CertA1 (about 4 GB), above a 2 GB share
  cd <worktree> && swarm/sw lean <ID> lake exe cache get    # finds every file in place: no download
  ```
  The copy takes about 10 s (6.9 GB apparent, shared on disk). The worktree must be on `/home` (btrfs): `/tmp`,
  where agents' scratchpads are, is tmpfs, so the copy there would be real and take 6.9 GB of RAM. Then
  `swarm/sw lean <ID> lake build` builds only the lane's files. A fresh clone elsewhere (the cluster):
  `cd lean && lake exe cache get`.
- **Cluster** (installed 8 Dec on the user's go, on the login node, `~/lean/mathlib_base/install_log.txt` there): elan
  in `~/.elan` (no change to shell startup files: `export PATH=$HOME/.elan/bin:$PATH`), Lean v4.36.0, base project
  `~/lean/mathlib_base` (the local base's `lean-toolchain`, `lakefile.toml`, `lake-manifest.json`, `MathlibBase.lean`;
  Mathlib v4.36.0 with its cache). Rocky 8.10 has glibc 2.28, and Lean's bundled clang needs 2.29: nothing compiles C
  there (`lake exe cache` cannot be built: the workstation's `cache` binary, glibc 2.17, was copied into
  `.lake/packages/mathlib/.lake/build/bin/`; run it as `lake env .lake/packages/mathlib/.lake/build/bin/cache ...`). Its
  bundled curl hangs there in parallel mode: copy `~/.cache/mathlib/*.ltar` from the workstation (`tar | ssh`, 30 s)
  and run `cache unpack!` (2 min). Never `cache get!` (it downloads again) and never `lake build` without
  `--no-build` before the oleans are in place (it compiles Mathlib on the login node). Verified 8 Dec 23:30: `lake build
  --no-build` of Mathlib modules up to date; `lake env lean` of a file importing PiL2: 64 s cold, 2.7 GB;
  `decide +kernel` and `native_decide` work (the latter's axiom: `<name>._native.native_decide.ax_1_1`).
  A project there: a clone, with `.lake/packages` copied or linked from the base (NFS: no reflinks).
- **The check:** `swarm/sw lean <ID> lean/check.sh` (exit 0 pass, 1 fail, 3 unfinished); `--comparator
  [--paranoid]` at milestones (`lean/comparator.json`, written when the top theorem exists); `blind <files> -o <dir>`
  for a careful review; `selftest` after any change to the check (14 planted cases in `lean/check_tests/`, 70 s
  under 2 GB). `lake comparator` and its `bwrap` sandbox work here (8 Dec: a toy challenge accepted, a changed
  statement rejected, `--paranoid` with all five extra kernels accepted). Details: `lean/README.md`, The check.

## Committing

`git add <named paths>` (never `-a`), commit with the session's trailers, `git push -q origin swarm`. A change to the
graph only after `swarm/sw facts check` passes.

### Pressure formalization

Use `swarm/sw lean-pressure <ID>` in place of `swarm/sw lean <ID>` for this
package. The commands otherwise agree, including `check.sh` and
`check.sh blind QS/Statements/X.lean -o swarm/<ID>/review/blind`.
See [the package guide](../../lean-pressure/README.md). Populate only
`lean-pressure/.lake/` from that package's cache in a pressure worktree.
When a lane runs in a worktree, put its absolute checkout root on one line in
`swarm/.state/<ID>.worktree` in the main checkout. Status and the watcher
then read the lane's own notes.

Carry the [standing decisions](WORKING_MEM.md#decisions-of-the-user) into
every handoff and brief. First ask which tables, subdivisions and certificates
can be omitted by using a simpler proof or checking a defining expression
directly. Reassess inherited files on main as well as additions. The old
workstation memory targets are obsolete. Use the cluster for direct tests.
Record the concrete reason for any substantial generated family that remains.
Keep related inputs together. The project has no file size threshold.

In every proof brief specify that any module prefix in Proofs or Lib
applies to the argument and its short applications. Put bulky generated
tables and checks in `lean-pressure/QS/Data/`, with their generators under
`gen/`. Before combining a lane, inspect its added files against the
current branch, including files from earlier worktrees. Check the
generator outputs as a family, since even small files can together
contain a large table. For example, from the main checkout with the
lane branch in `$id`, run

```sh
git diff --numstat "HEAD...$id" -- lean-pressure/QS/{Proofs,Lib,Data} | sort -nr | head -30
git diff "HEAD...$id" -- lean-pressure/gen
```

Check the actual contents of suspected files. A short proof that refers
to a generated input can stay in Proofs. Return misplaced large outputs
to the writer for separation before the combined build. Confirm the
register, commands and index point to the files being merged.

For a fresh lane put the brief in `swarm/<ID>/BRIEF.md`, add and commit the
RUNNING row using `worktree, Astra xhigh, 0-3, 3 GB` (or the assigned cores,
memory and model) and `YYYY-MM-DD HH:MM, 4 h`. Run
`swarm/ORCH/pressure_lane.sh <ID>` once from the main checkout. This prepares
a worktree and private copy-on-write copies of the cache and pinned Lean
toolchain. The wrapper uses the latter when the sandbox hides `~/.elan`.
New worktrees share empty lock files in `swarm/.state/` by hard link.
`swarm/sw lean-pressure` admits three commands at a time on the workstation.
One waiter scans for a free slot while the others wait on the queue lock.
Full audits queue on `pressure-slot-audit.lock` before requesting a slot.
This keeps waiting audits from occupying all the slots. They still take
`pressure-check.lock` inside the slot so that only one loads the
whole project. The command timeout starts after both waits. The six writers
can still work concurrently. Cluster jobs use their own private builds.
When the local `swarm/.state/claude-python` environment is present the
launcher copies its runtime and project packages into the worktree too.
Use `swarm/sw run <ID>` from that worktree to run generators. Return to
the checkout root before editing if the tool's working directory changed.
Use Astra xhigh with an X number for all roles from 14 Dec, including
proofs and reviews. The first line of the committed brief begins with
`# Lean proof lane X187 ·` or `# Lean statement lane X187 ·` using the
assigned ID. The launcher chooses the rules from this heading. When a
proof requires review, start `swarm/ORCH/pressure_proof_review.sh <ID>`
from the main checkout after the writer exits. To add a specific question
to the standard proof review, set `PRESSURE_REVIEW_FOCUS` for that launch.
A new statement needs a
separate careful Astra reviewer. While the user's Astra instruction stands,
leave `PRESSURE_ALLOW_CLAUDE` unset. Setting it to 1 would re-enable the
older Opus proof and automatic Fable statement review paths. For a paused
Astra lane follow the Codex resume procedure in that worktree. Review the verdict, freeze
only faithful statements and rerun the package check before merging. The
launch scripts never freeze or merge. The integration test
`swarm/ORCH/test_pressure_lane.sh` uses fake CLIs in a disposable checkout.

For pressure proofs the user's [check workflow](../../lean-pressure/README.md#proof-checks)
supersedes the generic end checks. Use it in every brief and resume message,
including older worktrees. Keep [large calculations](../../lean-pressure/README.md#large-calculations)
behind named lemmas. Trust standard cached builds unless there is evidence
of a problem. For each batch, combine compatible changes in a private worktree.
Run `swarm/sw lean-pressure ORCH check.sh` once on the combined revision
before merging. Record the revision, changes in open dependencies and result.
The older `pressure_replay.sh` tests named proofs only.

For the pressure builds deferred during maintenance, archive the
full revision specified below with `git archive <rev> lean-pressure` plus
any named inputs. For a `check.sh` audit add `lean/check.py lean/check.sh lean/check_tests`: lean-pressure's
`check.*` are symlinks into `lean/` (33881820 failed on this, 20 Dec). Stage it as `../in/ORCH-<ID>-<rev>.tar` and create
the job output directory.
Uploads to the cluster run at about 230 kB/s, so a 250 MB archive does not fit a 60 s ssh. Instead send a
bundle of the lane branch (`git bundle create <f> <ID> ^<base>`, under 1 MB), fetch it on the cluster into
`refs/lanes/<ID>` of the checkout (`git fetch -q ../in/<f> <ID>:refs/lanes/<ID>`) and run `git archive` there;
compare its sha256 with the workstation's (20 Dec, X315). Submit the shell job from the cluster checkout
with `swarm/ORCH/cluster/pressure_merged.sh <ID> <rev> targets`.
Each job gets a private copy of the last verified pressure build.
[The target commands](cluster/pressure_targets.sh) report per-build
times, peak RSS and the affected axioms. Inspect each job's log and
record the outcome in JOBS. Save the matching compiled modules, including
their Lake traces, for the next combined check. Reuse only with matching
sources and pinned dependencies. Let Lake check freshness.

| Lane | Revision prefix | Additional files to archive | Output under `../out/` |
|---|---|---|---|
| X219 | 7013569 | `swarm/X219/cluster` | ORCH/targetsX219 |
| X225 | 5483043 | `swarm/X225/generated.txt` | ORCH/targetsX225 |
| X227 | be732a7 | none | ORCH/targetsX227 |
| X241 | 98c73e7 | none | X241/third |
| X241 | e373088 | none | X241/waves |
| X241 | 951d220 | none | X241/even |

For a completed proof lane requiring a referee,
keep the lane's slot, mark it REVIEWING and run from the main checkout
`setsid nohup swarm/ORCH/pressure_proof_review.sh M196 </dev/null >swarm/.state/M196.review.launcher.log 2>&1 &`
with the appropriate ID. The fresh Astra xhigh referee works on the
completed revision without a commit. Check the verdict, evidence and
`swarm/.state/codex_referee_<ID>.log` before integrating.

**Lane slots** (`check_lane_slot.sh`, the user, 20 Dec). Cores do not restrict which lanes start: lanes may share
cores, since most of them leave the CPU idle. The check keeps the range 0-15 (ORCH keeps 16-19) and at most 16 active
lanes (`LANE_LIMIT`). Memory may be oversubscribed: the slice cap protects the machine. Spread lanes over the cores
anyway, and give a lane that times local builds a block of its own.
