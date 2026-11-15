# M18 NOTES (vacuum class (b), stage 10 on the rank-two stratum U: exact / structural route)

Status (14 Nov, start): read README, MISSION, referee sections M16/X3/X7/X10, report sec:round3, X12 NOTES.
Round 1: stellarator-symmetric (involution-invariant) reduction of M16's witness system: exact mod-p counts.

## Setting
Witness system (M16, accepted): Lap chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1. Levels chi_k -> k,
u_{k-1} -> k; stage L = levels <= L. Tools: import swarm/M16/vj.py (exact mod p Stage/Jacobian).

## Observations (by hand, to be checked)
- Stellarator symmetry I = rotation by pi about a line l: chi o I = -chi, I_* u = -u (u = e/W, e = grad F x grad G,
  F even, G odd, W even). So at points of l: G = B.grad F = 0. Points of the symmetry line are NOT in
  U = {dF^dG != 0, G != 0}; they lie in {G = 0} (dF in the +1, dG in the -1 eigenspace, so dF^dG != 0 generically).
- Logical gap: a finite-stage statement at points of l gives S_u = 0 (to some order) only ON l; it does not by
  itself give u Killing on an open set. Needs either an all-orders statement or nonexistence of invariant jets.
