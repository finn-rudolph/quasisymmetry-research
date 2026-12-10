# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). Round R19 (`rounds/R19/LANES.md`), opened 8 Dec
10:26 on 272597c. Written 9 Dec 21:04.

## Aim of round 19

`rounds/R19/aim.md` (the user, 8 Dec): "Translate the main definitions and statements in the proof of (N) to Lean. No
proofs yet." Small proofs are allowed (the user, 8 Dec). Agents in the repository read it through `rules/COMMON.md`;
independent lanes never get it.

## Running and waiting

- **R19 close** (the user, 9 Dec 20:39): graph merge (Opus, cores 0-3) and record (Opus, cores 4-7) started 20:40,
  background Agent tasks; record DONE 20:51 (`rounds/R19/RESULTS.md`, uncommitted; R20 proves `Bridge` (H3) too, track H
  started early (the user, 9 Dec, after RESULTS §2); graph merge DONE (uncommitted; facts check 0 errors, 2 warnings on superseded
  eb941ee0's old edges; KNOWN_THEOREMS 199 lines); record's referee (Opus, cores 0-7) started 21:04; then the drafter applies its
  corrections; I review the diffs, commit, push; then `open_round.sh 20`; the aim is in `rounds/R20/aim.md` (the user, 9 Dec: "Prove QS.N in Lean").
- **M173** REVIEWED (pitfall accepted; stored forms accepted with additions: a length R ≤ D+1 check, forms for
  bivariate eliminants and nontrivial gcds; `swarm/M173/REVIEW.md`). For every track C brief: lint data with
  `swarm/M173/review/lint64.py`, chunk, time one real step first; M152 alt. 2's data collide (15-62 % of products
  0 mod 2^64). Request p2_big: 32445040 OUT (timeout at 2 h, recorded 20:04); 32445039 still queued; when it ends:
  `cluster_out.py`, then a referee before any use (M173 REVIEW says what to read).
- **Statement lanes, all statements today** (the user, 9 Dec evening: one lane per row of my table, tiers as
  proposed). Worktrees `~/Code/mhd_wt/<ID>`. At each end: referee per tier, merge, freeze.
  - M174 K2: reviewed (FAITHFUL after edits, applied by me with the user's go; the referee confirmed them), merged,
    frozen (23 rows).
  - M175 H: reviewed (all FAITHFUL, careful `GenuineRows` included), merged, frozen. For H's proof lanes: prove
    `Hierarchy`, `LevelTwo`, `ProfileRelation`, `ChartIdentities` (its four row identities), `QZeroJets`;
    `GenuineRows` is off that path. Its notes are in (the user, 9 Dec): `lean/README.md` (tests, `meta import`,
    threads, the hash pitfall: adjust if M173's referee corrects it); `swarm/sw lean` sets `LEAN_NUM_THREADS` from
    the share (one per 2 GB); HOWTO's worktree recipe copies the built modules.
  - X95 K3: reviewed (all FAITHFUL), merged, frozen. Its review has hints for K3's proof lane.
  - X96 `QS.TopInputs`: reviewed (both FAITHFUL), merged, frozen. `NOfInputsOfTopInputs.proof` is
    `fun h => QS.N_of_inputs_of_flowBox h` (the referee type-checked it): for the next proof lane.
  - X97 C2: reviewed (all FAITHFUL), merged, frozen; notes for its proof lane in its review.
- **M176** REVIEWED (Lemmas T, L, A, I accepted; b400eeac's place form accepted in outline, pending cell (ii) for
  germs: candidate M176-a).
- **X98** merged, frozen (18 rows). `letI`/`let` in proofs allowed (the user, 9 Dec; `lean/README.md`, Forbidden).
- **X99** merged, frozen (18 rows). Open for K4/C4: a mixed mode for series over a residue field (LANES, before Next lanes).
- **M177** merged, frozen (20 rows). Its tie check for form 8a: LANES, before Next lanes.
- **Queue:** kind 12 needs a fan format (a design lane); M176-a (cell (ii) for germs, Opus); proof lanes (the
  user's go on which, tomorrow's Codex limits).
- **Watcher** (cluster and lanes) running; restart it after every exit, without exception (run_in_background):
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`
  It is blind to statuses inside worktrees: wait on a lane's PID (`kill -0`, PID in `swarm/.state/<ID>.pid`; check
  with `ps` that it is `codex_lane.sh`, not the parent shell) and check `head -1` of the worktree's NOTES.md for
  `MEMORY:` or `URGENT`. A `MEMORY:` status goes to the user at once.
- **Cores:** 0-15 free; 16-19 the orchestrator's.
- **Memory:** `swarm.slice` caps all lanes at 9 GB together; nothing runs now. Lean's oleans are
  shared file pages, so real use is below the shares. A statement file
  checks in 1.2-1.6 GB, the 380 KB row data in 1.4 GB (measured 17:15).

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

- The register `lean/STATEMENTS.md` (on swarm) holds every row's state: planned, draft, review, reviewed, frozen with
  sha256. Keep states there, never here. On swarm: 189 rows, all frozen ((N) 7, X91 8, M170 7, M169 25, X93 10,
  M171 13, X95 10, X96 2, M175 22, X97 6, M174 23, X98 18, X99 18, M177 20). `sorry`: the proofs of N, TStar4, TCore, TCurve, TConstCurv, Level2, Bridge, QZero, NOfInputs,
  `QZero_witness`, X95's seven K3 statements, `TopInputs`, `NOfInputsOfTopInputs`, M175's
  statements, X97's four. Proved: checker soundness CertSum, CertDeriv, CertTable (M169), CertBranch (X94);
  `QS.TStar4OfParts` (e384a4f).
- Trust: the kernel, the three standard axioms, `QS.N` with its definitions and the hypotheses that stay unproved
  (TStar4, Level2, Bridge, QZero, hTop). Certificate theorems state their conclusions in the problem's own objects,
  so a wrong checker-soundness statement costs work, never truth: light review for checkers, careful for end results,
  unproved hypotheses, statements the graph cites and widely used definitions.
- `native_decide` is forbidden unless the user allows it. English texts (`lean/statements/*.md`) carry no hash.
- **A statement and its proof come from different lanes** (ORCH.md). M169 broke it through my brief (recorded in
  LANES). Briefs never ask a lane to prove what it states; fit tests outside `QS/` only.
- Careful review: the writing lane writes the English text first; the referee back-translates blind, then compares
  source, English and Lean.

## Tomorrow (10 Dec): the bulk of the formalization

- Mostly Codex lanes; the free Codex reset lets two weekly limits be used. At most 4 lanes at a time.
- Briefs from S5's plan, `rounds/R19/formalization_plan/{plan,nodes,definitions,certificates,new_node}.md`:
  - track C: Theorem A's A2-A4 and the rows R5-R7 as data; the determinant pilot (C3); further step kinds;
  - track M: top-layer statements, curve library. First `QS.TopInputs`: M171's `hTop` (in
    `QS/Proofs/Endgame_of_inputs.lean`) as its own statement, frame on all of R (M171 referee A3); light review; the
    proved `N_of_inputs_of_flowBox` gives `TopInputs -> NOfInputs` (my call, 9 Dec).

  - track K: the place lemma (careful, Fable), threefolds;
  - track H: `Bridge`'s convention test (M171 referee: the degree-7 jet test; R1-R3 need a degree-10 chi, optional).
- Cite M156's flow box by label `prop:box` (it is Proposition 8; S5's plan says 7).
- Unknowns: the fan (kind 12) has no format; the size of N = 0's C5 is unknown; the kernel cost of determinants is
  unmeasured.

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
  user per lane (ORCH.md, 9 Dec): the tiers in the plan below are proposals to agree.
- (T0) parked as M166-a; no larger rerun of M166/w2.
- No new certificates go through the Python checkers of M152, M155: new certificates go through the Lean checkers
  only (the user, 9 Dec, after M172's referee; no M172-a).
- K4's research lane: Opus, with a brief writer (`rules/BRIEF_REPO.md`), at the first free slot (the user, 9 Dec).
- Lane candidates: `rounds/R19/LANES.md`, Next lanes. Parked elsewhere: M141's follow-ups; pressure candidates
  (`rounds/R16/LANES.md`).

## Round-close items

The graph merge's diff from 272597c misses `swarm/M163/REVIEW.md` (reviewed 8 Dec 01:35, after R18's close, before
272597c; Theorems A-F, G.1-G.6 not in the graph): name it in the merge prompt.
`rounds/R19/LANES.md`, Open items carried over, and the S5 row (stale lines of `statements/N_proof_nodes.md`: l. 184,
(F1)(b), (F2) "real-analytic", (P2) via the prime tree, N = 0 not stated). Also: (T*_4) as a graph fact; M167's
evidence line; M153 `scoping.tex` l. 642-644 outdated on native_decide; two test files `ClusterCheck*.lean` in the
cluster's base Lean project.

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
