STATUS 15:08 | now: X87 helix via PressureInput.rep_row | since last: checked shared requirements for 23, 26, 29 | next: specialize full-speed conic for 22 and 23
Working on the pressure project only. The assigned worktree branch is X264 (base de5c5a2).
The helix uses g = 1, all pairs absent, and the constants in X178 REVIEW item 2.
Use the generic table semantics for direct checks. For the conic the existing
Quartic.ConicInput bundles P5 as an assumption, so Full.lower cannot directly
prove sufficiency. Avoid the obstruction proof. No source gap identified.
