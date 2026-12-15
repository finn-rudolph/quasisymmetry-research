STATUS 22:03 | now: done, pressure check PASS | since last: 14 has only formal_moving_arc open, all three assigned proofs clean | next: orchestrator integration
Worktree X190, 4 GB, cores 4-5, deadline 01:38 EST Dec 15. No inbox file at first update.
Checked with LEAN_NUM_THREADS=1 SW_MEM_GB=4 swarm/sw lean-pressure X190 lake lean scratch/X190.lean.
RankMixedLowSlice originally imported RankSliceJets. Moved the declarations preceding row_jets unchanged to
RankMixedFourSliceJets and publicly imported them in both files. The old signatures of the helpers for 14
are preserved as specializations to disk.2, using the abbreviation ConstantEquations for the long shared conclusion.
The axiom report for row31_reduced, row_jets, row21_eq_free, rigidity_of_free and noMovingArc_of_free has
only propext, Classical.choice and Quot.sound. The full 14 still needs row4_reduced and formal_moving_arc.
M245 left stage4.json and proved RankRowsCoeff4. Try normalizing each solve in L modulo K/K = 1, with
Df2 and Df3 substituted before computing the fourth-degree rows.

21:12 EST, no inbox. The fourth-degree rows are proved on 936e046. See audit.lean.txt and axioms.txt.
The existing formal_moving_arc is still open. Waiting in the serialized full pressure check (log in
lean-pressure/scratch/pressure.log). The last successful builds of the thirteen degree-four modules took
about 13 minutes summed, with one Lean thread in the 4 GiB scope. No cluster work needed.
Run swarm/sw run X190 swarm/X190/emit.py --check for the reproducibility check. Coefficients are reduced
after each solve, including the Df₂ and Df₃ prescriptions. Rep.deriv is the key to differentiating the reduced
expressions. Collect R42 first in symbols for the coefficients and their derivatives, then split off the
high part. The 500-term result is elaborated as 20 blocks of 25 to fit.
The sandbox blocks the index write in swarm/sw sync X190. Commit named files directly, then sync and
verify a clean worktree.

22:03 EST, no inbox. Full pressure check passed with 16,169 declarations audited, including all
three assigned lemmas. The only unfinished dependency of 14 is formal_moving_arc. The check reached
the 4 GiB scope limit without an OOM kill. See check.txt and result.md. The scratch reproduction of
M245's slice helper also matches. All X190 runs finished.
