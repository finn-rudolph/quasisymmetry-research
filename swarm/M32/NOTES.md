# M32 NOTES

**Status (17 Nov 08:25):** reading done; near-axis dictionary of the axis-type second jet derived by hand (Sec. 1,
not yet machine-checked); engine wrapper `ad_gen.py` (M27's adapted variables, M25's engine by path) runs.
Next: machine check of Sec. 1; stage-9 solution set over (h, g, s), s != 0 (direction 4); Jacobian at symmetric jets.

## 1. Near-axis dictionary at the crossing point x0 (hand derivation; evidence: heuristic until checked)

Normal form at x0: B(0) = e_z, u(0) = e_z (a = 0), k = 1 (curvature of the axis = 1, Frenet normal n = e_x = the
symmetry line, binormal b = e_y), Hess chi(0) = [[0,h,1],[h,0,0],[1,0,0]], Du(0) = [[0,r,1],[t,0,0],[-1,0,0]],
r = h - g/2, t = 2s - h + g/2. Landreman-Sengupta first order (helical angle vartheta, X1 = (etabar/kappa) cos,
Y1 = (kappa/etabar)(sin + sigma cos), nu = (iota_0 - N)/l' = helical transform per unit length, dot = d/d(arclength)),
u = (1/G) d r/d phi at fixed (r, vartheta):

    transverse block of Du in the Frenet frame (n, b) = [[-kappa'/kappa, -tau], [kappa^2 sigma'/etabar^2 + tau, kappa'/kappa]]
    transverse block of Hess chi / B0             = [[-P, -T], [-T, P]],  P = kappa'/kappa - nu sigma,  T = tau + nu etabar^2/kappa^2
    (symmetry of the second matrix IS the Riccati equation  sigma' + nu (etabar^4/kappa^4 + 1 + sigma^2) + 2 tau etabar^2/kappa^2 = 0)

At a stellarator-symmetric point (kappa' = 0, sigma = 0), kappa = 1, B0 = 1:

    r = -tau,     h = -(tau + nu etabar^2),     g = -2 nu etabar^2,     s = sigma'/(2 etabar^2),
    Hess psi(0) = diag(nu/etabar^2, nu etabar^2, 0) = diag(2h - 2s - g/2, -g/2, 0),   elliptic iff g (g - 4h + 4s) > 0.

r = -tau is intrinsic: differentiate u(F) = 0 along b at an axis point (grad F = 2 F0 kappa n on the axis).
So the three parameters (h, g, s) of (AX) ARE the first-order near-axis data (tau, nu, etabar) at the symmetric point,
(E0) at x0 is the Riccati equation, and

    (AX)(i)  <=>  sigma'(x0) = 0  <=>  tau = -(nu/2)(e + 1/e), e = etabar^2/kappa^2
             <=>  Hess_perp chi = (|B|/2) [J, Hess_perp psi] at x0 (J = rotation by pi/2 in the normal plane)
             <=>  d(grad F . grad G)/d(arclength) = 0 at x0

("the flux-surface ellipse does not rotate against the Frenet frame at the symmetry point": Mercier's formula with
d' = 0.) General axis point (no stellarator symmetry): transverse strain of u on the axis = 0 iff kappa' = 0 and
sigma' = 0; if that held along a whole axis, kappa, sigma, tau would be constant (helix).
Orchestrator's (*) checked by hand: correct, with the remark that in terms of the helical angle the symmetry field is
d/dphi alone, so the off-diagonal strain is kappa^2 sigma'/(2 etabar^2) (no d/dtheta contribution).

## 2. Tools

- `ad_gen.py`: gen(L, p, h0, g0, s0) = M27's ax3_adapted.py as a module (conditions per nominal stage in the adapted
  variables a_j, s_j, n_j; symmetric jets = {s_j = n_j = 0}); `ad1_look.py` prints sizes. `m32lib.py`, `msrun.sh`:
  copies of M27's helpers with cores 6-9, 2 GB.
- Sizes at (h0, g0) = (1, 6), s0 symbolic, constant-pivot elimination only: stage 5: 1 condition (12 terms), stage 6: 2
  (63 terms), stage 7: 6 (254), stage 8: 6 (824), stage 9: 16 (6000 terms, degree 18), stage 10: 16 (13116 terms, deg 21).

## Dead ends

(none yet)

## Next steps

1. Machine check of Sec. 1 (independent first-order near-axis field, or M23's variables).
2. Direction 4: dimension / components of the stage-9 set over (h, g, s) with s != 0; which stage-10 conditions kill it.
3. Jacobian of the stage-10 system at symmetric jets in ALL non-symmetric directions (including s0): local isolation.
4. Direction 2 (grading) and 3 (complex slices).
