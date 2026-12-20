# Lean proof lane M314 · geometric part of the unit-strength collar

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:** you are part (ii) of a pair with M315.
- Prove `unitStrengthCollar` (`QS/Proofs/FlatFrontierEstimates_witness.lean`, private, now `sorry`) from a given
  analytic solution of the problem behind fact [0eb11dc3](../../knowledge/graph/0eb11dc3.md) (M186's shells,
  [M186 review/shell.md](../M186/review/shell.md)): the joint family, period angles and reference coordinates, and
  `FlatCollar.Valid`. State the analytic solution you need as a definition (the interface for M315), prove the collar
  from it, and leave only M315's existence lemma open.
- Why the collars are open, and the proposed split: [M308 result](../M308/result.md), "Why the two collar lemmas stay
  open". The witness statements: [X317 result](../X317/result.md) §"Two geometric constructions" and
  [X317 REVIEW](../X317/REVIEW.md) (the witness verdicts and §4's construction checks).
- The witness statements are frozen; their proof files are not. Change only the private lemma's proof, and add helper
  modules.

**Decisions already taken:**
- The plan for `QS.Rigidity` and its build hygiene: [plan.md](../../rounds/R25/rigidity_formalization/plan.md) §§1, 5.
  Proof modules import statements, definitions and cheap helpers only, never `QS.Proofs.AngularRigidity`.
- The B4 split and its verdicts: [M280 result](../M280/result.md) and [its review](../M280/REVIEW.md). The statements
  as frozen: [X317 result](../X317/result.md) and [its careful review](../X317/REVIEW.md).
- Frozen files stay unchanged (`lean-pressure/STATEMENTS.md`). `native_decide` stays forbidden.
- No local clean build. Build only your own targets from the cache. Lane X315 works on 13 and 20, so leave those alone.
- You may use every frozen statement through its `X.proof`, proved or still `sorry`.
- Merged: B1–B3, B4.1a–d (M303), B4.2, B4.3 and the B4 assembly (M304), B4.4a (M308). Running: M305 (J1), M306 (J2),
  M307 (C), M310 (B4.5); X318 states B4.4b, B4.4c. The witness lanes: M312 and M313 (`circularVacuumCollar`), M314 and
  M315 (`unitStrengthCollar`).
- Each pair splits as [M308 result](../M308/result.md) proposes: (i) one analytic existence lemma, (ii) the geometric
  part that builds the band, charts, family and action from a given analytic solution. The (ii) lane owns the
  interface: within its first 30 minutes it commits the definition of the analytic solution it needs and the
  statement it will prove from it, and writes `interface at <commit>` in its STATUS line. The (i) lane merges that
  commit of the partner's branch (`git merge <commit>` in its own worktree; the worktrees share one repository) and
  proves existence for exactly that definition. Read the partner's NOTES at `~/Code/mhd_wt/<ID>/swarm/<ID>/NOTES.md`. The orchestrator writes to your `INBOX.md` when a neighbour's result matters to you.

**Small proofs:** this lane is the witness proof.

**Setup:** cores 6-7 (shared), memory 4 GB, worktree `~/Code/mhd_wt/M314`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
