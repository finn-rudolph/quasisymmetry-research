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
- **Upper rank bounds from the scheme at infinity (astra-ultra-AX, M119 referee, 28 Nov).** A second way to bound a
  Macaulay matrix's rank over a parameter field, besides fraction-free elimination: functionals supported on the top
  weight layers (in weight D, S = K[w, t]/(t^4)) that kill every row and the constant column. Sources: evaluations at
  points at infinity of the weighted leading forms; local duals of those forms at such points (truncated by t^4 and a
  power of the maximal ideal, whose length is computed over K by Singular and over F_p). Independence and lifting are
  checked at one specialisation mod p. For (AX)(i) at stage 10 (10 residuals in 5 unknowns, D = 18), 59 = 41 + 1 + 17
  functionals gave rank 1402 = 1461 - 59, all in 36 s. The certificate is structural (the deficiency is the length at
  infinity) and needs no pivot schedule. With a 1402-minor at one point it gives an explicit containing hypersurface
  of the exceptional set and a one-rank-mod-p test for points. Scope: generic. Evidence: `swarm/M119/REVIEW.md`,
  verdict 4. Extends the entry above and K22.
- **Direct-engine check of a statement in seconds (M119 referee).** From the statement's definitions alone (T, D, the
  normal form and s0 as equations; python-flint series; lex linear pivots on the Cauchy data), stage 9 or 10 at a
  rational point takes about 1 s, and an exact unit certificate by a weighted Macaulay matrix takes about 7 s.
  - Singular std over Q on the same 19 remainders in dp did not finish in 3 min.
  - Use the weights (4, 3, 2, 2, 1) on (a40, a41, a42, a30, a31): stage-9 std mod p takes 1 s in wp, against more than
    8 min in dp.
  - The stage-9 point count (536; 535 on h0 = s0) is then a cheap cross-check of any (AX)(i) engine against CORE10
    [13abce5a].
  Evidence: `swarm/M119/review/` (`direct_engine.py`, `macaulay_cert.py`, `vdim9.txt`). Refines K57 (a second engine
  needs an independent exporter): here the exporter is the statement itself.
- **`swarm/sw run` starts in the repository root.** A lane's scripts with relative paths (an independent lane's copy
  in `lane/`) need a chdir wrapper: `swarm/M119/review/incopy.py <dir> <command>`.
- **Cause of the dirty cluster checkout (orchestrator, 28 Nov).** Old lanes' jobs (M48, X34, X36, X41) wrote outputs
  into 82 tracked data files in the checkout (JSON, Singular inputs and outputs; no code). Saved and stashed; the
  orchestrator now checks `git status --short -uno` after every pull (`swarm/ORCH/HOWTO.md`, Cluster step 2). A
  cluster command writes under `../out/<lane>/`, never into tracked files. Evidence: R13 `JOBS.md`, NOTE of 11-28 22:48.
- **One memory cap for all agents' runs (orchestrator, 28 Nov).** `swarm.slice` caps all runs together at the RAM
  less 6 GB (9 GB here), independent lanes' scopes included. Two agents' runs of 3 GB or more collided at 23:11 and
  were killed together (the M120 brief writer's and the R13 strategy agent's plane tests; neither is a result). Plan
  the memory of concurrent agents so their shares sum to at most 9 GB, and give each its share in its prompt.
  `SW_MEM_GB` takes integers only (`3.5` skips `swarm/sw`'s check of free memory).
- **No further entries (orchestrator, 29 Nov).** The user dropped lessons: no `knowledge/LESSONS.md`, no round
  `LESSONS.md` from round 14 on. This file stays as the record of round 13; operational points moved to
  `swarm/ORCH/HOWTO.md`.
