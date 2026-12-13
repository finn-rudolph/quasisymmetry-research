STATUS 11:34 | now: writing proof.md (finite order: rotation continues for A(0)=0 and A(0)!=0) | since last: symbolic checks second_factor.py, rows.py pass; low modes closed by a two-point bootstrap, no resonance condition | next: j=infinity note (isodynamic shells = lambda(psi) times a unit-strength field), result.md

# M181 notes

Started 11:09. Deadline 15:09.

## Working picture (to be checked, 11:20)

* `F_* = H/J` of X155 equals `rho T(calH) / ((1+eta) N(calH))`, `calH = p + F/2`: the slope of the level curves of
  `calH` against the flux surfaces. This is the same quantity as S6's transversality of the binormal.
* Leading coefficient `F_j` of `F_*` in flux is never constant on the closed meridian (any A, any j >= 1): for
  j >= 2 it would give `T f_j = c/b`, c != 0, with zero integral; for j = 1 an exponential in arclength.
* Second factor of `a_21` for general A at leading order: `3 G'^2 - 2 G G'' - (2 pi' + pi^2) G^2`,
  `pi = p_u/I'`, and `exp(int pi dI) = b^2` on an isodynamic join. Degenerate only for `G = c/b^2`, excluded by
  periodicity of `F_j`. First factor: `S^ = -2 t (1+eta)` on the join, order zero.
* Low modes at A != 0: the limit system leaves only `h, s_0`; dies if `n q(psi_0)` is not an integer. Resonant
  join needs more.
