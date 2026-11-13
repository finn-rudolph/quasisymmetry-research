# Junction lemma: differently symmetric pieces must be separated by a field-free shell

Notation: J = curl B, J x B = grad p, div B = 0 on a solid torus Omega foliated by nested tori S_t = {psi = t}
(psi of class C^1, grad psi != 0 off the axis, B.grad psi = 0, p = P(psi)). A *shell* is {a < psi < b}.
"xi-symmetric on U" means L_xi B = 0 on U for a Killing field xi of R^3.

## Setting (shell types)

Omega is the union of finitely many closed shells; in the interior of each shell the equilibrium is of one type:

- (a) xi-symmetric for some Killing field xi != 0, and *determinate*: on a dense set of surfaces of the shell
  P'(psi) != 0, or P' = 0 there and lambda = J.B/B^2 = Lambda(psi) with Lambda' != 0 on a dense set;
- (b) Beltrami: p constant and curl B = lambda B with lambda a constant (vacuum included), no symmetry assumed;
- (c) B = 0 identically.

B is assumed C^1 on Omega (a classical solution). For weak solutions (tangential discontinuities) only
Steps 0-1 are used; see Remark 2.

## Statement

If two shells of type (a) have Killing fields xi_1, xi_2 that are not proportional, then between them there is a
shell of type (c): an open set on which B = 0. In particular a C^1 equilibrium that is piecewise
Euclidean-symmetric with B != 0 on a dense set has ONE symmetry (up to a constant factor) in all its
determinate shells.

## Proof

**Step 0 (only rotations).** In an (a)-shell, L_xi B = 0 gives L_xi J = 0 and L_xi grad p = 0, so
xi.grad p = P'(psi) xi.grad psi = c is constant in the shell. Since div xi = 0, the flux of xi through the closed
surface S_t vanishes: int_{S_t} xi.grad psi / |grad psi| dA = 0, so xi.grad psi vanishes somewhere on S_t and c = 0.
Hence xi.grad psi = 0 on every S_t with P'(t) != 0. If P' = 0 on an open set, apply the same argument to lambda
(L_xi lambda = 0 because lambda is built from B; xi.grad lambda = Lambda'(psi) xi.grad psi = 0). So on a dense
set of t the compact torus S_t is invariant under the flow of xi; by continuity of the foliation every S_t of the
closed shell is. A Killing field tangent to a compact surface has bounded orbits, hence is a rotation about a
line A (translations and screw motions have unbounded orbits). So xi_i is a rotation about an axis A_i, and
A_1 != A_2 because xi_1, xi_2 are not proportional.

**Step 1 (two (a)-shells are never adjacent).** If they shared a boundary torus S, then S would be invariant
under the rotations about A_1 and about A_2, hence under the group G they generate. G contains all rotations
about a point (axes meet), or a translation (axes parallel or skew: the commutator of the two rotations, resp.
G = E(3)). The G-orbit of a point of S is then a sphere, or unbounded. A torus is neither. Contradiction.
(This step uses only the two foliations, not the continuity of B across S.)

**Step 2 (Beltrami shells between them collapse to one).** Among the (a)-shells pick two consecutive ones
(no (a)-shell between them) whose fields are not proportional; they exist if any two (a)-shells have
non-proportional fields. Only shells of type (b), (c) lie between them; suppose none is of type (c). By Step 1
there is at least one (b)-shell. If two adjacent (b)-shells have constants lambda' != lambda'', then, curl B being
continuous, lambda' B = lambda'' B on their common boundary S, so B = 0 on S. The extension by zero across S of B
from the first shell is then a weak solution of curl B = lambda' B, div B = 0 near S (the boundary terms n x B
and n.B vanish), hence real-analytic (constant-coefficient elliptic system: Delta B = -lambda'^2 B), hence B = 0
in that shell, which would make it a (c)-shell. So all the constants are equal, and B is a single Beltrami
field, real-analytic, on the union W of the (b)-shells; W is a shell bounded by S_1 (boundary of the
xi_1-shell) and S_2 (boundary of the xi_2-shell).

**Step 3 (unique continuation of the symmetry).** X_i = L_{xi_i} B is again a Beltrami field on W with the same
lambda (curl and div commute with the Lie derivative along a Killing field). For B of class C^1 across S_i,
X_i is continuous across S_i and vanishes on the xi_i-symmetric side, so X_i = 0 on S_i; as in Step 2 the
extension by zero is a weak solution, so X_i = 0 on W. Hence B|_W is invariant under xi_1 and xi_2 and under
the Lie algebra g they generate.

**Step 4 (doubly symmetric fields in a shell vanish).** By Step 0, g contains so(3) about a point O, or the
algebra e(2) of a plane (parallel axes), or is e(3).
- so(3): at each point B is fixed by the rotations about the radial line, so B = f rhat; L_xi B = 0 for all
  rotations gives f = f(r) locally, div B = 0 gives f = c/r^2 with c locally constant, and c is constant on the
  connected set W by analyticity. B is tangent to the compact torus S_1; at the point of S_1 farthest from O
  the normal is rhat, so c = 0.
- e(2) (axes parallel to z): B is locally independent of x, y and invariant under rotation about z, so
  B = b(z) zhat, div B = 0 gives b constant; at the highest point of S_1 the normal is zhat, so b = 0.
- e(3): B is invariant under all translations and rotations, so B = 0.
So B = 0 on W: W is a (c)-shell. This contradicts the assumption that no (c)-shell lies between. QED

## Remarks

1. **Continuous, piecewise C^1 fields** (bounded current with jumps on the shell boundaries, e.g. the Lipschitz
   pieces of torus_fb.py). Steps 0, 1, 4 are unchanged. Step 3 survives with a trace argument: let W be a
   Beltrami shell adjacent to a xi-symmetric shell along the torus S, B continuous across S. S is xi-invariant
   (Step 0), so xi is tangent to S and the trace on S of X = L_xi B = (xi.grad)B - (B.grad)xi involves only
   tangential derivatives of the trace of B, which is the trace of the symmetric field: X = 0 on S, the
   extension by zero is a weak Beltrami field, X = 0 in W. So W is xi-symmetric. Step 2 changes: adjacent
   Beltrami shells with different constants are now allowed (J jumps), and the symmetry is handed from one
   Beltrami shell to the next as long as their common boundary is xi-invariant. It is, unless the shell has
   all field lines closed with constant rational transform (then a flux torus need not be a level set of the
   stream function). Conclusion for continuous B: two differently symmetric (a)-shells are separated by a
   (c)-shell, or by a chain containing a Beltrami/vacuum shell with B != 0 and NO Killing symmetry. Such a shell
   is itself a non-symmetric force-free equilibrium with nested surfaces and would have to be quasisymmetric:
   that is the force-free version of the main problem (lane C7), not a gluing loophole.
2. **Weak solutions** (current sheets on shell boundaries, p + B^2/2 continuous): Step 1 survives, Steps 2-3 do
   not. The only extra configuration is (a_1) | Beltrami or vacuum shell W | (a_2) with current sheets on both
   boundaries; W is then a non-symmetric vacuum/Beltrami shell with B != 0, and whether W can be quasisymmetric
   is the vacuum/force-free version of the main open problem (lane C7). With W field-free one needs |B| constant
   on the boundary tori (sharp-boundary equilibria of Dominguez-Vazquez, Enciso, Peralta-Salas, arXiv:2005.04380).
3. Not covered: shells with no symmetry at all (that is the main problem), and (a)-type shells that are
   *indeterminate* (p and lambda both constant with B non-Beltrami cannot happen; the only indeterminate case
   is (b)). A (b)-shell may carry non-symmetric flux surfaces only if all its field lines are closed; by
   Steps 2-4 it still cannot connect two different symmetries.
4. Transversal junctions (a surface crossed by field lines, with xi_1-symmetry on one side and xi_2 on the
   other) are excluded for B != 0 by the same mechanism: on the junction the jet of B is invariant under g; if
   xi_1, xi_2, B are linearly independent there, grad p = 0 and grad lambda = 0 on the flux tube through the
   junction, the field is Beltrami and analytic there, hence g-invariant on the whole tube: a monopole or
   uniform field, whose lines are straight and leave any bounded domain. (Sketch; the lemma above is the
   statement with a complete proof.)
5. Hypotheses a nonexistence theorem must therefore carry: "B != 0 on a dense set" (or connected support), in
   addition to regularity; without it the composites of `NOTES.md` (field-free gap) are counterexamples to
   "quasisymmetric => Euclidean-symmetric".
6. **What is left outside the hypotheses** (connected support, B != 0 densely). (i) Shells with no Killing
   symmetry: a non-symmetric quasisymmetric shell (general, force-free, vacuum or isodynamic) is the main open
   problem itself; gluing adds nothing to it. (ii) Decompositions that are not shells: by LEMMA_propagation.md a
   C^inf solution that is locally symmetric on a dense open set can change symmetry only across points whose
   jet is invariant under two rotations about different axes, i.e. is the jet of a monopole field, of a uniform
   field, or zero; the first two cannot occur on a flux torus nor on a transversal junction (Remark 4), so B
   vanishes to infinite order on the interface, and an interface with B = 0 only on a surface is excluded
   because the surface would be invariant under both rotations (or, if it is a spherical cap crossed by the
   flux tori, the pressure surfaces would cut it in circles about two different axes). (iii) Non-toroidal
   geometry: in a periodic cylinder a connected-support example with two helical pitches is plausible
   (LEMMA_propagation.md, (iii)); it uses the cylindrically symmetric fields as doubly symmetric connectors,
   which have no analogue in a torus. (iv) Regularity below continuity of B (current sheets): Remark 2.
