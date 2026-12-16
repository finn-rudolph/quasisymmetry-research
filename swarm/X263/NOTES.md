STATUS 16:45 | now: pole comparisons | since last: R30 and W4_31 pass, MEMORY: full quartic expected above 5 GB | next: quartic cluster request, local projection

Private branch X263 based on 27814b6. All 55 Proofs and 9 Lib modules traced.
No gap or frozen changes. Target builds only, 5 GB. Old source retained until
replacements pass. In particular do not merge this intermediate tree.
Read BRIEF.md and the lane rules. The controller's restart rules in AGENTS.md
apply to the orchestrator after compaction.

- First trial on the old X190 inputs proved R42 by field_simp and ring directly,
  without the high42 intermediate and its blocks. One such row took about 16 min.
- The new generators are lean-pressure/gen/rank_mixed_{rows,disk,orders,projection,face}.py.
  Lean builds the 4 whole row maps, 43 source coefficients, common cubic
  representatives, R32, R31 and all three e=d3=0 slice comparisons. The
  R30 check left derivatives inside sums. Retesting with map_add before
  substituting Df₂, and planning to request the full unsplit quartic on cluster.
- compare.py replays all 640 row terms, the X190 solves and the free M245 cubic
  curls, the old projection, Taylor, face and 3 matrix checks. Extended to also
  compare the 18 pole conclusions, rerun pending. REGISTER.md from register.py
  lists provisional hashes and the exact 56 superseded files.
- Scratch logs in lean-pressure/scratch. Use bash lean-pressure/scratch/build.sh
  <name> <targets...> for capped tests. next.sh assembles the pole tests and
  final.sh builds targeted roots and runs the prints in axioms.lean.txt.

R30 passed after moving the additive rules ahead of prescribing derivatives.
3aab0e3 adds the Df₃ substitution to W4_31, checked separately (146 s).
Request quartic at that revision. Keep inputs in its import closure stable
for the cluster run. See cluster/README.md. Continue arc changes in parallel.
