# Lean proof lane X315 · build speed of the pressure proof: 13's generated data and 20's interface

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:** none new. The proofs of the frozen companions
[13 TransverseKernelRigidity](../../lean-pressure/statements/TransverseKernelRigidity.md) and
[20 ParticularAlgebraicity](../../lean-pressure/statements/ParticularAlgebraicity.md), and of everything that imports
them, must stay complete with the standard axioms. Change only files that are not frozen (`lean-pressure/STATEMENTS.md`):
generated definitions and data, their generators in `gen/`, proofs and imports.

**Sources:**
- [M273 result](../M273/result.md) and [cost map](../M273/cost_map.md): §4.1 (20 needs only the definitions of
  13's chain), §5 (mechanisms), §7 (targets for this lane, in order), and the per-module tables
  [modules.tsv](../M273/modules.tsv) and [companions.tsv](../M273/companions.tsv).
- [M273 review](../M273/REVIEW.md): Verdicts 2, 4 and 5, "Important", and Next steps 1–2 (the small split and the
  dependency split).
- [CALCULATIONS.md](../../lean-pressure/CALCULATIONS.md) for 13's generated families and their generators.
- [X309](../X309/result.md) for an earlier speedup of one check in 13 and 20 (its reuse accepted in
  [X271's review](../X271/REVIEW.md)).

**Order of work** (the user, 20 Dec, from M273's §7 and its referee):
1. The experiment of §7 item 1 on `TransverseInvRawTangent`: where its typeclass time sits (definitions or
   proofs), and whether a term shape removes it.
2. The definition/proof split of 13's chain so that 20 no longer waits on the chain's proofs (§7 item 2, review
   Next step 1).
3. If 1 shows a generator change pays: apply it to 13's generated families, measured family by family.

Item 1 alone is a result. Measure every change on the same target as its baseline (README, Large calculations).

**Decisions already taken:**
- R25 aims at a conceptually simpler proof and a faster, lighter build; line counts do not matter. Calculations go
  in `QS/Data/`, applications in `QS/Proofs/` ([aim](../../rounds/R25/aim.md)).
- `QS.PressureRigidity`, its witness and `QS.Rigidity` are frozen, as is every row frozen in the register.
- No local clean build of `lean-pressure`. Heavy modules (13's data take 6–12 GB) build on the cluster, from the
  verified cache `run-33707756-0` read only, as M273 did ([its job](../M273/cluster/README.md)). Write cluster
  requests as `rules/LANE.md` says; the orchestrator submits them. Above a few hundred GB or about a day needs the
  user.
- Lane X313 (route 19 → 30, under review) may later remove modules of 23 and 25; leave 21, 23 and 25 alone here.

**Small proofs:** none.

**Setup:** cores 0-3, memory 3 GB, worktree `~/Code/mhd_wt/X315`, time limit 5 h from the start in
`rounds/R25/LANES.md`; a pause for the cluster does not count.
