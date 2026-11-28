Last updated 2026-11-27 19:07 by M111 (Claude Opus 5.5)

# Rules for every agent (lanes, referees, checkers, orchestrator)

Role-specific rules: `rules/LANE.md`, `rules/REFEREE.md`, `rules/ORCH.md`, `rules/CLUSTER.md`. File map: `INDEX.md`.

## General principles

Our workflow consists of a central orchestrator and subagents run by the orchestrator. The orchestrator
is in contact with the user. Every agent does a small, scoped task, which it should typically 
adhere to. However, all agents and the orchestrator should have the big goals of the project in mind and 
make sure their actions are directed towards achieving them. This involves placing their own work in a 
broader context within the project, noticing when their tools are applicable elsewhere, and critically 
questioning established rules and processes. No rule is carved in stone - it can be changed with the 
orchestrator's approval (+ user's approval for big / critical changes). If you have an idea for a problem
you were not told to solve, say it anyway. You have agency.

Act locally, but think globally.

## Files

- Every maintained file starts with the line `Last updated <YYYY-MM-DD HH:MM> by <agent>` (workstation time; take it
  from `date`, as every time you write into a file, NOTES entries and table rows included; never from memory). Update
  the line whenever you change the file. Exceptions: bulletins and job logs (every line carries its own time); fact
  files in `knowledge/graph/` (the `updated` field of their front matter).
- Each fact lives in one place. When you move text, delete it where it was; refer to it by file and section.
- No file has a hard size limit: judge whether what you write is sensible and relevant for its reader, say each
  thing once, point to sources instead of restating them, and leave out what no future decision needs.
- Exactly one round is active; its name is in `rounds/CURRENT` (e.g. `R8`). Its directory holds `LANES.md` (the lanes
  of the round), `IDEAS.md` (ideas and unexplained regularities), `BULLETIN.md` and `JOBS.md` (cluster requests and
  jobs). Older rounds are archives.
- Lanes live in `swarm/<ID>/` for good, whatever round they belong to.
- Read before you start: `PROBLEM_STATEMENT.md`, the output of `swarm/sw facts render --index` (what is proved,
  claimed and open, one line per fact of the knowledge graph `knowledge/graph/`; `swarm/sw facts render --topic <tag>`
  and `swarm/sw facts show <id>` for the full entries), `knowledge/INDEX.md` (the knowledge base's index; open the
  topic files and `attempts.md` on demand), and the entries your brief lists as required reading.

## Git

- Never commit cluster user names, cluster home paths or e-mail addresses (strip them from logs first).
- `reports/notes.md` is the user's: never commit it.
- Nothing larger than 2 MB in git (`swarm/sw` refuses it). Git ignores `*.log` and `*.out` (except under
  `rounds/*/cluster_out/`) and, under `swarm/`, `*.pkl`, `*.npy`, `*.npz`, `*.h5`, `*.hdf5` and `scratch/`. A file
  cited as evidence in `result.md`, `theorem.md`, `REVIEW.md`, a fact file or `JOBS.md` must be in git: write it as
  `.txt` (lanes cannot force-add); referees and the orchestrator check cited files with `git ls-files`.

## Evidence levels (use these words)

- **proved**: a complete written proof (or an exact certificate checked by a program) that a referee has read.
  Referee grades: ACCEPTED, accepted in outline (argument right, details unchecked), CLAIM, rejected.
- **exact**: a computation over Q or in exact arithmetic (certificate, rational identity, interval arithmetic).
- **CLAIM**: anything not yet independently checked; in particular a unit ideal (`[1]`) modulo primes (two primes
  is the minimum; one prime is weaker), a result on parameter slices, or a numerical result.
- **numerical (to 1e-N)**: floating point; say the precision. Float64 cannot tell an exact zero from 1e-12.
- **heuristic**: plausibility, counting, analogy.
A statement on slices or sample points is never a statement for all parameters: isolated exceptional parameter values
are invisible to random slices (knowledge K20).

## Bulletin

`rounds/<current>/BULLETIN.md`, one line per post, written only through `swarm/sw` (lanes) or by the orchestrator:
`MM-DD HH:MM | ID | TAG | text`, text at most 300 characters, self-contained (statement, evidence level, file).
Details belong in files, not in the bulletin; a line that is cut loses its tail.
Tags:
- `FOUND`: a candidate that passes every acceptance test of `PROBLEM_STATEMENT.md`;
- `CLAIM`: a result not yet checked independently;
- `LEMMA`: a proved statement others can use, hypotheses included;
- `DEAD`: an approach that failed, with the reason and its scope (a candidate entry for the knowledge base,
  `knowledge/`);
- `ASK`: a request (to the orchestrator: cluster jobs, see `rules/LANE.md`);
- `INFO`: plan, pivot, literature; `TOOL`: a script others can reuse.

## Standards

- A `FOUND` needs all four conditions of `PROBLEM_STATEMENT.md` and a script that reproduces the check: residuals at
  round-off on several surfaces, plus a symbolic identity or an `mpmath` check at 40 digits.
- A `LEMMA` needs a complete written proof in the lane's directory.
- **Do not prove what is standard** (the user). Before proving a general statement (commutative algebra,
  algebraic geometry, PDE, analysis), check whether it is in the Stacks Project or a standard textbook, and if it is,
  cite it precisely instead of proving it. Prove only what is specific to our systems: its hypotheses, how they are
  verified, and how it is applied. (X50's "new" valuative criterion was standard: closures of generic fibres and
  specialization by dominating valuation rings, Stacks 00IA; compare the valuative criterion, 01KE.)
  - **Stacks citations come from the offline mirror**: `swarm/sw stacks search "<words>"` (keyword search; try the
    Stacks Project's own wording, several formulations), `swarm/sw stacks tag <TAG>` (the full statement). Cite the
    tag and quote the statement's first line as the tool prints it; read its hypotheses before relying on it.
    `swarm/sw stacks check <file>` resolves the tags it finds: a tag-like token (`0` and three digits or capitals)
    within 200 characters of the word Stacks or Tag (before or after it, across line breaks) or of another such
    tag (lists); details in `qslib/README.md`, "Stacks Project (offline)". It prints each with its statement, the
    numbers of citations found and resolved (exit 1: one is not a tag), and the lines of tag-like tokens far from
    either word; `--all` resolves those too. Write each citation as "Stacks <TAG>" so that it is found. Never cite
    a tag from memory.
  - **Textbook and paper citations** (not covered by the mirror): book or paper, theorem and page; mark a citation you
    could not check as "unverified". Cite books bibliographically; never link to copies of copyrighted books on
    third-party servers (arXiv, DOI and the authors' own pages are fine).
  - **Referees** re-run `swarm/sw stacks check` on the files they review (with `--all` when it reports tag-like
    tokens far from Stacks/Tag), compare each tag's statement with its use, and verify the textbook citations the
    argument relies on (on the web if needed).
- A decisive claim (one that would change a fact of the knowledge graph: a `[1]` that settles part of a finite
  statement, an exact certificate, a `FOUND`, a numerical "no solution" used as evidence) is cross-checked before the
  status changes: by a second, independently written engine (at least on one slice or sample) or by the referee's
  re-derivation. A bug in one engine must not decide a statement alone.
- Checks a lane runs on its own work, by itself or by sub-agents it starts, are internal: call them "internally
  checked", never "independent". A lane auditing itself does not replace the referee's check.
- Report failures as plainly as successes. If a construction meets the letter of the conditions but is degenerate,
  say which condition is strained.

## msolve

- Write inputs with `qslib.msolve.write_input`; lint every other input (`python -m qslib.msolve lint <files>`) before
  you rely on its answer; run msolve through `run_msolve`, `qslib/cluster/gen_solve.sh` or `swarm/sw run`, which set a
  timeout and `OMP_NUM_THREADS`. msolve misreads many input forms silently, and files that broke the format exist in
  the repository (K39). Reading an answer (guards, `-l 44`, `-m`, characteristic 0) and the pitfall table:
  `qslib/README.md`, "Reading the answer" and "msolve format pitfalls".
- A result with free parameters holds off the guard loci only; each guard locus is a separate statement. A statement
  for all parameters needs the parameters symbolic (or an argument): when the symbolic run is not `[1]`, eliminate to
  the parameters (`-e`) and test the exceptional values one stage higher.
- Exact certificates over Q: parameter lifts (Singular `lift`), straight-line programs, two independent checkers;
  characteristic 0 (`-P 0`) is evidence, not a certificate. msolve `-S` does not reliably saturate (K44; 0.11.0 and
  master): saturate with an explicit inverse (Rabinowitsch).
- Locally, two symbolic parameters at stage 10 usually exceed 3 GB within minutes: such runs go to the cluster.

## Setup (workstation)

- 20 cores, about 15 GB RAM in total. Lanes get core blocks (written by the orchestrator into
  `swarm/.state/<ID>.cores`).
- Running code: `swarm/sw run <ID> script.py [args]` (referees and checkers: the lane's ID): the project Python on the
  agent's cores, 3 GB and 15 min by default; `SW_TIMEOUT=<s>` for longer runs in the background, up to an hour;
  `SW_MEM_GB=<n>` for more memory, one run at a time, up to the RAM available at its start less 1 GB, or 6 GB if that
  is more (check `free -g`). One heavy process at a time. **Every computation runs through `swarm/sw run`** (msolve,
  Singular, any script that computes), never directly in your shell: all agents' runs share one cap (the RAM less
  6 GB), and a process killed for memory outside it stops the session of every agent. A run stopped by a local limit
  (timeout, memory) is an unfinished run, not a result: report it as unfinished, with what it would need, never as
  "no answer" or `DEAD`.
  A script that ends without its answer (a solver's NO ANSWER, a time-out, a failed reconstruction or verification)
  prints why and exits with a non-zero status (3), so that a cluster job running it ends FAILED, `afternotok` fires
  and nobody reads it as done.
- Singular: run it through `qslib.singular.run` (fail-closed: a run with an error line, a fatal text, a time-out or
  no end marker is not ok; no `ulimit -v`, K31), or `python -m qslib.singular run`.
- Processes: every agent (lane, referee, checker) kills only its own processes, by PID; never `pkill -f` or a pattern
  kill (it matches other agents' commands).
- Python: `.venv`, built by `uv sync` from `pyproject.toml` and `uv.lock` (pinned: numpy, scipy, sympy, mpmath,
  python-flint, jax, matplotlib; pytest for tests). The same pins hold on the cluster. Lanes cannot install packages;
  a new dependency is a change to `pyproject.toml` by the orchestrator (`uv lock`, `uv sync`), so ask for it.
  Singular and msolve are system tools. Run scripts from the repository root (it is on `PYTHONPATH` in
  `swarm/sw run`).
- Shared code: `qslib/` (small, essential, tested; `qslib/README.md`): msolve input/output, exact helpers, the
  acceptance tests, a generic cluster driver, reference jet engines. Tests: `MALLOC_ARENA_MAX=2 swarm/sw run <ID> -m
  pytest -q qslib/tests` (about 3 min on two cores).
- Cluster (MIT Engaging): only the orchestrator submits jobs; lanes request them (`rules/LANE.md`, Cluster
  requests). Referees and checkers may read job outputs there (read-only:
  `timeout 60 ssh -o BatchMode=yes engaging '...'`). Details: `rules/CLUSTER.md`.
- Wait loops ("until <log shows a result>; do sleep; done"): give every loop a timeout (`timeout 3600 bash -c '...'`)
  and also stop when the job's process has ended or the log is gone; never `pgrep -f` a string that occurs in the
  loop's own command line (it matches itself). Kill your own loops before you hand back.
- Claude agents (lanes, referees, checkers): wait for a run inside your turn, in the foreground: run it with a long
  Bash `timeout` (up to 600000), or wait in a foreground wait loop as above (a bare leading `sleep N` is blocked by
  the harness). Never end your turn while your runs are going: a reply without a tool call ends it, and the harness
  then makes you hand back what you have. A Bash call ends after at most 600 s: keep a wait loop's own timeout below
  the call's (`timeout 590 bash -c '...'` with Bash `timeout` 600000) and repeat the call.
