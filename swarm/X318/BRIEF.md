# Lean statement lane X318 · B4.4b and B4.4c, the finite-order join at zero and at nonzero pairing

**Rules:** `rules/lean/STATEMENT_LANE.md`, with the paths of `lean-pressure/README.md` (write in `lean-pressure/`
and `swarm/X318/`; `statements/X.md` there means `lean-pressure/statements/X.md`).

**Statements** (all careful): the companions B4.4b (zero pairing) and B4.4c (nonzero pairing) of the frozen
`QS.FiniteOrderFrontier` (B4.4), and an assembly statement if the split needs one. Together with the frozen
`QS.FiniteOrderCommonLine` (B4.4a) they must give B4.4. Also the sub-statements the B4.4c proof needs, as companions:
Proposition A in 34's form, Proposition B (fixed modes), and the `Inputs` constructor at an isodynamic join (A4).
- B4.4 and B4.4a as frozen: the [register](../../lean-pressure/STATEMENTS.md),
  [statements/FiniteOrderFrontier.md](../../lean-pressure/statements/FiniteOrderFrontier.md),
  [statements/FiniteOrderCommonLine.md](../../lean-pressure/statements/FiniteOrderCommonLine.md),
  [X317 result](../X317/result.md) and [REVIEW](../X317/REVIEW.md).
- The split and the proofs: [M280 proofs/B4.4.md](../M280/proofs/B4.4.md) and [M280 REVIEW](../M280/REVIEW.md);
  M181 and M186 ([f78b2eda](../../knowledge/graph/f78b2eda.md)).
- The step list for Proposition A in 34's form and the zero-pairing appendix: [M287 proof.md](../M287/proof.md),
  [result](../M287/result.md) and [REVIEW](../M287/REVIEW.md) (Important 2–3: the orbit at t₀ via
  `IsFamilyTranslation`; A4 and Proposition B are outside M287's estimate).
- 34 as formalized (`ZeroJoin*`), and its frozen statement in the register; [DEPENDENCIES.md](../../lean-pressure/DEPENDENCIES.md).

**Decisions already taken:**
- Every frozen register row stays unchanged. Where a frozen statement looks wrong, report it; do not work around it.
- A fresh Opus careful reviewer reviews each new statement; the orchestrator freezes on FAITHFUL. Opus proof writers
  follow. Proof writers M303–M308 are proving the frozen B4 companions now; M298 (research) looks for a continuation
  estimate at zero pairing that might change B4.4b or B4.4c, and the orchestrator writes to your `INBOX.md` if it does.
- No local clean build: build only your own targets from the cache.

**Small proofs:** witnesses.

**Setup:** cores 10-11, memory 4 GB, worktree `~/Code/mhd_wt/X318`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
