# M19 result: MHS class (b), genuine integrability conditions in closed form; stage 11 on the rank-two stratum

Setting: the one-system of `SEARCH_INSTRUCTIONS.md` in Cartesian jets at a point (unknowns B, p and the profiles
C(p), D(p); u := (C B + grad p x B)/|B|^2), class (b) meaning u0 != 0 (g0 = grad p(0) != 0 or C0 != 0), with the levels
p_k -> k, B_k -> k+1, c_k -> k+1, d_k -> k+2. Details, proofs and checks: `theorem.md`; log: `NOTES.md`.

## 1. Proved (theorem.md)

**Lemma 1 (MHS analogue of M18's Lemma 1).** For L >= 4 and X in Z_{L-1}, X extends to stage L if and only if
[Phi]_{L-4}(X) = 0 (C(L-2,2) scalar conditions), where

    Phi = [Lap, u.grad] F + 2 u . grad( |grad B|^2 + B . curl(u + D(p) B) ),     F = |B|^2,

which equals Lap(u . grad F) - 2 u . grad[(B.grad) div B - B . curl E1] identically (E1 = curl B + u + D(p)B). So the
genuine conditions are the Taylor coefficients of the Laplacian of the quasisymmetry residual u.grad|B|^2, corrected by
the equations; [Phi]_{L-4} involves only levels <= L-1. Stage 11 = the 36 conditions [Phi]_7 = 0 on Z_10: no projector,
no level-11 unknowns. Proof: the identity Q = u.grad F = -F div E1 - grad p.E1 + (C+FD) E2 + (C'+D+C/F+FD') E3 (QS is a
first-order consequence of the one-system), the identity for Phi, and the top symbol: kernel L+7, cokernel
(L-2)^2 = C(L-1,2) (automatic syzygy div E1) + C(L-2,2) (Phi); the level-L unknowns reach Q only through
2(u0.grad)(B0.grad)h with h harmonic. Same structure as vacuum (M18: top kernel L+5).

**Lemma 2 (transfer, pressure-stream part).** The pressure-stream kernel directions p_{L-1} = psi (functions of the two
coordinates transverse to B0) transfer into the level-L conditions as (w . grad) Lap psi, w = 2 B0 x grad P(0)/F0,
P = p + |B|^2/2 (= 2 B0 x curvature). On U with C0 != 0, w != 0 automatically (QS at degree 0), so this part absorbs
exactly the polynomials independent of the B0-direction.

## 2. Exact computations (mod p at sample points; CLAIM level)

- Lemma 1 and 2 checked mod p (`lemma_check.py`, `transfer_struct.py`): identities, symbol, spanning, and at exact points
  of Z_{L-1}: solvable iff [Phi]_{L-4} = 0, both directions.
- Transfer rank L-1 out of L+6 (as in vacuum), = L-3 when S_u(0) = 0; 7 more conditions are absorbed by older fibre
  directions, so stage L adds C(L-2,2) - (L+6) conditions on lower data.
- **Agreement with the chart (M2/M9/M15):** exact points of Z_6 by linear algebra (stage 6 puts one condition on the 3-jet);
  at such points dim Z_6 = 46 and the conditions on the 6-jet are 10, 18, 25, 38, 57, 84 (stages 7..12). Hence
  dim pi_6(Z_10) = 8, exactly the chart's free family, stage 11 adds 19 (expected dimension -11, the chart's
  "overdetermined by 11"), stage 12 adds 27 (M15: 19, 27).
- **Stellarator-symmetric jets** (symmetry-line points, G = 0, outside U): genuine conditions 0,2,2,6,6,12,12,20,20 and
  transfer ranks 0,2,2,3,3,4,4,5,5 (L = 4..12), identical to M18's vacuum pattern; dim Z_6^inv = 31,
  dim pi_6(Z_10)^inv = 12, stage 11: expected dimension +1 (not overdetermined), stage 12: -10.
- **Relation to M2's chi:** the newest transfer image lies in ker((u0.grad)(B0.grad)) (exact, L = 6..9), so [(u0.grad)(B0.grad)Phi]_{L-6}
  (symbol (xi.u)(xi.B), M2's form with Phi for rho) survive the newest absorption.

## 3. Numerical (float64; CLAIM)

- Chart <-> Cartesian (`convert.py`): M2's stage-10 jet and X11's endpoints (newE, pin_curve, face_B_finer) convert to
  points of Cartesian Z_10 (all rows of level <= 10 at round-off, u = X_s): chart stage N = Cartesian stage N.
- `cfiber.py` (TOOL): projector-free Cartesian stage-11 objective, min over the exact stage-10 fibre over the 6-jet of
  |[Phi]_7|; at X11's endpoints 7.0e-8 / 1.8e-10 / 2.3e-7, small where X11's chart objective is small; coupling rank 17,
  with two of the 17 absorbing directions weak (1e-2 .. 1e-10) at the endpoints nearest X11's magnetic guard.
- Stellarator-symmetric jets (`invsolve.py`, seed 0, c0 = .6, log runs/invsolve_N11_s0.txt): stage-by-stage homotopy
  reaches stages 7, 8, 9, 10 with |F| ~ 1e-15, O(1) coefficients, rank two (|dF x dG|(0) .16 -> .03) and not symmetric
  (Killing ratio through degree 5: .27, .23, .11, .02 -- drifting towards the symmetric locus, as M18/X3 saw). At
  stage 11 the homotopy stalled at tau = .52 (|F| 5.9e-2 -> 2.8e-2). So the predicted 1-parameter invariant stage-11
  family (count +1) is NOT established numerically; one branch, no guard, inconclusive. (`inv12.py`, the stage-12 test,
  was prepared but not run.)

## 4. Stage 11 on U: status

Not decided. Lemma 1 restates it as 36 explicit polynomial conditions [Phi]_7 = 0 on Z_10 (equivalently, by Lemma 2 and
the transfer counts, 19 conditions on the 8-dimensional family pi_6(Z_10) after the 17 absorbed directions), with no
projector; the count is overdetermined by 11, as in the chart. No exact decision was reached: exact points of
pi_6(Z_10) need 38 nonlinear conditions on the 46-dimensional Z_6 (no rational or F_p points known), and no
factorisation or triangular structure forcing symmetry appeared. The degeneration seen by X11 (descent towards the
magnetic-symmetry and rank-one guards) coincides with two of the 17 absorbing directions becoming weak.

## Files
`cart.py` (exact/float Cartesian jets, Phi, Ccal, Syz), `lemma_check.py`, `transfer.py`, `transfer_struct.py`,
`ccount.py`, `zcount.py`, `inv_counts.py`, `convert.py`, `cfiber.py`, `invsolve.py`; logs in `runs/`.
