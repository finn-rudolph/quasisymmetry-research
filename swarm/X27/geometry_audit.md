# Independent audit of the symmetry-line geometry

Auditor: X27 pressure helper. Source audited:
`degenerate_geometry.md`, Lemmas A, B, C, the conditional corollary,
the counterexample, and the local zero-strain refinement.

Conclusion: the arguments are correct under their explicitly listed
regular-axis assumptions, with one small missing hypothesis in the
version read: Lemma C additionally needs `div B=0`. The proof uses it
to make `DB` traceless. This is automatic for a vacuum magnetic field
in the research problem, but should be stated because Section 1's
abstract list did not include divergence-free. No step proves that
arbitrary nested smooth flux tori give a Morse axis for the particular
normalized witness flux. That hypothesis must remain explicit.

## 1. Lemma A

The restriction argument for h is valid even though `u=hB` is known
only on the curve. In differentiating that equality along B, one
differentiates only in a tangent direction, where the restricted
identity is valid. Consequently

    (Du)B = B(h)B+h(DB)B,
    [u,B]=(DB)u-(Du)B=-B(h)B

on the axis. Since B is nonzero, B(h)=0, and connectedness gives one
constant h. No extension of h off the curve was silently used here.

The identity u(F)=0 is an ambient identity, so its full Cartesian
gradient can be taken. Substituting u=hB yields

    (B.grad)grad F=-h^(-1)(Du)^T grad F

on the axis. This is a homogeneous linear ODE with continuous
coefficients along the B orbit. If grad F vanishes at any point,
uniqueness forces its vanishing around the entire connected orbit.
The given C2 regularity is enough for this step.

Force balance gives `(B.grad)B=grad(p+F/2)` without requiring
div B=0. Since F is constant and positive on the axis, writing
B=b t with constant b gives `(B.grad)B=b^2 kappa`. Thus
`grad F=2 F0 kappa`. An everywhere-zero curvature regular curve
is an affine straight line and cannot be embedded and closed.
Therefore grad F and curvature are nowhere zero. This argument
does not require analyticity or stellarator parity.

## 2. Lemma B

After Lemma A, h is one scalar constant, so `v=u-hB` is legitimately
defined on the full neighborhood. Since v=0 on the axis,
differentiating `v(F)=-hG` gives exactly

    grad G=-h^(-1)(Dv)^T grad F.

At the axis, dpsi=0 implies `Hess psi` kills the tangent vector:
differentiate dpsi=0 along the axis. Thus its transverse restriction
Q maps the normal plane to itself. Differentiating `B cross v=dpsi`
has no `DB cross v` contribution because v=0. It gives

    b J (Dv)_normal=Q,
    (Dv)_normal=-JQ/b.

The latter map is invertible if Q is definite (in fact nondegenerate
suffices for this lemma). Since grad F is a nonzero normal vector,
the transpose normal map cannot annihilate it. The normal projection
of `(Dv)^T grad F` is already nonzero; no information about other
components is necessary. Lemma B follows.

## 3. Parity and the conditional corollary

Under the proper half-turn and anti-invariance of B, F is even and
G=B(F) is odd. At the fixed line their gradients are respectively
parallel and perpendicular to the line. Lemmas A/B make both
nonzero at the axis crossing, hence independent. This gives an
open interval of rank-two points by continuity, not just a single
axis point. The two proposed alternatives, F constant along the
line and dG identically zero there, are therefore excluded under
the axis hypotheses.

If the stated finite-stage exclusion is assumed, each point on
that interval gives an invariant actual solution jet, so its strain
vanishes. The analytic identity theorem then applies to the matrix
entries restricted to one connected line segment. The note correctly
does not infer a three-dimensional open zero set from this argument.

The example `chi=z, u=(4y^3,0,1)` satisfies every asserted identity:
div u=0, [u,B]=0, u.B=1, B cross u=grad(y^4), and
Sxy=Syx=6y^2. Its degeneracy is correctly stated; it is not a
rank-two or toroidal counterexample.

## 4. Killing obstruction and local refinement

Add curl B=div B=0 explicitly. A Killing field on a connected
Euclidean neighborhood is affine `u=a+omega cross x` by the
standard permutation of the differentiated Killing equations.
Because u=hB is nonzero and tangent to the closed axis, that curve
is a periodic orbit of u. A translation has none. A rotational
screw has a periodic orbit only with zero pitch, so omega is
nonzero and perpendicular to u along the orbit.

Then H=DB is symmetric traceless. Constancy of F along the axis
gives `t.Ht=0`, so the normal restriction H_perp is symmetric
traceless. The normal restriction of `omega cross` equals
`(omega.t)J=0`. Therefore

    Q=-bh J H_perp,
    det Q=(bh)^2 det H_perp <= 0.

The determinant of a nonzero definite real symmetric 2x2 Q is
positive, giving the contradiction. No symmetry of B beyond the
assumed Killing witness is implicitly required.

For zero strain at only one point, skew Du has axial vector omega
without the global zero-pitch constraint. Then

    Q=-b(omega.t)I-bh J H_perp.

Since JH_perp is symmetric traceless with squared eigenvalue
`|H_perp|_F^2/2`, the determinant formula in the note follows.
Definiteness forces `(omega.t)^2>h^2|H_perp|_F^2/2` and therefore
`u.curl u=2hb(omega.t) != 0`. The distinction between local skew
derivative and a global Killing field is handled correctly.

## 5. Scope of the magnetic-axis hypothesis

The initial search problem permits a smooth flux label with
continuously nested tori, including zero-field and degenerate axes.
It does not explicitly require the particular witness flux psi in
`B cross u=dpsi` to have definite transverse Hessian. The proof
uses that extra assumption essentially in Lemma B and Lemma C.

Surface geometry alone does not determine the Hessian of a label:
if a regular label rho has a Morse minimum on the axis, rho^2 has
the same nearby level surfaces and a zero Hessian there. This
observation is not a counterexample to the full normalized vacuum
witness equations; changing a label need not preserve a witness
with u.B=1. It shows why one must supply a further argument relating
the normalized witness flux to a regular Morse label, rather than
infer its Hessian from the bare existence of nested surfaces.

An adequate additional assumption is exactly the one stated in
Section 1. Alternatively, if a Morse flux label rho is given and
the witness flux satisfies `psi=f(rho)` with f'(rho_axis) nonzero,
then at the axis `Hess psi=f'(rho_axis) Hess rho` on the normal
plane, and definiteness follows. No such nonzero relabel derivative
has been proved for every allowed field in this lane.

Accordingly, the conclusions should be described as conditional
on a nonzero regular magnetic axis and a nondegenerate witness
flux Hessian. They are not yet a theorem excluding every field
allowed by the original four acceptance conditions.
