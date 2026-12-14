STATUS 02:16 | now: measuring clean/incremental module cost and independent replay | since last: library QS/Lib/AngularDetKrylov proved (no sorry); direct, shared, factored routes compared at R1-R3; direct and shared R3 killed at 4 GB | next: replay with the external kernels, result.md

# M191 notes

Target identity (X155/determinant.md §3, the first factor of the top coefficient a_21):
rows L M^3..L M^6 of the 4x4 fast block M_f (columns y,d,u,e) and the row L_f of (18).
Closed form derived here: det[L M^j]_{j=3..6} = (det M)^3 * B * Q(L)^2, Q = J x^2 - beta B z^2,
and with L_f: Q = 16 Delta B (beta B f^2 Shat^2 - J m^2). Checked in sympy (gen/first_factor.py, gen/sizes.py).

Files: lean-pressure/QS/Lib/AngularDetKrylov.lean (library, all proved),
QS/Tests/AngularDetDirect.lean, AngularDetFactored.lean, AngularDetNegative.lean.
Scratch benchmarks (not built by the project): lean-pressure/scratch/M191_*.lean, copied to swarm/M191/bench/.

Measurements so far (lake lean with -Dprofiler=true, warm Mathlib, cores 8-11, 4 GB cap, /usr/bin/time on sw):
- direct R1: simp 825 ms, ring 96 ms, kernel 153 ms; wall 2.89 s; maxrss 1.07 GB
- direct R2: simp 948 ms, ring 158 ms, kernel 410 ms; wall 3.57 s; 1.11 GB
- direct R3: killed at 4 GB after 21.2 s (simp alone: 952 ms, 1.05 GB; so ring blows up)
- shared R3 (rows via the row lemmas, one ring on the det): killed at 4 GB after 21.6 s
- factored R1+R3: elaboration 43 ms, kernel 1.9 ms; wall 1.52 s; 1.02 GB
