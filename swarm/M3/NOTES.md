# M3 notes: the near-axis obstruction as a quadratic form in the non-circularity

Status (11-14 10:10, HANDED BACK): results in the SUMMARY below and in `quadratic_form.md` (sections 1-8).
Restart points: `hom_N6_n2_b.pkl` (P_6 homotopy at lam .0081), `bif_N5_n2_a.pkl`, `bif_N5_n2_b.pkl` (P_5 seeds),
`lsr_N4_n2_pp.pkl` (P_4 zero of o). Next steps: `quadratic_form.md` section 7.

## SUMMARY (for a fresh agent; details below and in `quadratic_form.md`)
- Structure (exact for P2's truncated tower, Lyapunov-Schmidt with the circle symmetry): a nearly circular axis
  (amplitude eps, mode n) through an axisymmetric base z0 needs (i) z0 in the bifurcation locus B_n (ker J_n has
  a vector v with axis part; codim 2(coker+1) = 4/10/18 real at P_4/P_5/P_6) and (ii) o(z0) = 0 with
  o = Pi_coker(J_2n) R''[v,v]/2 (C^1/C^4/C^8). Off B_n the floor is s_n eps; on B_n it is |o| eps^2. The
  "quadratic form" is rank one in the amplitude: a^2 o(z0). No closed form beyond this Melnikov formula: the
  mode-n linearisation of P_5 has 156 real unknowns and the base 28 constants.
- P2's 4th-order floor 0.10 eps^2 = |o| = .0956 at a P_5 bifurcation seed next to P2's family (iota0 .2158;
  P2: .216); validated on P2's residual (|R|/eps^2 -> .0958).
- Can o vanish? P_4: yes, regular zero found next to the seed (Newton, Q 1.8e-2 -> 8e-13). P_5: not at any regular
  base reached (2 seeds); |o| -> 0 only toward etabar -> 0 (iota0 ~ etabar^2, p'(0) -> 0, data blow up).
  P_6: no regular bifurcation seed found (slope descents from 2 starts go the same degenerate way; weak evidence,
  the same descent also fails at P_5 from P2's generic seed). Newton homotopy P_5 seed -> P_6 seed: see R14.
- Tools: naetools.py (P2 import, complex-step 2nd derivatives), bifseed.py (bordered seed solve), quad.py (o at
  a seed), lsred.py (minimise |o| along B_n), locrank.py (rank of D o on T B_n), slopemin.py (minimise the linear
  slope over A_N), homot.py (Newton homotopy P_{N-1} seed -> P_N), direct.py (check on P2's residual), trunc.py.

## Plan (from MISSION.md, refined)
1. Analyse P2's fourth-order family (sol_f_N5_nf4{_f05,,_f2}.pkl, nfp 2, axis mode cos(2 phi) frozen at eps):
   scaling of each toroidal harmonic with eps; extrapolate the axisymmetric base (eps -> 0).
2. Structural point to check: an O(eps^2) residual at P_5 needs the mode-n linearisation J_n at the base to have a
   kernel vector with nonzero axis part (bifurcation seed, codim 10 real at P_5 by P2's count). Check at the base.
3. Second order: obstruction = orthogonal projection of the quadratic forcing at mode 2n onto range(J_2n)^perp,
   minimised over the kernel freedom at mode n. Compare with P2's 0.10 eps^2.
4. Closed form (symbolic, per toroidal mode) and the zero locus over base states.

## Done
- R1 (`fam.py`): P2's three family points (eps .025/.05/.1, sol_f_N5_nf4*.pkl): x_0 harmonic j=1 is linear in eps,
  j=2 quadratic; but the higher axisymmetric constants (iota2, iota4, I, B_3..B_5, beta_0) differ by O(1) between
  the three points (flat least-squares valley), and the first-order vector is large (|z1| ~ 48 per unit eps,
  x_2..x_4 parts 10-15 eps): eps = .025 is only marginally perturbative.
- R2 (`base.py`): polished axisymmetric base of the eps=.025 point (change .074): mode-2 slope 0.067 (P2's generic
  seed: 0.61; this base at n=3,4: 1.39, 2.46). Not a bifurcation seed, but near one.
- R3 (`bifseed.py`, `naetools.py`): bordered system {R_axi(z0)=0, J_n(z0) v=0, v radial cos(n phi) axis coeff = 1,
  radial sin = 0}, G0 and p'(0) frozen, mixed 2nd derivatives by complex step (residual is polynomial).
  From that base it converges to |F| = 2.1e-14: a BIFURCATION SEED of P_5 (fourth-order QS) at mode n = 2 with O(1)
  constants: iota0 .2158, etabar -.7016, I2 .2693, p'0 .1426 (frozen), |v| = 38.8. Saved `bif_N5_n2_a.pkl`.
  Kernel of J_2 there: 4 real = dangling (2, zero axis part) + v and its phase-rotated copy.
  So P2's second instance's failure to find bifurcation seeds (at P_4, from a different seed) was the start point.
- R4 (`quad.py`): second order at that seed: R(z0+eps z1+eps^2 z2) = eps^2 (R''[z1,z1]/2 + J z2) + O(eps^3),
  z1 = v + dangling, z2 free in harmonics 0 (axisym. constants) and 2. min |.| = Q = 0.0956 (P2's residual norm),
  entirely in harmonic j = 2 (mode 2n = 4); harmonic-0 forcing absorbed by the axisymmetric constants; the dangling
  freedom does not lower it (R''[d,d] = 0, R''[v,d] in range). P2's family: 0.0987, 0.1022, 0.1017 at eps .025,
  .05, .1 and iota0 -> 0.216. => P2's floor 0.10 eps^2 IS this second-order obstruction at (a seed near) this
  bifurcation seed. Residual spread over orders 0..5 by the least squares (4.5e-2 ... 2e-3).
  Pitfall: including v itself among the first-order freedoms gives Q = 0 trivially (rescales eps).

- R5 (`secord.py`): plain LM on the full second-order system G = [R_axi; J V; R''[V,V]/2 + J Z2] trades constraint
  violation for Q (|G| .096 -> .047 in 50 its, constraints violated by .02-.03): not useful, replaced by R6.
- R6 (`lsred.py`): minimise Q along B_n (tangent Gauss-Newton + Newton projection onto B_n, z2 by variable
  projection). Works (|C| 1e-13 throughout), but Q falls only as the high-order data blow up:
  Q .096/.051/.034/.025/.018 at |v| 39/69/127/190/340, v's x_3,x_4,x_5 parts 16->45, 12->84, 30->132, B_5 -> 17.
  So along this path Q -> 0 only in a degenerate limit (as P2's bifurcation searches at P_4 drifted).
- R7 (`locrank.py`) at the seed: dim T(constraint set in (za,v)) = 21 (= dim B_n 19 + dangling 2); the
  obstruction space is 8-dim (rank of span{r, D o} = 8), but D o|_T has rank 7: s.v. .12, 6.6e-3, 6.2e-3, 3.1e-3,
  8.4e-4, 1.5e-4, 8.7e-5, then 1e-13. o itself lies in range(D o) up to 5e-6; the min-norm linear step to o = 0 has
  size 640 (far outside the linear regime).

- R8 (`locrank.py ... 1`, p'(0) free): dim T = 22, D o|_T has FULL rank 8 (s.v. .12 ... 9.8e-5, 5.7e-6, then
  1e-13); the linear model reaches o = 0 only with a step of size 640. So the rank 7 of R7 came from freezing p'(0).
- R9 (`lsred.py ... 1`, p'(0) free, `lsr_N5_n2_pp.txt`): Q .096 -> .034 -> .010 -> .0032 -> .0013 -> 8.1e-4 while
  iota0 .216 -> .045, p'(0) .143 -> .024, |v| 39 -> 524, and dim T jumps 22 -> 23 at it 9 (an extra kernel direction
  of J_2 appears: the bifurcation becomes degenerate). Both descents (p'(0) frozen / free) approach |o| = 0 only at
  the singular boundary of B_2 (data -> infinity or iota0, p'(0) -> 0 with a degenerate kernel). No interior zero.
- R10 (`direct.py`): P2's residual (nf = 4, its own grid) at z0 + eps V + eps^2 Z2: |R|/eps^2 = 2.19, .239, .116,
  .0981, .0958, .0958 at eps = 1e-3, 1e-4, 3e-5, 1e-5, 3e-6, 1e-6 -> Q = .0956 (validated). The bare series has a
  cubic term ~2200 eps^3 (|v|^3 large), so its eps^2 regime is eps < 1e-5; P2's finite-eps optimum (which includes
  all higher corrections) gives .099-.102: consistent, not a proof that P2's points lie on this branch.

- R11 (`trunc.py`, P_4 = third order): the P_5 seed truncates to a P_4 bifurcation seed (|J_n v| 1e-14). There:
  Q_4 = .0176 (o in C^1), dim T = 20, D o|_T rank 2 (full), linear step to o = 0 has size 0.30, and `lsred.py`
  (p'(0) free) converges quadratically: Q 1.8e-2, 4.5e-4, 2.8e-7, 7.8e-13 at iota0 .2149, etabar -.7052,
  p'(0) .1389, |v| 24.4 (`lsr_N4_n2_pp.pkl`). => at THIRD order the quadratic form VANISHES on special bases
  (regular zero, codim 4 + 2 in A_4), as the count predicts: the floor there is O(eps^3).
- R12: P_5 seed b (`bif_N5_n2_b.pkl`) from that P_4 zero (bordered solve, |F| 2e-14): nearly stellarator-
  symmetric (sin coefficients <= 1e-3), iota0 .211, Q_5 = .125, D o|_T rank 8, smallest s.v. 2.2e-4, linear step
  to o = 0: 67. Descent with p'(0) free (`lsr_N5_n2_b.txt`): same as R9: Q .125/.068/.037/.022/.015 while iota0
  .211 -> .084, p'(0) .139 -> .046, |v| 32 -> 211. Stopped. Two seeds, same picture at P_5.

- R13 (P_6, fifth order): bordered solve from seed b padded to N = 6 (`bifseed.py ... 6 2 80`): |F| 5.0 -> 6.7e-2
  after 80 its, base moved (iota0 .211 -> .275), NOT converged; continuation crawled (.067 -> .063 in 20 its,
  mu = 1e-7 every step: curved valley), stopped. Replaced by `slopemin.py` (variable projection: slope
  s_n(z0) = min_v |J_n(z0) v| minimised over A_N kept exact; reproduces s = 1.5e-13 at the P_5 seed a).
  P_6 results (p'(0) free, dim A_6 = 32 = P2's 31 + 1):
  * from the bordered point (`slo_N6_n2_b.txt`): slope .40 -> .22 -> .12 -> .046 -> .012 -> 2.4e-3 while iota0
    .20 -> .036, etabar -.66 -> -.35, p'(0) .12 -> .018, I2 .28 -> .147, |v| 48 -> 2900; iota0 ~ etabar^2 (sigma
    equation at fixed I2), p'(0) ~ iota0/2, slope ~ iota0^2.4, |v| ~ iota0^-2. Same path as the P_5 Q-descents R9/R12.
  * from P2's generic seed `swarm/P2/axi_N6.pkl` (`slo_N6_n2_g.txt`): slope .58 -> .29 -> .20 -> ... -> .021, stuck at
    iota0 = I2 = p'(0) = 0, etabar -.079 (vacuum-like degenerate base, dim T jumps 32 -> 46).
  => NO regular P_6 bifurcation seed at mode 2 found: at fifth order the axis is linearly rigid (floor O(eps)) at
  every regular base reached; the slope shrinks only toward etabar, iota0, p'(0) -> 0.

- R14 (`homot.py`, Newton homotopy F(w) - (1-lam) F(w0) from P_5 seed b padded to N = 6, p'(0) free; new rows:
  E2-E4 at order 6, E1, E5 at order 5; |F(w0)| = 59 on them): steps of .05, .017, .0056 fail (LM 12 its: |F|
  1.8e-3, 2.8e-4, 3.8e-5 ~ lam^1.9), lam = .0019 and .0046 converge to 4e-14 at regular data (iota0 .211,
  |v| 32). Then crawled (steps ~.002, 1-3 min each); stopped at lam = .0081 (regular data: iota0 .2111, |v| 31.9,
  |B_6| .07; pickle `hom_N6_n2_b.pkl` = restart point). P_6 UNDECIDED.
- R15: cross-check of the P_4 zero with `quad.py` (complex-step Hessian, independent of lsred's circle formula):
  |J_n v| 1.3e-14, Q = 7.0e-13 against |R''[v,v]/2| = 69. Confirmed.

## Dead ends
- Row-scaling homotopy (new equations times lam): wrong, the zero set does not depend on lam > 0.
- pkill -f with a pattern that also occurs in the same shell command kills the shell (exit 144): kill by PID.

## Structure (for the write-up)
- Linear order: at a generic axisymmetric base the axis is rigid at P_4 and P_5 (slope ~0.6). An O(eps^2) residual
  needs the base on the bifurcation locus B_n (codim 10 real at P_5 by P2's count: coker 4 + 1, complex).
- Second order: forcing at harmonics 0 and 2n; harmonic 0 absorbed; obstruction = projection of R''[v,v]/2 onto
  coker J_2n (4 complex at P_5), a C^4-valued function on B_n (quadratic in the axis amplitude).
