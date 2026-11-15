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

## R1 results (exact mod p = 67108859; scripts in swarm/M18, logs in runs/)
- inv_counts.py (CLAIM, exact ranks at random invariant data, two seeds): involution-invariant (stellarator-
  symmetric, I = rot(pi) about x-axis, chi odd, u anti-invariant) symbol kernels 3,4,4,5,5,6,6,7,7,8,8 (L=1..11),
  genuine conditions 0,0,0,0,2,2,6,6,12,12,20, transfer ranks (L=4..11) 0,2,2,3,3,4,4,5, junk 3 per level for
  L>=5, residual gauge 3 (rotation about the axis, 2 scalings). Count: invariant stage 10 = 12 conditions on a
  13-dim quotient (1 spare: NOT overdetermined), stage 11 = 20 on 9 (overdetermined by 11). Generic system
  reproduced (M16). => the stellarator reduction does not make stage 10 decisive; it moves the decision to
  stage 11 at symmetry points, which are in {G = 0}, outside U anyway.
- phi_lemma.py: LEMMA 1 (theorem.md): the genuine level-L conditions on Z_{L-1} are exactly the degree-(L-4)
  coefficients of Phi = Delta(u.grad F) (F = |grad chi|^2). Stage 10 = [Delta(u.grad F)]_6 = 0 on Z_9: a cubic
  polynomial map of the stage-9 jet, no projector, no level-10 unknowns. Proof complete (uses X12's symbol lemma
  + integer rank check at B0 = e_z for L <= 10). Transfer T_L read off from Phi (Remark 2).
