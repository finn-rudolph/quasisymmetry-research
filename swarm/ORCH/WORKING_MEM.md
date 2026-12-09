# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). Round R19 (`rounds/R19/LANES.md`), opened 8 Dec
10:26 on 272597c. Written 9 Dec 10:32.

## Aim of round 19

`rounds/R19/aim.md` (the user, 8 Dec): "Translate the main definitions and statements in the proof of (N) to Lean. No
proofs yet." Agents in the repository read it through `rules/COMMON.md`; independent lanes never get it.

## Now

- **Lean statements: their states live in `lean/STATEMENTS.md`** (on branch `swarm`, the record: draft, review,
  reviewed, frozen; rows of unmerged lanes end in `branch <lane>, not merged` and what the merge waits for). Keep
  them current there, never here. The module convention is in `lean/README.md`, Modules (the user, 9 Dec).
- **X92** MERGED 09:50 (8514986): reviewed all FAITHFUL, `QS.N ↔ QS.X90.N` proved, `N.md` cut to paper style and
  re-checked (`REVIEW_2.md`). Waiting for the user: reads `lean/statements/N.md`, decides the optional edit (elliptic
  witness with curl nonzero at the elliptic point, as X90; the referee and I: keep), then the go to freeze the seven
  rows. Remove the worktrees `~/Code/mhd_wt/X92eq`, `X92` and `X90` (the evidence is in `swarm/X92/review/`).
- **M168** ENDED 10:19, REVIEWED 10:31 (all FAITHFUL, no edits; `N.md`'s remarks true; `QS.N ↔ QS.X92.N` proved;
  7f51249 in the worktree `~/Code/mhd_wt/M168`). Waiting for the user: M168's or X92's `N.md` (asked; I recommend
  M168's), the optional ψ-on-a-tube clause. If M168: merge it (it replaces X92's files: resolve to M168's; the
  register's rows to M168's declarations), check, then the freeze on the user's go. Then remove the worktrees
  `M168eq`, `X92eq`, `X92`, `X90` (and `M168` after its merge).
- **X90** SUPERSEDED by X92 (the user, 9 Dec): branch and worktree kept unmerged as the independent check; its module
  conversion stays uncommitted and is moot. Remove its worktree after X92's equivalence check.
- **X91** (merged): freeze its eight careful rows next (asked the user); then remove its worktree.
- **M167** (Lean pilot P1) ENDED 01:08, REVIEWED 01:33 (answer holds; soundness gap: no kernel range check on cofactors,
  `ctl_carry` passes falsely; the user told). Proposals M167-a/b/c in LANES.md. Also for the user: `*.log` is
  gitignored (LaTeX section) while lanes write evidence logs as `.log` (a LANE.md or sw warning; rules are the
  user's); M153 scoping.tex l. 642-644 outdated on native_decide (round's close).
- **History squash DONE** (the user's go, 9 Dec 07:50): f9e2f08+837f260 -> 7da459a, 19 later commits rebuilt with the
  same trees; pushed; cluster checkout pulled. Local backup branch `pre-squash-swarm` (old chain with the large
  blobs; never push it; delete it once the user is content).
- **Cluster Lean** DONE 23:30 (the user's go): elan, Lean v4.36.0, Mathlib v4.36.0 with all oleans in the cluster
  home (HOWTO, Lean, Cluster: the glibc and curl workarounds). Two test files `ClusterCheck*.lean` left in the base
  project. Told M167 (INBOX). A slip: one `rm -f ~/.cache/mathlib/*.part` there outside `cluster_rm.sh` (no such
  files existed; told the user).
- **Lean setup** done (21:33; agent ENDED, reviewed by me; selftest 14/14 rerun): `lean/` lakefile (autoImplicit off,
  glob `QS.*`), layout, `lean/README.md` (trimmed for agents), `lean/STATEMENTS.md` (six planned rows for (N), careful),
  `lean/check.sh`, `swarm/sw lean`; HOWTO, Lean. Memory: (N)'s imports peak 3.0 GB, fine under 2-3 GB caps;
  `import Mathlib` 6.8 GB. Open: the `module` keyword (Lake suggests it; not used). Rules in place (the user,
  8 Dec): `rules/lean/`, `rules/templates/LEAN_BRIEF.md`.
- **M166** (the (T0) probe) REVIEWED 14:28 (`swarm/M166/REVIEW.md`): (T0) open, parked (M166-a); no accepted fact
  affected; corrections for the merge in R19's LANES.md. Cluster w1-w3 all OUT (w2, w3: no answer at the 60 GB cap,
  both primes); no M166 jobs left, no rerun (the user).
- **Leftovers and merge items** for R19's close: `rounds/R19/LANES.md`, Open items carried over (M163's graph text,
  (T*_4) as a fact, the stale line in `statements/N_proof_nodes.md`, M158's H40 marking, `G_proof.md` l. 3-5).
- **Cores:** 0-15 free, 16-19 the orchestrator's.
- **Watcher:** start it at session start and restart it after every exit, without exception:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`
  (run_in_background).

## Decisions of the user

- New lanes need the user's go before their brief writer starts; a lane whose brief writer recommends launching is
  launched without asking. Dropped and parked candidates are recorded in the rounds' `LANES.md`.
- Agents run on the subscription, as tracked background tasks (not setsid/nohup, except `codex_lane.sh`). An
  independent lane that needs Python gets an environment in its own directory (HOWTO). PDFs are never committed.
- (T0) (8 Dec 14:03): no larger rerun of M166/w2; formalize the existing proof of (T); (T0) parked as candidate M166-a.
- Lean reviews (8 Dec 20:21): (N) and its definitions get very careful reviews; for every other statement the user
  says whether it wants a careful one (e.g. the loop identity, (T)); not too pedantic. Lean agents may run in 12 h
  cluster jobs on mit_normal (not preempted); elan, Mathlib and the agents are not on the cluster yet.
- Lean (8 Dec 20:45): the core is (T*_4), the four-row form. The cluster setup for Lean lanes is the user's.
- (N) for Lean (8 Dec 21:17): B in C^inf, u in C^1, Hessian definite at one point; the C^6, C^2, C^1 forms follow from
  the regularity input (Weyl: a C^1 field with curl B = div B = 0 is C^inf), an explicit assumption until a library
  lane proves it. Not C^6 (derivative bookkeeping, a C^6 bridge interface), not analytic (Mathlib: no analytic ODEs,
  analytic inverse function theorem in one variable only).
- Careful Lean reviews (8 Dec 21:41): by Opus, never Codex (the user: Codex is less careful).
- Lean (8 Dec 20:31): small proofs (witnesses of the definitions) are allowed in R19; the Lean project is
  `lean/` at the repository root (created, 4e8e4b7; HOWTO, Lean).
- Lane candidates: `rounds/R19/LANES.md`, Next lanes (S4-1 to S4-6 from S4's strategy; M151-a, M166-a, T-a parked or
  tooling). Parked elsewhere: M141's follow-ups; pressure candidates (`rounds/R16/LANES.md`).

## Open for the user

Rule suggestions:
- INDEPENDENT_LANE.md: save cited outputs as `.txt` (`.gitignore` ignores `*.out`, `*.log`, `*.pkl`).
- BRIEF_INDEPENDENT.md: allow an "origin" section in a statement when the problem asks for natural terms.
- REFEREE.md:
  - number every verdict;
  - for conceptual or independent lanes, assess how the results can make (N)'s proof simpler and more conceptual,
    with concrete proposals, not mainly novelty (the user on M163's referee).
- CLUSTER.md: the scratch file-count limit.
- RECORD.md: the grade source for paused lanes and late cluster results.

## Tooling backlog, no lane

- X81's `diagonal_exact.py` broken at HEAD (by fdfe005); the graph cites it at a5303ca. `swarm/X79/scratch/
  shear_universal_q.in` untracked although cited. M139's `run_checks.sh` skips checks silently without
  `angleD_sym_2.pkl`. X80's `.sing` scripts lack `quit;`.
- Fork B's pressure facts lack `depends_on` 5b666e97; the P2 mode at k^2 = 1 may be pinned to the wrong X17 seed
  (906451f7 instead of 05e4f39e): for a referee.
- qslib: a "finishing modulo p" helper (M146 referee); a shared exact printer with a float guard (M151 referee);
  `qslib.singular.run`'s `max_rss_gb` only polls, only `sw run`'s SW_MEM_GB cap is hard (M160 referee).
- `swarm/sw`: `sw run` fails in a lane worktree (looks for `.venv` there; M168); SW_MEM_GB takes whole numbers only; `sw changed <ID>` refuses without BRIEF.md; `sw run` runs only Python
  (M166). `swarm/.gitignore`: `*/scratch/` misses deeper scratch directories.
- M166 referee's tangent-cone certificate (`swarm/M166/review/sing_local.py` with CONE=K, `sing_orbit.py`): fibre
  dimension at a point in seconds; reusable, could go into qslib.
- census_merge.py: assert one twist flag for all slices; census.sh: log the jets pickle's sha256 (M132, M141).

## Cluster

- Access: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`; on "Permission denied" ask the user for
  `! ssh engaging true` (Duo). A suspend of the workstation ends the session.
- Exclude list for every submission: node1305, node4802, node4803, node4100-c1, node5702-c1, node5800-c1, node2629,
  node2016.
- `cluster_out.py <lane>/<REQ> <jobs>` drafts the OUT row and copies the Slurm logs; copy the task outputs the lane
  needs by hand (`scp` into `rounds/R<n>/cluster_out/<lane>_<REQ>/`); `--meaning "..." --append` writes the row.
- Scratch has a file-count limit (about 1M files): remove pinned worktrees after their OUT rows
  (`cluster_rm.sh --worktree`, `--dry-run` first). Kept: mhd_m85a, mhd_m85c.
- Char-p pitfall for mod-p jet censuses: p well above the number of coordinates. Do not submit PLINE or PUNIV.

## Notes

- A stuck agent: check its wait loops (`pgrep -x sleep`, their parents) before anything else.
- Next free IDs: M169 (Claude), X93 (Codex), S5 (strategy agents), Q4 (checking agents).
