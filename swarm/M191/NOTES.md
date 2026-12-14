STATUS 01:27 | now: done, result.md written | since last: second factor (19), (21) and flux order 4n proved; ladder L1-L3 measured; replay of 4 theorems with all six kernels; check.sh PASS on 5fd23d5 | next: nothing (lane complete)

(The status line of 3faa731 said 02:16 by mistake; it was about 01:00.)

# M191 notes

Result: `result.md`. Everything is proved (no sorry), three standard axioms only.

Target identity (X155/determinant.md §3, the first factor of the top coefficient a_21):
rows L M^3..L M^6 of the 4x4 fast block M_f (columns y,d,u,e) and the row L_f of (18).
Closed form: det[L M^(s+i)] = B Q^2 (-B Delta)^s, Q = J x^2 - beta B z^2; at (18) the first factor is
-256 B^6 Delta^5 (beta B f^2 Shat^2 - J m^2)^2. Checked in sympy (gen/) and against X155 check_det jets.

Files: lean-pressure/QS/Lib/AngularDet{Defs,Krylov,Second,Order}.lean, QS/Tests/AngularDet{Direct,Factored,Negative}.lean.
Benchmarks: bench/ (copies of lean-pressure/scratch/M191_*.lean; modules.sh). Replay: replay/ (challenge, comparator.json,
export.sh, kernels.py, lint_literals.py). Exports preserved in lean-pressure/scratch/M191_replay{,2,_v2} (not in git).

To continue: the follow-ups in result.md §5 (uncensored direct R3 at 12 GB; atoms-then-instantiate rule on an M190 row;
a Lean replay of one check_det 8x8 jet).
