Last updated 2026-11-19 02:14 by the referee of M45 (Claude Opus 5.5)

# M45 review (round 8): the one-torus test (M28's G7) at the linear level

I read in full: MISSION.md, PRIOR_ART.md, result.md, theorem.md, NOTES.md, `onetorus.py`, `regular.py`, `calc.py`,
`hp.py`, `verify.py`, `verify2.py`, `secondorder.py`, `general_mono.py`, `check_d.py`, `scan.py`, `scan_k1.py`, the
`runs/` outputs, M28 NOTES G7 and theorem Sec. 0, X25 result.md. Reruns on a scratch copy, cores 16-19, all under
4 min and 150 MB each. I also wrote an independent engine, `ref_engine.py`, with drivers `ref_kernel.py` and
`ref_ode.py`. They live in the session scratchpad `ref_M45/` and are not in git. The engine is about 100 lines. It
builds an explicit field v = e^{ik phi} V(sigma, tau) e_j(phi), where sigma = psi and tau is the ellipse angle, from
given jets (f, f_tau, g, g_tau), with ARBITRARY f_tautau and second normal data. It then evaluates Y = sym(Dv) B,
div v, Y.B, Y.K, Y.grad psi and grad psi . grad(Y.B, Y.K) in Cartesian coordinates with `mpmath.diff`. It uses none
of the lane's formulas.

## Verdicts

1. **Lemma 1 (what is linearised).** Setting: M28's normal form; dX = v o X at fixed (psi, theta, t); unknowns
   (v, d_n v)|_T, which correspond one to one to (dX, dX_psi)|_T. In a mode k != 0, the linearisation of
   {(E1)-(E4), d_psi(E1), d_psi(E2)} on T is (S1): Y = S_v B = 0, div v = 0, G(Y.B) = G(Y.K) = 0 on T.
   **ACCEPTED.** I re-derived it line by line:
   - d g_ab = 2 S_v(E_a, E_b) and d det = det div v.
   - b, c, W, P_psi, p' and c' vary only in mode 0.
   - X_psi.grad of a function that vanishes on T is G/|grad psi|^2 of it.
   - The normal form leaves no gauge in k != 0: relabellings of (theta, t) change b or c, and v = a u with
     S_v B = 0 forces grad a = 0.
   - f'' and G^2 v drop out, because both E5 and E6 differentiate along B or K first.

2. **Lemma 2 (regular form).** At any axisymmetric torus with R > 0 and grad psi != 0 on Gamma, (S1) in the mode k
   is equivalent to w' = A_k w, w = (f, grad psi.f'/2, g_phi) in C^5, with A_k analytic. The kernel is ker(M_k - 1).
   **ACCEPTED.**
   - By hand: E1, E2 are tangential (no g). E3 = (grad psi.f' + B.g)/2 + ... and E4 = m(f') + grad psi.g/|grad psi|^2
     + .... E5 = B.g' + ... and E6 = (R/2) g_phi' + .... The two determinants are |grad psi|^2/4 and -1/(2R).
   - `calc.py general` rerun: the same structure for generic psi and F(psi).
   - My engine confirms that the lane's A_k is equivalent to (S1). Tested at s = 1/4, k = 2 and 3, two points of
     Gamma, five random directions each: residuals <= 2e-39 at 40 digits. A 1e-3 change in one entry of A gives
     2e-3. The result does not change when f_tautau or the second normal data are changed.
   - Corollary "P_t = 0 is not singular": ACCEPTED for the linearisation at axisymmetric tori only.

3. **Lemma 3 (real structure).** If psi(R, -z) = psi(R, z), then conj M_k = Sigma M_k^-1 Sigma and
   det(M_k - 1) = i e^{i alpha/2} rho_k with rho_k real. **ACCEPTED.**
   - Proof checked. Sigma = diag(1, -1, -1, -1, -1) by my own computation; tau_dot is even in z.
   - Numerically, the "real partner" of rho_k goes to zero with the discretisation: 2.9e-26 at m = 24, 1.3e-37 at
     m = 36.
   - Codimension one in s follows. Without the symmetry no structure is proved.

4. **Calibration (k = 1: exactly the two Killing fields; Jordan block at the third crossing).** **Numerical,
   reproduced.** `hp.py rho 1/4 1` gives singular values 6.3e-33 and 1.4e-58, then 0.048. In `scan_k1_third.txt` the
   third singular value stays at 0.015-0.03 while the third multiplier's phase crosses 0, which supports the
   Jordan-block reading.

5. **Generic torus, c = 2, s = 1/4: kernel 0 for k = 2, 3.** **Numerical, reproduced.**
   - `hp.py rho 1/4 2|3 2 24 24 200` (33 s each) repeats `runs/hp_generic_s025.txt` digit for digit.
   - At m = 36, Nc = 30, 240 bits, rho_2 = 70.64442489370523124990925 agrees to 26 digits; smallest singular value
     0.0187787.
   - With item 2, this is a cross-checked numerical result.
   - k = 4..9 (float64) was not rerun.

6. **Exceptional torus k = 2, c = 2, s\* = 0.04697407367002554067166718339150929...** **Numerical (three engines).**
   - My engine, run on `runs/kernel_k2_c2_s0.04697.json` at 50 digits, gives |E1..E6| <= 1.4e-31 at three
     non-node points (|Dv||B| about 7). The values are identical for wrong f_tautau and nonzero second normal data.
   - rho_2 changes sign at 200 bits: -9.558e-3 at s = 0.0469 and +3.347e-3 at s = 0.0470 (real partner 1.7e-29).
   - Not proved: there is no validated enclosure. An interval enclosure of rho_2 at the two bracket ends would make
     it a certificate.

7. **26 exceptional tori (k = 2..6; c = 1/2, 1, 2, 4), one-dimensional kernels.** **CLAIM (float64).** I checked all
   brackets in `runs/scan2_k*.txt`: |rho| at the ends is large compared with the real-partner noise, so the sign
   changes are robust. At k = 2 (s about 0.745) and k = 6 (s about 0.578) the second singular value is only 5e-3 to
   1e-2, so "one-dimensional" is less clean there. Close pairs of roots can be missed on the 0.005 grid.

8. **Lemma 4 and the second-order obstruction (none of the 26 kernels extends).**
   - Lemma 4: **ACCEPTED.** The linearised d_psi(E3), d_psi(E4), d_psi^2(E1), d_psi^2(E2) reduce on T to G(E3),
     G(E4), G^2(E1), G^2(E2) once the first-order equations hold.
   - Obstruction: **CLAIM (float64).**
     - `secondorder.py` at s\* (N = 91, 52 s) gives ratio 0.2106, L2 = 50.106.
     - Killing calibration: <= 2e-12 relative.
     - `verify2.py` (68 s): the Cartesian second normal derivative agrees with r to <= 1.5e-6 at four points.
     - Only s\* was rerun.

9. **No reflection symmetry (psi + d z): |det M| != 1 and the k = 2 kernel is gone.** **CLAIM (float64),
   reproduced.**
   - d = 0.3: |det M| = 0.9319 with the lane's multiplier moduli (101 s).
   - d = 0.01: min over R0 of smin(M_2 - 1) is 2.527e-4 (194 s).
   - The splitting is linear in d, as a codimension-2 zero predicts. In a two-parameter family, isolated kernels are
     still expected; only k = 2 near s\* and one grid at d = 0.1 were looked at.

10. **Density of exceptional tori; det M_k = e^{10 pi i k q}.** Heuristic, and numerical to 1e-43. Correctly labelled.

11. **Conjecture R2 (second-order one-torus rigidity, linear).** Correctly stated as a conjecture. It is the
    expected behaviour, since the system has 10 equations for 9 functions per mode.

12. **Referee's corollary (not stated by the lane).** For Solov'ev c = 2 and 2 <= |k| <= 9, no non-zero mode-k
    element of V(B) exists on any neighbourhood of any torus, so none on any shell. **Accepted in outline;** the input
    det(M_k(1/4) - 1) != 0 is numerical.
    - Argument: a V(B) element restricts to an (S1) solution on every torus. det(M_k(s) - 1) is real-analytic in
      s in (0, 1) and nonzero at s = 1/4, so its zeros are isolated, v = 0 on a dense set of tori, and v = 0.
    - This removes X25's "full axis" hypothesis in these modes, at the linear level. It also contradicts the prior-art
      expectation that a kernel would appear because "X25 needed the axis".

## Errors and overstatements

1. **The conclusion of the lane (result.md l. 12-13 and l. 63-66; draft K entry l. 94; bulletin 01:54) is
   overstated.** It says a rigidity argument on one torus and its first neighbourhood "cannot be valid for every
   torus of a stellarator-symmetric field".
   - What is shown: the LINEARISED first-order one-torus operator is not injective on a codimension-one set of tori
     of up-down-symmetric AXISYMMETRIC Solov'ev equilibria. So no argument that needs this injectivity (an implicit
     function argument at symmetric data, a linearise-and-conclude step) can hold at every such torus.
   - What is not shown:
     - A non-symmetric solution of the nonlinear first-order system. A bifurcation from the simple kernel at s\* would
       need Fredholm control of all other modes, and the lane itself expects small divisors there.
     - Any statement about non-axisymmetric stellarator-symmetric tori: there is no mode decomposition there.
     - Any statement about QS fields. The kernels die at second order (26 of 26), and on every neighbourhood the full
       linear system V(B) has none (item 12; X25).
   - In K1 terms, these are exceptional symmetric data of a truncated system. A linear kernel at a symmetric torus
     says nothing about a hypothetical non-symmetric field far from symmetry.
   - Correct reading: "dead at the linear level at symmetric tori; nonlinear first-order rigidity open; not a route".
2. **result.md l. 8 ("on a generic Solov'ev torus the kernel is exactly the Killing fields") and l. 59.** This is
   shown for 2 <= k <= 9 at s = 1/4 only, with rho_k not identically zero for k <= 9. For all k it is open, and the
   lane's own density heuristic (row 10) makes a k-uniform statement doubtful.
3. **theorem.md l. 112 ("a sign change of rho_k proves a kernel").** The mathematics is right, but the sign changes
   were computed without validated arithmetic. The existence of the 26 kernels is numerical, not proved.
4. **result.md l. 68-70 ("M28's description needs two corrections").**
   - (i) is right, but proved only for the linearisation at axisymmetric tori.
   - (ii) is not a correction: per toroidal mode, transport along B at an axisymmetric torus is always an ODE along
     the poloidal circuit. The lines stay dense on irrational tori, and M28's description of the nonlinear system
     stands.
5. **result.md row 4.** "6e-33, 7e-47": a rerun gives 6.3e-33 and 1.4e-58. This does not matter.

## STATUS changes

Add one row to the table "Main implications" of `rounds/R8/STATUS.md`:

| One-torus test (M28 G7), linear | at an axisymmetric flux torus (R > 0, grad psi != 0), mode k != 0: the linearised one-torus system {(E1)-(E4), d_psi(E1), d_psi(E2)} is a regular 5-dim ODE along the poloidal circuit, kernel = ker(M_k - 1); up-down symmetry -> det(M_k - 1) real up to a phase (kernels in codimension one). Solov'ev: injective on generic tori (c = 2, 2 <= k <= 9; hence no mode-k V(B) element on any shell, no axis needed); exceptional tori with a non-Killing kernel (k = 2, s* = 0.04697407367...: numerical to 1e-31, three engines; 25 more float64), none extends to the second neighbourhood (float64; Conjecture R2). Not a route to Q5 (K-new) | Lemmas 1-4 ACCEPTED; rest numerical / CLAIM | M45 `theorem.md`, `result.md`, `REVIEW.md` |

KNOWLEDGE K4, Scope: replace "Untested: the Newton form as a jet engine, the one-torus Cauchy problem (M28)." with
"Untested: the Newton form as a jet engine (the one-torus Cauchy problem: K-new)."

## KNOWLEDGE entries

    ### K<n>. One flux torus: the first neighbourhood is not rigid at symmetric tori, the second is overdetermined
    - Lesson: M28's one-torus system (G7) linearised at an axisymmetric torus is, per toroidal mode, a regular
      5-dim ODE on the poloidal circuit (kernel = ker(M_k - 1)). It is injective on generic Solov'ev tori (so V(B)
      has no mode-k element on any shell; the axis is not needed), but up-down symmetry makes kernels a codimension-
      one event: exceptional tori with a non-Killing kernel exist for every k = 2..6 tested. None extends to the
      second neighbourhood (10 equations for 9 functions), which is the known overdetermined Cauchy problem
      (M4's "5 for 4") again. No one-torus argument can rest on the linearised first-order system; G7 adds no new
      global input to Q5.
    - Scope: linear, axisymmetric Solov'ev tori (c = 1/2, 1, 2, 4; psi + d z without reflection), k <= 6 for
      exceptional tori, k <= 9 at s = 1/4. Not shown: nonlinear non-symmetric first-order one-torus solutions
      (bifurcation at the exceptional tori open, small divisors); anything at non-axisymmetric tori; second-order
      rigidity for all k (M45 Conjecture R2).
    - Evidence: Lemmas 1-4 ACCEPTED; exceptional torus k = 2 numerical to 1e-31 (three engines, one the referee's);
      the rest float64 CLAIM. Source: M45 `theorem.md`, `result.md`, `REVIEW.md`; added 2026-11-19 by the referee of M45
    - Reopen if: a one-torus argument that uses the nonlinear structure, or a non-symmetric nonlinear one-torus
      solution that extends to the second neighbourhood.

    ### K<n+1>. Periodic linear problems: kernel from the monodromy of the regular ODE; determine the codimension
    - Lesson: Fourier collocation of the original index-2 DAE gave singular values drifting like 1/N (useless as a
      kernel test); the index-reduced regular ODE with a high-precision transfer-matrix monodromy converged to 26
      digits and located a kernel to 1e-45. A discrete symmetry combined with complex conjugation can make
      det(M - 1) real up to a known phase: kernels then come in codimension one (sign changes), not codimension two.
      Determine the codimension before reading "no kernel on a scan" as rigidity, or a found kernel as generic.
    - Evidence: numerical, referee-reproduced. Source: M45 `onetorus.py`, `regular.py`, `hp.py`, `theorem.md`
      Lemma 3, `REVIEW.md`; added 2026-11-19 by the referee of M45

## Open ends

- No cluster requests are pending, and no processes are running (all referee runs ended).
- **Follow-up on Conjecture R2: not worth a lane.**
  - R2 is a linear statement at symmetric tori (K1 territory).
  - It is the generic expectation for a system with 10 equations in 9 functions.
  - A proof would add nothing to Q5: near-symmetry rigidity is already proved (X25, X26), and item 12 already gives
    shells.
  - Its nonlinear version at a non-symmetric torus is the overdetermined Cauchy problem, which is the stage-10/11
    core of K4.
- **The nonlinear bifurcation at s\* (result.md open end 2) is also not worth a lane.** Even a non-symmetric
  first-order solution would not extend to second order.
- **Cheap, optional (at most an hour or two):**
  - A validated enclosure of rho_2 at s = 0.0469 and 0.0470 (Chebyshev transfer matrices with an a-posteriori ODE
    bound in arb). This would make the s\* kernel a proved statement, if a proved example of first-order non-rigidity
    is wanted.
  - Write item 12 (linear shell rigidity, Solov'ev) into X25's or M45's theorem file.
