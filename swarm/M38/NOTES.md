# M38 NOTES

**Status (17 Nov, 15:05 EST): search done on the workstation; no stage-10 zero with strain at a point of U; controls
positive; the two lowest near misses are not regular zeros (mixed precision; nothing more is shown, see the referee
report in swarm/ORCH/referee_round3.md and the corrections of 17 Nov 16:00 below). Final texts: `result.md`, `theorem.md`. Cluster job proposed:
`cluster/README.md` (ASK posted). RESUME HERE: (1) the cluster runs MS10a/b/u/w and their analysis (`ana2.py`,
`ana_zero.py`, `refine10.py`); (2) if any 'zero' with W0, G0 != 0 appears: `refine10.py --rtol 1e-12`, then a Krawczyk
certificate (adapt M36's `cert9.py`: fixed entries chi_x = chi_y = 0, chi_z = 1, u_y(0) = 0, u_z(0) = 1; L = 10; Lemma 2 of
theorem.md gives the row bases for every a), then stages 11, 12 with `Gen(12)`; (3) otherwise: enumerate the local
minima (repeats) to get a coverage statement; exact-arithmetic valley floors near W0 = 0 (`mpref.py --pin logw`);
the complex question (needs non-holomorphic walls or none).**

## 0. Reading done
Guide Sec. 2.4, 3.3, 4, Q5; M36 result/theorem/engine (`jetsys.py`, `jetlib.py`); M21 result; X12, X13 results; M18 theorem;
M16 result; K1 notes (exact stage-10 runs at one second jet all out of memory).

## 1. Plan: engine at generic points in KERNEL COORDINATES (feasible in the level structure)

Normal form at a generic point: B0 = e_z, u0 = (a, 0, 1) (3 rotations + chi-scaling used), dilation used for |S(0)| = 1:
second jet p2 = (a, H11, H12, H13, H23, theta, omega), S(0) = [[s,t,0],[t,-s,0],[0,0,0]], (s,t) = (cos theta, sin theta),
H33 = -a H13, H22 = -H11 + a H13, U = grad u(0) = [[s, t-omega, (Hu0)_x],[t+omega, -s, (Hu0)_y],[-(Hu0)_x, -(Hu0)_y, 0]].
G0 = -2 a H13; W0 = F_x G_y - F_y G_x at 0 (needs level 3).

Levels n >= 3: level-n equations A_n(a) x_n + b_n(lower) = 0 (M36's `JetSys` rows/cols, imported read-only).
- structural ROW basis (independent of a): all rows except br_z rows with z-exponent >= 1 (implied by the divergence
  syzygy) and dot rows with z-exponent >= 3 (these carry the C(n-2,2) genuine conditions);
- structural FREE columns (n+5 kernel coordinates, valid for a != 0): u_x[x^i y^(n-1-i)] (n), u_y[x^(n-1)] (1),
  chi[x^n], chi[x^(n-1) y], chi[x^(n-1) z], chi[x^(n-2) y z] (4);
- x_n[dep] = - A_n[piv,dep]^-1 (b_n[piv] + A_n[piv,free] c_n): square solve, exact derivatives by propagation.
Conditions q_n = C_n R_n(X), C_n = Laplace(d_z e_dot + e_br,z) (M18 Lemma 1), n = 4..10: 84 conditions in the 84
parameters (p2; c_3..c_9) (5 of them level-9 junk: the effective count is 84 on 79).
Search: staged Gauss-Newton / LM in these 84 parameters (10 ms per iteration expected), many thousand starts, real and
complex; classification of limits by (residual, a, G0, W0, |c|); deflation of {G0 = 0}, {W0 = 0}.

## 2. Log
- 12:55 `gen.py` (engine), `v1_engine_check.py`: OK. Structural pivots valid (rank A_n = #piv for n = 3..10); QR charts keep
  cond M_n <= 4e5 up to a = 20 (structural chart only for a < 1.5). On random parameters M36's JetSys residual vanishes on
  all pivot rows (1e-11), derivative dX/dp, dq/dp exact (FD 1e-9). ONE BLAS thread: build + Jacobian 6 ms (4 threads: 50 ms).
- 13:00 `solve.py`, `t1_staged.py`: staged LM to stage 9 in ~1-2 s; at the stage-9 jets found: all 765 equations of M36's
  JetSys vanish (1e-10 at |p| ~ 1e3), rank of d(q_4..q_9)/dp = 56 of 56, dim = 28 = dim Z_9 - 5 (guide's table). W0 of the
  jets found: -13 .. 19 (generic). About half of the random starts reach stage 9 within 500 iterations.
- 13:05 `t3_stage10.py`: at stage-9 jets the 84 x 84 Jacobian of the stage-10 system has exactly 5 zero singular values
  (level-9 junk; M16's count). PLAIN LM at stage 10 (|S(0)| = 1) drifts to the UNIFORM-FIELD limit H -> 0 (so W0 ~ H^3 -> 0,
  G0 -> 0): there chi = z, u = (psi_y, -psi_x, 1) is an exact solution family with arbitrary strain, and the residual
  decays trivially. This sink (T1), the rank-one family W = 0 (T3), G0 = 0 (T4) must be walled off: deflation factors
  sqrt(1 + (w_min/W0)^4) etc. on the residual; a near-miss map is then f_min as a function of the wall position.
- 13:10 Plain LM is too slow (sloppy problem); `vp.py`: VARIABLE PROJECTION:
  the conditions are affine in the kernel coordinates of levels 6..9 (M36 Lemma 1), these are eliminated exactly at every
  step, LM runs on the 34 parameters of the 5-jet (7 ms per iteration). Converges where plain LM crawls.
- T1 sink explained: (symmetric or any) jet dilated by eps -> 0 plus a constant strain of size 1 has q_n ~ eps^(n-2) for
  free (q_n = 2 S : Hess F at degree n-4, weight n-2 in Hess chi). So the natural, scale-invariant residual is
  q_n / (|S| |H|^(n-2)): linear in the strain, degree n-2 in Hess chi. With |S| = 1: divide q_n by N^(n-2); N = |H|_F, or
  N = |W0|^(beta/3) |G0|^(gamma/2) |H|^(1-beta-gamma) to repel the loci W0 = 0 and G0 = 0 (`solve.Solver(inv=(beta,gamma))`).
  With this normalisation VP-LM converges to INTERIOR local minima (first ones: f^ = 1e-6 .. 3e-5).
- `search.py`: multistart driver (4 single-thread workers; numpy must see OMP_NUM_THREADS=1 BEFORE import, otherwise the
  workers oversubscribe and hang).
- 13:15 CONTROL (no walls, beta = gamma = 0, `runs/ctl00_a.*`, 40 starts): 2 runs converge to ZEROS (f^ 5e-12, 9e-12) with
  W0 = -5e-6, -2e-5, G0 = 4.05, 3.71, |S| = 1: the known rank-one family W = 0 with strain. So the search finds stage-10
  jets with strain where they exist (positive control). All other runs: positive values.
- 13:20 `vp.py` rewritten: Tikhonov filter (continuous reduced residual), geodesic acceleration, larger initial damping
  (no more blow-up at the first step); 'nostep' with |J^T F|/(|J||F|) < 1e-5 counts as a local minimum.
- 13:22 anatomy of one interior local minimum (`t8_floor.py 3 9`): f^ = 2.7e-5 at a = 1.02, G0 = -1.50, W0 = -1.79, |H| = 1.48,
  |Q| = 0.62, gradient 1e-7 (relative): a genuine local minimum. The reduced Jacobian (39 effective conditions, 34
  parameters) has singular values 10 .. 1.5e-5 with NO gap (sloppy): the residual at the minimum is of the size of the
  smallest singular values, so "f^ = 1e-5" is an O(1) miss in parameter space, not a near solution. The minimiser is not
  on Z_9 (all levels 4..10 carry residual of similar size).
- Boundary strata of the scale-invariant picture (limits where the problem degenerates; a jet of a solution germ at a
  generic point of U with S(0) != 0 is in the interior): T1 = |H|/|S| -> 0 (uniform field; with a |H| = O(1), a -> oo,
  this is class (a), C = u.B -> 0, at leading order), T2 = |S|/|H| -> 0 (symmetric jets; rigid near regular ones by X15,
  but X17's exceptional symmetric data are boundary zeros), T3 = W0 -> 0 (rank one; genuine stage-10 zeros with strain),
  T4 = G0 -> 0 (a -> 0 axis type, or H13 -> 0: M18's stage-10 jets).
- 13:28 `v2_known_jets.py` (log `runs/v2_known_jets.txt`): X3's certified stage-9 jet satisfies M36's JetSys (8e-14); X12's
  optimised centre is in this lane's normal form (a = 0.4473, G0 = -0.1175, W0 = -0.0377, |S| = 0.1133 at |H| = 1):
  params_of -> build reproduces it to 3e-15, q_4..q_9 = 0 (1e-13), and max |coeff of [Laplace(u.grad F)]_6| =
  3.35573259e-6 (engine) = 3.35573202e-6 (direct polynomial arithmetic with M16's ring) = X13's 3.3557324e-6;
  X3's centre: 2244.73059 (direct) = X13's value. So the stage-10 conditions of this engine agree with X12/X13.
- 13:26 normaliser corrected: G0 has weight 1 (not 2): N = |W0|^(beta/3) |G0|^gamma |H|^(1-beta-gamma) is homogeneous of
  degree 1 in Hess chi; with the earlier exponent gamma/2 the limit T1 was still (mildly) attracting.
  PRODUCTION RUN A: `search.py --seed 11 --beta 0.75 --gamma 0.25 --hs 0 --amp 0 --maxit 2400 --tmax 9000 --chunk 100`
  (4 workers; random |H|/|S| scale hs in [0.25, 4] log-uniform, amp in [0.25, 1], a log-normal(0, 0.7)); about 20 s per start.
- 13:38 `rho.py` (M36's relative extension defect rho_L of the 6-jet, same weights): X12's optimised stage-9 centre has
  rho_9 = 1.9e-14, rho_10 = 1.6e-9 (the benchmark near miss at a generic point); random staged stage-9 jets:
  rho_10 = 5e-4 .. 3e-3 (`runs/rho_stage9.txt`). Complex engine: Jacobian holomorphic (FD 2e-10), `t9_cplx.py`; 3 complex
  starts: positive minima 7e-8 .. 1e-6, 70 s per start.
- 13:38 running in parallel: A (4 workers, walls beta .75 gamma .25), C (1 worker, beta 1 gamma 0: G0 OPEN; should find
  M18's stage-10 jets with H13 = H11 = 0 if the search is sensitive to small families), Z (1 worker, complex, walls).
  Logs `runs/A.txt`, `runs/C.txt`, `runs/Z.txt`; chunks `runs/{A,C,Z}_w*_*.npz`. NOTE cores 6-9 are two physical
  cores (hyperthreads): 4 workers give about 2x one worker.
- 13:42 Run A stopped after 139 starts (log `runs/A.txt` kept). 28 % of its runs drifted to a = 6..11 with |H| = 5..7,
  |p| = 1e6..7e7 and slowly decreasing f^ (2e-8..5e-8, unconverged). This is the CLASS (a) corner T5 with a symmetric
  background: translation-invariant fields chi0(y,z) (B perpendicular to e_x) have the exact NON-Killing witnesses
  g(psi) e_x with u.B = 0 (shear flows; strain and vorticity of equal size, so the relative strain |S|/|grad u| does not
  see it); class (b) jets near them have a = 1/(u.B-normalisation) large and W0/|H|^3 ~ 1/a. The W-wall alone (power 2)
  does not stop the drift. Walls added: `Solver(sig=0.1, amax=4)`: factors sqrt(1 + (sig_min/sigma)^4) (symmetric
  limit, sigma = |S|/|grad u(0)|) and sqrt(1 + (a/a_max)^4) (class (a) limit).
- 13:44 relaunched with these walls, tmax 75 min (until ~15:00): A3 (2 workers, beta .75 gamma .25), C3 (1 worker,
  beta 1 gamma 0: G0 open), Z3 (1 worker, complex). `hop.py`: monotone basin hopping from the best minima (to be run
  on A3's chunks).
- 13:50 POSITIVE CONTROL 2 (run C3: G0 OPEN, walls W0 (beta = 1), a <= 4, sigma >= 0.1; `runs/C3_w0_000.npz`,
  `ana_zero.py`): 3 of the first 25 starts converge to ZEROS (f^ 6e-13 .. 4e-12) with G0 = 0 to 1e-10, a = 1.46, 0.63, 1.53,
  W0 = -92.7, 11.4, 120, |S(0)| = 1. All 1045 stage-10 equations of M36's JetSys vanish (1e-11, level 10 completed).
  Second jets: H11 = H13 = 0, theta = +-pi/2 (s = 0): the stellarator-symmetric normal form; the jets are exactly
  invariant under the half-turn about e_y through level 8 (anti-invariant part 1e-9 .. 1e-13), levels 9, 10 carry free
  junk. So the search, with NO symmetry imposed, lands on M18's family of stage-10 jets with strain on G = 0 (M18 Prop. 4).
  Local dimension of the zero set: 6 = 5 junk + 1 (scaled Jacobian: exactly 6 zero singular values): a set of
  codimension 33 in the 34 nonlinear parameters is found by 12 % of generic starts. None extends to stage 11
  (rho_11 = 4e-7, 6e-7, 4e-4; rho_10 = 1e-12).
- 13:50 first two chunks of A3 (walled, G0 and W0 != 0): 38 converged local minima, ALL DISTINCT (`ana2.py`: 5-jets differ
  by more than 1e-3 relative, mod mirror), f^ = 5.8e-7 .. 5e-4 (median 1e-5); no zero.
- 13:58 Stage-9 control inside U with the same walled objective (`search.py --Lq 9`, `runs/ctl9.npz`): 14 of 16 generic
  starts converge to stage-9 zeros in 25..50 iterations (the other two stop at 1e-9). C3 after 60 starts: 6 zeros, all
  with G0 = 0 (10 %); replaced by U3 (restriction to UMBILIC second jets, Q = 0, two extra rows).
- 13:59 FALSE ALARM, complex run Z3: one 'zero' (f^ = 6e-12, G0, W0 != 0, off M18's quadric) was a zero of the HOLOMORPHIC
  WALL FACTOR sqrt(1 + (sig_min/sigma)^4) (complex zeros), not of the conditions: M36's JetSys gives relative
  residuals 1e-5..1e-4 from level 4 on (`t12_dbg.py`). Lesson: holomorphic walls are useless; every reported zero is
  now checked by the unnormalised ratio max|q_n| / max|X_(n-1)| (`qrel`, status 'fake0' if > 1e-8) and by M36's JetSys.
  Z3 discarded (log `runs/Z3_flawed.txt`); Z4 = complex search without walls (only the holomorphic normaliser).
- 14:01 P3 = planted-zero calibration (1 worker): the constant F^(p*) is subtracted from the residual, p* = an interior
  local minimum of A3 (`runs/plant_p.npy`: f^ = 1.0e-5, a = 0.94, G0 = 1.57, W0 = -1.12, |H| = 1.73, sigma = 0.5), so p* is
  an exact regular ISOLATED zero of the shifted system with the same Jacobian; hits appear as 'fake0' with dstar < 1e-5
  in `runs/P3.txt` / chunks. Remark: jets of an actual solution germ would form a family of dimension >= 3 (moving the
  base point), so an isolated planted zero underestimates the detection rate of what is searched for.
- 14:12 `scans.sh` / `scan.py` (`runs/scans.txt`): near-miss map from the interior minimum A3_w1_001 #6 (f^ 1e-5; a 0.94,
  G0 1.57, W0 -1.12, |H| 1.73), one invariant pinned, the others re-minimised:
  * w = W0/|H|^3 -> 0 (defect normalised by |G0|^.25 |H|^.75, no W wall): 9e-7 (w .22), 2.7e-7 (.089), 3e-8 (.036),
    1.6e-8 (.015), 7e-9 (.0024), 3e-9 (.001), then a plateau 3e-8 down to w = 4e-6 (unconverged, round-off limited):
    the defect falls roughly like w^1.3; the plateau is float round-off, so nothing is known about the limit W0 = 0. For larger |w| it grows
    (1e-4 at w = 1.3, 2e-2 at w = 46).
  * g = G0/|H| -> 0 (normaliser |W0|^(1/4) |H|^(1/4)): 8e-6 (g .91) -> 2e-7 (g .41), then a plateau 2e-7 down to g = .017.
  * a: flat 1e-5 for a = 1.3..3.8, about 1e-6..2e-6 for a = 5..31 in the walled normalisation (w ~ 1/a, so the
    |H|-normalised defect falls like a^-2: class (a) corner); towards a -> 0 the |H|-normalised defect stays 3e-7..8e-7.
  * |H| (= |H|/|S|): no decay towards 0 (uniform field: 2e-5 -> 2e-3), slow decay towards oo (2e-7 at |H| = 20, a = 8).
- 14:15 Lemma 2 (structural row basis) PROVED (theorem.md), so Prop. 3 (zeros of the 84 conditions = stage-10 jets) is
  proved given X12's symbol lemma and M18 Lemma 1.
- 14:18 `rho.py --top`: the lowest A3 runs (f^ 3e-8..1e-7, 'nostep'/'maxit', W0/|H|^3 ~ 5e-3) have rho_9 = rho_10 =
  4e-12..9e-10: tiny, but the 6-jets themselves violate levels 4..6 at 1e-8 relative (`t14_spec.py`), and the scaled
  Jacobian is hyper-sloppy there (10 singular values below 1e-8). To exclude "zero hidden by round-off":
  `refine10.py` (M36's refine adapted, mpmath) and `mpref.py` (MIXED-PRECISION LM: conditions in mpmath by iterative
  refinement of the level solves, Jacobian in float64, parameters in mpmath; validated: mp and float values of |F| agree
  to 6 digits).  Control zero C3 #16: |F| 7e-13 -> 1e-15 -> 2e-20 -> 3e-24 in 3 iterations (a true zero; also
  `refine10.py` on C3 #7: all 1045 equations 2e-33 at 40 digits, G0 = 4e-31, W0 = -92.7126).  Best candidate
  A3_w1_001 #15 (a 1.804, G0 0.872, W0 -0.0302): |F| = 3.85e-13 decreases by 0.15 % per iteration (3.63e-13 after 40
  iterations at 30 digits): NOT a zero limited by round-off; a flat valley floor. P3 (planted isolated zero): 0 hits in 62.
- 14:32 `mpref.py --mpjac` (Jacobian by forward differences of the mpmath residual, accurate to 15 digits; control zero:
  same 3-iteration convergence to 3e-24). Best candidate A3_w1_001 #15: |F| = 2.40e-11 -> 6.9e-12 -> 1.4e-12 -> 5.5e-13
  -> 4.06e-13 -> 3.85e-13 -> 3.82e-13 -> 3.81e-13 with relative gradient 0.4 -> 0.025, then creeping (still descending at
  iteration 12, relative gradient 3e-3: NOT stationary) at a, G0, W0 = 1.80417, 0.87159, -0.03021. Conclusion (corrected
  after the referee report): not a regular zero (no quadratic convergence); a positive local minimum is NOT shown.
  With log(|W0|^(1/3)/|H|) pinned: 4.2e-13 (also unconverged). (Logs `runs/mpref_A3_w1_001_15_{free,pin}.txt`.)
  P3 final: 86 starts, 0 hits of the planted ISOLATED zero. Z4 (complex, no walls): 19 starts, no zero (min 1.5e-8,
  unconverged, |H| 20).
- 14:45 exact-arithmetic defect along the best valley with W0 pinned (mpref --mpjac --pin logw, 14 iterations each):
  1.23e-11 at W0 = -8.2e-4, 2.72e-11 at W0 = -2.2e-5 (still creeping down by 1..4 % per iteration), against 3.8e-13 at
  W0 = -0.0302. CORRECTION (referee): these pinned runs stopped at the iteration limit while still falling; they are
  unconverged upper bounds and do not show that the valley has no zero towards W0 -> 0.
- 15:00 A3 FINAL: 449 starts, 0 zeros; 336 converged minima, 335 distinct (ONE pair found twice; Chao1 ~ 5e4 minima);
  log10 f^ quantiles (5, 25, 50, 75, 95 %) = -6.18, -5.57, -5.08, -4.69, -3.9, min 2.4e-7; ranges of the converged
  minima: a 0.16..8.1, |W0|/|H|^3 0.028..2.0, |G0|/|H| 0.2..1.5, |H|/|S| 0.65..22. U3 (umbilic): 245 starts, 0 zeros.
  Second candidate A3_w0_003 #1 (a 4.96, G0 -6.41, W0 4.04) in mixed precision: 2.1e-11 -> 1.28e-12, creeping: positive.
- 15:36 FINAL COUNTS. In U, stage 10, 0 zeros in: A 139 (walls W0, G0 only), A3 449 (direct), A6 191 (two-phase: stage 9
  first), A7 123 (weaker walls beta .4 gamma .15, sigma >= .05, a <= ~10; lowest 3.3e-9, unconverged) = 902 starts.
  Umbilic U3: 257 starts, 0 zeros (110 converged minima, >= 1.3e-5). Planted isolated zero P3: 0 / 86. Planted
  3-plane P4: 1 / 155 (run #105: f 3e-12, distance from the plane 1e-5). Basin hopping (`hop.py`, `runs/hopA3.txt`):
  six lowest minima, 17..20 perturbed restarts each: 2.9e-8, 3.2e-8, 3.5e-8, 4.6e-8, 6.2e-8, 7.8e-8 (improvements <= 30 %).
  Second candidate in mixed precision: |F| = 1.2734e-12 after 12 iterations, relative gradient 4e-3 (positive).
  C3 non-zero runs: only 3 of 54 have |G0|/|H| < 0.1, so the 10 % hit rate of M18's family is not a generic drift to
  G0 = 0; the half-turn-invariant subsystem is not overdetermined at stage 10 and its subspace attracts.
- Dead ends / lessons: plain LM (too slow; sloppy); |S(0)| = 1 without a scale-invariant residual (T1 sink);
  exponent gamma/2 for G0 (G0 has weight 1); holomorphic wall factors for complex jets (zeros of their own);
  hard rank cut in the variable projection (discontinuous: 'nostep'); numpy imported before the thread caps with
  several workers (hang); `pkill -f` with a pattern contained in the same command line (kills the shell);
  rho_L of the 6-jet alone (blind to violations at levels 4..6: use the unnormalised q_n / X_(n-1) check).

## 3. Follow-up after the referee report (17 Nov, from 15:55)

- 16:00 Corrections in `theorem.md`, `result.md`, this file: (a) the stabiliser of the normal form is Z2 x Z2 = {id, m,
  tau, m tau} (m: mirror y -> -y, W0 -> -W0; tau: half-turn about e_y with (chi, u) -> (-chi, -u), G0 -> -G0,
  (H11, H13, theta) -> (-H11, -H13, pi - theta)); checked numerically (`t15_sym.py`: normal form preserved exactly, |q_n|
  and f^ unchanged). (b) Claim C weakened to "not a regular zero (no quadratic convergence)"; "positive local minimum
  in exact arithmetic", "valley does not end in a zero at W0 = 0" withdrawn (the mpref runs were unconverged).
  (c) "5 junk" is numerical; Prop. 3 "conversely" needs a chart with M_n(a) invertible (QR chart at aref = a);
  P3's planted zero has the basin of one local minimum (0/86 expected); Chao1 with f2 = 1 hardly determined.
- 16:05 `cover.py`: coverage analysis modulo Z2 x Z2, scalable (canonical representative G0 > 0, W0 > 0; level-wise
  normalised 5-jets; candidate pairs by a KD-tree on an orthonormal 12-dim projection, verified in full dimension;
  union-find). Self-test: 250 000 synthetic rows with 2 500 planted copies under random group elements: exactly
  247 500 clusters in 7 s. Local runs: A3: 336 converged, 332 distinct, f1 = 328, f2 = 4 (the four pairs have equal f to
  1e-14: group images of the same minimum; without the group all 336 are distinct, with the mirror only 335).
  A3 + A6 pooled: n = 483, S_obs = 473, f1 = 463, f2 = 10, Good-Turing unseen mass f1/n = 0.959, Chao1 = 1.1e4 minima
  modulo the group. Umbilic U3: n = 110, S_obs = 108, f1 = 106, f2 = 2, f1/n = 0.964.
- 16:10 Calibration job CAL prepared (`cluster/README.md` Sec. 2; replaces the cancelled MS10b):
  `cluster/plants.json` = 20 converged interior minima of the MS10a objective from A3 / A6 (`cluster/make_plants.py`;
  f 9e-7..4e-4, a 0.5..3.4, pairwise in different Z2 x Z2 orbits; plants 0..7 in the structural chart);
  `search.py --plant cluster/plants.json --pidx k` (isolated zero: constant F^(p*) subtracted), `--pdim 3` (3-plane,
  plants 0..7), `--near 1e-3` (sanity: starts next to the plant), status `hit` (f < 1e-9 and level-wise relative
  distance < 1e-4), every worker prints `starts tried / dropped in the stage-9 phase / rows / hits`;
  `cluster/cal_job.sh OUT MODE K0 K1 NPROC TMAX`, `cluster/cal_report.py OUT` (exact Poisson intervals; 0 hits: 3/n).
  Local tests: sanity mode 80 hits of 80 starts over the 20 plants, 16 of 16 for the 4 planes; a 40 s iso run and the
  report script work. Sizing: 3400 s x 64 cores ~ 2.4e4 starts per plant (bound 1.2e-4 per plant, 6e-6 pooled; ~0.6
  expected hits per plant, ~12 pooled, if a basin has mass ~2e-5).
- 16:12 `keypoints.py`, `runs/key_points.json` (committed; npz are git-ignored): 5 control zeros, the 2 near misses, the
  interior minimum of the scans. `cover.py --match plants.json` counts the runs that converged to each plant's orbit.
