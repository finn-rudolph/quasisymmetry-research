# Lean statement lane X317 · the companions of the bridge B4 IsodynamicContinuation

**Rules:** `rules/lean/STATEMENT_LANE.md`, with the paths of `lean-pressure/README.md` (write in `lean-pressure/`
and `swarm/X317/`; `statements/X.md` there means `lean-pressure/statements/X.md`).

**Statements** (all careful): the companions B4.1a–d, B4.2, B4.3, B4.4 and B4.5 of the frozen bridge
`QS.IsodynamicContinuation` (B4), and an assembly statement if the split needs one. Together with the frozen
companions they must give B4.
- B4: [statements/IsodynamicContinuation.md](../../lean-pressure/statements/IsodynamicContinuation.md) and its frozen Lean
  file in the [register](../../lean-pressure/STATEMENTS.md); [fact cb833b77](../../knowledge/graph/cb833b77.md).
- The split and its proofs: [M280's split](../M280/split.md), [result](../M280/result.md) and [proofs/](../M280/proofs/).
  M280's Opus referee is running now. Its `swarm/M280/REVIEW.md` decides which parts are accepted, so read it when it
  appears; the orchestrator also writes to your `INBOX.md`.
- The accepted route: [X186 proof](../X186/proof.md), [result](../X186/result.md), [REVIEW](../X186/REVIEW.md); M181 and
  M186 for the finite-order join ([f78b2eda](../../knowledge/graph/f78b2eda.md)).
- The plan: [plan.md](../../rounds/R25/rigidity_formalization/plan.md) §§4–5, and [X316's result](../X316/result.md) and
  [review](../X316/REVIEW.md), "Graph and other lanes", for B4's reading. The frozen companions you may build on:
  [DEPENDENCIES.md](../../lean-pressure/DEPENDENCIES.md), in particular 01, 02 and 31–35.

**Decisions already taken:**
- Every frozen register row stays unchanged, B4 included. Where B4 as frozen looks wrong, report it; do not work
  around it.
- Statements that M280's referee leaves unaccepted (for example parts resting on `proofs/B4.5_shear.md`, which lane M286
  checks) may still be written, marked as such in `result.md`.
- A fresh Opus careful reviewer reviews each new statement; the orchestrator freezes on FAITHFUL. Opus proof writers
  follow.
- No local clean build: build only your own targets from the cache (X316 result, Checks).

**Small proofs:** witnesses.

**Setup:** cores 2-3, memory 4 GB, worktree `~/Code/mhd_wt/X317`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
