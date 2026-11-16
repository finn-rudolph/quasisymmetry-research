# M22 notes (stellarator-symmetric vacuum QS: zero strain along the symmetry line)

**Status (15 Nov, 20:35):** (1) INDUCTIVE STEP proved by hand (Lemma 1: S_u = O(rho^2) on the line and F' != 0
=> u Killing; write-up in theorem.md in progress). (2) BASE CASE (zero strain on the line => quadratic part of u at
every line point vanishes): TRUE at invariant stage 9 on 8 fixed zero-strain second jets, exact mod 32003 (msolve:
ideal + T*alpha - 1 is the unit ideal; base ideal = the linear Killing ideal), incl. the umbilic slice h = 0 and the
axis slice a = 0. At stage 7 it is FALSE (non-Killing components, dim 3, degree 32; 3-jet projection = one relation).
Parametric version (h, r free; then a free) running. See Round 2 below.

## Setting
E: Delta chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1. sigma(x,y,z) = (x,-y,-z), chi odd, u anti-invariant,
line l = x-axis. On l: B perp l, u perp l, grad F parallel l, G = 0, S_u has the single component S_x,perp
(perp = direction orthogonal to l and B). rho = distance to l.

## Round 1 (hand derivations, not yet machine-checked)
1. Zero strain on l <=> Du|_l = omega(x) x  with omega = e_x x u0'(x), u0 = u|_l. The osculating Killing field K_x is
   constant along l iff u0'' = 0. First normal derivative of S on l: S_1 = alpha (e_x e_x - e_perp e_perp),
   alpha = -u0''.(y,z).
2. INDUCTIVE STEP (n >= 2): if S = O(rho^n) then u = K + w, w = O(rho^(n+1)); leading part w_(n+1)(x; y,z);
   tr S = 0 and S B = 0 force w_(n+1) = c(x) y^(n+1) e_x (y = coordinate perp to l and B0(x)): exactly X27's example
   u = (4y^3,0,1). Then Lop(S) = div(S grad F) + 2 Hess chi : grad_B S (M21 Lemma A) at order rho^(n-1) gives
   F'(x) c(x) n y^(n-1) = 0. So c = 0 where F' != 0. Hence S = O(rho^2) on l  =>  S = 0 to infinite order => u Killing.
3. BASE CASE: need u0'' = 0. Level-2 relation: u0' = Hess_perp(F) u0 / F' on l (from u(F) = 0 and zero strain).
   Stage-5 (Lop at order rho) gives ONE linear relation (*) between alpha_y, alpha_z with coefficients from the
   3-jet of chi; the other stage-5 condition fixes a level-4 junk coordinate. More relations needed: go deeper.

## Plan
- write the inductive-step lemma with a machine check (theorem.md);
- base case: exact jet computation at a line point (invariant stage-L system + line conditions s^(j) = 0),
  first over fixed zero-strain second jets (mod p), then structure / parametric; M20's level-set form
  (Codazzi + L1 on the level set chi = 0, reflection across l) as the second angle.

## Round 2 (exact computations, mod p; CLAIM level)
Tools: `line_model.py` (X29's InvariantModel + the line conditions [x^j](d_y u_x + d_x u_y)(x,0,0) = 0 for levels
3..L-1, top level compatibility-only), `sweep_line.py` (msolve over slices), `show_eqs.py`, `elim7.py`,
`to_singular.py`, `line_param.py` (X29's ParametricModel + line conditions; free subset of a, h, omega = r).
- Level 3 with the line condition: 3 kernel coordinates k3v0 (Killing potential freedom; W = -8 k3v0 - 4 on the
  slice (1,1,1,1,-1)), k3v1 = -alpha_y/2, k3v3 = alpha_z/2; u_2 is determined by (alpha_y, alpha_z) as predicted:
  u_2 = (x(alpha_y y + alpha_z z), -alpha_y (x^2+y^2)/2 - alpha_z y z, alpha_z (y^2 - x^2)/2).
- Stage 5: ONE relation, linear in alpha: (k3v0 - 3/2) k3v1 + (6 k3v0 + 3/2) k3v3 = 0 on that slice (the relation (*)).
- Stage 7 (slice (1,1,1,1,-1), p = 32003): 15 equations in 7 active variables, dimension 3, degree 32; the
  elimination ideal in the level-3 coordinates is (*) alone. So non-Killing zero-line-strain jets exist at stage 7.
- Stage 9: 46 equations, 9 active variables; leading ideal [k3v1, k3v3, k4v1, k4v2]: the variety is the Killing
  family (free: k3v0, k4v0, k5v0, k6v0, k7v0). T*alpha_y - 1 and T*alpha_z - 1 give the unit ideal. Same on
  (2,1,1,-1/2), (1,-3,1/2,-2), (3,1/2,1,2/3), (1/2,2,1,-3), (-1,1,1,5), the umbilic (1,0,1,1) and the axis slice
  (0,1,1,2) (msolve < 1.5 s each). File runs/sweep_sw1_p32003_L9.json.
