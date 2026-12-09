# Lane M172: close the `pivot` gap in M152's and M155's Python checkers

**Rules:** `rules/LANE.md` (with `rules/COMMON.md`).

**The problem.** X93's referee found a soundness gap in the `pivot` step of both Python branch checkers,
`swarm/M152/check.py` (l. 978) and `swarm/M155/check.py` (l. 1572): a pivot transforms each nonzero hypothesis but
keeps its old inverse symbol, which is wrong when the unit is not 1 and that symbol is already pinned by an
equation. Read `swarm/X93/REVIEW.md`, "For other lanes", item 1: the gap, a counterexample both checkers accept
(`swarm/X93/review/pivot_demo.py`), a scan of all 23 stored certificates (`swarm/X93/review/pivot_scan.py`: none is
affected) and a proposed one-line fix. X93's Lean checker avoids the gap by giving each changed hypothesis a fresh
inverse (`lean/QS/Defs/CertBranch.lean`, now proved sound). The format and the negative controls:
`swarm/M152/FORMAT.md` (Steps; Negative controls), `swarm/M155/FORMAT_M155.md`.

**The task.** Close the gap in both checkers with the smallest correct change; the referee's guard is a candidate,
check it before you adopt it. Add the counterexample as a negative control that must FAIL, next to the existing
controls. Rerun all 23 certificates and all negative controls of both lanes; record the transcripts. Add a line to
each FORMAT file saying what the step now checks.

**Do not overengineer:** no refactoring, no new framework, no changes beyond the gap. If you think the change is
unnecessary (for instance because the gap cannot arise in the way these checkers are used), say so outright in
your status line and in `result.md`, with the reason, and do not make it.

**Where you write.** You edit files of the lanes M152 and M155, so you work in your own git worktree
`~/Code/mhd_wt/M172` (branch M172) and commit there with git; the orchestrator merges. Your notes and result go to
`swarm/M172/` in that worktree. Python through `swarm/sw run M172 …`.

**Setup:** cores 0-3, memory 2 GB (`SW_MEM_GB=2`), time limit 1 h from 16:40. No cluster.
