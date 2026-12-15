STATUS 20:42 | now: measuring reduced degree-four expressions | since last: row31_reduced and row_jets proved, 14 uses only free identities from 12 | next: close R42 and R43
Worktree X190, 4 GB, cores 4-5, deadline 01:38 EST Dec 15. No inbox file at first update.
Checked with LEAN_NUM_THREADS=1 SW_MEM_GB=4 swarm/sw lean-pressure X190 lake lean scratch/X190.lean.
RankMixedLowSlice originally imported RankSliceJets. Moved the declarations preceding row_jets unchanged to
RankMixedFourSliceJets and publicly imported them in both files. The old signatures of the helpers for 14
are preserved as specializations to disk.2, using the abbreviation ConstantEquations for the long shared conclusion.
The axiom report for row31_reduced, row_jets, row21_eq_free, rigidity_of_free and noMovingArc_of_free has
only propext, Classical.choice and Quot.sound. The full 14 still needs row4_reduced and formal_moving_arc.
M245 left stage4.json and proved RankRowsCoeff4. Try normalizing each solve in L modulo K/K = 1, with
Df2 and Df3 substituted before computing the fourth-degree rows.
