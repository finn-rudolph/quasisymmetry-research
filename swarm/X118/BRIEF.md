# Lean data lane X118: the stored certificates, continued from X106 (R20, D1)

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**What this lane continues:** X106 (D1) put the stored certificates (M152, M155, M160/M165, M164) into the Lean
formats: 245 acceptance statements, 410 data modules, 3 definitions modules, generators `lean/gen/stored_*.py`, all
`draft X106` in `lean/STATEMENTS.md`. It ended at its context limit. Its brief `swarm/X106/BRIEF.md`, result
`swarm/X106/result.md`, notes, catalogue `swarm/X106/kernel_status.txt`, cluster notes `swarm/X106/cluster/README.md`.
Your branch X118 starts from X106's branch with the current swarm merged in. The light review
`swarm/X106/REVIEW.md` found most families FAITHFUL and some not; its section "Exact edits" gives E1-E8.

**Your task:** apply the review's edits as the user decided (below), regenerate what they touch, and kernel-check
the changed statements; then, as time allows, the acceptances not yet checked (`kernel_status.txt`).

**Decisions already taken** (the user, 10 Dec, the referee's four recommendations):
1. C1 rows 0, 3, 6: tie them to the frozen X91 seeds at dl = 1 (E1; the referee's probe `swarm/X106/review/e1_probe.lean`
   passed in 14 s and 1.7 GB).
2. M165 vertices V1-V4: keep the 13 kernel-meaningful relations now, drop the seven vacuous ones, state the claim as
   13 relations, and make the generator refuse vacuous identities (E2); the layer extraction in Lean comes later.
3. M148 Prop 3 static charts: store the target homogenized for the chart's weights and use the frozen branch checker
   with the target at the root where the homogenized target exists; elsewhere keep the bespoke replay and state a
   soundness lemma for "target installed after normalization".
4. The Lean ties between certificates: E3 (the conic identity on the census rows), E4 and E5 (M164 steps) now; E7
   (C2 lifts to the five corrected C3 generators) before anything uses C3 for [fa81b4a3]: do it in this lane if time
   allows. E6 and E8 (graph ids in docstrings) as the review says.
- A changed statement is re-reviewed (light) after you end; say in result.md exactly which statements and data
  changed and why.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from the generators, recording source sha256s;
  lint for the hash pitfall. No identity that holds for any data.
- Memory: the worktree's build includes the compiled files of X106's largest replays as built on the cluster (the
  user, 10 Dec): do not rebuild those locally. A check that needs more than your share: `MEMORY:` in your status
  line; more than about 8 GB: `MEMORY: CLUSTER CHECK <commit>` with the module names, and it runs on the cluster.
  Memory is not a design constraint (`lean/README.md`).
- Never edit a frozen file. Running beside you, each in its own worktree: X112 (the threefolds), X116 (research, cell
  (ii) for germs), X117 (the regular leaves' lemmas). None of you writes another's files.

**Small proofs:** acceptance proofs by kernel reduction, as X106's.

**Setup:** cores 8-11, memory: your scope's cap of 4 GB, Lean included, worktree `~/Code/mhd_wt/X118` (branch X118),
time limit 4 h from the start your log gives.
