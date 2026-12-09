# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). Round R19 (`rounds/R19/LANES.md`), opened 8 Dec
10:26 on 272597c. Written 9 Dec 14:58.

## Aim of round 19

`rounds/R19/aim.md` (the user, 8 Dec): "Translate the main definitions and statements in the proof of (N) to Lean. No
proofs yet." Agents in the repository read it through `rules/COMMON.md`; independent lanes never get it.

## Now

- **Lean statements: their states live in `lean/STATEMENTS.md`** (on branch `swarm`, the record: draft, review,
  reviewed, frozen; rows of unmerged lanes end in `branch <lane>, not merged` and what the merge waits for). Keep
  them current there, never here. The module convention is in `lean/README.md`, Modules (the user, 9 Dec).
- **(N) in Lean: M168 MERGED 10:43** (1cb5849, 0443ff1; the user's choice of English text, with the tube clause,
  re-checked). Its files replaced X92's (merged 8514986). X90, X92 and M168 proved equivalent in Lean. Q4 (is `N.md` what
  physicists care about?) ENDED 11:04: yes, a strong form; report in `rounds/R19/N_to_physics.md`; the user: `N.md`
  stays as it is. FROZEN 11:13 (the user's go): the seven (N) rows, sha256 in the register; check PASS. Worktrees X92,
  X92eq, M168, M168eq removed (copies in `swarm/X92/review/`, `swarm/M168/review/`).
- **X91** (T*_4): FROZEN 11:18 (the user's go), eight rows. All 15 register rows are frozen. Worktrees X90 (the module
  diff in `scratch/X90/modules.patch`) and X91 removed; no Lean worktree left. English texts stay out of the checker
  (the user, 9 Dec: no hash of `lean/statements/*.md`).
- **S5** ENDED 12:33 (`rounds/R19/formalization_plan/`, b44923e). On the user's go (9 Dec): node a221f893 added (7755989);
  T1, T2 launched. Round-close item: the stale lines of `statements/N_proof_nodes.md` S5 lists (LANES, S5).
- **M170** FROZEN (a06aa50); `TStar4OfParts` PROVED (e384a4f, K1 closed). Worktree removed.
- **X93** RUNNING since 14:57 (Codex Astra, statement lane: checker kinds 5-6, soundness NOT proved; cores 0-3, 2 h;
  worktree `~/Code/mhd_wt/X93`; wait on the PID in `swarm/.state/X93.pid`). Then: light review (Opus,
  `rules/lean/STATEMENT_REFEREE_LIGHT.md`), edits, merge, freeze (the user's go for the three steps, 9 Dec), then X94
  = Astra proof lane on the frozen soundness statements (no further go needed). Measure its proving speed.
- **Rule (ORCH.md l. 92): a statement and its proof come from different lanes.** M169 broke it through my brief
  (recorded in LANES). Briefs never ask a lane to prove what it states; fit tests outside QS/ only.
- Weyl's lemma lane (S5's optional W): DROPPED by the user (9 Dec); `QS.N` assumes B C^∞, nothing needs it.
- **M171** reviewed FAITHFUL (no Lean edit; English E1-E3), MERGED e4d29b9, check PASS. Asked the user: freeze its 13
  rows (defs #2-5 needed by tomorrow's track M); A3 = state `hTop` as `QS.TopInputs` (careful) and freeze it as the
  top layer's target; X93 (Astra, checker kinds 5-6) as a proving-speed test. Worktree kept until the freeze.
- (history) **M170** (T1) and **M171** (T2) launched 12:48, Fable xhigh,
  cores 0-3 / 4-7, 5 GB each (the user: "give them 5GB each; tell them to say outright if they don't have enough
  memory"); worktrees `~/Code/mhd_wt/M170`, `M171` (`.venv` linked). Statuses in the worktrees (watcher blind):
  check `head -1 ~/Code/mhd_wt/M17*/swarm/M17*/NOTES.md`; a `MEMORY:` status goes to the user at once. At each end:
  careful referee (Opus) per `rules/lean/STATEMENT_REFEREE_CAREFUL.md`. M171's defs #2-5 need the user's freeze
  before tomorrow's track M.
- **M169** FROZEN (a06aa50; A4 (b) confirmed by the user). Worktree removed. 47 of 47 rows frozen; 5 sorry
  (N, TStar4, TCore, TCurve, TConstCurv).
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
- **Cores:** 0-15 free; 12-15 free; 16-19 the orchestrator's. Memory caps 5+5+6 GB.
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
- `lean/check.sh` checks the files on disk: a referee of a running lane needs a clean `git archive` export; a
  `--commit <sha>` option or a documented recipe (M169 referee).
- `swarm/sw`: `sw run` fails in a lane worktree (looks for `.venv` there; M168; workaround since M169: link
  `~/Code/mhd/.venv` into the worktree, excluded in `.git/info/exclude`); SW_MEM_GB takes whole numbers only; `sw changed <ID>` refuses without BRIEF.md; `sw run` runs only Python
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
- Next free IDs: M172 (Claude), X94 (Codex, reserved for the proof lane), X95, S6 (strategy agents), Q5 (checking agents).
