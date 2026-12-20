# Lean proof lane X322 · the core of B4.5's fixed modes (E2b, (25))

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.FlatFixed.body` (`QS/Proofs/FlatFrontierFixed.lean`, a named `sorry` lemma of M321): (25) of
  [M280 proofs/B4.5_E2b.md](../M280/proofs/B4.5_E2b.md) §0 for one mode. It is the only open obligation of E2b.
  M321 asks that someone check it says what (25) says: do that first, and report a GAP if it does not.
- What it needs, from M321's [result](../M321/result.md): cases (i)–(iii) of B4.5_E2b §§1–4; the rows R ((4), (5)
  with (15), (6) with (16)) in the fixed-mode class, which have no Lean statement yet; S.2–S.5, S.7, O.3 and O.4;
  the jet identities of §4 Step 3. M321's unused helpers are in `QS/Proofs/FlatFrontierFixedCases.lean`.
- Sources: [M280 proofs/B4.5.md](../M280/proofs/B4.5.md), [B4.5_E2b.md](../M280/proofs/B4.5_E2b.md),
  [B4.5_O4.md](../M280/proofs/B4.5_O4.md), [B4.5_expansions.md](../M280/proofs/B4.5_expansions.md);
  [M280 REVIEW](../M280/REVIEW.md); the rows in [M288 rows_identities.md](../M288/rows_identities.md) and
  [its review](../M288/REVIEW.md); M310's proved R files (`QS/Proofs/FlatFrontierRows*.lean`).
- X321 (high modes, Astra persistent, `~/Code/mhd_wt/X321`) owns G, S and O.1–O.3. Their statements are shared at
  commit 83cad28 of branch X321 and X321's STATUS line reports later ones. Merge those commits rather than proving
  them again. O.4 and the fixed-mode rows are yours. Read X321's NOTES at `~/Code/mhd_wt/X321/swarm/X321/NOTES.md`.

**Decisions already taken:**
- The plan for `QS.Rigidity` and its build hygiene: [plan.md](../../rounds/R25/rigidity_formalization/plan.md) §§1, 5.
  Proof modules import statements, definitions and cheap helpers only, never `QS.Proofs.AngularRigidity`.
- Frozen files stay unchanged (`lean-pressure/STATEMENTS.md`). `native_decide` stays forbidden.
- No local clean build. Build only your own targets from the cache. Lane X315 works on 13 and 20, so leave those alone.
- You may use every frozen statement through its `X.proof`, proved or still `sorry`.
- Cauchy–Kovalevskaya lives in `QS/Lib/` (the user): `QS.CauchyKovalevskaya` (X320's statement) is proved by M312
  except `QS.CK.quasilinearLocal`; `QS.CK.normalCoordinates` is proved (M315). Both are merged.
- Merged today: B4 up to named lemmas (M303–M310, M316), J2 up to three lemmas (M306), M313's `circularVacuumCollar`.
  B4.4c up to Proposition A (M317), B4.5's product chart (M319), E2b up to `FlatFixed.body` (M321). Running: M314 (`unitStrengthCollar`), M318 (B4.4b, Proposition B), X321 (B4.5's high modes), M322,
  M323 (J2's three lemmas), M324 (local CK), M325 (pairing-one witness), M326 (Proposition A's tests) and X322. The orchestrator writes to your `INBOX.md` when a neighbour's result
  matters to you.

**Small proofs:** none.

**Setup:** cores 4-5 (shared), memory 4 GB, worktree `~/Code/mhd_wt/X322`, time limit 5 h from the start in
`rounds/R25/LANES.md`.
