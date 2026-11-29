# This round's lessons

Append-only. Referees append the lessons that hold (the lane's and their own); the orchestrator appends its own.
One entry per lesson: a few lines that would change a future decision (a tool pitfall, a method that worked or failed
and why, with its scope), a pointer to the evidence, and the line of `knowledge/LESSONS.md` it corrects, if any. At
the round's close an agent merges this file into `knowledge/LESSONS.md` (`rules/close/LESSONS_REWRITE.md`).

- **Memory-capped agents.** A systemd scope with `MemoryMax` stops the whole agent when one child is killed for memory,
  unless it has `-p OOMPolicy=continue` (the astra-AX experiment, 27 Nov; `swarm/ORCH/independent_lane.sh` sets it).
- **Codex messages.** `codex exec` cannot receive a message during a turn; `codex queue` delivers at the next resume
  (tested 28 Nov). A running Codex lane is reached through its `INBOX.md`, or by interrupting and resuming it.
- **Editing scripts.** Never edit a running script in place (bash reads it lazily): write a copy and `mv` it over, and
  stop the watcher before restarting it on a changed script.
- **Shell and Python edits by the orchestrator.** Quote heredoc delimiters (`<<'EOF'`) when the text has backticks;
  never write `open(p,'w').write(f(open(p).read()))` (it empties the file before reading it).
- **Fresh agents on clean statements.** Given only a self-contained statement, independent Astra agents settled
  generic cases quickly by formulations of their own (astra-AX: (ii-a) at stage 15 from a 29-equation subsystem, in
  71 min and 4 GB; `swarm/M112/REVIEW.md`), where the swarm's stage-10 mod-p planes took 6-37 h and 111-185 GB. On
  (AX0) a run mostly rediscovered known results (`swarm/M115/REVIEW.md`).
