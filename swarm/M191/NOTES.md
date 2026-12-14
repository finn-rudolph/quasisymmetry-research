STATUS 01:22 | now: second factor of a_21, identity (19) and the leading determinant (21) | since last: comparator replay with all six kernels passes (also from preserved exports, byte-reproducible); module costs measured; check.sh PASS | next: (19)/(21) in Lean, result.md

(The status line of 3faa731 said 02:16 by mistake; it was about 01:00.)

# M191 notes

Target identity (X155/determinant.md §3, the first factor of the top coefficient a_21):
rows L M^3..L M^6 of the 4x4 fast block M_f (columns y,d,u,e) and the row L_f of (18).
Closed form derived here: det[L M^j]_{j=3..6} = (det M)^3 * B * Q(L)^2, Q = J x^2 - beta B z^2,
and with L_f: Q = 16 Delta B (beta B f^2 Shat^2 - J m^2). Checked in sympy (gen/first_factor.py, gen/sizes.py).

Files: lean-pressure/QS/Lib/AngularDetDefs.lean (definitions), AngularDetKrylov.lean (proofs, no sorry),
QS/Tests/AngularDetDirect.lean, AngularDetFactored.lean, AngularDetNegative.lean.
Scratch benchmarks (not built by the project): lean-pressure/scratch/M191_*.lean, copied to swarm/M191/bench/.
Replay: swarm/M191/replay/ (challenge source, comparator.json, export.sh, kernels.py).

Measurements (warm Mathlib, cores 8-11, 4 GB cap, /usr/bin/time around swarm/sw):
- direct R1: simp 825 ms, ring 96 ms, kernel 153 ms; wall 2.89 s; maxrss 1.07 GB
- direct R2: simp 948 ms, ring 158 ms, kernel 410 ms; wall 3.57 s; 1.11 GB
- direct R3: killed at 4 GB after 21.2 s (simp alone: 952 ms, 1.05 GB)
- shared R3: killed at 4 GB after 21.6 s; grind R3: killed at 4 GB after 30.2 s
- ring on the R3 right side alone: 47.3 s wall, 3.24 GB (ring 5.7 s, share 9.9 s, predefs 10.2 s, kernel 9.7 s)
- factored R1+R3: elaboration 43 ms, kernel 1.9 ms; wall 1.52 s; 1.02 GB
- modules (serial): clean 11.2 s for five; no-change 0.93 s; comment edit in the library: only it rebuilds, 1.6 s
- comparator --paranoid (no nested sandbox): 34.8 s, 2.27 GB peak (the export); from exports 27.0 s, 0.20 GB
- kernels on solution.export (37 MB, 8039 decls): 0.75-9.9 s, <= 191 MB each; con-* need --jobs=1 under ulimit -v
