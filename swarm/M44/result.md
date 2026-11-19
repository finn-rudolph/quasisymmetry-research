Last updated 2026-11-19 02:23 by M44 (Claude Fable 5.2)

# M44 result: no exact (W)-only example; a precise obstruction in the symmetric corner of the live branch

Definition used: weak quasisymmetry (W) (triple-product / symmetry-field form; with all lines closed: every line of a
flux surface carries the same |B| profile up to a shift). Not the Boozer form. Nothing here is a FOUND, and nothing
has been refereed. Proof-level text: `theorem.md`. Working notes: `NOTES.md`.

## 1. Results

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | The gate of the brief (M7's periodic planar S4 against the S3 control) cannot be read as an obstruction: M7's "floor" 1.9e-6 at M = 12 is an unconverged curved valley of an ill-conditioned least-squares problem (cond 1e11; 28 singular values in 4e-9..1e-4, carried by the top-order normal components at the curvature zeros; Gauss-Newton predicts a 90 % decrease of the residual, the actual gain is 55 % of the prediction at steps of 8e-4). With M7's constants fixed or freed the value keeps falling slowly (1.82e-6 -> 1.78e-6 in 60 trust-region steps); at M = 16 the same picture (9.0e-7 after 25 steps, still falling, tails 2.5e-4, same flat directions). Neither a floor nor a solution; not decidable by this solver in float64. | numerical, float64 | `gn.py`, `tr.py`, `spec.py`, `runs/drive_a.txt`, `runs/b_N4_M12_p1_fix.txt` |
| 2 | L2's branch has a small parameter c_a with a symmetric limit: at c_a = 0 the axis is straight and the axisymmetric closed-line bumpy cylinder (B_phi = 0) belongs to the cylinder version of the branch. First order in c_a is the linear problem "S.B0 = A(psi) psi^(-1/2) cos(phi) grad(psi) + psi^(1/2) C(psi) sin(phi) grad(phi), div xi = 0" for a displacement xi (S its strain). | derivation by hand; checked exactly against the Eulerian linearised MHS equations and the linearised triple product | `theorem.md` Sec. 1, `corner/check_euler.py`, `corner/check_euler5.py` |
| 3 | Normal form: order r gives no condition (axis slope proportional to the flux-tube radius g = B0^(-1/2)); order r^3 is a polynomial flow on (g, g', g'', y) with three constants (a 4th-order ODE for g; solvable, 7-parameter family); order r^5 is one polynomial relation Rt = 0 along that flow, affine in three new constants. | exact (sympy, flint), five cross-checks | `theorem.md` Prop. 1, `corner/gy.py`, `corner/Rt.txt` |
| 4 | Obstruction: if B0 has a critical point on the axis (every periodic profile does), no first-order (W) bending of the symmetric base survives order r^5: at the extremum (normalised by the scalings) the invariance conditions E_k, k <= 13, have no common zero. First y = 0 is forced (the profile would be mirror symmetric about its extrema), then the y = 0 system is empty. | exact over Q, given the polynomials E_k of result 3: explicit Nullstellensatz certificates (sum of cofactors times 4x4 minors = h^9 resp. h^18; rationals up to 4924 digits) verified by python-flint and independently by Singular, for minima and maxima; the ideals are also [1] modulo 65521, 32003 (msolve, Singular) and 2147483629; controls: 142 points at K = 11, positive-dimensional at K = 9, non-unit on the slice containing the trivial component | `theorem.md` Prop. 2, Sec. 4a; `corner/cert_minors.py`, `check_cert_sing.py`, `cert_la.py`, `gy_slice.py`, `sing_slice.py`, `corner/runs/` |
| 4b | The same at inflection points of g = B0^(-1/2) (g'' not identically 0). | CLAIM: [1] modulo 65521 and 32003 (msolve) | `theorem.md` Sec. 4 |
| 5 | Generic failure: at random rational points of the order-3 flow the order-5 system has no solution (exact ranks); the explicit order-3 solutions g'^2 = c g^4 + d and g = z^0.71602 fail order 5; ten slices through generic points (g g''/g'^2 = 3/7, -5/3 at two primes; 1/5, 1, 2, 5, 12, -1/4, -1, -3 at one) are unit ideals. | exact / CLAIM mod p | `corner/ord5_num.py`, `corner/quartic.py`, `corner/power_scan.py`, `corner/gy_slice.py` |

Reading. The only live branch for a (W)-only torus (L2: regular axis, B0 varying, closed lines) cannot be reached by
deforming a symmetric closed-line equilibrium of mirror type (families analytic in the amplitude whose leading
non-axisymmetric term is the bending; `theorem.md`, Consequence): the overdetermination that L2 counted (planar: at
Phi_6) appears in the corner already at r^5, because the functions that absorb Phi_3..Phi_5 in the generic count
(nu, g_2, g_4) are frozen to their symmetric values at first order in the bending. This also covers tori with many
field periods that tend to a bumpy cylinder, and vacuum bases with their axisymmetric foliation (P1 = P2 = 0).
It says nothing about the branch at finite c_a, where planar S4 has local solutions (X1) and S5 is open (X14).

## 2. What failed or was not done

- No exact example, no candidate. Closed-form ansatz classes looked at by hand and discarded (not new evidence):
  fields linear in the transverse coordinates with B_z = b(z) (exact MHS family; (W) forces axisymmetry), flux
  surfaces swept by congruent field lines under surface-wise isometry groups (lead to B0 constant on the axis).
- The gate solver: see result 1. A resolved floor or a converged solution of the periodic planar S4 / S5 problem needs
  a formulation without the flat directions (the two-point connection problem between the curvature zeros), or
  higher precision; not attempted further.
- Profiles on which g' g'' has no zero (g = B0^(-1/2); monotone and convex or concave on the whole segment): only
  the ten sampled slices; a statement for all values of g g''/g'^2 needs that value symbolic (9 variables: no answer
  in 13 min locally). Not needed for periodic profiles.
- Exactness over Q for the inflection and generic slices (modular only). Singular `std` / `modStd` over Q on the
  full extremum systems gave no answer in 10-20 min; the certificates through the 4x4 minors replaced them.
- Bases with B_phi != 0; limits c_a -> 0 onto a non-axisymmetric straight-axis (W) field.
- The one profile that passes order r^5: g'' = 0 identically (B0 = 1/(z - z0)^2, the monopole field on the axis, with
  P1 = P2 = 0 and one linear relation among the constants; `corner/conical.py`, exact). It is not periodic and B0 is
  unbounded, so it gives no closed axis; orders beyond r^5 were not examined.

## 3. For KNOWLEDGE.md (candidate entries)

- Corner of the closed-line (W) branch: L2's branch does not bifurcate from axisymmetric B_phi = 0 closed-line
  equilibria: first-order obstruction at r^5 for every base whose B0 has a critical point (exact over Q with
  certificates, given the computer-algebra normal form; unrefereed). Scope and files as above. Reopen if: a base
  with B_phi != 0, or a non-symmetric straight-axis (W) field as the limit.
- Exact unit ideals: when the system is affine in some unknowns, pass to the minors of the coefficient matrix (fewer
  variables), homogenise, and solve the Macaulay system for cofactors: explicit certificates in seconds where
  Singular std / modStd over Q gave nothing in 20 min (adds to K23). Singular pitfall: 15/224 on ints is integer
  division; write number(15)/number(224).
- Reading a least-squares stall: M7's planar S4 number (K12, PRIOR_ART of M44) was neither converged nor a floor; the
  spectrum of the Jacobian at the endpoint (flat directions with O(1) Gauss-Newton steps) shows it. Check the spectrum
  before quoting a floor (adds to K24).
- Method: a near-axis tower linearised about a symmetric member reduces to a polynomial flow plus invariant
  relations; "relation vanishes along a trajectory" is decided by the ideal of its Lie derivatives at a point every
  trajectory of interest must visit (here: an extremum of B0, after using the scalings), in few variables.

## 4. Pending

Nothing is running and there is no cluster request. Files larger than 2 MB are not in git and are regenerated by
the commands in `theorem.md` Sec. 6: `corner/ek.pkl` (only for `ek_search.py`), `corner/runs/certminors_*_B_*.pkl`
(1 min each), `corner/runs/cert_min_A_K9_D8.pkl` (15 min).
