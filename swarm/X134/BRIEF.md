# Lean proof lane X134: X118's stored certificates, kernel-checked (R20, D1 continued)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements:** X118's 250 frozen acceptance statements: for each basename `X` in `swarm/X118/statement_changes.tsv`,
`QS.X` in `lean/QS/Statements/X.lean`, proved as `QS.X.proof` in `lean/QS/Proofs/X.lean` by `decide +kernel` on the
frozen checkers in `QS/Defs/` (series: `QS/Defs/CertSeries.lean`, `checkSeries`). The proofs and data come from the
generators named in their headers and register rows (series: `lean/gen/stored_series.py`). Your task: every one of
the 250 proofs passes the kernel, so that the whole-project check passes and X118's work can be merged.

**Where they stand:**
- `swarm/X118/kernel_status.tsv` and `swarm/X118/result.md`: 128 pass locally, one passed on the cluster, 13 stopped
  at 4 GiB, 108 were never checked.
- `rounds/R20/JOBS.md`, rows X118/full_check3, full_check4 and timeout_measure (logs in
  `rounds/R20/cluster_out/X118_*`): 18 series proofs, `QS.Proofs.M152CurveIi{Alt2,Full}Series{De,R0Xi,...,R7H40}Accept`,
  fail with `(kernel) deterministic timeout` at the default heartbeat limit (about 3 min each). Without a limit,
  `M152CurveIiAlt2SeriesDeAccept` (257 kB of data) passes in 14:39 at 60 GB; `...R3H04Accept` (805 kB) needs more
  than 55 GB. Their siblings with 6.5 kB of data pass locally.
- Cluster job X118/full_check5 (32602112) runs the whole check at 4a48d78 with 10 builds side by side. The orchestrator
  writes its complete list of failures into your INBOX when it ends.

**What the user asked:** whether these proofs can be changed to build faster, or whether the large certificates make
the cost inherent. Find out, then act on it:
1. Measure first, on one or two of the failing proofs: where do the kernel's time and memory go (reading the data, the
   chart's speed and inputs, the series products and derivatives, the final comparison)? The workstation cannot run
   the heavy ones; ask for cluster runs (below).
2. Routes, your choice by the measurements: (a) a raised limit, `set_option maxHeartbeats N in` with a comment saying
   why (never `0`), built on the cluster; (b) work shared by the proofs of one chart (the roughly ten series of one
   chart each recompute its speed and inputs) proved once and reused; (c) one check split into several modules;
   (d) a faster computation with a kernel-checked proof that it agrees with the frozen checker. A change that cuts
   time or memory several times over is worth making; a marginal one is not.
3. Record the measurements and your choice, with reasons, in NOTES.md and result.md: the user will read the answer
   to their question there.

**Decisions already taken:**
- The 665 rows frozen on 10 Dec with the user's go (`lean/STATEMENTS.md`: X106's and X118's statements, data and
  defs) and every other frozen file are never edited. Proof files, generators, and new (unfrozen) data and helper
  modules are yours; new data gets register rows and the hash-pitfall lint. Kernel only: nothing from
  `lean/README.md`, Forbidden.
- Memory is not a design constraint (`lean/README.md`): a proof that needs 60 GB on the cluster is acceptable. Write
  `MEMORY: CLUSTER CHECK <commit>` with the module names and the memory you expect per module in your status line;
  the orchestrator runs it in a cluster worktree of your branch and copies the built files back (option (a)).
- The referee's recommendations at the freeze (`swarm/ORCH/WORKING_MEM.md`, X118): the vertex wording "13 relations,
  12 distinct" at the next regeneration of those statements; the C1 derivative rows (E1b) are for the lane that
  proves [fa81b4a3], not for you.
- No other lane is running. Several lanes wait for your result (K2b `CurveNoPoleI`-`III`, N = 0
  `NineRowsGenericFibre`, X112's three D1 lemmas): getting all 250 checked comes before polish.

**Small proofs:** the proofs are generated; the task is to make them pass.

**Setup:** cores 0-3, memory: your scope's cap of 6 GB, Lean included (`swarm/sw lean` sets Lean's threads from your
share), worktree `~/Code/mhd_wt/X134` (branch X134: X118's branch with swarm merged in, 720f75b; about 130 of X118's
data and proof modules are not built here; the cluster's `lean_X118` has X118's data modules built at 4a48d78), time
limit 4 h from the start your log gives.
