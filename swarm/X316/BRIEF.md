# Lean statement lane X316 · the bridges from the frozen companions to `QS.Rigidity`

**Rules:** `rules/lean/STATEMENT_LANE.md`, with the paths of `lean-pressure/README.md` (write in `lean-pressure/`
and `swarm/X316/`; `statements/X.md` there means `lean-pressure/statements/X.md`).

**Statements** (all careful): the new companion statements that, together with the frozen companions, give a proof
of the frozen theorem `QS.Rigidity` (45). Choosing them is the first part of the task; report the chosen split in
`result.md` before encoding.
- `QS.Rigidity`: [statements/Rigidity.md](../../lean-pressure/statements/Rigidity.md) (the source of truth) and the
  frozen Lean files in the [register](../../lean-pressure/STATEMENTS.md).
- The route: [X186's result](../X186/result.md), [its review](../X186/REVIEW.md) and `review/`; facts `df0ad718` and
  `cb833b77` (`swarm/sw facts show <id>`); [M273's cost map](../M273/cost_map.md), summary item 8, and
  [its review](../M273/REVIEW.md), verdict 9.
- The relation to `QS.PressureRigidity` and a hint for the proof writer: [M274's result](../M274/result.md) and
  [review](../M274/REVIEW.md).
- The frozen companions you may build on: [DEPENDENCIES.md](../../lean-pressure/DEPENDENCIES.md) and
  `lean-pressure/statements/` (41 in particular).
- The planner P1 is writing [rounds/R25/rigidity_formalization/plan.md](../../rounds/R25/rigidity_formalization/plan.md):
  the top-level split and a list of bridge statements. Read it when it appears; the orchestrator also writes to your
  `INBOX.md`. Where you disagree with it, say why.

**Decisions already taken:**
- The proof of `QS.Rigidity` need not use `QS.PressureRigidity` (the user, 19 Dec).
- `QS.PressureRigidity`, its witness, `QS.Rigidity` and every frozen register row stay unchanged.
- `statements/Rigidity.md` is the source of truth for `QS.Rigidity`, not the user's paper; $\mathbf B$ is nowhere zero.
- A fresh Opus careful reviewer reviews each new statement; the user freezes.

**Small proofs:** witnesses.

**Setup:** cores 12-15, memory 4 GB, worktree `~/Code/mhd_wt/X316`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
