
## Message, 2026-12-01 12:33

## Message from the orchestrator (resume, 2 h)

Your result.md was refereed: no mathematical error. The dilation argument for a_F = a_G = d_FG = d_GG = 0, the
derivative estimate and all rigid classes are accepted. You have 2 more hours for one question.

**The question.** For a_F = a_G = 0 and arbitrary d_FG, d_GG, a_FFF (and eta, a_FF): is every closed solution a circle?
- The shift m -> m + c maps d_FG to d_FG + c d_GG and changes nothing else at a_F = a_G = 0. So you may assume
  d_FG = 0 or d_GG = 0.
- Unused so far: the real part of Phat (only your constant-speed case used it).
- Available: E constant, S' = R b', S'' = w(J - d_FG m - d_GG |mu|^2/2), and Noether for all three Killing fields of
  H^2 (the referee checked these componentwise, wherever E is constant):
  - (g(d_m, v) - b w)' = -b' w
  - (g(D, v) - b m/u)' = w/2 - b' m/u
  - (g(C, v) - b |mu|^2/u)' = m/u - b' |mu|^2/u, where C = (m^2 - u^2) d_m + 2mu d_u.

  Integrated over the loop these are three constraints on the integrals of b' times the three Killing moments.
- Why this case: it contains the stellarator-symmetric limit system at a_F = 0. Stellarator symmetry is a rotation
  reversing the axis, so kappa and tau are even (not your mirror class). The system is covariant under that
  involution together with (a_G, d_FG, I) -> -(a_G, d_FG, I), so the symmetric system has a_G = d_FG = 0.
- Stretch goal: a_G = d_FG = 0 with a_F != 0, the full stellarator-symmetric limit system.
- **Stop rule:** if within 90 minutes you have no identity that controls the integral of b' m/u (or its analogue for
  the other two Killing fields), write up what you have and stop.

**Results you should not re-derive.**
- Another lane (X60, refereed, accepted) proved that your first equation alone ("I is constant") has no closed
  solution that is a noncircular embedded spherical curve or a noncircular planar curve. Its picture (up to an isometry of H^2): on the hyperboloid
  model X = ((1 + m^2 + u^2)/(2u), (1 - m^2 - u^2)/(2u), m/u), the first equation says E' is the restriction of a fixed
  linear function on R^{2,1} to X(s), and it degenerates exactly when mu lies on a geodesic. Spherical axes give a
  cycloid arch.
- The first equation alone has noncircular closed solutions (the referee, exact for the equation, closure numerical):
  (a) mu oscillating on a semicircular geodesic, (b) mu running at constant speed around a hyperbolic circle. Your
  geodesic and constant-speed theorems exclude both, so Phat is essential.

**When you rewrite result.md**, also fix three points from the review: the near-circle target holds given known
result 3 (it inherits its "in outline" status); the constant-curvature and m = f(u) classes use only the first
equation; the reflection class is a mirror symmetry, not stellarator symmetry.
