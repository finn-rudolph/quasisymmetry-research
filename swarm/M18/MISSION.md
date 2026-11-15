# M18: vacuum class (b) at stage 10 on the rank-two stratum: an exact, structural route

Claude lane. Protocol: `swarm/README.md` (all sections), ID M18, cores 14-15 (`swarm/sw run M18 ...`).

## Why and what is known

Read `swarm/ORCH/referee_round3.md` sections M16, X3, X7, X10 and `reports/quasisymmetry.tex` Section `sec:round3`.

- Vacuum class (b) locally: Lap chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1 (M16). By X10 + X7 (refereed),
  an analytic vacuum QS field with nested tori and |B| varying has jets on the rank-two stratum
  U = {dF ^ dG != 0, G != 0} (F = |B|^2, G = B.grad F) on an open dense set, and on U a magnetic symmetry forces u
  Killing. So "no non-symmetric stage-N jet on U for some N" would prove that no such vacuum field exists.
- M16's count: stage 10 = 28 conditions on a 23-dim quotient (overdetermined by 5); the only known coincidence locus
  on U is the symmetric one. X3 certified a real non-symmetric stage-9 jet on U (so stage 9 is not the end) and
  gave the correct affine cutoff (levels >= h enter affinely at stage L iff 2h > L + 1), a complete affine elimination,
  and a stage-2 normal form on G0 != 0 with seven parameters. X3's numerical stage-10 searches stalled and drifted
  to the rank-one boundary (X7 audit).
- **X12 (Codex, running) does the numerical stage-10 search on U.** Do not duplicate it: read its NOTES and bulletin
  lines; use its findings.

## Task: find an exact or structural route to decide stage 10 on U

Suggested directions (choose, combine, replace):
1. **Discrete-symmetry reduction.** QA/QH stellarators are stellarator-symmetric: an involution (a rotation by pi
   about a line, reversing B appropriately) fixes a line through the plasma. At a point on that line the jet is
   invariant under the involution, which roughly halves the unknowns and conditions. Set up the vacuum witness system
   for involution-invariant jets (work out how chi, u transform), redo M16's exact counts there (symbol kernel,
   genuine conditions, transfer ranks, invisible directions, gauge), and see whether the stage at which the count
   turns negative is earlier and the system small enough for exact elimination (Singular / msolve over Q or F_p,
   python-flint). A result "no non-symmetric stellarator-symmetric vacuum jet on U at a point of the symmetry line
   beyond stage N" would already exclude every stellarator-symmetric vacuum QS field with nested tori.
2. **Normal form + exact elimination.** Use the gauge (rotations, scalings) and X3's stage-2 normal form to reduce the
   low-level unknowns; eliminate the affine high levels exactly; decide whether the stage-10 conditions on the
   remaining variables have common zeros on U off the symmetric locus, e.g. by Groebner bases over F_p (Singular,
   msolve) on random slices of the right dimension, saturating by the U-conditions and the non-symmetry condition.
3. **Structure of the 28 conditions.** Their leading terms in the invisible / gauge-free directions: is there a
   triangular or determinantal structure (as in M11's accident scalar or X2's cubic cancellation) that forces
   symmetry?

Report exactly what is decided and how (exact over Q, exact mod p with the transfer argument, or numerical).

## Output

`swarm/M18/NOTES.md` (status line at the top), `swarm/M18/theorem.md` for proved statements, scripts and outputs in
`swarm/M18/`, `swarm/M18/result.md` at the end. Tools: python-flint, Singular, msolve, HomotopyContinuation.jl (Julia,
precompiled; batch work in one script because Julia loads slowly).
