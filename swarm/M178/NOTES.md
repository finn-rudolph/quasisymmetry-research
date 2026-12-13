STATUS 23:10 | now: mpmath precision runs (X31 axes, controls) | since last: closure.py + 13 float64 tests pass; X31 Bishop cross-check agrees to 2e-15 | next: precision runs, result.md

# M178 notes

## Environment
- The sandbox hides `.venv/bin/python` (a symlink into ~/.local), so `swarm/sw run` fails with "No such file".
  `swarm/M178/run.sh` replaces it: same cores (4-7), address-space cap, timeout, system python3 3.14 (numpy 2.4.6,
  scipy 1.16.2) + the venv's pure-Python mpmath 1.3.0. Unset BLAS thread counts + ulimit -v hang numpy's import;
  run.sh sets them to 1.

## Design (closure.py)
- Integrate the rigid motion G=[[R,X],[0,1]], G'=g G Xi, Xi=g[[Omega,e1],[0,0]] (speed g=ds/dt), each step from the
  identity by s-stage Gauss-Legendre collocation (linear stage equations solved exactly; R R^T preserved), compose step
  motions by pairwise tree reduction. Doubling table for refinement; DOP853 on the 12-dim Frenet system as an
  independent integrator; mpmath backend `closure_mp` for precision tracking.
- Errors per return (|dX|/L and rotation angle theta): err_int (two finest levels, floor 8u sqrt N, orthogonality
  defect), err_cross (DOP853), err_input (rigorous: d_SO3(R1,R2)(L) <= int |omega1-omega2| ds by bi-invariance).
- Structure: for T-periodic data the circuit motion g=(M,dX) decides every repetition: g^n=id iff n theta in 2 pi Z
  and pitch a.dX=0 (theta != 0), or dX=0 (theta=0). (theta, pitch) are conjugacy invariants (base-point free).
  Reported as `repetitions_to_close()`.

## Results so far
- test_closure.py: 13 tests pass (helix exact motion incl. direction & sign of tau, circle, planar control half-turn
  with zero skew part, X31 three axes 1 vs 3 periods, phi convention, sampled input, input-precision separation,
  refinement tables). File: swarm/M178/test_closure.py.
- X31 axes (x31_axes.py, runs/x31_axes.txt): one period pi/nu: theta = 2pi/3 to 1e-15, pitch ~1e-15 +- 3e-13,
  |dX| = 2.74495 / 2.61938 / 2.45268 (rho = 0, 1/5, 2/5) all perpendicular to the axis; 3 periods: |dX|/L ~2e-15,
  theta ~1e-15. Frenet (ours) vs X31's Bishop Taylor integrator: |dX diff|/L <= 2.4e-15, frame angle <= 2.2e-15.

## Pitfall found
- mpmath: T = 3*mpmath.pi/nu evaluated at the default 15 digits leaves a 4e-16 closure residual at 40 digits although
  the integration converges to 1e-23. Every constant and T must be at working precision. closure_mp now warns on float
  T and says so in its docstring.
