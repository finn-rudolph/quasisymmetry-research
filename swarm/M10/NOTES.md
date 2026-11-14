# M10 NOTES (near-axis expansion about a closed axis: 4th/5th order, vacuum)

STATUS (11-14 ~12:30, round 4): main finding so far (R3-R5): at P_5 (n=2) the obstruction o restricted to the
bifurcation locus has DEFICIENT RANK: in the SS class o in R^4 but rank D o|_{T B_2^SS} = 2 (p'(0) frozen) / 3 (free)
at all 9 points tested (2 seeds), clean gaps; o has a part outside the reachable directions (.092 / .008-.012).
B_2 = 8 SS dims + 8 gauges + 3 odd top-order dirs; most SS dims are top-order data (I6, iota4, pp4, x5) idle for o.
Next: GN minimisation of |o| in SS (interior floor?), then P_6 in SS, then vacuum.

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
  (Invariant test inconclusive: flux functions change O(s^2) also for pure gauge steps, the projection lands off
  the curved gauge orbit.)
- R3 (gauge.py): the 8 gauge generators (z-transl., rotation about z, phi -> phi + f1 psi + f2 psi^2 + f3 psi^3,
  theta -> theta + g0 + g1 psi + g2 psi^2; formulas in the docstring) are exact tangent vectors of A_5 (|Ja dz|
  ~1e-15) and odd. odd T A_5 = 15 = 8 gauges + 7 genuine; odd T B_2 (z0 part) = 11 = 8 gauges + 3 genuine, the 3
  supported mostly on top-order data (x5 1.5, B5 .5, beta3 .3, x3 .3, x4 .2). So near M3's seed, B_2 = gauge orbit
  of B_2^SS (dim 8) times 3 top-order odd directions: 8 + 8 + 3 = 19. Codim 9 = 5 even conditions + 4 (the odd
  block has rank 4 on the 7 genuine odd directions). M3's 'count 10 vs measured 9' = symmetric-locus effect.
- R4 (ohom.py, orank.py): o in the SS class at sym seed a: |o| = .0963 (M3: .0956 in another gauge); SS QS cokernel
  at mode 2n = 4 (rank gain from mode-2n B_k columns); dim T B_2^SS = 9 (8 + 1 dangling). D o|_T: rank 2,
  s.v. .122, 6.4e-3 | 1e-13 (p'(0) frozen); part of o outside range(D o): .092. Same at 3 more points of B_2^SS
  (random tangent steps .05|za|, projected to 1e-14). Newton homotopy o -> 0 fails at once (r0 not in range).
  With p'(0) free: rank 3 (s.v. .12, 1.0e-2, 3.0e-3 | 1.6e-13), outside part 7.7e-3 (seed a), 8.3e-3 (a step).
  Support: T B_2^SS mostly I6, iota4, pp4 (.27 each), x5 .11; o-active directions x5 .55, B5 .16, x4 .13, B4 .10;
  low-order constants (iota0, etabar, I2, pp0) move little along T B_2^SS.
  => M3's 'linear step 640 to o = 0' went through near-zero s.v. from slight asymmetry/gauges: spurious.
- R5: seed b symmetrised (sym_N5_n2_b.pkl, iota0 .2108, etabar -.7096, |v| 31.8): rank 3 (p' free), s.v. .12,
  8.9e-3, 2.9e-3 | 1e-13; outside part 1.2e-2. M3's descent end (lsr_N5_n2_pp, iota0 .045) is NOT gauge-equivalent
  to an SS point (symmetrised solve stalls at 9.8e-2, odd part of v 153/524): M3's descent left the SS class.
