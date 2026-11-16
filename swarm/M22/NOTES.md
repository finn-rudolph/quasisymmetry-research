# M22 notes (stellarator-symmetric vacuum QS: zero strain along the symmetry line)

**Status (15 Nov, start):** reading done; first structural finding (hand, to be written up and machine-checked):
the propagation splits into an easy INDUCTIVE STEP (order >= 2, closed by M21's Lop at leading normal order, needs
only F' != 0 on the line) and a BASE CASE (zero strain on the line => first normal derivative of the strain zero,
equivalently u restricted to the line is affine in x), which is open and is the real content.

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
