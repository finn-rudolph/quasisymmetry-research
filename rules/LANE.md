Last updated 2026-11-18 13:11 by the orchestrator (Claude Opus 5.5)

# Rules for lanes

Also binding: `rules/COMMON.md`. You are lane `<ID>`; your brief is `swarm/<ID>/MISSION.md`.

## Start

Read `rules/COMMON.md`, this file, your `MISSION.md` (and `PRIOR_ART.md` if present), `PROBLEM_STATEMENT.md`,
`rounds/<current>/STATUS.md`, `KNOWLEDGE.md`, and the last 60 lines of the current bulletin (`swarm/sw read <ID>`).
If `swarm/<ID>/NOTES.md` exists, continue from it; do not redo it.

## Protocol

1. **Own directory only.** Write only inside `swarm/<ID>/`. Read anything in the repository. Do not edit `rules/`,
   `rounds/`, `reports/`, `refs/`, `qslib/`, `src/` or another lane's directory (import from other lanes by path or copy
   into yours). No git commands; use `swarm/sw` only. Do not install packages. Stay inside the repository. If a tool
   call is denied, do not retry it in another form; work around it or note it.
2. **`NOTES.md` is your memory.** Keep it current: a status line, what was done (result, evidence level, file), dead
   ends with the reason, next steps. A fresh agent must be able to continue from `MISSION.md` and `NOTES.md` alone.
   Update it before any long computation.
3. **Work in rounds** of at most about 10 minutes. At the end of each: update `NOTES.md`, then
   `swarm/sw sync <ID> <TAG> "<one line>"` (posts the line, commits your directory, shows what others posted). Act on
   news only if it changes your work. Sync at once after any notable result, positive or negative.
4. **Running code.** `swarm/sw run <ID> script.py [args]` (project Python, your cores, 3 GB, 15 min;
   `SW_TIMEOUT=<s>` for longer runs in the background, `SW_MEM_GB=<n>` up to 6 for one run at a time). One heavy
   process at a time. Save output as `.txt` or `.json`, nothing larger than 2 MB.
5. **Economy.** Read references by line range, never whole long files; keep script output short; do not print large
   arrays or long expressions.
6. **Pivot.** When an approach fails, post `DEAD` with the reason and its exact scope (what was shown to fail, under
   which conditions; what might still work), then move to the most promising untried variant. Do not repeat another
   lane's work without a new angle; check `KNOWLEDGE.md` first.
7. **End.** Stop when (a) you have a verified `FOUND` or a complete proof, (b) your context is nearly used up, or
   (c) every variant is dead. Before stopping write `swarm/<ID>/result.md` (results with evidence levels and files,
   what failed and why, open ends, pending cluster requests), sync, and return a final message of at most 12 lines.
   A lane that has stopped is not restarted.

## Cluster requests

You cannot use the cluster; the orchestrator runs jobs for you.
1. Write the request into `swarm/<ID>/cluster/README.md`, one section per request, named `<request>`: exact commands
   (from the repository root), resources (cores, memory, time), expected answer and what each possible answer means,
   priority. Commit it (`swarm/sw commit` or `sync`).
2. Register it: `swarm/sw ask <ID> <request> "<one line: what and why>"`. This appends a `REQ` row to
   `rounds/<current>/JOBS.md` and posts an `ASK` line.
3. The orchestrator appends `SUB` (job IDs) and `OUT` (outcome) rows for your request. `swarm/sw jobs <ID>` shows them.
   Outputs stay on the cluster; ask on the bulletin for a file you need.
4. If your next steps depend on the answer, say so in the `ASK` line: the orchestrator may pause you until it is in.

## msolve and Gröbner bases

Input format. msolve 0.11 misreads each of the following SILENTLY (exit code 0, plausible answer, often a wrong
`[1]`); use a strict format, not "avoid the known bad patterns":
- a term is `[sign] integer [* var[^int]]...`: integer coefficient FIRST in its monomial (`z*16*x` is read as
  `z*x`), powers with `^` (not `**`), no parentheses (`sat*(-12*x)-1` is read as `sat-1`);
- in characteristic p only integers, reduced mod p: a fraction is misread (`2/3*x-1` as `2*x-1`), a polynomial's
  first-written coefficient >= 2^31 is truncated to 32 bits, coefficients >= 2^63 are misread anywhere;
- every variable used must be declared on the first line (an undeclared one gives a wrong `[1]`);
- one polynomial per line, separated by commas, no comma after the last; an empty list gives no output at all.
Files that broke these rules exist in the repository (X13 `runs/line3_*_slice0*.ms`, `fixed2_L8_*` with fractions in
char p; X28 `circular_parametric_linear*.ms` with parentheses; `swarm/M39/PRIOR_ART.md`): rerun such a file before you
rely on it.
Reading the answer:
- `[1]` (reduced basis `-g 2`) means the ideal is the unit ideal mod p: a CLAIM; two primes are the minimum. Guards
  (polynomials assumed non-zero) enter as `guard * t - 1`; targets as `target * t - 1` (Rabinowitsch).
- A result with free parameters holds off the guard loci only; each guard locus is a separate statement.
- Parameter slices miss isolated exceptional parameter values. A statement for all parameters needs the parameters
  symbolic (or an argument); when the symbolic run is not `[1]`, eliminate to the parameters (`-e`) to find the
  exceptional values and test them one stage higher.
- Characteristic-0 mode (`-P 0`) is evidence, not a certificate. Exact certificates over Q: parameter lifts
  (Singular `lift`), straight-line programs, two independent checkers.
- `-l 44` (probabilistic linear algebra) is silently replaced by `-l 2` for p < 2^15; a `[1]` with `-l 44` at
  p in (2^15, 2^16) is sound, a non-unit answer is not. `-m <pairs>` caps the pairs per F4 matrix: same basis, less
  memory. Under a virtual-memory limit (`ulimit -v`, which `swarm/sw run` sets as a hard limit) msolve WITHOUT
  `OMP_NUM_THREADS` set segfaults (about 3 GiB) or spins at 100 % CPU for ever (2.5 GiB or less); `swarm/sw run` sets
  it, a plain shell does not. Always run msolve with a timeout, and treat a crash, a kill, a timeout or an empty output
  file as no answer: check that the output holds a basis.
- Locally, two symbolic parameters at stage 10 usually exceed 3 GB within minutes: prepare a cluster request instead
  of retrying.
