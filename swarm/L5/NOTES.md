# L5 NOTES: the chart (p, b = B^2, e = |grad p|^2)

STATUS (14 Nov 01:31): see SUMMARY items 4-7. Previous status (00:05): chart system derived and checked. C != 0 chart jets EXIST at N=5 (continuation from N=4
solutions: 4/4 converge to 1e-14; random starts failed: LM artefact, earlier 'N=5 obstruction' retracted).
Running: continuation chain N=5 -> 11 (chain.py, chain_s4.txt) to find where (if anywhere) the obstruction is.

## SUMMARY (for a successor; details below)
1. The chart system (chart_system.md) is derived, proved equivalent to QS-MHS with C != 0 on the set where
   dp, db, de are independent, and checked (chart_check.py: formulas vs Cartesian calculus 5e-15; Solov'ev in
   coordinates (p,b,phi) satisfies R1, R3 to 2e-13). Jets: chart_jets.Chart (PAlg), check_jets.py.
2. R2 (e = |grad p|^2) is an ALGEBRAIC gauge for the third coordinate: its symbol vanishes on X_e, so "no gauge"
   holds only at order zero; symbol counts at random jets differ from those at solution points (symbol_at_sol.py).
3. Hidden consequences: Raychaudhuri tr((grad B)^2) = Laplace(p+b/2) (2nd order in X), and one more scalar of
   3rd order (unidentified).
4. Existence at low order (float64, regular points: generic Jacobian rank, smallest nonzero s.v. >= 3e-4, so an
   exact solution of the truncated system lies within ~1e-9): first-order non-symmetric (u.grad e = 1.22), C=0.7,
   non-isodynamic chart jets exist at X-degree N = 5 (5 seeds), 6 (2 seeds), 7 (1 seed). Projections to K-jets:
   d(1..3) = 5, 16, 24 stable for N = 5..7, d(4) = 35, 31, 27.
5. N = 8: not reached. From the one N=7 solution, plain LM (1500 fev) and a Newton homotopy both stall at
   ~7e-4..9e-4. Plain LM is unreliable (3/4 chains stalled at N=6 where solutions exist); the homotopy
   (chain.py homo=10) is better (fixed one N=6 stall). Status of N=8: OPEN.
   Extension record (success/attempts): N=4->5 plain 4/4; 5->6 plain 1/4, homotopy 1/1; 6->7 plain 1/1,
   homotopy 0/1 (branch h8, 2.3e-4); 7->8 plain 0/1, homotopy 0/1 (branch s4, 6.5e-4, 9.3e-4).
   Declining success with N: consistent with an obstruction near N = 7-8 (P1: linearised v0-family with
   v(0) != 0 dies at X-degree ~7 at symmetric seeds) but equally with solver limits. NOT a claim.
6. Calibration in the s-gauge (gauge='s': third coordinate = u-flow parameter, symmetric jets allowed),
   e_s(0) = 0 imposed, C0 = 0.7 (chain_gs0.0.txt): N = 5, 6, 7 converge in ~60 fev each to jets that are
   non-symmetric from degree 1 on (e_s by degree at N=7: 0, 2.6e-2, 0.11, 0.11, 0.11, 0.20). At N = 8 the LM
   creeps (|F| 4.5e-10 after 800 fev) and the asymmetry is squeezed out of the low degrees: e_s by degree
   7e-13, 1.2e-6, 5.7e-6, 3.9e-5, 7.7e-3, 2.2e-2, 5.2e-2 (pushed to the top degrees = truncation artefact, as C5
   and P1 saw). Together with the e-chart (no symmetric jets; N = 8 stalls with |y| growing, i.e. drifting to
   the symmetric locus at infinity): numerical evidence that non-symmetric C != 0 jets die at X-degree 8 (B-jets
   of degree 7), also far from symmetric seeds. One branch per gauge; CLAIM, not proof.
7. Next steps: (a) more branches/seeds and other C0, |X_e(0)| at N = 8, 9 (s-gauge chains are cheap and robust:
   start from batch_lm.py 4 1.0 C0 3 800 gs es=0.0, then chain.py 4 <file> 9 tag gs es=0.0 fev=800);
   s-gauge with e_s(0) = 1.0 imposed (first-order non-symmetric, as in the chart): N = 5, 6, 7 solved
   (8.9e-15, 5.6e-14, 8.9e-14; generic rank; e_s by degree O(1)) -> independent confirmation of item 4 in a
   second gauge. Its N = 8 step (finished after hand-back): STALLS, |F| = 1.80e-03 after 800 fev (chain_gs1.0.txt),
   as predicted: with e_s(0) pinned the jet cannot slide to the symmetric locus.
   (a') check the earlier calibration idea: es = 0 (gauge='s', third coordinate = u-flow
   parameter, contains symmetric jets): es = 0 must pass; running queue4.sh -> chain_gs0.0.txt, chain_gs1.0.txt.
   (b) a better extension method: random walk on Z_{N-1} (move along the null space of J, re-project) and many
   extension attempts per stage; or exact arithmetic (mod p) Newton on the stage map. (c) vary C0 and |X_e(0)|.
   (d) identify the third-order hidden condition symbolically (it may be what kills the jets).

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

- Continuation in N works much better than random starts: ray N=3 -> N=4 from 5 saved N=3 solutions: 5/5
  converge (batch_N4_ray_cont.txt) vs 1/5 from random starts.
- Running (queue2.sh, 14 Nov 00:01): plain N=4 save (10 seeds) -> N=5 continuation; ray N=4 -> N=5
  continuation; s-gauge N=5 (no constraint, and e_s(0) = 1.0, 0.2, 0.05); box-bounded N=5.
- Hypothesis now tested: the first-order asymmetry es = e_s(0) (s-gauge, normalised b0=1, |u0|=1, C0=0.7) is
  bounded at each jet stage N, with the bound shrinking in N (P1: near symmetric seeds v(0) != 0 is allowed up to
  X-stage ~6 linearly). es_path.py N es0 step esmax seed: continuation in es at fixed N (next to run).

- chain.py (continuation in N, C0=0.7, |X_e(0)|=1, from sol_N5_ge_c0.7_s4.npy), chain_s4.txt:
  N=6: |F| 5e-14, rank 197 = net, dimZ 80; N=7: |F| 3e-13, rank 301 = net, dimZ 93 (generic rank, mu0 = 1.221:
  first-order non-symmetric). Coefficients O(1) by degree (coef_by_deg.py).
- projdim.py (dim of the projection of T Z_N to K-jets): N=5 [5,16,25,35]; N=6 [5,16,24,31,42];
  N=7 [5,16,24,27,34,46]: d(1)=5, d(2)=16 stable, d(3)=24, d(4) falls by 4 per stage (integrability conditions).
- lowdiff.py: between stages the low-degree part moves O(1) (degree<=1: 0.64 at N=6, 0.24 at N=7): each stage
  pushes the low jets around; no convergence of the jet sequence yet.
- chain s4, N=8: LM from the padded N=7 solution STALLS at |F| = 6.5e-4 (1500 fev, |g| not small, |y| 13 -> 19,
  mu0 drifts off sqrt(1+C0^2)): first sign of an obstruction at X-degree 8 (cf. P1: linearised v0-family with
  v(0) != 0 dies at (E,F)-degree 6 ~ X-degree 7). Running: chains from seeds 8, 1, 7 to N=8 (queue3.sh,
  chain_s*.txt); then s-gauge calibration chains es = 0, 0.05, 1.0 to N=8 (queue4.sh).
  RESULT: seeds 8, 1, 7 already stall at N=6 (|F| 7e-4..1.4e-3 after 800 fev; s1, s8 drift to D0 -> 0,
  beta0 -> 3.4-3.9), although N=6 solutions exist (s4). So plain LM continuation is NOT a reliable decider:
  1/4 chains reach N=7, the N=8 stall of s4 is not evidence of an obstruction by itself.
- chain.py homo=K: Newton homotopy F(y) - (1-tau) F(y_pad) = 0, tau = 1/K..1. Test (queue5.sh): s8 N=5->6
  (must succeed if the homotopy is better than plain LM), then s4 N=7->8, then queue4 (s-gauge calibration).
  RESULT h8: the homotopy (10 steps) extends s8 from N=5 to N=6 (|F| 6e-14, rank 197 = net, dimZ 80) where plain
  LM stalled. Use homo=10 for all further extensions.
  RESULT h4: the homotopy does NOT extend s4 from N=7 to N=8 either (|F| 9.3e-4 after 10 steps + 1000 fev,
  |y| 13 -> 25): second failure at N=8 for this branch. Running: homotopy chain from h8's N=6 to N=10
  (queue6.sh, chain_hh8.txt): an independent branch at N=7, 8.

## Dead ends
- 'Obstruction at N=5' (random-start LM 0/5): artefact; continuation from N=4 solutions converges (batch_N5_cont.txt).
- Psi_0 hypothesis (3-jet obstruction): false, ray system solvable at N=4 and N=5.
