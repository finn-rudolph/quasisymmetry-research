Last updated 2026-11-19 11:14 by M56 (Claude Opus 5.5)

# M56 result: det S on REAL invariant stage-9 jets of (AX)(i)

**Verdict: DEAD.** The real-jet route through transversal rigidity fails. det S vanishes at real invariant
stage-9 jets with g s != 0. Two zeros are certified, on two different real sheets over the line (h, g) = (1, 6):

    s*  = 0.97463796683914879341...  (certified interval of width 1.9e-312; sheet of start 22 of M40's (1,6,1) list),
    s** = 0.81490899940751375041...  (width 9.8e-318; sheet of start 34).

The certificates use interval arithmetic (Krawczyk) on M40's model lifted to Q. Evidence level: exact for that model,
**CLAIM** overall: not refereed, and one engine only (Sec. 4; Sec. 6, item 1).

At both jets v is not in Pi (interval enclosures: sin(angle) = 0.2008 and 0.9499). So (R_A) holds there, and M40's
Theorem 2 still excludes an extension of these jets to stage 10. What survives over R is the weaker statement (R_A)
(Sec. 3). Evidence words: `rules/COMMON.md`.

## 1. Results

| Statement | Evidence | Files |
|---|---|---|
| **A real invariant stage-9 jet y\* over (1, 6, s\*) has det S(y\*) = 0**, with C_{J,I} invertible there. So [C_I \| c_P \| c_u] is singular while C_I has full rank 26. Hence some (a, b) != 0 lies in Pi(y\*), and y\* is NOT transversally rigid. This step does not need M40's identity rank C <= 26; with it, dim Pi(y\*) = 1. y\* lies on the real sheet through start point 22 of M40's list at (1, 6, 1) (q = -13.797, r = 60.729), between that point and a fold at s = 0.97182. At y\*: q = -13.6239137, r = 57.5275085, largest coordinate about 1e8 (the best-scaled real jets). | exact (interval arithmetic: arb, 2000 bits) on M40's model over Q; CLAIM | `m56_cert.py`, `m56_cert2.py`; `runs/cert_S1_k22.txt`, `runs/cert2_S1_k22.txt`, `runs/cert_1_6_1_m2o5_k22_cert2.json` |
| Certificate details. The t-interval T = [t1, t2] has width 4.8e-312 on the segment (1, 6, 1 - 2t/5). (a) Krawczyk at fixed t1 and t2 (radius 1e-301, scaled): a unique solution of the 28 even conditions in each box. (b) Krawczyk on X x T with T as an interval (radius 1e-140): for every t in T a unique solution x(t) in X, which is a continuous real curve; both endpoint boxes lie in X. (c) D = det [C_I \| c_P \| c_u] on the endpoint boxes: -2.8135920e-235 +- 3.1e-243 at t1 and +2.8135920e-235 +- 3.1e-243 at t2. dCI = det C_{J,I} on X x T: 6.5665438e63 +- 3.8e55. So det S = D / dCI changes sign on x(T), and the intermediate value theorem gives t\*. | exact (interval) | same |
| **v(y\*) is not in Pi(y\*).** On the certified box, S = [[5.9075e6, 2.1968e6], [6.2012e5, 2.3060e5]] (rank 1), Pi = span(2.19675e6, -5.90749e6) and v = (q + 4hs, -q + (g - 4h)s) = (-9.7253618, 15.5731896). sin(angle(v, Pi)) is in 0.200846 +- 2e-7, and the two rows of S give the same value. So (R_A) holds at y\* and y\* does not extend to stage 10 (M40 Theorem 2). | exact (interval) on the model; CLAIM | `t8_vPi.py`, `runs/t8_vPi_k22.txt` |
| H_R meets the segment (1, 6, s), s from 1 to 3/5, many times. All 55 real branches started at (1, 6, 1) were followed for 100 s each. D changes sign while dCI keeps its sign on 14 of them: starts 6, 7, 9, 11, 20, 22, 23, 28, 32, 33, 34, 36, 43, 46. Starts 20 and 22 lie on one curve through a fold, and 23 is unreliable, so this is 12 distinct curves. Clean single crossings: 6, 7, 11, 20/22, 28, 34, 46. min kappa (a scale-free measure of det S, defined in `m56_track.py`) falls below 1e-2 on 16 branches. | numerical. Exact evaluation at 400-bit rational points; the tracker itself is not certified, and branches 23, 26, 37 step back and forth (unreliable). | `m56_run.py`, `runs/track_S1f.txt`, `runs/track_S1f.jsonl` |
| **Second certified zero**, on the sheet of start 34 (q = -7.094 at (1, 6, 1)): s\*\* = 0.81490899940751375041 (t-interval width 2.4e-317). Krawczyk at t1, t2 and on X x T all pass. D on the endpoint boxes: +1.2873663e-235 +- 4e-243 and -1.2873663e-235 +- 4e-243; dCI on X x T: -3.6145553e65 +- 3.7e57. At the zero: q = -6.2725871, r = -239.83117, v = (-3.0129511, 7.9024051), Pi = span(1.54395e9, 1.25397e9), sin(angle(v, Pi)) = -0.949903 (interval): v is not in Pi. | exact (interval) on the model; CLAIM | `runs/cert_S1_k34.txt`, `runs/cert2_S1_k34.txt`, `runs/cert_1_6_1_m2o5_k34*.json`, `runs/t8_vPi_k34.txt` |

## 2. Method (all in `swarm/M56/`)

- **Q-model** (`m56_qmodel.py`). M40's engine (`swarm/M40/m40_engine.py`) is built with (h, g, s) symbolic (build
  0.3 s per prime). It gives 28 even conditions in 33 even kernel coordinates (14443 terms, degree <= 8) and the odd
  matrix M (28 x 32, 34306 terms). These were lifted to Q by CRT over 15 primes of 26 bits plus one check prime;
  coefficients have at most 6 digits. The five free coordinates e7_4, e8_0, e8_2, e8_5, e8_6 are set to 0, as in M40.
  A zero found with them at 0 is a genuine invariant jet, so K45 does not weaken the negative answer.
- **Tracker** (`m56_track.py`, `m56_run.py`). Pseudo-arclength continuation of the real solution curves of the even
  system in (28 coordinates, t), with (h, g, s) = base + t dir. Every polynomial evaluation is exact (fmpq_mpoly at
  dyadic points), and the linear algebra uses arb at 400 bits. The scaling is uniform within each level, with a
  quadratic predictor; folds are passed. At each point the tracker records D, dCI and det S = D / dCI, with I = 26 odd
  columns (o3_0..o7_5, o8_1, o8_2; the same as M40) and J^c = rows 26, 27.
- **Sign identity.** sign det S = sign D * sign dCI at every point. A zero of det S is a flip of D with dCI fixed. A flip
  of dCI alone is a pole of the row choice, and a flip of both is a common zero; neither is a zero of det S.

**Checks.**
- `t6_validate.py`: M40's `Model.validate` against M16's residual and Jacobian, for the build with (h, g, s)
  symbolic: True at 3 random points, at both 32003 and 67108859.
- M40's 55 real jets of (1, 6, 1) polish in one Newton step to 1e-60 .. 1e-80 in this model. Those jets come from
  M40's slice-wise reduced system over Q and msolve.
- The sign of D at 24 of these jets equals M40's exact t18 signs (`swarm/M40/runs/real_scan.jsonl`, a separate
  slice-wise lift and evaluation).
- `t7_detcheck.py`: arb's determinant encloses the exact fmpq determinant.
- Consistency with M40's own exact data. M40's t18 gives sign D = -1 at start 22 and +1 at start 20 of (1, 6, 1).
  Here dCI = +1 at both, and the tracker joins the two jets by one real curve through the fold at s = 0.97182. So
  det S has opposite signs at the two ends of that curve. The certified zero lies on it.
- `m56_crt.py 1 6 3/5`: 66 real jets, the same count as M40.

## 3. What this means for (AX)(i)

- "Real invariant stage-9 jets with g s != 0 are transversally rigid" is **false**. No sign statement on V_9(R)
  exists, so the (TR) route to (i) for all real parameters is closed. This is unlike the exceptional loci of K8: H_R
  has real points: two certified, and about a dozen crossings on one segment through (1, 6, 1).
- M40's Theorem 3 needs only (R_A): v(y) not in Pi(y). At both certified jets, (R_A) holds by a clear margin
  (sin = 0.20 and 0.95). The real route that remains is the set E_T(R) of real jets with v in Pi.
  - On the real surface H_R (dimension 2 in parameter space) this is one more real equation, sigma = det[v, k] = 0,
    where k spans Pi.
  - If sigma changes sign on H_R, then E_T(R) is a real curve, and stage 10 is needed only over it. That is
    M40's "support reduction", now over R. Not tested.
- Panel prediction (Fable Sec. 5, "failure mode (likely): a sign change"): confirmed for det S. The
  pitchfork / Y' question (M40 Sec. 6, step 5) now has a real starting point. In M40's Lyapunov-Schmidt picture, a
  branch of non-invariant stage-9 jets leaves the invariant family where the essential odd kernel is
  1-dimensional, as it is at y\*. Not examined here.

## 4. Coverage and limits (honest)

- Only the forward run of the first segment was done: 55 branches from (1, 6, 1) toward (1, 6, 3/5), 100 s each.
  - 26 branches exited the segment: 22 reached s = 3/5, and 4 returned to s = 1 through folds.
  - 28 hit the wall-clock limit (badly scaled jets, scale 1e20 .. 1e100, take hundreds of steps).
  - 1 stopped with an error (start 54: division by zero in a record).
  - The backward run from the 66 jets of (1, 6, 3/5) and the segment that moves (h, g) were not run. The brief says
    to stop at the first confirmed real zero.
- No planted calibration was run. The positive result does not depend on the tracker: the certificates re-derive the
  curve and the sign change independently. Branches WITHOUT a sign change say nothing, because the tracker is
  uncertified and jumped on some branches.
- One engine. M40's model (refereed as a description of N_9 with M32 and M40) is lifted to Q by CRT. The
  decisive-claim standard (`rules/COMMON.md`) asks for a second engine or a referee re-derivation (Sec. 6, item 1).

## 5. Reproduce (from the repository root; about 4 min per zero)

    swarm/sw run M56 swarm/M56/m56_qmodel.py 15                         # Q-model, 2.5 min -> runs/qmodel.pkl
    swarm/sw run M56 swarm/M56/m56_cert.py 1 6 1 0 0 -2/5 swarm/M40/runs/invQ_1_6_1.json 22 0.0625 0.065
    swarm/sw run M56 swarm/M56/m56_cert2.py swarm/M56/runs/cert_1_6_1_m2o5_k22.json 2000 150      # 30 s
    swarm/sw run M56 swarm/M56/t8_vPi.py swarm/M56/runs/cert_1_6_1_m2o5_k22.json                  # v vs Pi
    # second zero: the same with start 34 and bracket 0.46 0.483 (files *_k34*)
    SW_TIMEOUT=2400 swarm/sw run M56 swarm/M56/m56_run.py S1f 1 6 1 0 0 -2/5 swarm/M40/runs/invQ_1_6_1.json 0 100

## 6. Open ends

1. **Second engine** at y\*. Use M16's full bilinear stage-9 Jacobian with no kernel coordinates (M40's
   `t16_bruteforce.py` pattern, or the referee's `full_tangent.py`), evaluated in interval or exact rational
   arithmetic at the certified endpoint boxes x(t1) and x(t2). A fixed maximal minor of [J_oo | J dP | J du11] should
   change sign while the corresponding minor of J_oo does not. The jets x(t1) and x(t2) can be regenerated from
   `runs/cert_1_6_1_m2o5_k22*.json`.
2. **E_T(R)**: continue the real zero (y\*, s\*) of det S as (h, g) vary (a real surface), and watch
   sigma = det[v, k]. A sign change of sigma is a real point where (R_A) fails; there stage 10 is needed.
3. More zeros: about ten further crossings on S1f are uncertified. The tracker, made more robust, could map H_R on
   a grid of lines; this is useful only for E_T(R).
4. No cluster request is pending.
