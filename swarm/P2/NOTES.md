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
  with phi about z (axisymmetric = phi-independent coefficients), field periods nfp, equations E1..E5 in the
  docstring of `nae.py`; solver `gn_solve` = Levenberg-Marquardt through the SVD (rank-deficiency safe).
- VALIDATED (`val2.py qa 8`): fixed axis R = 1 + 0.045 cos 3phi, z = -0.045 sin 3phi, etabar = -0.9 gives
  iota0 = 0.418307004 against pyQSC 0.418306910 (difference = Fourier truncation at nf = 8). Checks E1-E4 to
  order 2 incl. the sigma equation. E5 and orders 3, 4 are checked only by the existence of axisymmetric
  solutions with residual -> 1e-10 (weak). QH case (`val2.py qh 8`) not run yet.
- `run_tower.py` (free axis, QS): unconstrained solves of P_2, P_3 crawl towards axisymmetry (residual 1e-9
  at non-axisymmetry 4e-3, then 5e-10 at 2e-4), like the jet searches in the report.
- `obstruction.py` / `obs2.py`: F_N(eps; nf) = min residual of P_N with one axis Fourier coefficient frozen
  at eps (cos(nfp phi) mode, radial component, rotating frame), free axis otherwise.
  nfp 3, eps 0.03, 80 iterations each, not fully converged (`obs_nfp3_e03.txt`), nf = 3, 5, 7:
    N=2: 2.8e-5, 1.1e-8, 6.0e-12   (clean exponential decay: non-axisymmetric P_2 solutions exist)
    N=3: 4.5e-6, 2.9e-7, 1.5e-8    (decays by ~17 per two modes; floor not reached, if any)
    N=4: 5.4e-5, 3.0e-6, 5.7e-7    (decay slowing: 18, then 5)
  nfp 2, eps 0.1 (`obs_nfp2_e10.txt`, 150 its, running): N=2 nf=3: 1.5e-6; N=3 nf=3: 1.1e-5.
  Caveat (C5 warning): p'(0) is free and drifts small in P_2 (1e-3); rerun with p'(0) frozen (7th argument).
- Heuristic count (free functions of phi minus QS conditions, cumulative): order 0: +1, order 1: +2,
  order 2: +1, order 3: -1, order 4: -4 (free: boundary harmonics m=1 | m=0,2 | m=n+1; conditions: n+1 per
  order). Matches Garren-Boozer. So P_2 should have a 1-function family and P_3 should be overdetermined by
  one function; the numerics must show a floor in F_3 if this is right. Not yet seen: open.
- On the axis: S = 0 there iff kappa and sigma are constant (then tau const from the sigma equation), i.e.
  S|axis = 0 iff the axis is a helix with a constant ellipse in the Frenet frame (closed: circle). Proof:
  normal block of grad u on the axis is l' tau J + M' M^-1 with M = [[eta/kappa, 0],[sigma kappa/eta,
  kappa/eta]], symmetric part zero iff M^T M constant.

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
2. Converge `obstruction.py` (more iterations, nf up to 9-11, eps 0.03 and 0.1, nfp 2 and 3): does F_3, F_4
   decay with nf (solutions) or saturate (obstruction, then fit F ~ eps^k)?
3. Nullity of the Jacobian of P_N at converged solutions (dimension of the solution set).
