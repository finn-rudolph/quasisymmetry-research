# M329 brief notes (brief writer, 21 Dec 05:30)

**Closest earlier work.**
- X313 ([route.md](../X313/route.md), "Concrete changes to the clock proof"): a file-by-file list of the edits to 25,
  24 and 26. Its REVIEW accepts the mathematics of 25E, 25C (also at one Taylor center), 26C and 26′, and the Lean
  reuse in outline only. Errors item 4: `Curve.reduce` forgets the input.
- M279, `result_1.md` item 6 (branch M279): a static estimate of retyping `Curve.rows`. It found about two dozen direct
  users and saw that the level-five readers fall in X313's cut. No census script was run.
- The planner ([plan](../../rounds/R25/X313_ending/plan.md) §2 NL2) listed what is still to write.

**What is new.** The per-declaration map; the three statements written down to the level of the frozen Defs and of
X325's drafts; ρ = 3/4 and the frequency filter in Lean's terms; a coexistence design with rebuild costs.

**First test.** Two parts, under an hour in total, local, on cores 6-7.
1. `brief/curve_uses.py` scans the import headers and sources of the closure of 25's and 26's proofs:
   - 1,953 modules; 605 of them downstream of `Curve`;
   - 65 direct uses of `rows`, `active` and `finite`, in 27 modules;
   - level five is read directly in three modules, all in X313's cut;
   - every other direct use goes through lemmas generic in r, or through three lemma families bounded by m ≤ 5,
     which X313 names.

   So the map is a bounded task: about 30 modules of direct edits plus the boundary of the cut.
2. `brief/Curve3Probe.lean` typechecks:
   - a `Curve3` beside `Curve`, built from 24 at r = 3, whose link to `d, J, s` holds by `rfl`;
   - a structure weaker than both, which both project to.

   It also found a point the problem did not mention. The old `Curve` is not stronger than a P5 curve in every
   field: its activity is through degree four, and a curve whose only active pairs are quartic has no P5
   counterpart. "Weaker structure beside `Curve`" therefore needs care in its activity field.

Commands, from `lean-pressure/` for the second:
`SW_CORES=6-7 swarm/sw run M329 swarm/M329/brief/curve_uses.py lean-pressure swarm/X313/price.txt > swarm/M329/brief/curve_uses.txt`;
`swarm/sw lean-pressure M329 lake env lean ../swarm/M329/brief/Curve3Probe.lean` (exit 0, no messages).

**Likely failure point.** The migration design rather than the map.
- About 600 lemmas are stated for `u : Curve`. Reusing one for a P5 curve means re-basing it, which edits its module
  and rebuilds its users. Those users include the heavy checks downstream of `Curve`: 49,076 s for an edit to `Curve`
  itself, with peaks up to 380 GiB.
- Unless M4 shows that Lake skips them, or D0 decouples them, a design that keeps the old proofs compiling must
  choose between one planned heavy rebuild and duplication.
- A second risk is level five reached through derived objects that a text scan misses. The census's use graph or a
  declaration-level query on the verified build would catch it before C1 builds.

**Recommendation.** Launch. It is the first step of the plan's critical path (NL2 → S2 → C1 → C2), and X325 waits for
NL2a.

Changes against the problem as given:
- "level five" is defined;
- NL2a must meet X325's drafts D1, D2 and 26C, and name each consumer;
- NL2a must choose the form of 25C (one Taylor center, or 20's subarc);
- the brief says that the link to `d, J, s` is automatic in a statement, which imports Defs only, and is a matter
  for the proof (shown by the probe);
- the activity point above;
- M4 and a declaration-level census query are options the lane may request;
- the user's decisions (coexistence on `swarm`, retirement at the end, `CompatibleOn`) are carried over.

No rule seemed wrong.
