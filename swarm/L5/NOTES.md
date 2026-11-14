# L5 NOTES: the chart (p, b = B^2, e = |grad p|^2)

STATUS (13 Nov ~23:55): chart system derived and checked; jet machinery works; symbol counts done; LM at N=5
finds only C(0)=0 jets (C!=0 runs stall ~1e-3), but LM also fails at N=4 with C fixed although N=4 C!=0 jets
exist -> LM evidence unreliable; now: completing the system (Raychaudhuri) and order-by-order construction.

## Plan
1. chart_system.md: the system in the chart, embedding form X(p,b,e) in R^3 (flatness automatic).
2. chart_check.py: formulas checked on a random polynomial embedding; R1, R3 checked on a Solov'ev
   equilibrium in coordinates (p, b, phi) (R2 is the only equation that uses e = |grad p|^2).
3. chart_jets.py: truncated Taylor jets (PAlg of src/pjets.py), counts, LM search with continuation in N.

## Done
- chart_system.md: system R1 (|B|^2=b), R2 (|grad p|^2=e), R3 (curl, 3 comps, one closure identity
  d_e R3pb - d_b R3pe + d_p R3be = Delta D divB). R2 only fixes the third coordinate (gauge).
- chart_check.py (float64): (a) random polynomial embedding: all formulas vs Cartesian calculus <= 5e-15;
  (b) Solov'ev in coords (p,b,phi): R1, R3 = 0 to 2e-13 (R2 != 0 as expected). Note: chart B has the toroidal
  field reversed relative to pjets' convention (I -> -I, also a solution); mu = +c1.
- chart_jets.py: class Chart(N, use_R2, fix_Xe, fix_C, extra=('ray',)): PAlg jets at q0=(0,1,1);
  check_jets.py: series residual = pointwise residual at degrees 0,1,2 (<= 1e-16).
  Gauge: X(0)=0, X_e(0) || z, X_b(0) in yz-plane (first version had X_b(0) in xz: degenerate starts, ignore
  cont_s0.txt).
- Raw counts (N: unknowns / eqs / identities): 10: 927/935/120, 12: 1461/1586/220, 16: 3069/3672/560.
- symbol_rank.py (float SVD at random jets): at stage N the top block has kernel 3N+7 and cokernel
  2*C(N-1,2) = closure identity + ONE more scalar family (a hidden second-order consequence; expected:
  Raychaudhuri tr((grad B)^2) = Laplace(p + b/2), = div of force balance).
- LM (diag_lm.py, chart_cont.py): N=3 always solvable; N=4: C!=0 jets found (C0 = 0.36, 0.69, 2.59; Jacobian
  rank = net count 66, i.e. no extra degeneracy); N=5,6: every converged run has C0 = D0 = 0 (rank 107/120:
  the J.B=0-type component, where R3be no longer implies div B = 0); runs keeping C != 0 stall at 1e-3.
  BUT with C(0)=0.7 fixed LM also stalls at N=4 (4/4 seeds, 8.5e-4) where C != 0 jets exist: LM is unreliable.

- symbol_rank.py ray: with Raychaudhuri rho = tr((grad B)^2) - Laplace(p+b/2) added (extra=('ray',)), the
  symbol rank rises (rho is a genuine hidden 2nd-order consequence = div of force balance); kernel per stage
  N+10; cokernel exceeds the two expected identity families by C(N-2,2): one more hidden scalar condition of
  order 3 (not identified yet).
- Options in chart_jets.Chart: extra 'com' ([u,B]=0 explicitly; needed when C=0), gauge='s' (mu=1, i.e. the
  normal-form coordinate s instead of e: contains the symmetric solutions; used as a solver calibration),
  fix_es (fix e_s(0) in gauge s). batch_lm.py runs many seeds.

- batch_lm.py (C(0) fixed, |X_e(0)|=1, same random starts): N=4: 6/15 converge (C0 = 0.3, 0.7, 1.5: 2/5 each),
  failures crawl to beta0 ~ 5, |y| ~ 12 (degenerate direction). N=5: 0/4 so far (incl. seeds that converge at N=4),
  same crawl. (batch_N4_x1.txt, batch_N5_x1.txt)
- Working hypothesis (to test): in the plain system the stage-5 conditions are rho at degree 2 (6); the stage-4
  freedom absorbs 5 of them (ray-system rank +5 not +6), the 6th is a scalar condition Psi_0 on the 3-jet (the
  third-order hidden condition at the base point). If Psi_0 cannot vanish for C != 0, that is the obstruction;
  it must be invisible to P1's linearisation at symmetric seeds (v0-family free up to X-stage 6), e.g. quadratic
  in the non-symmetry. Test: 'ray' system at N=4 (queue1.sh), and the s-gauge with e_s(0)=1.
  RESULT: hypothesis FALSE in this form: the ray system (rho imposed to degree N-2) has C != 0 solutions at N=4
  (1/4 so far, batch_N4_ray.txt), so the 3-jet is not obstructed by Psi_0.
- symbol_at_sol.py: at points satisfying the degree-0 equations the symbol rank is LOWER than at random jets
  (plain: kernel 17,23,30,38,47,57 for N=3..8 ~ C(N+2,2)+N+4, cokernel 3,10,20,33,49,68). Reason found: R2
  (e = |grad p|^2) is a zeroth-order (algebraic) gauge condition for the third coordinate; its symbol vanishes on
  the gauge direction v || X_e (X_e . grad p = 0). So the random-point counts above are not the relevant ones.

## Dead ends
(none yet)
