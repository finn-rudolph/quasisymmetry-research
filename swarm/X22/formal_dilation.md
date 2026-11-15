# Formal spatial dilation removes the last parameter-family direction

Evidence: **LEMMA, written formal-algebra proof.** This strengthens the
parameter-family corollary to allow wholly formal spatial coefficients.
It does not give a fixed finite-stage neighborhood theorem for arbitrary
unrelated nearby germs. The final section explains that remaining gap.

Use the vacuum system and base of `theorem.md`. Let X denote Cartesian
coordinates centered at x0=(3/5,0,4/5); physical position is x0+X. The
background is the convergent germ

    chi0=phi+asinh(z/R), K0=partial_phi.

Let epsilon be a deformation parameter. Assume

    chi,u in R[[epsilon,X1,X2,X3]],
    (chi,u)|_(epsilon=0)=(chi0,K0),

and every normalized vacuum witness equation holds as a formal series.
No convergence in epsilon or X is assumed.

## 1. Algebraic form of the first-division theorem

The first projective blowup argument used in X19 B1 works over any
characteristic-zero field K once its local formal parametrizations and
the stated nonzero minors are defined over K. More explicitly, suppose
in formal coordinates the selected original equations define a smooth
formal manifold M, N is a smooth formal zero submanifold, and in a
projective normal chart the divided equations are F(s,r,eta). Suppose
at a K-valued incidence point the derivative of F has rank k+1, and a
smooth formal incidence manifold Dhat of dimension dim(M)-k-1 lies in
F=0,r=0 through that point. Then every formal K[[epsilon]]-arc of
F-zeros based there has r=0.

Proof. Select k+1 components with independent derivatives. The formal
implicit-function theorem, which uses only inversion of that nonzero
minor, puts their ideal in the form (y1,...,y_(k+1)). Their zero formal
manifold P is smooth of dimension dim(M)-k-1. The parametrization of
Dhat into P has invertible derivative because the dimensions agree and
Dhat is embedded. The formal inverse-function theorem identifies the
two formal manifolds. Since r vanishes on Dhat, it belongs to the
selected equation ideal. Substitution in a formal arc gives r=0. No
order, positivity, compactness, or convergence hypothesis on K is used.
QED.

The data needed below are available over K=R((tau)), the field of formal
Laurent series in an auxiliary variable tau. The original selected-row
and N charts are real analytic at the fixed seed and therefore have real
formal Taylor expansions. The exceptional family D and its three-mode
bundle are analytic; their projectivization Dhat has a real formal
embedded parametrization of dimension 29. Replacing a projective base
point eta0 by eta(tau), with eta(tau)-eta0 in tau R[[tau]], is legitimate
in these expansions: each coefficient obtained by expanding in the
other variables is a tau-adically convergent formal series. It belongs
to R[[tau]], hence to K. Subsequent formal IFT inversions may introduce
finite negative tau powers coefficient by coefficient; these are allowed
in K. The formal epsilon series is taken over K, so there is no demand
for a uniform lower bound on tau orders across all epsilon coefficients.

## 2. Legal recentering of a wholly formal spatial series

Set lambda=1+tau and define

    chi_tilde(epsilon,X,tau)
        =chi(epsilon,lambda X+tau x0),
    u_tilde(epsilon,X,tau)
        =lambda^(-1) u(epsilon,lambda X+tau x0).

Each substituted spatial variable has zero constant term in (X,tau).
Consequently this composition is defined in
R[[epsilon,X1,X2,X3,tau]], even if the original spatial series diverges
at every nonzero real X. This is formal dilation of physical position
about the spherical center, not numerical evaluation at a displaced
point.

The chain rule shows that the normalized vacuum equations are preserved:
the Laplacian gains lambda², divergence of u gains no factor, the dot
product is unchanged, and the commutator vanishes after the reciprocal
scalings. Since chi0 is homogeneous of degree zero and K0 of degree one,

    (chi_tilde,u_tilde)|_(epsilon=0)=(chi0,K0)

as an identity of formal series in X,tau. Thus the background seed is
fixed exactly. Taking the stage-11 X-jet gives a formal epsilon arc
with coefficients in R[[tau]], which we may view over K=R((tau)).

## 3. Contradiction for the last projective mode

Suppose S_u has a first nonzero epsilon coefficient, at order m. The
formal symmetric-family parametrization matches all lower coefficients,
just as in the proof of X19 B5; its construction is formal and uses
only units at the seed. Subtract such a symmetric comparison family.
The order-m difference solves the full formal linearization at the
seed. X17's complete formal mode classification gives, modulo Killing
variations, a constant combination of its three analytic exceptional
modes. Although the remaining symmetric potential part may be a
divergent formal harmonic series, this non-Killing witness part is a
combination of the three displayed analytic fields. Their low strain
jets are independent, so the stage-11 normal arc has the same first
nonzero order m.

X19's generic projective cone exclusions, together with X22's log and
P2 second-division exclusions, apply to formal one-parameter arcs.
Therefore its leading normal direction must be the sole remaining
point

    w0=[a:b:c]=[2/3:40/9:1].

Under the formal dilation of Section 2, the two Legendre witness modes
scale by lambda^-3. The logarithmic witness scales by 1 modulo a
Killing rotation; the added log(lambda) term is a formal scalar multiple
of that Killing field. Thus the transformed leading normal direction is

    w(tau)=[lambda^-3(2/3):lambda^-3(40/9):1].       (3.1)

All lower strain coefficients remain zero because similarities preserve
Killing fields, so this is still the first nonzero normal coefficient.
Normal coordinates for the stage-11 arc may acquire symmetric terms,
but their leading class in ker J/TN is exactly (3.1).

At (3.1) the stage-11 mixed pencil has rank 20 over K. To justify the
field extension precisely, X19's exact rank certificate proves rank 20
at every sufficiently close real lambda!=1: the curve (3.1) is neither
log, P2, nor the zero-strain point there. If every 20-by-20 minor were
the zero rational function of lambda, that real conclusion would fail.
Thus at least one such minor is a nonzero rational function of lambda.
After lambda=1+tau it is a nonzero Laurent/formal series, hence a unit
in K. The pencil has only 20 effective columns, so its rank is exactly
20 over K. This argument uses the accepted exact characteristic-zero
certificate, not sampled numerical ranks.

The pure quadratic column is independent of the mixed image over K.
Indeed X17/X19 prove that all six normal quadratic monomials are
independent modulo the union of the three mixed images over R (in fact
over Q at this seed). Extending scalars to K preserves that independence.
At (3.1) the c² coefficient equals 1, so the pure column has nonzero
class. Therefore the derivative of the first divided equations has
rank 21 over K.

The analytic 27-dimensional family D with its rank-three mode bundle
gives an embedded 29-dimensional formal incidence Dhat over K through
the point (seed,w(tau)). This is exactly the parametrization explained
in Section 1. The first-blown source has dimension 50; selecting 21
independent equations leaves dimension 29, matching Dhat. The formal
first-division theorem over K therefore forces r=0 on the transformed
epsilon arc. But its order-m normal coefficient (3.1) is nonzero.
This contradiction excludes the final direction.

Hence S_u=0 coefficientwise for every such wholly formal parameter
family. In three-dimensional Euclidean formal coordinates the equations
S_u=0 imply u is affine Killing coefficientwise: differentiate the
Killing equations and permute the indices to get every second spatial
derivative equal to zero. The normalization u.grad chi=1 makes the
Killing field nonzero. This completes the proof.

## 4. Exact scope and the remaining neighborhood gap

The lemma strengthens the parameter-family result to formal epsilon
families with wholly formal spatial coefficients. It contains jointly
analytic families as a special case. It does not prove that every
unrelated actual solution germ whose finite jet is sufficiently near
the seed belongs to such a parameter family.

A tempting one-spatial-prolongation argument is insufficient without
an additional radical-ideal proof. Dilation differentiates the
stage-L equations into tangent equations at stage L+1, but a vector
annihilating their Jacobian need not preserve the reduced zero locus:
the equation x²=0 has zero derivative at zero in every direction.
Thus tangency of the prolonged dilation field to the equation ideal
does not, by itself, exclude the last finite-stage direction.

The auxiliary tau argument uses the entire formal spatial series, hence
arbitrarily many prolongations implicitly. It supplies no explicit
finite stage K with Z_K contained in symmetric-low jets and no uniform
finite-jet neighborhood theorem for arbitrary germs. Extracting such a
K would require a further differential-ideal/elimination argument or a
separate finite-determinacy theorem. No such bound is claimed here.
