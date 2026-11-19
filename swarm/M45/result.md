Last updated 2026-11-19 01:54 by M45 (Claude Fable 5.2)

# M45 result: the one-torus test (M28's G7) at the linear level

**Gate outcome.** Neither of the two expected answers. The linearised one-torus system (one flux torus and its
first-order neighbourhood) at an axisymmetric torus is, for each toroidal mode k, a REGULAR linear ODE system of
dimension 5 along the poloidal circuit; its solutions on the torus are the fixed vectors of a 5 x 5 monodromy matrix
M_k. On a generic Solov'ev torus the kernel is exactly the Killing fields (zero for |k| >= 2). But on up-down
symmetric equilibria (the whole Solov'ev family of X25) there are EXCEPTIONAL tori, for every k = 2..6 tested, on
which a one-dimensional NON-Killing kernel exists (verified to 1e-29 at one of them by two engines). None of the
26 exceptional tori tested survives the SECOND-order neighbourhood (10 equations for 9 functions). Without up-down
symmetry the exceptional tori disappear (a kernel is then a codimension-2 event). So: one torus and its first
neighbourhood do not force symmetry on every torus; one torus and its second neighbourhood did in every case tested.
No non-symmetric equilibrium and no nonexistence theorem; everything is linear, at symmetric tori (K1 territory).

## 1. Results and evidence levels

| # | Statement | Evidence | Where |
|---|---|---|---|
| 1 | Linearised {(E1), (E2), (C1), (C2)} in a mode k != 0 = (S1): Y = S_v B = 0, div v = 0, G(Y.B) = G(Y.K) = 0 on T | proof written (unrefereed) | `theorem.md` Lemma 1 |
| 2 | (S1) at ANY axisymmetric torus (psi, F arbitrary) = regular linear ODE w' = A_k(t) w, w = (f, grad psi . f'/2, g_phi) in C^5; the zeros of P_t are not singular points; kernel = ker(M_k - 1) | proof written; algebra exact symbolic for generic psi, F; three derivations agree | `theorem.md` Lemma 2; `calc.py general`, `check`, `check2`; `regular.py checksym` |
| 3 | Up-down symmetric tori: conj(M_k) = Sigma M_k^-1 Sigma; det(M_k - 1) = i e^{i alpha/2} rho_k, rho_k real; a kernel is a codimension-one event in the torus label | proof written; numerically Re-part 1e-12 (scans), 6e-44 (one point); alpha = 10 pi k q(s) numerical | `theorem.md` Lemma 3; `scan.py`, `hp.py` |
| 4 | Calibration and k = 1: the kernel is exactly the two Killing fields on every torus scanned (M_1 - 1 has two singular values 6e-33, 7e-47 at s = 1/4, 200 bits; the third is >= 0.014 on 0.01 <= s <= 0.8, although a third multiplier passes through 1 near s = 0.47 and 0.71: a Jordan block, no new periodic solution); k = 0: three-dimensional (profiles frozen) | numerical (200 bits at one torus, float64 scan) | `hp.py rho 1/4 1`; `runs/scan2_k1.txt`, `runs/scan_k1_third.txt` |
| 5 | Generic torus, c = 2, s = 1/4: kernel 0 for k = 2, 3 (smallest singular value of M_k - 1: 0.018779, 0.025039; float64: non-zero for k = 2..9) | numerical (200 bits; three discretisations) | `runs/hp_generic_s025.txt`; `regular.py sv`, `mono`; `describe.py mult` |
| 6 | Exceptional torus k = 2, c = 2: s* = 0.0469740736700255406716671833915092970086 (psi_S = s*; k q = 0.3698784279...); M_2 - 1 has singular values 92.92, 2.584, 0.6072, 0.3051, 1.4e-45; kernel element satisfies the six equations to 1e-32 (engine 1) and 8e-30 (engine 3, Cartesian finite differences) | CLAIM, numerical to 1e-29, two independent engines, and a sign change of the real function rho_2 | `runs/hp_root_k2_a_fine.txt`, `runs/verify_k2_a_NF181.txt`, `runs/kernel_k2_c2_s0.04697.json` |
| 7 | Exceptional tori exist for every k = 2..6 at c = 2 (2, 3, 3, 5, 4 found in 0.01 <= s <= 0.8, step 0.005) and at c = 1/2, 1, 4; 26 in all; kernel one-dimensional at each | CLAIM, float64 (sign changes of rho_k; collocation singular value 1e-12 against 1e-2) | `runs/scan2_k*.txt`, `runs/batch2_part*.txt` |
| 8 | Second-order neighbourhood: the first-order kernel does NOT extend at any exceptional torus tested: obstruction (residual of G^2(E1)) = 6 % to 52 % of the largest term of the equation at all 26 tori found; for Killing fields 5e-12 | CLAIM, float64; forms exact-checked; at s* the obstruction value reproduced by an independent Cartesian engine to 1e-6 | `secondorder.py`, `verify2.py`, `runs/batch2_part*.txt` |
| 9 | Without up-down symmetry (psi_S + d z, exact Solov'ev equilibrium): |det M_k| != 1, no unimodular multiplier, and the k = 2 exceptional torus is gone: min over nearby tori of the smallest singular value of M_2 - 1 = 2.5e-4 (d = 0.01), 2.5e-3 (d = 0.1) | CLAIM, float64; code path calibrated on the Killing fields at d = 0.3 and on the root at d = 0 | `general_mono.py`, `check_d.py` |
| 10 | The union over k of the exceptional tori of an up-down symmetric equilibrium is dense in the torus label | heuristic (their number grows with k; the phase of the unimodular multiplier advances by about 0.19 * 2 pi per unit k at s = 1/4) | `describe.py mult` |

Notation: Solov'ev family of X25, psi_S = (R^2-1)^2 + c R^2 z^2, B = (psi_z/R, 1/R, -psi_R/R), torus psi_S = s,
0 < s < 1, safety factor q(s); v = e^{i k phi}(v_R, v_phi, v_z); f = v on the poloidal curve, g = grad psi . grad v.

## 2. The numbers

- Exceptional tori (float64 roots of rho_k; k q in brackets), c = 2: k = 2: 0.046974073670 (0.370), 0.741722069405
  (1.288); k = 3: 0.014217100444 (0.537), 0.402421233131 (0.863), 0.743847619187 (1.947); k = 4: 0.233581408072,
  0.410354898329, 0.763935394051; k = 5: 0.074085498597, 0.159156171075, 0.708370032951, 0.776106428467,
  0.799111484632; k = 6: 0.060841975136, 0.576131713855, 0.738484734878, 0.779462176225. c = 1, k = 2:
  0.573574605535, 0.724133611680, 0.775936902376; c = 4, k = 2: 0.083642681725; c = 1/2, k = 3: 0.5913, 0.6523, 0.7063, 0.7417, 0.7667. The values k q are not rational: these are not the rational
  surfaces.
- The kernel at s* (k = 2, c = 2), normalised max |f_j| = 1: normal displacement up to 0.94, poloidal-tangential 0.97,
  toroidal 0.42; poloidal harmonics 0, +-1, +-2 of the ellipse angle dominate; Fourier coefficients decay like
  e^{-0.88 |n|}; the torus is R in [0.885, 1.103], |z| <= 0.154. All 45-digit coefficients:
  `runs/kernel_k2_c2_s0.04697.json`.
- Floquet multipliers, c = 2, s = 1/4: one strongly hyperbolic pair (modulus 46 at k = 2, 41040 at k = 9; a factor
  4.6 down to 2.0 per unit k); the other three are all unimodular (k = 2, 4, 9) or one unimodular and a mildly
  hyperbolic pair (k = 3, 5, 6, 7, 8). Smallest singular value of M_k - 1 for k = 2..9: 1.9e-2, 2.5e-2, 2.2e-3,
  7.4e-3, 3.5e-2, 1.5e-2, 6.2e-3, 2.0e-2.
- Second-order obstruction max |r| / largest term: c = 2: k = 2: 0.21, 0.068; k = 3: 0.32, 0.096, 0.066; c = 1, k = 2:
  0.128, 0.119, 0.116; c = 4, k = 2: 0.25; c = 1/2, k = 3: 0.144, 0.141, 0.138, 0.137, 0.136; c = 2: k = 4: 0.52, 0.35,
  0.065; k = 5: 0.101, 0.106, 0.066, 0.063, 0.062; k = 6: 0.111, 0.081, 0.065, 0.062. Converged in N (L2 norms agree
  to 5-7 digits between two resolutions in the four cases checked).

## 3. Answer to the brief

Question: does {(E1), (E2), (C2)}, linearised at a symmetric torus, have only Killing solutions in each non-zero mode?

- On a generic torus: yes (step 2 of the brief). On the exceptional tori of an up-down symmetric equilibrium: no
  (step 3). The checker's reason for expecting a kernel ("X25 needed the axis") is not what happens: no axis is needed
  on a generic torus; the kernels come from a Floquet multiplier crossing 1, which the reflection symmetry makes a
  codimension-one event.
- Consequence for arguments: a rigidity argument that uses one torus and only its FIRST neighbourhood cannot be valid
  for every torus of a stellarator-symmetric field; near every exceptional torus the operator M_k - 1 is nearly
  singular, so a uniform estimate in k on a fixed torus is not to be expected (small divisors; heuristic, row 10).
  The argument is not dead on a fixed generic torus, and for a background without reflection symmetry no
  exceptional torus was found.
- M28's description of the system needs two corrections: (i) it is not singular at P_t = 0; pose it for (X, beta)
  with (C1) as an equation; (ii) it is not "a transport system along B with dense characteristics" at the linear
  level but, per mode, a periodic boundary-value problem for a 5-dimensional ODE with one strongly hyperbolic pair.

**Conjecture R2 (one-torus rigidity at second order, linear level).** Let T be a regular flux torus of an
axisymmetric MHS equilibrium of the Solov'ev family and k != 0. Every smooth solution (v, d_n v, d_n^2 v)|_T, in the
mode k, of the linearised second-order one-torus system {Y = 0, div v = 0, d_n Y = 0, d_n div v = 0, d_n^2(Y.B) = 0,
d_n^2(Y.K) = 0 on T} is the 2-jet of a Euclidean Killing field (zero for |k| >= 2).
Evidence: on tori that are not exceptional the first six equations already give it (for |k| >= 2; numerical);
at all 26 exceptional tori tested the obstruction is non-zero (float64, calibrated). Not tested: |k| > 6, tori where
the h-system degenerates, other equilibria. Not implied by X25 (which treats full germs); for c = 2 X25's local statement gives the conclusion for
complete germs only.

**Calibration required by the brief (K24, correction 5).** The six equations are the mode-k parts of "g(B,B), g(B,u),
g(B,X_psi) and the volume do not depend on theta" and of the normal derivatives of the first two. Without the
theta-invariance of g(B,B) and g(B,u) (quasisymmetry) four of the six equations disappear and at most two remain for
six functions, so the test cannot produce rigidity for a non-quasisymmetric equilibrium. No computation on Landreman's
or Issan's fields was made (they are not quasisymmetric, so the system (S1) does not apply to them).

## 4. Draft KNOWLEDGE entry (for the orchestrator)

    ### K<n>. One flux torus: the first neighbourhood is a regular ODE with exceptional tori; use the second
    - Lesson: M28's one-torus Cauchy system (G7), linearised at an axisymmetric torus, is per toroidal mode k a regular
      5-dimensional linear ODE along the poloidal circuit (the points P_t = 0 are artefacts of eliminating beta); its
      kernel is ker(M_k - 1). On generic tori the kernel is Killing, but stellarator-symmetric (up-down symmetric)
      equilibria have exceptional tori with a one-dimensional non-Killing kernel for every k tested (codimension one by
      a real structure; without the reflection symmetry codimension two, none found). Do not plan a rigidity argument
      on the first neighbourhood of one torus; the second-order neighbourhood (10 equations, 9 functions) removed
      the kernel in all 26 cases tested. Read kernels of such systems from the monodromy of the index-reduced ODE, not
      from a collocation of the index-2 DAE (it has singular values drifting like 1/N).
    - Scope: linear level; Solov'ev tori (c = 1/2, 1, 2, 4), modes k <= 6, first and second neighbourhood; one asymmetric
      Solov'ev equilibrium (psi + d z). Not shown: second-order rigidity on every torus or for every k (Conjecture R2);
      nonlinear non-symmetric one-torus solutions bifurcating at the exceptional tori (expected, untested); anything at
      non-symmetric backgrounds.
    - Evidence: regular form proved (exact symbolic, unrefereed); one kernel numerical to 1e-29 with two engines; the
      rest CLAIM, float64, calibrated on the Killing fields. Source: M45 `result.md`, `theorem.md`; added <date>
    - Reopen if: a proof of Conjecture R2 (a one-torus rigidity lemma usable in an implicit-function argument on shells
      without axis), or a nonlinear continuation of a first-order kernel.

## 5. What failed, pitfalls

- First attempt: Fourier collocation of the six equations as a DAE in (f, g) (`onetorus.py sv`). Correct kernels for
  k = 0, 1, but two singular values drift like 1/N for every k: the DAE has index 2 (approximate null vectors of
  frequency n with ratio 1/n), so "smallest singular value" is not a usable kernel test there. Replaced by the regular
  form (all singular values converge geometrically) and the monodromy.
- The phase of det M_k was first guessed with the wrong sign (the scan then shows a large "real partner"): the correct
  identity det M_k = e^{+10 pi i k q} is checked in every scan line.
- `float('1/2')` in `regular.colloc` stopped the first batch (fixed; `runs/batch2_part1.txt`, `batch2_part2.txt`).
- Finite-difference steps in `verify.py` were first too large for the normal derivatives (1e-16 floor); fixed by
  raising the working precision to 480 bits.
- k = 0 is outside the test: the profiles vary there, and the second-order h-system is singular.

## 6. Open ends

1. Conjecture R2: proof, or a counterexample at some (k, torus). A structural reason for the non-vanishing of the
   obstruction r is not known.
2. Nonlinear one-torus system {(E1), (E2), (C1), (C2)} for (X, beta): the simple kernel with a transversal crossing
   (rho_k changes sign) suggests a branch of non-symmetric solutions bifurcating from the Solov'ev torus s*; whether
   the full linearisation (all modes, profile sector) is Fredholm there is open (small divisors in the other modes).
3. Is the exceptional set of an up-down symmetric equilibrium dense in s? Is it empty for a generic equilibrium
   without reflection symmetry (only one family, d = 0.01, 0.1, 0.3, k = 2 looked at)?
4. alpha = arg det M_k = 10 pi k q(s) is numerical (1e-43 at one point); a proof would come from tr A_k.
5. No pending cluster requests. Nothing is running. Time used: gate about 35 min, lane about 90 min.

## 7. Files (swarm/M45/) and reproduction (from the repository root)

- `theorem.md`: Lemmas 1-4 with proofs. `NOTES.md`: log.
- `onetorus.py`: the six equations in jet form; `check` (Killing fields, test field), `sv` (index-2 DAE collocation).
- `regular.py`: the regular 5-dimensional system; `checksym`, `sv <s> <k> <N,..>`, `mono <s> <k>`, `scan`.
- `scan.py`: rho_k(s) on a grid (4 processes) and `root` (brentq). `hp.py`: monodromy at high precision
  (`rho`, `root`). `verify.py`: engines 1 and 3 on a stored root. `describe.py`: kernel and multipliers.
- `calc.py`: operator calculus (second derivation; `general`, `check`, `check2`). `check_d.py`: the same check for
  psi + d z. `secondorder.py`: extension test; `verify2.py`: its Cartesian cross-check; `batch2.py`: all roots.
- `general_mono.py`: monodromy by field-line integration for psi + d z (`one`, `scan`, `min`). `scan_k1.py`: third
  multiplier for k = 1.
- `runs/`: all outputs quoted above.

      swarm/sw run M45 swarm/M45/onetorus.py check
      swarm/sw run M45 swarm/M45/calc.py general;  swarm/sw run M45 swarm/M45/calc.py check2
      swarm/sw run M45 swarm/M45/regular.py sv 1/4 2 31,51,71;  swarm/sw run M45 swarm/M45/regular.py mono 1/4 2
      swarm/sw run M45 swarm/M45/scan.py 2 0.01 0.80 159;  swarm/sw run M45 swarm/M45/scan.py root 2 0.045 0.05
      SW_TIMEOUT=3000 swarm/sw run M45 swarm/M45/hp.py root 0.046974073670 2 2 48 28 240            (about 5 min)
      SW_TIMEOUT=3000 swarm/sw run M45 swarm/M45/verify.py swarm/M45/runs/root_k2_c2_s0.04697.json 181 22 240
      swarm/sw run M45 swarm/M45/secondorder.py 0.25 1 61;  swarm/sw run M45 swarm/M45/secondorder.py 0.04697407367002554 2 91
      swarm/sw run M45 swarm/M45/verify2.py 0.04697407367002554 2 61
      swarm/sw run M45 swarm/M45/general_mono.py one 1 3/10 1.10305;  swarm/sw run M45 swarm/M45/general_mono.py min 2 1/100 1.09 1.115
