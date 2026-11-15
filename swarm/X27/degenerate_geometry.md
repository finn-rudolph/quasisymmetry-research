# X27: the symmetry-line degeneracies at a regular closed magnetic axis

The finite-stage exclusion needed in M18's conditional statement is **not
assumed proved** here. This note excludes its first alternative at a
regular closed magnetic axis with nonzero extended witness, and excludes
its second alternative when the witness flux additionally has a
nondegenerate definite transverse Hessian. Under this extra Morse-axis
hypothesis the remaining alternative is zero strain along each
axis-crossing symmetry line. A nonzero magnetic field on an axis alone
does **not** imply the Morse-axis hypothesis. No strain propagation
theorem is asserted.

## 1. Precise regular-axis assumptions

Let B,u be C2 vector fields on a neighborhood of a connected embedded
closed C3 curve Gamma in Euclidean three-space. Assume:

* B is nonzero and tangent to Gamma;
* [u,B]=0 and u(F)=0, where F=|B|^2;
* B cross u=grad psi, where psi is C3 and dpsi=0 on Gamma;
* u=hB on Gamma with h nowhere zero;
* force balance holds and grad p=0 on Gamma.

Where explicitly stated below, assume additionally that the transverse
Hessian Q of this particular witness flux psi is definite on Gamma.
Definiteness can be positive or negative; changing the sign of psi fixes
the orientation if desired. This is an extra nondegeneracy assumption,
not a consequence asserted here of nested tori or B being nonzero on
the axis. The condition on pressure follows from p=P(psi) with P C1.
Vacuum is included.
For the normalized vacuum witness u.B=1, the nonzero-h hypothesis is
automatic. These assumptions are stronger than the triple-product QS
equation alone and are stated explicitly for that reason.

### Lemma A: the axis has nowhere zero curvature

Under the assumptions above, h is one nonzero constant on Gamma, F is
one positive constant F0 there, and q=grad F is nowhere zero on Gamma.
Consequently the curvature vector kappa of Gamma is nowhere zero, and

    q=2 F0 kappa.                                               (1)

Proof. Restricting the commuting-field identity to Gamma gives

    0=[u,B]=-[B(h)]B,

so h is constant. Then u(F)=hB(F)=0 gives constant F0 on the connected
axis. Differentiating u(F)=0 in ambient Cartesian coordinates yields

    (Du)^T q + Hess(F) u=0.

Along Gamma, u=hB, so q satisfies the linear homogeneous ODE

    (B.grad)q=-h^(-1)(Du)^T q.                                 (2)

Uniqueness for this ODE shows that a zero of q at one axis point would
force q to vanish along the entire axis. Force balance and div-free
are not both needed for the usual vector identity: force balance alone
gives (B.grad)B=grad(p+F/2). On the axis grad p=0 and B has constant
speed sqrt(F0), so (1) follows. If q vanished everywhere, Gamma would
have zero curvature everywhere and would lie on a straight line,
contradicting its being a regular closed curve. Thus q is nowhere zero.
This proves the lemma. QED.

The no-zero-curvature conclusion does not assume stellarator symmetry,
analyticity, irrational field lines, or a near-axis power series.

### Lemma B: dG is nowhere zero on the axis

Under the same assumptions, and additionally assuming Q is invertible,
put G=B(F). Then dG is nowhere zero on Gamma. Definiteness of Q is
sufficient. In the normalized vacuum case h=1/F0.

Proof. Put v=u-hB with the constant h from Lemma A. On Gamma, v=0,
and the identity u(F)=0 becomes v(F)=-hG throughout the neighborhood.
Differentiating it and restricting to Gamma gives

    grad G=-h^(-1)(Dv)^T q.                                    (3)

Let t=B/sqrt(F0), and let J be the 90-degree rotation Jw=t cross w
in the normal plane. Differentiating B cross v=grad psi at an axis
point gives B cross (Dv)w=Qw for normal w, because v=0. Hence

    (Dv)_normal=-JQ/sqrt(F0).                                  (4)

This normal-to-normal map is invertible because Q is invertible. Since q
is a nonzero normal vector, its transpose sends q to a nonzero normal
covector; equivalently (Dv)^T q cannot be zero. Equation (3) proves the
claim. No assumption about the tangential part of Dv is needed. QED.

## 2. Consequence at a stellarator symmetry line

Let sigma be rotation by pi about a fixed straight line ell through an
axis point x0. Suppose B and u are anti-invariant under sigma, so in
coordinates ell={(x,0,0)} one has

    B(sigma x)=-D sigma B(x),  u(sigma x)=-D sigma u(x).

Then F is sigma-even and G is sigma-odd. At every point of ell,

    grad F is parallel to ell,       grad G is perpendicular to ell.

Lemma A makes grad F nonzero at x0 without any Hessian nondegeneracy.
With the additional invertibility hypothesis on Q, Lemma B makes grad G
nonzero there as well. Under that additional hypothesis,

    (dF wedge dG)(x0) != 0,                                   (5)

and the derivative of F along ell is nonzero at x0. By continuity the
same rank-two property holds on a sufficiently small interval of ell
around x0, including points on regular flux tori. Thus:

* F cannot be constant along this symmetry-line interval;
* dG cannot vanish identically along this interval.

This resolves the first alternative for a regular closed axis with the
stated nonzero witness, and the second for a nondegenerate witness-flux
axis. It does not merely say that they fail for generic nonzero axis
curvature: Lemma A shows that zero curvature cannot occur at the
crossing under the stated QS assumptions. If the transverse Hessian of
the witness flux is singular, the dG=0 line case remains open here.

### Conditional corollary (exact scope)

Assume a finite-stage theorem establishes that every real invariant
vacuum stage-11 jet with dF wedge dG nonzero has S_u=0 at its base point.
For an analytic stellarator-symmetric normalized vacuum witness field
satisfying the regular-axis hypotheses above with invertible Q, S_u then vanishes on an
open interval of every axis-crossing symmetry line, hence identically
on each connected analytic line segment in the domain by the identity
theorem.

Proof. Equation (5) and continuity place an interval of ell in the
rank-two stratum. Each point of this interval supplies a genuine
invariant stage-11 jet, to which the hypothesized theorem applies.
The matrix entries of S_u restricted to ell are analytic one-variable
functions. Their vanishing on an open interval gives the stated
continuation. QED.

This corollary does not establish the hypothesized finite-stage theorem
and does not turn zero strain on a line into zero strain on an open
three-dimensional set.

## 3. Why analyticity alone does not propagate zero line strain

The following elementary example obeys the analytic vacuum witness
system and the stellarator parity, yet has strain zero on the whole
fixed line and nonzero arbitrarily close to it:

    chi=z,  B=(0,0,1),  u=(4 y^3,0,1),
    sigma(x,y,z)=(x,-y,-z).

Indeed Delta chi=0, div u=0, [u,B]=0 and u.B=1. Its only nonzero strain
entries are S_xy=S_yx=6y^2. Thus S vanishes for y=0, in particular on
ell, without vanishing near ell. Also B cross u=(0,4y^3,0)=grad(y^4).
This example has constant F, invariant rank zero, degenerate flux
levels, no regular closed axis, and no toroidal conclusion. It is
**not** a counterexample to the rank-two, regular-torus problem. It
shows only why analyticity, parity, and the bare witness equations do
not themselves justify the missing propagation step.

For a Morse witness-flux axis, the exact remaining global issue after a
prospective invariant-stage exclusion is: can a rank-two analytic vacuum
QS field have S_u zero on its axis-crossing symmetry lines while S_u is
nonzero elsewhere? None of the arguments here decides it. Without the
Morse assumption, the dG=0 line case is an additional unresolved case.

## 4. A Killing vacuum witness cannot support this regular closed axis

### Lemma C

Under the assumptions of Section 1, additionally assume curl B=div B=0,
that Q is definite, and that u is a Euclidean Killing field on a
neighborhood of the entire closed axis. These hypotheses are inconsistent.

Proof. A Euclidean Killing field on a connected open subset has the
form u=a+omega cross x with constant a,omega. This follows directly
by differentiating sym Du=0 and permuting three indices to obtain
all second derivatives of u equal to zero. Since u=hB is nonzero
and tangent on Gamma, Gamma is a periodic integral orbit of u.
A nonzero translation has no periodic orbit, and a screw motion
with nonzero pitch has no periodic orbit. Thus omega!=0 and
a.omega=0. Consequently omega.u=0, and omega is perpendicular to
the axis tangent t=u/|u| at every axis point.

Let b=sqrt(F0), H=DB, and U=Du. Vacuum makes H symmetric, and
div B=0 makes it traceless. Constant F on Gamma gives t.Ht=0, so
the two-by-two normal restriction H_perp is symmetric traceless.
The normal-to-normal restriction of U=omega cross is zero because
omega.t=0. With v=u-hB, formula (4) therefore gives

    Q=b J(Dv)_perp=-bh J H_perp.

Hence det Q=(bh)^2 det H_perp<=0: a real symmetric traceless
two-by-two matrix has determinant minus the sum of two squares.
This contradicts the assumed definiteness of Q. QED.

This excludes the regular vacuum-axis problem only when the witness
is Killing near the entire axis. A purely toroidal axisymmetric
vacuum field does not contradict it: it does not furnish a regular
normalized QS witness with definite transverse Hessian of psi.

For an analytic solution on a connected domain, a theorem that
propagated S_u=0 from a symmetry line to an open three-dimensional
neighborhood would suffice: analytic continuation would give S_u=0
near the entire axis, and Lemma C would then be contradictory.
The missing propagation theorem is therefore a substantive remaining
step, not a harmless appeal to the identity theorem on the line.

### Local refinement at a zero-strain axis point

If S_u=0 at just one axis point, write U=omega cross at that point
and omega_parallel=omega.t. Its normal restriction is
U_perp=omega_parallel J. In the same notation,

    Q=-b omega_parallel I-bh J H_perp,
    det Q=b^2(omega_parallel^2-h^2 |H_perp|_F^2/2).

Definiteness requires omega_parallel^2>h^2|H_perp|_F^2/2 and in
particular omega_parallel!=0. Thus u.curl u=2hb omega_parallel
is nonzero at that point (with t=B/b). This is compatible with
zero strain at a single point or on a line, but incompatible with
the zero-pitch global Killing field of Lemma C. It identifies a
necessary feature of the surviving line-zero-strain possibility.
