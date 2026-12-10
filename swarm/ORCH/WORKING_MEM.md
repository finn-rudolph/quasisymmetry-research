# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). Round R20 (`rounds/R20/LANES.md`), opened 9 Dec
21:17 on ccdc9cb (R19's close). Written 9 Dec 21:18.

## Aim of round 20

`rounds/R20/aim.md` (the user, 9 Dec): "Prove QS.N in Lean". `Bridge` (H3) included, track H started early (the
user, 9 Dec, option (a) of `rounds/R19/RESULTS.md` §2). Agents in the repository read it through `rules/COMMON.md`.

## Running and waiting

- **Proof lanes:** draft in `rounds/R20/proof_plan.md`. Wave 1 (P1 compositions, H1, H2, C78; Astra from the Codex
  reset 10 Dec 08:39) waits for the user's go; S1 (`TCore` from its parts) takes P1's slot; D1 (certificates in the
  Lean formats) next. What each review hands the proof lanes: `rounds/R19/RESULTS.md` §2 (table by layer). Proof
  referee only when a `sorry` lemma or a GAP is left (ORCH.md). `NOfInputsOfTopInputs.proof` is
  `fun h => QS.N_of_inputs_of_flowBox h` (X96 REVIEW).
- **M173** request p2_big (comparison only): 32445039 still queued (NOTE row in R20's JOBS); when it ends:
  `cluster_out.py`, then a referee before any use (M173 REVIEW says what to read). For every track C brief: lint data
  with `swarm/M173/review/lint64.py`, chunk, time one real step first.
- **Queue:** M176-a (cell (ii) for germs, Opus, research); kind 12 needs a fan format (a design lane); S2 (formats
  9, 13, 15, 16). All in `proof_plan.md`; each needs the user's go.
- **Watcher** (cluster and lanes) running; restart it after every exit, without exception (run_in_background):
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`
  It is blind to statuses inside worktrees: wait on a lane's PID (`kill -0`, PID in `swarm/.state/<ID>.pid`; check
  with `ps` that it is `codex_lane.sh`, not the parent shell) and check `head -1` of the worktree's NOTES.md for
  `MEMORY:` or `URGENT`. A `MEMORY:` status goes to the user at once.
- **Cores:** 0-15 free; 16-19 the orchestrator's.
- **Memory:** `swarm.slice` caps all lanes at 9 GB together (15 GB machine); nothing runs now. Lean's oleans are
  shared file pages, so real use is below the shares. A statement file checks in 1.2-1.6 GB, the 380 KB row data in
  1.4 GB; certificate data more (X99: 2.56 GB for 840 terms; M173: up to 3.3 GB).

## Open for the user

- `pre-squash-swarm` (local backup of the pre-squash chain, large blobs): never push; delete once the user is content.
- Rule suggestions:
  - INDEPENDENT_LANE.md: save cited outputs as `.txt` (`.gitignore` ignores `*.out`, `*.log`, `*.pkl`; lanes write
    evidence logs as `.log`).
  - BRIEF_INDEPENDENT.md: allow an "origin" section in a statement when the problem asks for natural terms.
  - REFEREE.md: number every verdict; for conceptual or independent lanes, assess how the results can make (N)'s
    proof simpler and more conceptual, with concrete proposals (the user on M163's referee).
  - CLUSTER.md: the scratch file-count limit. RECORD.md: the grade source for paused lanes and late cluster results.

## Lean state

- The register `lean/STATEMENTS.md` (on swarm) holds every row's state; keep states there, never here. 189 rows,
  all frozen. 79 files in `QS/Proofs/` still `sorry` (list: `grep -rl sorry lean/QS/Proofs`). Proved: checker
  soundness kinds 1-6 (M169, X94), `TStar4OfParts`, `CertA1`, `N_of_inputs_of_flowBox` (M171), the witnesses.
- Certificate theorems state their conclusions in the problem's own objects, so a wrong checker-soundness statement
  costs work, never truth.
- `native_decide` is forbidden unless the user allows it. English texts (`lean/statements/*.md`) carry no hash.
- **A statement and its proof come from different lanes** (ORCH.md). M169 broke it through my brief (recorded in
  LANES). Briefs never ask a lane to prove what it states; fit tests outside `QS/` only.
- Careful review: the writing lane writes the English text first; the referee back-translates blind, then compares
  source, English and Lean.

## Notes for R20's briefs

- Cite M156's flow box by label `prop:box` (it is Proposition 8; S5's plan says 7).
- Unknowns: the fan (kind 12) has no format; the size of N = 0's C5 is unknown.
- Codex: today's limit ran out at 19:35 (9 Dec); the reset at 08:39 lets two weekly limits be used.

## Recipes

- Lean worktree, each step a separate command (a chain backgrounded with `&` misbehaves):
  `git worktree add -q -b <ID> ~/Code/mhd_wt/<ID> HEAD`;
  `ln -s ~/Code/mhd/.venv ~/Code/mhd_wt/<ID>/.venv` (excluded in `.git/info/exclude`);
  `mkdir -p ~/Code/mhd_wt/<ID>/lean/.lake && cp -a --reflink=always ~/Code/mhd/lean/.lake/packages ~/Code/mhd_wt/<ID>/lean/.lake/`;
  `cp -a --reflink=always ~/Code/mhd/lean/.lake/build ~/Code/mhd_wt/<ID>/lean/.lake/` (the built frozen proofs: a
  fresh `lean/check.sh` otherwise rebuilds CertA1, about 4 GB; M175 was killed at 2 GB, 9 Dec);
  `echo <cores> > swarm/.state/<ID>.cores`;
  `cd ~/Code/mhd_wt/<ID> && SW_TIMEOUT=600 swarm/sw lean <ID> lake exe cache get`.
- Codex Lean lane launch (its own command, after the setup):
  `CODEX_RULES=rules/lean/<STATEMENT|PROOF>_LANE.md CODEX_WORKTREE=$HOME/Code/mhd_wt/<ID> CODEX_MEM_GB=6 CODEX_HOURS=<h> setsid nohup swarm/ORCH/codex_lane.sh <ID> <a-b> 3 >/dev/null 2>&1 & disown`
  Usage: the `turn.completed` line of `swarm/.state/codex_<ID>.jsonl`.
- Lean referee: Opus agent, `rules/lean/STATEMENT_REFEREE_{LIGHT,CAREFUL}.md`, in the lane's worktree with its cores
  and `SW_MEM_GB=5`; no commit; writes only `swarm/<ID>/REVIEW.md` and `swarm/<ID>/review/` (its
  writes elsewhere are refused, even with the user's go relayed: 9 Dec). I apply its edits exactly (the user's go,
  9 Dec), then the referee checks my diff (one short pass).
- Merge: only when `lean/check.sh` passes and no frozen file changed; then check on swarm. Freeze on FAITHFUL
  (ORCH.md; (N) only with the user's go; today I asked for every freeze: an open question to the user): the sha256
  of each file into its row, "frozen <date>, swarm/<ID>/REVIEW.md"; check; remove the worktree.

## Decisions of the user (standing)

- New lanes need the user's go before their brief writer starts. Lean briefs have no brief writer.
- Agents run on the subscription, as tracked background tasks (not setsid/nohup, except `codex_lane.sh`). PDFs are
  never committed.
- Lean: (N) with B in C^inf, u in C^1, Hessian definite at one point; core (T*_4), the four-row form. Weyl's lemma
  lane dropped (9 Dec). Careful reviews by Opus, never Codex. Review tier (careful or light) agreed with the
  user per lane (ORCH.md, 9 Dec).
- (T0) parked as M166-a; no larger rerun of M166/w2.
- No new certificates go through the Python checkers of M152, M155: new certificates go through the Lean checkers
  only (the user, 9 Dec, after M172's referee; no M172-a).
- K4's research lane: Opus, with a brief writer (`rules/BRIEF_REPO.md`), at the first free slot (the user, 9 Dec).
- Lane candidates: `rounds/R20/LANES.md`, Next lanes, and `rounds/R20/proof_plan.md`. Parked elsewhere: M141's follow-ups; pressure candidates
  (`rounds/R16/LANES.md`).

## Round-close items

`rounds/R20/LANES.md`, Open items carried over.

## Tooling backlog, no lane

- `lean/check.sh` checks files on disk: a referee of a running lane needs a clean export; a `--commit <sha>` option.
- `swarm/sw`: `sw run` fails in a lane worktree without the `.venv` link (workaround above); SW_MEM_GB takes whole
  numbers only; `sw changed <ID>` refuses without BRIEF.md; `sw run` runs only Python. `swarm/.gitignore`:
  `*/scratch/` misses deeper scratch directories.
- X81's `diagonal_exact.py` broken at HEAD (by fdfe005; the graph cites a5303ca). `swarm/X79/scratch/
  shear_universal_q.in` untracked although cited. M139's `run_checks.sh` skips checks silently without
  `angleD_sym_2.pkl`. X80's `.sing` scripts lack `quit;`.
- Fork B's pressure facts lack `depends_on` 5b666e97; the P2 mode at k^2 = 1 may be pinned to the wrong X17 seed
  (906451f7 instead of 05e4f39e): for a referee.
- qslib: a "finishing modulo p" helper; a shared exact printer with a float guard; `qslib.singular.run`'s
  `max_rss_gb` only polls (only `sw run`'s SW_MEM_GB is hard). M166 referee's tangent-cone certificate
  (`swarm/M166/review/sing_local.py`) could go into qslib.
- census_merge.py: assert one twist flag for all slices; census.sh: log the jets pickle's sha256.

## Cluster

- Access: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`; on "Permission denied" ask the user for
  `! ssh engaging true` (Duo). A suspend of the workstation ends the session. Lean v4.36.0 and Mathlib are installed
  there (HOWTO, Lean, Cluster).
- Exclude list for every submission: node1305, node4802, node4803, node4100-c1, node5702-c1, node5800-c1, node2629,
  node2016.
- `cluster_out.py <lane>/<REQ> <jobs>` drafts the OUT row and copies the Slurm logs; copy the task outputs by hand
  into `rounds/R<n>/cluster_out/<lane>_<REQ>/`; `--meaning "..." --append` writes the row.
- Scratch file-count limit (about 1M): remove pinned worktrees after their OUT rows (`cluster_rm.sh --worktree`,
  `--dry-run` first). Kept: mhd_m85a, mhd_m85c. Delete there only with `cluster_rm.sh`.
- Char-p pitfall for mod-p jet censuses: p well above the number of coordinates. Do not submit PLINE or PUNIV.

## Notes

- Edit `swarm/sw` (and any script agents run) atomically: write a new file and `mv` it over; bash reads a running
  script as it goes, so an in-place edit broke two of M173's referee's runs (9 Dec).
- Take every time from `date` or git, never from memory. Record a thing before saying it is recorded.
- A stuck agent: check its wait loops (`pgrep -x sleep`, their parents) before anything else.
- Next free IDs: M178 (Claude), X101 (Codex), S6 (strategy agents), Q5 (checking
  agents).
