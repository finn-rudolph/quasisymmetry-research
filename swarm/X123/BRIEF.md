# Lean proof lane X123: the hierarchy's two lemmas (R20, H2 continued)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements:** X103 (merged) proved `ChartIdentities` and `BridgeOfHierarchy`, and reduced the frozen `Hierarchy`
(and through it `Bridge`, `QZero` and `N`) to two named `sorry` lemmas in `QS/Proofs/HierarchyCoefficients.lean`:
`QS.Hierarchy.ResidualSeries.cubic_rows` (W11, H03, H12) and `QS.Hierarchy.ResidualSeries.quartic_rows` (W12, H04,
H13, H22). Your task is to prove them. What each needs: `swarm/X103/result.md`; the proof referee's verdict (both exact,
plausibly true, smaller), the source route and the alternatives: `swarm/X103/REVIEW.md` §3.

**The natural-language proof:** the sources X103's result and REVIEW name (direction (13) for the seven coefficients;
the potential coefficients and the eliminations; the rows' generation from `swarm/X73/brief/res_L45.json`; M145 §5,
(16), Lemma H″ as the route for H04 and H13 that avoids c₅*). Which route is cheaper is your choice (REVIEW §3 item 2).
You may use every frozen statement through its `X.proof`, and every merged lemma and data module (X103's chart and jet
data among them).

**Decisions already taken:**
- The named lemmas are not frozen: you may restate one (smaller, exact) or split it, and say so in result.md. Never
  edit a frozen file; if a statement is false as frozen, report it (`URGENT:`). A step you cannot close stays a named
  `sorry` lemma with its exact statement and source, for a proof referee.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256; lint it for the hash pitfall. A checked identity must not hold for any data.
- Large checks: X103's `ChartRowH04Division` needed 10.5 GB and was built on the cluster; the worktree's build has its
  compiled files: do not rebuild it locally. A check that needs more than about 8 GB runs on the cluster: write
  `MEMORY: CLUSTER CHECK <commit>` with the module names in your status line. Memory is not a design constraint
  (`lean/README.md`).
- Running beside you, each in its own worktree: X118 (the stored certificates), X121 (the surfaces' five lemmas),
  X122 (`GermCellII`), and X112's proof referee (an Opus agent, on your cores). None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 12-15, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X123` (branch X123), time limit 4 h
from the start your log gives.
