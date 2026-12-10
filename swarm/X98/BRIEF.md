# Lean statement lane X98: track K4 (the surfaces) and K2's germ statements

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Sources:** M176's sheet `swarm/M176/K4_sheet.md` (§2 the statements, §3 the node list, §4 cautions) and its
place-form proof `swarm/M176/b400eeac_place.md`, both read with their referee's corrections in `swarm/M176/REVIEW.md`
§2 (items 1-5) and §7; M174's germ notes `swarm/M174/result.md` §9; the graph nodes each sheet section names
(`swarm/sw facts show <id>`). Plan: `rounds/R19/formalization_plan/plan.md`, track K, items 2 and 4.

**Statements:**
- K2's germ statements (sheet 2.2 and 2.3, "Inputs"; REVIEW §7 item 1):
  - the germ object `IsGerm` (a new `QS/Defs/` file): **careful**;
  - `PlaceLeaf` (M176 Lemma L, `b400eeac_place.md` §3; sheet 2.2 with REVIEW §2 item 2): **careful**;
  - G1, the germ form of the frozen `QS.CurvePoleCells`, cell (ii) at least (`b400eeac_place.md` §4; REVIEW §2
    items 3, 4): light;
  - G2, the type-(ii) first coefficients (M176 Lemmas A and I, `b400eeac_place.md` §5, §6): light.
- K4 (sheet §2, all light): 2.1 Lemma T, 2.3 [b400eeac] in the form (N) uses, 2.4 [0d12eb98] l. 7-37, 2.5
  [a5f03b8f] and [e7997b82], 2.6 [1acb4528] at moving centre, 2.7 [0e11e0c0] (ii), (iii), 2.8 [5dc10038] in its weak
  form, 2.9 [0e11e0c0] (i) entry Lo, 2.10 the top node (P3), and a statement composing 2.10 from the others as K2's
  frozen `QS.TCurveOfLeaves` does for the curves.
- English text for the careful ones: one file for both is fine (precedent M169, M174). Lean names and file names are
  yours to choose; the sheet's names are suggestions, its signatures sketches, not compiled.

**Decisions already taken:**
- Frozen files (rows with a sha256 in `lean/STATEMENTS.md`) are imported, never edited; among them `QS/Defs/Places.lean`
  and K2's statements (M174), `TStarPrimes`, `TStarSystem`, X97's `TStarRows8` and `EightRowsAreFour` (M163's Theorem
  A, the input wherever R_4..R_7 enter), `QS.TCore`, and K3's statements (X95).
- The node list is the sheet's §3 with REVIEW §2, not `plan.md`'s K4 list.
- Guard of 2.3 and G1: `k.dl * k.hF ≠ 0`, the frozen `CurvePoleCells`' guard (REVIEW §2 item 3, its first option).
- The review tier is the user's choice (9 Dec): careful for `IsGerm` and `PlaceLeaf`, light for the rest.
- 2.3's proof is accepted in outline only (the transfer of cell (ii) to germs, REVIEW §1, item 5); state it anyway.
- Do not prove the statements, not even outside `QS/`. In `result.md`, say for each statement why you expect it to be
  true and what its proof lane must supply.
- Running beside you: referees, and possibly other statement lanes. None of you writes another's files.

**Small proofs:** the witnesses. The exact zero-constant orbit of M174's referee (`swarm/M174/REVIEW.md` §3) is a
witness for `IsGerm` and G2 (REVIEW §7 item 1).

**Setup:** cores 0-3, memory: your scope's cap of 4 GB, Lean included (a statement file checks in 1.2-1.6 GB;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X98` (branch X98), time limit 6 h from
the start your log gives. If 4 GB is not enough for a check you need, say so at once in your status line (`STATUS
HH:MM | MEMORY: <which check, how much> | ...`) and in result.md; never weaken a statement or skip a check to fit.
