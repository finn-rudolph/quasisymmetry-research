# P2 notes (global nonexistence)

Status (11-12, after the 18:35 stop and 22:20 restart): identities written and proved (`identities.md`);
near-axis solver with unknown axis written (`nae.py`), validation NOT yet passed (see "In progress").
Sync at least every 10 minutes from now on.

## Done
- `identities.md` (proved, short proofs): normal form (N): with the flux label fixed so that L_u B^flat = 0,
  J = -p'(psi) u - C'(psi) B, B x u = grad psi, u.B = C(psi); starred Shared facts (L_u B^flat = (C'-D)dp,
  S B = (C'-D) grad p/2, D = (CT)'/T) are correct. u-orbits are closed where |B| varies on the surface, period
  constant in the normalised label. Regular axis forces M = 1 (free circle action). Lagrangian form:
  x(psi,s,t), x_s = u, x_t = B, with x_t.x_t = B^2(psi,t), x_t.x_s = C(psi), x_t.x_psi = W(psi,t),
  W_t = d_psi B^2 + p', det = 1. Strain components: S_11 = -(B^2/2|grad psi|^2) u.grad|u|^2, etc.
  Hyperbolic-plane picture (loop of quotient metrics, speed 2|S|).
- Failed attempts recorded in `identities.md` I5: no identity of differential order <= 2 in u gives a sign
  (Maxwell stress, Bochner, d^2 det g_s, Gauss-Codazzi on one surface, zero count of S on tori/discs).

## In progress: near-axis tower with unknown axis (`nae.py`)
- Problem P_N: Boozer coordinates (r,th,ph), psi = r^2/2, Cartesian unknowns x_n(th,ph) in the frame rotating
  with phi about z (so axisymmetric = phi-independent coefficients), field-period number nfp, equations
  E1..E5 in the docstring of `nae.py`. Solved by least squares (scipy trf, JAX Jacobian).
- Validation target (pyQSC "r1 section 5.1"): axis R = 1 + 0.045 cos 3phi, z = -0.045 sin 3phi, etabar = -0.9,
  I2 = 0 gives iota0 = 0.418306910215178. Script `dbg1.py N nf` (N = 2, qs=False, axis fixed).
  State at the stop: N = 1 run did not converge cleanly (residual 2e-3 after 300 evaluations, iota0 ran away
  because it is undetermined at N = 1); N = 2 run was cut off. Suspects: (a) rank deficiency makes trf slow,
  (b) residual floor from Fourier truncation of the Frenet frame, (c) a sign/convention bug. Not resolved.
- Planned experiments once validated: dimension of the solution set of P_N (N = 1..4) at non-axisymmetric
  solutions; does any non-axisymmetric solution of P_3 survive P_4.

## Ideas not yet pursued
- Trigonometric-orbit lemma: if x(psi,s,t) is a trigonometric polynomial of degree K in the symmetry angle s,
  the top Fourier mode a = x_K satisfies a_t.a_t = 0, a.a_t = 0, a_t.a_psi = 0 (null conditions). For K = 1
  this forces the u-orbits to be coaxial circles (axisymmetry) in a few lines (sketch only, degenerate cases
  mu = 0 and a_t = 0 not written). General K: triangular system mode by mode, 9K complex equations for 3K
  unknown functions of (psi,t). Not written up, not a lemma yet.

## Dead ends
- See `identities.md` I5.

## Next steps
1. Read the bulletin, referee the pending claims (C1, C2, C3, C6).
2. Get `nae.py` validated (start with N = 1 and the exact first-order solution as initial guess, check each
   residual part; then N = 2 and iota0).
3. Run the P_N experiments.
