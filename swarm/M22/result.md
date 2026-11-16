# M22 result: stellarator-symmetric vacuum QS fields, the two degenerate alternatives on a symmetry line

(Preliminary version, written while runs are still going; the final status line is at the top of NOTES.md.)

Setting: E = {Delta chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1}, B = grad chi, F = |B|^2, G = B.grad F,
W = det(grad F, grad G, B). sigma = rotation by pi about the line l (x-axis); chi odd, u anti-invariant (for an odd
chi the witness can be symmetrised; it is anti-invariant when unique). On l: B perp l, u perp l, G = 0,
grad F parallel to l, grad G = g (e_y - a e_z) perp l, W = 2 k g, and the strain S_u has the single component
s = S(e_x, e_perp). Invariant normal form at a point of l (X27): B0 = e_z, u0 = (0,a,1),
Hess chi = [[0,h,k],[h,0,0],[k,0,0]], Du = [[0,r,ah+k],[t,0,0],[-ah-k,0,0]], s = (r+t)/2, F' = 2k.
rho = distance to l. "Stage L" as in M16; "line conditions" = vanishing of the Taylor coefficients in x of a
function restricted to l, to the order the stage sees.

For an analytic stellarator-symmetric vacuum QS field the functions s(x), g(x) on l are analytic, so one of three
cases holds on l:  (1) s and g both not identically zero (then points with s != 0, W != 0: the pointwise problem of
X29, not this lane);  (2) s = 0 on l (zero strain along the line);  (3) g = 0 on l (dG = 0 along the line), s not
identically zero. This lane treats (2) and (3).

## 1. Proved (LEMMA; hand proofs in theorem.md, exact symbolic checks)

**Lemma 1 (propagation from second order).** chi harmonic near l with B != 0, B perp l and vanishing normal Hessian
block on l (true for odd chi); v in V(B) = {div v = 0, S_v B = 0}; F' != 0 on a dense subset of l. If S_v = O(rho^n)
on l for some n >= 2, then S_v = O(rho^(n+1)). Mechanism: v = Killing + c(x) eta^(n+1) e_x + O(rho^(n+2)) (eta the
coordinate perpendicular to l and B0), and harmonicity of (v - K).B at normal degree n gives c F' = 0.
**Corollary 3.** For an analytic solution with F not constant on l: if S_u and its first derivatives vanish on l
(equivalently: S_u = 0 on l and u restricted to l is affine in x; equivalently the 2-jet of u at every point of l is
that of a Killing field), then u is Killing, i.e. B is Euclidean-symmetric.
The hypothesis F' != 0 is necessary (chi = z, u = (4y^3,0,1), X27), and the step fails for n = 1
(chi = z, u = (xy, -(x^2+y^2)/2, 1)). Files: theorem.md, lemma1_check.py, runs/lemma1_check.txt.

**Proposition 2 (what zero strain on l means).** If S_u = 0 on l: Du = omega(x) x on l with omega = e_x x u0'(x),
u0 = u|_l; the osculating Killing field turns along l with rate omega' x (q - p_x); the first normal part of the strain
is alpha (e_x e_x - e_perp e_perp), alpha = -u0''.(y,z); the quadratic part of u at a line point is an explicit
function of (alpha_y, alpha_z); for the witness u0' = (Hess_perp F / F') u0. So case (2) reduces to the BASE CASE
    B: zero strain along l  =>  alpha = 0 on l  (u|_l affine in x).

**The helical rank-one family (exact).** chi = d phi + c Z (cylindrical coordinates about an axis A perpendicular to
l), u = alpha(R) d_phi + beta(R) d_Z, alpha d + beta c = 1, alpha(R) arbitrary: solutions of E, stellarator-symmetric
about the radial lines through A, G = 0 identically (|B| constant on field lines, W = 0), strain on the line
s = (R^2 c^2 + d^2) alpha'(R)/(2Rc). Their second jets are exactly the hypersurface  a h^2 = k (r - h)
(helical_check.py, runs/helical_check.txt, exact sympy). B is helically symmetric; u is Killing iff alpha' = 0.

## 2. The base case B at stage 9 (CLAIM: exact computations over F_p on fixed second jets)

Model: X29's exact invariant exporter (constant-pivot elimination, no component lost) plus the line conditions
[x^j](d_y u_x + d_x u_y)(x,0,0) = 0 at levels 3..L-1 (`line_model.py`); msolve for the ideal with T*alpha - 1.
- **B(9) holds on all 54 zero-strain second jets tested**: for (a,h,k,r,-r) in the lists below, every invariant
  stage-9 jet with zero line strain (over the algebraic closure of F_p) has alpha_y = alpha_z = 0, i.e. the quadratic
  part of u vanishes. p = 32003: 8 slices (`runs/sweep_sw1_p32003_L9.json`); p = 65521: 46 slices
  (`runs/sweep2_L9_p65521_seed1.txt`), including a = 0 (the axis point; also with W = 0), h = 0 (umbilic), r = 0,
  k = -1, and 30 seeded random rational slices. On generic slices the whole ideal is the LINEAR ideal
  (k3v1, k3v3, k4v1 - ., k4v2 - .): the solution set is the Killing family (one free coordinate per level), reduced.
- **B(7) is false**: at stage 7 the variety has dimension 3 and degree 32 on (1,1,1,1,-1); its projection to the
  3-jet is the surface (k3v0 - 3/2) k3v1 + (6 k3v0 + 3/2) k3v3 = 0 (one relation, linear in alpha, the first hidden
  condition), not the Killing line.
- Positive control: on (a,0,0,0,0) (F' = 0) the explicit non-Killing solutions chi = z, u = (xy, a-(x^2+y^2)/2, 1)
  exist and the model keeps them (T*alpha_y - 1 not unit).
- Equations needed on (1,1,1,1,-1): degree <= 7 (42 of 46); no small subsystem.
Not done: all second jets (parametric), and Q. See Section 5.

## 3. The dG = 0 alternative, route 4 (CLAIM: exact mod p on fixed second jets; exact family)

dG = 0 along l <=> g = 0 <=> W = 0 on l <=> B(B(F)) = 0 on l (in M20's chart F_tt(psi,0) = 0). At the axis crossing
grad_perp G = -2 F0^(3/2) Q J kappa, so this needs Q_perp,perp = 0 there: X27's unresolved case (singular Q).
Model: `wline_model.py` (conditions [x^j] d_y G(x,0,0) = 0, j <= L-4; strain free).
- **Off the hypersurface a h^2 = k (r - h): no stage-9 jet with W = 0 along l and s != 0** (unit ideal on 40 of
  40 slices, p = 32003, incl. a = 0 with h != r, h = 0, k = -1 and 30 random ones; `runs/sweep3_L9_p32003_seed1.txt`).
  At stage 7 such jets still exist.
- **On the hypersurface** (11 slices, incl. a = 0, h = r, where W = 0 is forced by the 2-jet, and h = r = 0):
  non-unit; the variety is linear with one free coordinate per level (stages 9, 10, 11), and at random points of it
  G = B.grad F vanishes identically through the computed degree (7 at L = 9, 9 at L = 11) and W likewise
  (`wline_family.py`): these are jets of fields with |B| constant along field lines, as in the helical family.
- Positive controls: constant B with stream-function witnesses, and the purely toroidal field with
  u = d_phi + w(R) d_Z, are found by the model.
So, at the level tested: in case (3) the field has G = 0 to the visible order at the line points with s != 0.
For a field this gives G = 0 identically only if the statement holds at every stage (tested: 9, 11).

## 4. What this gives for the stellarator-symmetric vacuum problem (conditional statement)

Let (chi, u) be analytic, stellarator-symmetric, with nested flux tori about a regular closed axis, F' != 0 at the
crossing (X27 Lemma A, proved). Assume
  (P)  no real invariant stage-11 jet with W != 0 and s != 0 (X29's pointwise claim; sampled),
  (B)  B(9) for every real zero-strain second jet with k != 0 (this lane; sampled, Section 2),
  (R)  for every stage L, a jet with W = 0 along l and s != 0 has G = 0 to the visible order (this lane; sampled
       at L = 9, 11, Section 3).
Then: case (1) is excluded by (P); in case (2), (B) and Corollary 3 give u Killing; in case (3), (R) gives G = 0
identically, i.e. |B| constant along field lines, hence constant on every flux torus with a dense line. So such a
field is Euclidean-symmetric or has |B| constant on its tori. No Morse hypothesis on the flux function is used
(the dG = 0 case is covered by (R)), and X27's Lemma C is not needed for the search (u Killing already means that
B is symmetric); with Lemma C or L4's no-O-point lemma the symmetric case is excluded as well.

## 5. Open, and what a proof needs
- (B) and (R) for ALL real second jets: parametric elimination in (a, h, r) (resp. (a, h, r, t)), k = 1 by scaling.
  A field with zero line strain and u not Killing has alpha != 0 on a dense subset of l, so (B) is needed along a
  curve of second jets: sampling does not prove it. Attempts: section "Parametric attempts" in NOTES.md.
- Exact-Q certificates on fixed slices (Singular lift / std over Q): running or not finished, see NOTES.md.
- (R) at all stages: a structural proof (presumably through M21's ridge formula: the second-generation image of the
  ridge junk, which IS the x-jet of the line strain, is proportional to W0).
- (P): X29.
- Pressure analogue: not started.

## Files
theorem.md (Lemma 0, Lemma 1, Proposition 2, Corollary 3), NOTES.md; lemma1_check.py, helical_check.py;
line_model.py, sweep_line.py, sweep2.py, show_eqs.py, elim_ms.py, subset_test.py (base case);
wline_model.py, sweep3.py, wline_gb.py, wline_family.py (route 4); line_param.py, core_param.py, wline_param.py,
pivots.py (parametric attempts); slice_cert.py (exact-Q attempt); logs in runs/.
