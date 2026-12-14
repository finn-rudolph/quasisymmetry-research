STATUS 05:41 | now: encoding the disk | since last: five English drafts, replayed transfers and checked equality witness | next: Lean definitions, statements and interface tests
Work in lean-pressure/ only plus swarm/X177/. The branch X177 starts from 3109ef4.
Use 06's signature for rank one, 07 near the entire orbit, and 08 on the actual unit-speed curve.
The zero-mixed binormal case needs a true slice and modified moments. 10 itself has the wrong drift for it.
In V center the disk on the minimizing graph before extracting jets (X157/bounded).

English drafts in lean-pressure/statements/. 14 has a new equality control with a sixth-order minimum.
check_witness.py and witness.txt are internal exact checks. The worktree has no .venv. Used the main checkout's
swarm/sw run X177 with the absolute path of the script and checked that the X157 inputs were identical.
Replayed controls, geometry, review/derive, vcheck, momcheck and lpole byte-for-byte. Use PYTHONPATH=$PWD/swarm/X157
for review/derive, since the wrapper prepends X177. Flow().allrows() gave lengths B 154, C 448, D 520.
The isolated pressure wrapper works. Git's worktree index is mounted read-only in the sandbox. Use approved git
add/commit with named paths and verify clean status. The wrapper's own git add hits that lock even on a clean tree.
