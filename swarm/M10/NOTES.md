# M10 NOTES (near-axis expansion about a closed axis: 4th/5th order, vacuum)

STATUS (11-14 ~13:35, FINAL, handed back). Write-up: `result.md` (summary at its top). Restart points: SS seeds
`sym_N5_n2_a.pkl`, `sym_N5_n2_b.pkl` (P_5, n=2, keys z0, v_sym), `sym_N4_n2_zero.pkl` (P_4 zero of o),
`p6lm_fold.pkl` (best P_6 SS point, |F| .037), `ogn_N5_n2_a_pp.pkl` (end of the |o| descent).

## SUMMARY (for a fresh agent)
- M3's P_5 seeds are stellarator-symmetric (SS) up to 8 explicit gauges; in the SS class all is real: codim B_2^SS
  = 5 = coker+1; M3's codim 9 = 5 + 4 is a symmetric-locus effect (R1-R3).
- MAIN: at P_5 (n=2) o restricted to B_2^SS = Phi(etabar, iota0, p'(0)) (round-off clean, 3 points): 4 equations,
  3 unknowns, zeros not expected; |Phi| -> 0 only toward iota0, p'(0) -> 0 with diverging data (R4-R7). P_4: o
  depends on order<=2 data (5 dims), 1 equation: zero hypersurfaces (M3's zero).
- P_6: the 9 bifurcation conditions put 2 conditions on lambda (data of order >= 2 control only 7): B_6^SS over a
  curve; no seed found (homotopy fold t=.61, LM .037, lambda scan valley .037) (R8-R11). o_6 has 8 components.
- Vacuum: constraints force iota0 = 0 on axisymmetric bases (R12): the vacuum nearly-circular case is the singular
  corner of Phi; the real vacuum question is the tower about a 3D axis (count balanced at 3rd, -3 functions at 4th).
- Next steps: (1) analytic reason for the factorisation (order-triangular J_n, diagonal blocks depend on order<=1
  data); (2) same tests for asymmetric bases (first-order data then include sigma), other n, nfp; (3) P_6 seed by a
  continuation along the lambda-curve (2 conditions on lambda); (4) vacuum: P_4^vac / P_5^vac floors with a 3D axis
  (result.md Sec. 5).
- Also: n = 3 SS seed not found from seed a's base (nseed.py: LM 1.43 -> .61, drifting to etabar -.35).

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
- R6 (ogn.py, ogn_N5_n2_a_pp.txt/.pkl): LM minimisation of |o| along B_2^SS (p'(0) free) from sym seed a: Q .096 ->
  .069 -> .023 -> .017 -> .0128 -> .0048 -> .0022 -> 7.4e-4 (it 13) while iota0 .216 -> .043, etabar -.70 -> -.38,
  pp0 .143 -> .023, I2 .269 -> .151, |v| 39 -> 618, max coefficient 5.7 -> 250; part of o outside range(D o)
  7.7e-3 -> 1.2e-4; rank D o|_T stays 3 (next s.v. at the noise level 1e-11 as data grow). Same valley as M3
  (iota0 ~ etabar^2 at nearly fixed I2: sigma equation iota0 (1 + etabar^4 R0^4) = 2 etabar^2 R0^2 G0 I2, checked).
- R7 (odep.py): which base data does o depend on along B_n^SS? Rank of T B_n^SS projected onto base coefficients
  of order <= k (x_j, B_j: j; beta_j: j+1; flux coeff of r^2i: 2i), and |D o| on the kernel of that projection:
  P_5 (p' free; sym seeds a, b; GN point it 13): k<=0: rank 2 (iota0, pp0), D o on kernel .39 (rank 1);
  k = 1, 2, 3: rank 3, D o on kernel 1e-11..1e-12 (rank 0; GN point 2e-9 at |coef| 250); k = 4: 5; 5: 8; 6: 9.
  => o|B_2^SS = Phi(lambda), lambda = (etabar, iota0, p'(0)); the order-2 and order-3 base data are functions of
  lambda on B_2^SS; orders 4-6 (top-order data) are idle for o. Phi: R^3 -> R^4 (rank 3): zeros non-generic.
  P_4 (sym_N4_n2_zero.pkl, M3's zero symmetrised: iota0 .2148, |v| 24.1; codim B^SS 2, full 4): rank D o 1;
  k = 1: rank 3, D o on kernel .22 (rank 1); k = 2, 3: rank 5, D o on kernel 3e-13. So at P_4, o depends on order
  <= 2 data (5 dims) and o in R^1: zero set = hypersurface (M3's regular zero).
  Explains the referee's puzzle (count expected a 10-dim zero set at P_5): the count treated all of B_2 (19-20
  dims) as acting on o; 8 are gauges, 3 odd top-order, and of the 8-9 SS dims only lambda (3) acts.
- R8 (p6seed.py, p6_N6_n2_b.txt/.pkl): Newton homotopy F(w) - (1-t) F(w0) for the SS bordered system of P_6 from
  sym seed b padded (|F(w0)| 57.7): t = .05 ... .58 in 3-4 Newton its per step at bounded data (|v| 31-41, coef <= 8;
  M3's full-space homotopy crawled at t = .008), then a FOLD at t = .6076: t stops advancing while the state drifts
  (iota0 .264 -> .255, pp0 .21 -> .20, I2 .38, |v| 42 -> 47). Not a decision (one path).
- R9 (bifrank.py): which base data control the bifurcation conditions? At a point of A_N^SS (seed b padded and
  re-solved axisymmetrically), W = range([J_g, b, J_B]) - range(J_g) (dim QS coker + 1), M = W^T d(J_n v)/dza on
  T A_N^SS, rank of M on directions fixing all data of order <= k:
      k:          -1   0   1   2   3   4   5   6
      P_5 (5 cond) 5   5   5   2   1   0   0       dim A_5^SS = 14 (p' free); free dirs 14 12 11 8 7 4 1
      P_6 (9 cond) 9   8   7   4   3   1   0   0   dim A_6^SS = 15;            free dirs 15 13 12 9 8 5 4 0
  (gaps: P_5 smallest kept s.v. 1.2e-3 vs 1e-13; P_6 1.6e-2 vs 6.6e-14 at k = 1.) At P_5 order>=2 data absorb all 5
  conditions (B_5^SS is a graph over lambda: R6-R7); at P_6 only 7 of 9: two conditions on lambda = (etabar, iota0,
  p'(0)), so B_6^SS (codim 9, dim 6 if nonempty) projects to at most a curve in lambda-space; the order-5,6 data
  never enter the conditions. Slope at this P_6 base: .83.
- R10 (p6lm.py): LM on the SS bordered system of P_6: from the fold point |F| 22.6 -> .86 -> .044 (it 10) -> .0368
  (it 60, crawling) at iota0 .248, etabar -.614, pp0 .151 (p6lm_fold.txt/.pkl); from padded seed b 57.7 -> .27 ->
  .128 (it 60, crawling) at iota0 .248, etabar -.744, pp0 .169 (p6lm_pad.txt). No P_6 seed (M3 full space: .067).
- R11 (lamscan.py, lamscan_N6_e614.txt): floor of the P_6 bordered system with lambda held (penalty rows), etabar
  -.614, grid iota0 .12-.40 x pp0 0-.30 (20 LM its each, upper bounds): min .037 at (.25, .15), .07-.41 elsewhere:
  a valley, no zero on the grid. P_6 seed existence UNDECIDED; but by R9 B_6^SS (dim <= 6) lies over a curve in
  lambda-space and o_6 has 8 components: no zeros expected even if B_6^SS exists (floor O(eps) or O(eps^2)).
- R12 (vacaxi.py): vacuum constraints in P2's tower (I = 0, p' = 0, G_k>=1 = 0, beta = 0, SS): axisymmetric P_3^vac
  and P_4^vac converge (|R| 7e-16, 1.5e-15) with iota0 = 1e-18 (and iota2 = 0 at P_4): no regular axisymmetric
  vacuum base (sigma equation with I_2 = 0 on a circle). The vacuum nearly-circular problem is the corner
  iota0, p'(0) -> 0 where Phi -> 0 and the fibres blow up (R6): iota0 = O(eps^2), a singular perturbation.
