# Lean proof lane X338 · retire the old route, 44 and three witnesses

**Rules:** `rules/lean/PROOF_LANE.md`, with the paths of `lean-pressure/README.md`.

**Start.** Merge the local branch `int-RX` into your branch first (`git merge int-RX`; in `rounds/R25/JOBS.md` keep
your side). It holds `swarm` with X337 (29′ and 30 on X313's shorter ending), M332, X336, X326 and X327. The
orchestrator checks that tree on the cluster while you work. `swarm` gets your result only after a cluster check.

**Goal.** `QS.Rigidity` is the only top theorem, on the shorter ending, and the package holds nothing that only
retired statements needed. A reader should not notice that there was an older route. Readability counts as much as size.

**What the user decided (21 Dec).** These are frozen rows; this is the go to retire them:

| Retired | Lean | Replaced by |
|---|---|---|
| 23, 25, 26, 29 and their witnesses | `QuarticRigidity`, `ClockCurveExclusion`, `CubicFirstExclusion`, `PressureP6Rigidity` | X313's ending, 29′ |
| the Lean witnesses of 20, 21, 22 | `Particular{Algebraicity,Places,Conics}_witness` | their English witnesses, which stay |
| 44 and all that only it needs | `PressureRigidity`; 43 `ForceFreeProfile` and its witness | `QS.Rigidity` |

20, 21, 22 themselves, 41 and its two witnesses, and 29′'s witness stay. No other frozen statement changes.

**Tasks**
1. **Modules.** Delete each module that no remaining root reaches. Roots: the proofs of all remaining statements, and
   the tests worth keeping. A static count on `int-RX` gives 200 unreached modules besides the 40 in `QS/Tests`
   (86 Proofs, 61 Lib, 41 Data, 12 Statements). About 40 of them were unreached before; look at why each is there
   before deleting it (a check, a generator or a test may use it). Trim or delete tests of retired statements.
   If the statement file of 43 still carries a definition that `QS.Rigidity` uses, keep the definition in a fitting place.
2. **What served them.** Generators, certificates, check cases and entries of `check.py`, `interfaces.py` and
   `cert/` that serve only deleted modules. The remaining generators must still replay byte for byte.
3. **Texts.** `STATEMENTS.md`: remove the rows and add one short table of retired statements (number, name, last
   commit with its Lean proof, replaced by). Don't renumber. Remove the retired English statements, after moving into
   the surviving ones what they refer to (26′ and 29′ cite the witnesses of 26 and 29; X337's review names the example
   in `QS/Tests/DefiniteCircleInterfaces.lean` and the account of 30). Update `DEPENDENCIES.md`, `CALCULATIONS.md`
   and the pressure guide: the build of the top theorem alone is `QS.Proofs.Rigidity QS.Proofs.Rigidity_witness`,
   with new module counts. Leave its build time marked open; the clean build measures it.
4. **Last, as a separate commit: the Jacobian cutoff.** Apply `swarm/X328/cluster/jac.patch` to
   `QS/Lib/PressureInputShape.lean` and refresh the headers and register digests of the eight tables that embed
   its hash (`swarm/M332/REVIEW.md`, replay issue 1).

**Limits.** This is a deletion, not a new cleanup. Don't rewrite surviving proofs, and don't search for unused
declarations inside surviving modules. If the retirement makes a clear simplification possible (for example the level 4
case in `Curve`, or `swarm/X334/REVIEW.md`, Simplifications 1), describe it in result.md and leave it.

**Check.** Locally: every import resolves, steps 1 and 2 of `check.py` pass, the generators replay, and the light
modules you changed build. List the surviving modules whose source changed and what they force to rebuild, before and
after the cutoff. The orchestrator runs the cluster checks: a cached one of all remaining proofs and tests, then a
clean build. Write `URGENT: ready for the cluster at <commit>` in your status line when the tree is complete, stay
until the cached check has started without import errors, then end.

**Setup:** Astra xhigh, cores 4-5, memory 4 GB, worktree `~/Code/mhd_wt/X338`, time limit 4 h from the start in
`rounds/R25/LANES.md`. No other lane is running.
