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
- **Rank certificates over a parameter field (astra-AX, confirmed 28 Nov).** To prove a target is in an ideal
  generically:
  - Build a Macaulay matrix with multipliers from one `lift` mod p.
  - Lower bound: its rank mod p at one point.
  - Upper bound: fraction-free elimination over Z[params] along a pivot schedule chosen mod p, ending with every
    remaining row identically zero. Use it on the columns of the kernel support.
  - (ii-a) at stage 15 in (rho, gamma) and (i) in (alpha, gamma, rho) took 1 min and 5 min, under 2 GB each. A
    Singular rerun over Q(p, g) agreed.
  - Scope: generic only, with an implicit exceptional set; a given point is then decided by one rank mod p.
  - This extends K22 to three parameters for generic statements. K67's "three: no method over Q" concerns
    certificates for all parameters.
  - Evidence: `swarm/M112/REVIEW.md`, addendum of 28 Nov.
- **Dirty cluster checkout.** Every logged cluster job since 25 Nov 15:44 (commit fdfca11) started on a `+dirty`
  checkout. The start line shows that tracked files differ from the commit, not which ones, so the log alone cannot
  show that the submitted code ran. Two remedies:
  - A decisive request should hash-check inside the job every file it runs, not only its inputs. AXREPRO checked the
    copies and step 4's input, but not its runner scripts.
  - Otherwise the referee reruns the job from a clean worktree when it fits the workstation (AXREPRO: 7 min, 2 GB,
    asked as 32 GB and 2 h).
  - Evidence: `swarm/M112/REVIEW.md`, addendum of 28 Nov; `swarm/ORCH/cluster/shell_job.sbatch` line 23.
