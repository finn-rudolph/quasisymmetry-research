STATUS 23:24 | now: done (result.md final) | since last: 'unfinished' verdict at Nmax, oscillation-aware start N, 19 tests pass (plain + pytest 9.2) | next: none; ideas in result.md

# M178 notes

## Environment
- The sandbox hides `.venv/bin/python` (a symlink into ~/.local), so `swarm/sw run` fails with "No such file".
  `swarm/M178/run.sh` replaces it: same cores (4-7), address-space cap, timeout, system python3 3.14 (numpy 2.4.6,
  scipy 1.16.2) + the venv's pure-Python mpmath 1.3.0. Unset BLAS thread counts + ulimit -v hang numpy's import;
  run.sh sets them to 1. pytest: symlinked the venv's pure-Python pytest, _pytest, pluggy, iniconfig, packaging,
  pygments, py.py into $TMPDIR/m178_pyext; `python3 -m pytest -q -p no:cacheprovider swarm/M178/test_closure.py`
  -> 17 passed.

## Design (closure.py)
- Integrate the rigid motion G=[[R,X],[0,1]], G'=G Xi, Xi=g[[Omega,e1],[0,0]] (speed g=ds/dt), each step from the
  identity by s-stage Gauss-Legendre collocation (linear stage equations solved exactly; R R^T preserved), compose step
  motions by pairwise tree reduction. Doubling table for refinement; DOP853 on the 12-dim Frenet system as an
  independent integrator; mpmath backend `closure_mp` for precision tracking.
- Errors per return (|dX|/L and rotation angle theta): err_int (two finest levels, floor 8u sqrt N, orthogonality
  defect), err_cross (DOP853), err_input (rigorous: d_SO3(R1,R2)(L) <= int |omega1-omega2| ds by bi-invariance).
- Structure: for T-periodic data the circuit motion g=(M,dX) decides every repetition: g^n=id iff n theta in 2 pi Z
  and pitch a.dX=0 (theta != 0), or dX=0 (theta=0). (theta, pitch) are conjugacy invariants (base-point free).
  Reported as `repetitions_to_close()`; `screw_residuals(k,tau,T,p,q)` gives the two smooth conditions for searches.

## Results (all numerical, internally checked)
- test_closure.py: 19 tests pass (runs/tests.txt, runs/pytest.txt); the last two added: Jacobian/rank 2, and
  unconverged (Nmax) -> 'unfinished' + rapidly oscillating data resolved. Helix exact motion (5 (k,tau) incl. tau<0, 3 circuits each) to
  1e-13; full-turn drift direction (tau T0 + k B0)/w with sign; circle; planar control (pos returns 1e-15, theta = pi
  to 1e-13, skew part < 1e-13, two repetitions close); X31 axes; input-precision separation (A shifted 1e-9);
  phi convention; sampled input (256 samples ok, 24 samples flagged); refinement tables; generic non-symmetric closed
  Fourier curve (k down to 0.017, tau to -103: closes, partial circuits equal the true curve in the initial frame to
  1e-13); Z3 curve without reflection symmetry (screw axis = symmetry axis, 3 repetitions); screw residuals; non-Frenet
  input flagged.
- X31 axes (x31_axes.py, runs/x31_axes.{txt,json}): one period pi/nu: theta = 2pi/3 (to 2e-15), pitch < 4e-15
  (+-3e-13), |dX| = 2.74495 / 2.61938 / 2.45268 for rho = 0, 1/5, 2/5, all perpendicular to the screw axis -> 3
  repetitions close; circuit 3 pi/nu: |dX|/L ~2e-15, theta ~1e-15 (budgets 1.6e-13) -> closed. Frenet (ours) vs X31's
  Bishop Taylor integrator (independent equations): |dX diff|/L <= 2.4e-15, frame angle <= 2.2e-15. mpmath 40 digits
  (N = 72/144, s = 12): 3-period residual |dX|/L ~3e-32, theta ~2e-31.
- precision.py (runs/precision.{txt,json}): helix full turn, planar 1 and 2 periods at 25 and 40 digits: residuals
  1e-22..1e-27 -> 1e-36..1e-44; |dX| - pi and theta - pi likewise.
- projection_probe.py: projecting step propagators onto SO(3) does not reduce errors; the product's orthogonality
  defect ~ N u overestimates the true error 10-100x (kept in err_int: conservative).

- jacobian_rank.py (runs/jacobian_rank.json): closure_jacobian vs central differences 3-9e-10; at the closed 3L0
  circuit of all three X31 axes: period-L0 perturbations (13 Fourier modes each for k, tau) give singular values
  11.7-12.4, 7.8-10.3, then <=1.7e-14 (rank 2); period-3L0 perturbations rank 6 (smallest sv 2.6). Image = twist
  about / slide along the one-period screw axis to 4e-15. Proof of rank <= 2 (result.md): d(g^q) g0^-q =
  sum_j Ad_{g0^j} xi = q P_fix xi, fixed space of an elliptic g0 = {twist about, slide along its axis}.
- Two Bash calls were denied (an `sed -i` edit; a run + inline `python3 -c` summary). Not retried; the edit was done
  with the Edit tool, the extra one-period rank computation was dropped.
- gray_zone.py (runs/gray_zone.json): A shifted by 1e-12 / 1e-13: float64 says returns/undecided resp. closed;
  closure_mp at 40 digits: MISMATCH 7.84413e-13 / 7.84413e-14 (and 2.4e-32 for no shift). 'returns' = within budget.

## Pitfall found
- mpmath: T = 3*mpmath.pi/nu evaluated at the default 15 digits leaves a 4e-16..1e-15 closure residual at 40 digits
  although the integration converges to 1e-23 (runs/x31_axes_T15digits.txt). Every constant and T must be at working
  precision. closure_mp warns on float T and says so in its docstring.
