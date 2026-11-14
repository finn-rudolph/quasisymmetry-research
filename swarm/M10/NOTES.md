# M10 NOTES (near-axis expansion about a closed axis: 4th/5th order, vacuum)

STATUS (11-14 ~12:05, round 2): stellarator-symmetric (SS) restriction built (m10tools.py). M3's P_5 seed a is
gauge-equivalent to an exactly SS seed; in the SS class codim B_2 = 5 = coker+1 exactly (real count). Now testing
whether the 11 odd tangent directions of B_2 at that seed are all gauge/dangling (then B_2 near it = gauge orbit of
B_2^SS, and the 'codim 9' of M3 = 5 + 4 is a symmetric-locus effect).

## Plan (from MISSION.md)
1. P_5: zeros of o on B_n with bounded data (homotopy, several seeds) -- now in the SS class first (o real, R^4?).
2. Explain codim 9 of B_2 at P_5 (in progress: see R1-R2); etabar -> 0 limit.
3. P_6: regular bifurcation seed (SS class: codim 9 real in A_6^SS).
4. Vacuum (p'=0, I=0): no axisymmetric vacuum base with iota0 != 0 (sigma eq.: iota0 ~ I2 = 0), so the vacuum
   question is the tower P_N^vac with a genuinely 3D axis, not a nearly circular one.

## Tools
- m10tools.py: parity of P2's coefficients under SS ((th,ph)->(-th,-ph), x_rf -> (x,-y,-z), beta odd);
  SymNAE (odd coefficients fixed at 0: removes all odd gauges), load_axi(sym, free_pp), Modes (SS columns),
  Bif (bordered system cons/cons_jac/project, q2 = R''[V,V]/2 by circle extraction, Jz, obstruction o).
- symcheck.py (parity of a seed; note: beta_0 and the tangential m=0 part of x_2 are the gauge phi -> phi + c psi,
  B_3 sin the gauge theta -> theta + c psi: raw odd parts are not a symmetry test).
- symseed.py seed.pkl out.pkl [free_pp] : symmetrise, re-solve bordered system in SS, compare tangent dims.
- asymstep.py sym_seed.pkl : step along odd tangent directions of B_n, project (full), dim T there.

## Done
- R1 (symseed.py, sym_N5_n2_a.pkl): seed a (P_5, n=2) symmetrised -> SS bordered system |F| .97 -> 1.8e-3 -> 2.6e-14
  in 2 LM its; same constants (iota0 .2157, etabar -.7019, pp0 .1426, I2 .2691, |v| 38.6). Tangent dims (pp0 frozen),
  clean gaps (1e-1..1e-3 vs 1e-15): A_5^SS 13, A_5 28 (15 odd), B_2^SS 8 => codim 5 in SS (= coker 4 + 1, real
  count); full B_2 at this point: 19 => codim 9 (M3's number) = 5 even conditions + odd block of rank 4 on 15 odd dirs.
- R2 (asymstep.py): 12 odd tangent directions of B_2 (11 in z0 + 1 odd dangling in v); stepping along random
  combinations (odd part of za up to 3.0) and projecting (Newton, |C| 1e-14): dim T stays 21 (codim 9) everywhere.
  B1s/B2s ratio is the same (-0.233) at all six points = pure theta-shift gauge; iota0 unchanged to 4 digits.
  Suspect: all 11 odd z0-directions are gauges (z, rot z, theta+g0+g1 psi+g2 psi^2, phi+f1 psi+f2 psi^2+f3 psi^3)
  or top-order dangling. Test next: invariants (G, I, iota, pp) to 1e-12 at the stepped points.
