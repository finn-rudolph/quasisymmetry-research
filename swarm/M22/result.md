# M22 result: stellarator-symmetric vacuum QS fields, the two degenerate alternatives on a symmetry line

Status: **partly proved, partly decided on samples.** Proved: the propagation of zero strain from second order on
(Lemma 1, Corollary 3), the exact helical rank-one family (Proposition 4), the geometry of the dG = 0 alternative
(Proposition 6), and exact rational certificates on fixed second jets (Proposition 5: R(9) on 40 slices, B(9) on
axis slices). Decided by exact computation on samples (CLAIM level: fixed second jets at two primes, some in
characteristic 0, whole planes / lines over small fields): the base case B(9) (zero strain along the line forces the
Killing 2-jet of u) and the dG = 0 alternative R(9) (it leads to zero strain or to the helical family). NOT proved:
B and R for all real second jets (the full parametric runs are on the cluster, see Section 5), R at all stages, and
X29's pointwise statement. No non-symmetric field, formal solution or torus was constructed.

Setting: E = {Delta chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1}, B = grad chi, F = |B|^2, G = B.grad F,
W = det(grad F, grad G, B). sigma = rotation by pi about the line l (x-axis); chi odd, u anti-invariant (for an odd
chi the witness can be symmetrised; it is anti-invariant when unique). On l: B perp l, u perp l, G = 0,
grad F parallel to l, grad G = g (e_y - a e_z) perp l, W = 2 k g, and the strain S_u has the single component
s = S(e_x, e_perp). Invariant normal form at a point of l (X27): B0 = e_z, u0 = (0,a,1),
Hess chi = [[0,h,k],[h,0,0],[k,0,0]], Du = [[0,r,ah+k],[t,0,0],[-ah-k,0,0]], s = (r+t)/2, F' = 2k.
rho = distance to l. "Stage L" as in M16. "Line conditions" = vanishing of the Taylor coefficients in x of a function
restricted to l, to the order the stage sees.

For an analytic stellarator-symmetric vacuum QS field the functions s(x), g(x) on l are analytic, so on l:
 (1) s and g are both not identically zero (points with s != 0 and W != 0: the pointwise problem of X29); or
 (2) s = 0 on l (zero strain along the line); or
 (3) g = 0 on l (dG = 0 along the line) and s is not identically zero.
This lane treats (2) and (3).

## 1. Proved (LEMMA; hand proofs in theorem.md, exact symbolic checks)

**Lemma 1 (propagation from second order).** chi harmonic near l with B != 0, B perp l and vanishing normal Hessian
block on l (true for odd chi); v in V(B) = {div v = 0, S_v B = 0}; F' != 0 on a dense subset of l. If S_v = O(rho^n)
on l for some n >= 2, then S_v = O(rho^(n+1)). Mechanism: v = Killing + c(x) eta^(n+1) e_x + O(rho^(n+2)) (eta the
coordinate perpendicular to l and B0; this is X27's example (4y^3,0,1)), and the harmonicity of (v - K).B at normal
degree n gives c F' = 0.
**Corollary 3.** For an analytic solution with F not constant on l: if S_u and its first derivatives vanish on l
(equivalently S_u = 0 on l and u restricted to l is affine in x; equivalently the 2-jet of u at every point of l is
that of a Killing field), then u is Killing, i.e. B is Euclidean-symmetric.
F' != 0 is necessary (chi = z, u = (4y^3,0,1)), and the step fails for n = 1 (chi = z, u = (xy, -(x^2+y^2)/2, 1)).
Files: theorem.md, lemma1_check.py, runs/lemma1_check.txt.

**Proposition 2 (what zero strain on l means).** If S_u = 0 on l: Du = omega(x) x on l with omega = e_x x u0'(x),
u0 = u|_l; the osculating Killing field turns along l with rate omega' x (q - p_x); the first normal part of the strain
is alpha (e_x e_x - e_perp e_perp), alpha = -u0''.(y,z); the quadratic part of u at a line point is an explicit linear
function of (alpha_y, alpha_z); for the witness u0' = (Hess_perp F / F') u0. So case (2) reduces to the BASE CASE
    B: zero strain along l  =>  alpha = 0 on l  (u|_l affine in x).

**Proposition 4 (the helical rank-one family; exact).** chi = d phi + c Z (cylindrical coordinates about an axis A
perpendicular to l), u = alpha(R) d_phi + beta(R) d_Z, alpha d + beta c = 1, alpha(R) arbitrary: solutions of E,
stellarator-symmetric about the radial lines through A, G = 0 identically (|B| constant on field lines, W = 0),
strain on the line s = (R^2 c^2 + d^2) alpha'(R)/(2Rc), non-zero unless u is Killing. Their second jets are exactly
the hypersurface  a h^2 = k (r - h), which (given g = 0) is the degeneracy of the normal Hessian of F on l.
B is helically symmetric. (helical_check.py, runs/helical_check.txt, exact sympy.)

## 2. The base case at stage 9 (CLAIM: exact computations on fixed second jets)

Model: X29's exact invariant exporter (constant-pivot elimination, no component lost) plus the line conditions
[x^j](d_y u_x + d_x u_y)(x,0,0) = 0 at levels 3..8 (`line_model.py`); msolve on the ideal with T*alpha - 1.
- **B(9) holds on all 54 zero-strain second jets tested**: every invariant stage-9 jet with zero line strain (over
  the algebraic closure of F_p) has alpha_y = alpha_z = 0. 46 slices at BOTH primes 32003 and 65521
  (`runs/sweep2_L9_p{32003,65521}_seed1.{txt,json}`): 16 special ones (a = 0, the axis point, also with W = 0;
  h = 0, umbilic; r = 0; k = -1; a = h = r = 0) and 30 seeded random rational ones; 8 more at 32003
  (`runs/sweep_sw1_p32003_L9.json`). On generic slices the whole ideal is the LINEAR ideal
  (k3v1, k3v3, k4v1 - ., k4v2 - .): the solution set is the Killing family (one free coordinate per level), reduced.
- Characteristic 0 (msolve multi-modular Groebner basis over Q; probabilistic reconstruction, not a certificate):
  unit ideals on the 6 slices (1,1,1,1), (2,1,1,-1/2), (0,1,1,2), (1,0,1,1), (1/2,2,1,-3), (3,1/2,1,2/3)
  (`slice_q.py`, `runs/slice_q.jsonl`).
- **B(7) is false**: at stage 7 the variety has dimension 3 and degree 32 on (1,1,1,1,-1); its projection to the
  3-jet is the surface (k3v0 - 3/2) k3v1 + (6 k3v0 + 3/2) k3v3 = 0 (one relation, linear in alpha: the first hidden
  condition), not the Killing line.
- Positive control: on (a,0,0,0,0) (F' = 0) the explicit non-Killing solutions chi = z, u = (xy, a-(x^2+y^2)/2, 1)
  exist and the model keeps them (T*alpha_y - 1 not unit).
- Equations needed on (1,1,1,1,-1): those of degree <= 7 (42 of 46); no small subsystem.
- Parameters free, Killing-potential coordinates specialised (`core_kappa.py`: k3v0, k4v0, ... set to random field
  elements; pseudo-elimination with parameter-only pivots; guards for the pivot factors): alpha = 0 for ALL (h, r)
  in the algebraic closure of F_p off the guard curves (h = 0 and one curve depending on the chosen values), at
  a = 1 (p = 32003) and a = 1/2, 0, 3 (p = 65521) (unit ideals, 3-13 s; `runs/core_kappa.jsonl`); likewise for
  ALL a != 0 at h = r = 1 (guard a^2 + const). With (a, h) or (a, h, r) free, or with one Killing-potential
  coordinate left free, msolve exceeds the 2 GB cap (rc -11): no result.
  In the 8-dimensional space (a, h, r; k3v0..k7v0) of low data, the set E where B(9) fails is constructible. The
  fixed-slice runs (random (a,h,r), Killing-potential coordinates free) show that the projection of E to the
  parameter space (a,h,r) is not dense; these runs (random a and Killing-potential values, (h,r) free) show that
  its projection to (a; k3v0..k7v0) is not dense. Evidence, not a proof: E could still be a thin set.
- Exhaustive point scans of two parameter lines over a small field (`scan_line.py`): B(9) holds at EVERY point of
  the lines (a,h,k,r,t) = (1,h,1,1,-1), h in F_1009, and (1,1,1,w,-w), w in F_1009 (1009 slices each,
  Killing-potential coordinates free, no failure; `runs/scan_h_1009.txt`, `runs/scan_omega_1009.txt`). Since -1 is a
  square mod 1009, a complex-only locus of the kind found for R (Section 3) would have rational points there: none
  seen for B on these lines.
- The full parametric jobs (B_h, B_a, B_hw, R_hr and the variants listed in `cluster/README.md`) are being run by
  the orchestrator on the cluster (swarm/ORCH/cluster/JOBS.md); their answers are not part of this file.

## 3. The dG = 0 alternative, route 4 (CLAIM: exact computations on fixed second jets; exact family)

dG = 0 along l <=> g = 0 <=> W = 0 on l (k != 0) <=> B(B(F)) = 0 on l (a != 0; in M20's chart
F_tt(psi,0) = -a g = 0). At the axis crossing grad G = -2 F0^(3/2) Q J kappa (X27 (3),(4)), so this needs
Q_perp,perp = 0 there, the singular-Q case that X27 left open, and then det Q = 0 along the whole axis by M1's
transport of Q (theorem.md Proposition 6).
Model: `wline_model.py` (conditions [x^j] d_y G(x,0,0) = 0, j <= L-4; strain free).
- **Off the hypersurface a h^2 = k (r - h): no stage-9 jet with W = 0 along l and s != 0** (unit ideal on 40 of 40
  slices at both primes 32003 and 65521, incl. a = 0 with h != r, h = 0, k = -1 and 30 random ones;
  `runs/sweep3_L9_p{32003,65521}_seed1.txt`; 3 slices also in characteristic 0). At stage 7 such jets still exist.
- **On the hypersurface** (11 slices, incl. a = 0, h = r, where W = 0 is forced by the 2-jet, and h = r = 0):
  non-unit; the variety is linear with one free coordinate per level (stages 9, 10, 11, 13), and at random points
  of it G = B.grad F vanishes identically through the computed degree (7 at L = 9, 9 at L = 11, 11 at L = 13) and W
  likewise (`wline_family.py`, `runs/wline_family_L13.txt`): jets of fields with |B| constant along field lines, of
  the type of Proposition 4.
- Whole planes of second jets (`scan_wlines.py`: (h, r) free; for EVERY h in F_p the r-line is decided over the
  algebraic closure with the guards s != 0, a h^2 != k (r - h) and the pivot factors, pivot slices checked
  separately): no exceptional line at all for p = 103 with (a,k,t) = (1,1,1), (3,1,2) and for p = 107 with
  (1/2,1,-3), (-2,1,5), (5,1,0), (7,-1,1/3) (`runs/scanwl_10[37]*.txt`). So on these planes the exceptional set of R(9) is
  exactly {s = 0} and the helical hypersurface.
- **A complex-only exceptional locus.** For primes with -1 a square the same scan finds exactly the lines
  4 h^2 + k^2 = 0 (p = 101: h = +-5 for k = 1, h = +-10 for k = 2, for a = 1 and a = 2; p = 65521: h = i/2), with
  two values of r on each. So over C there are stage-9 jets with W = 0 along the line, s != 0, off the helical
  hypersurface; they have no real points. A certificate for R must be real-algebraic (as for M18's quadric).
- Positive controls: constant B with stream-function witnesses, and the purely toroidal field with
  u = d_phi + w(R) d_Z (h = 0, r = 0), are found by the model.

## 4. What this gives for the stellarator-symmetric vacuum problem (conditional; theorem.md Section 5)

Let (chi, u) be analytic, stellarator-symmetric about l, with F not constant on l (true at the crossing with a
regular closed axis: X27 Lemma A). Assume
  (B)  B(9) for every real zero-strain second jet with k != 0                (sampled: Section 2),
  (R)  for every stage L: a jet with W = 0 along l and s != 0 has G = 0 to the visible order
                                                                               (sampled at L = 9, 11, 13: Section 3),
  (P)  no real invariant stage-11 jet with W != 0 and s != 0                 (X29's lane; sampled there).
Then: case (1) is excluded by (P); in case (2), (B) and Corollary 3 give u Killing; in case (3), (R) gives G = 0
identically, i.e. |B| constant along field lines, hence constant on every flux torus with a dense line. So an
analytic stellarator-symmetric vacuum QS field with nested tori on which |B| varies would be Euclidean-symmetric.
No Morse hypothesis on the flux function is used (the dG = 0 case is covered by (R)), and X27's Lemma C is not needed
for the search (u Killing already means that B is symmetric).
The implication "(B), (R) => (2), (3)" is proved (theorem.md, Conditional theorem); (B), (R), (P) are not.

## 5. Open, and what a proof needs
- (B) and (R) for ALL real second jets. A field with zero line strain and u not Killing has alpha != 0 on a dense
  subset of l, so (B) is needed along a curve of second jets (and of Killing-potential coordinates): sampling does
  not prove it. The full parametric msolve runs (parameters and all kernel coordinates free; 10-13 variables,
  15k-130k terms) crash under the 2 GB cap (rc -11) or time out; generator commands and expected answers for the
  cluster are in `cluster/README.md` (ASK posted; note the caveat on complex-only loci there).
- Q certificates: obtained for R(9) on 40 slices and for B(9) on 5 axis slices (a = 0) (theorem.md Proposition 5).
  On slices with a != 0 the B(9) system (9 variables) is too large for Singular (std: no result in 25 min; lift:
  no result in 45 min); msolve in characteristic 0 says unit there (probabilistic).
- (R) at all stages: needs a structural proof (presumably via M21's ridge formula: the x-jet of the line strain IS
  the ridge junk, whose second-generation image is proportional to W0).
- (P): X29.
- Not examined: whether zero strain at ONE line point (with W != 0) already forces alpha = 0 at stage 11 (X29's s0
  slice with T*alpha - 1); the pressure analogue.

## Evidence levels
| Statement | Level | Files |
|---|---|---|
| Lemma 0, Lemma 1, Proposition 2, Corollary 3 | LEMMA: hand proof + exact symbolic check | theorem.md, lemma1_check.py |
| Proposition 4 (helical family, hypersurface a h^2 = k(r-h)) | exact (sympy) | helical_check.py |
| Conditional theorem (B, R => cases (2), (3)); Proposition 6 (geometry of dG = 0) | proved | theorem.md Sec. 5, Prop. 6 |
| R(9) on 40 second jets (strain != 0, off the hypersurface): no jet, over any field of characteristic 0 | exact over Q: Bezout identities / constant equations, verified with flint | cert_batch_w.py, runs/cert_batch_w_L9.json |
| B(9) on 5 axis-type second jets (a = 0): (0,1,1,2,-2), (0,1,1,1,-1), (0,2,1,2,-2), (0,1,1,0,0), (0,1,1,-3,3): alpha_y, alpha_z in the ideal over Q | exact over Q: lift identities verified with flint | slice_cert.py, cert_batch_b.sh, runs/cert_batch_b_a0.txt |
| B(9) on 54 zero-strain second jets | CLAIM: exact mod p (46 slices at two primes); 6 slices char 0 (msolve, probabilistic) | sweep2.py, sweep_line.py, slice_q.py |
| B(7) false (dimension 3, degree 32 on one slice) | CLAIM: exact mod p (Singular, msolve) | to_singular.py, elim_ms.py |
| R(9) on 44 + 7 second jets; exceptional set = {s = 0} + helical hypersurface on 6 planes (every h in F_p, r over the closure); complex locus 4h^2 + k^2 = 0 | CLAIM: exact mod p | sweep3.py, wline_param.py, scan_wlines.py |
| B(9) for all (h, r) at fixed a and specialised Killing-potential coordinates (4 runs) | CLAIM: exact mod p | core_kappa.py |
| On the hypersurface: G = 0 to the visible order at L = 9, 11, 13 | CLAIM: exact mod p at random points of the variety | wline_family.py |

## Files (swarm/M22/)
theorem.md, NOTES.md, cluster/README.md; lemma1_check.py, helical_check.py; base case: line_model.py,
sweep_line.py, sweep2.py, show_eqs.py, elim_ms.py, elim7.py, to_singular.py, subset_test.py, slice_q.py,
scan_line.py; route 4: wline_model.py, sweep3.py, wline_gb.py, wline_family.py, wline_minors.py, scan_wlines.py, scan_wplane.py;
parametric: line_param.py, core_param.py, core_kappa.py, wline_param.py, pivots.py, pivots2.py; slice_cert.py
(exact-Q attempt); point_s0.py (side question); logs in runs/.
Reproduce the two central computations (about 1 s each after a 2 s build):
    swarm/sw run M22 swarm/M22/sweep_line.py 9 32003 chk 1,1,1,1          # B(9) on (1,1,1,1,-1)
    swarm/sw run M22 swarm/M22/wline_model.py --stage 9 --pars 1,1,1,1,1  # R(9) on (1,1,1,1,1)
