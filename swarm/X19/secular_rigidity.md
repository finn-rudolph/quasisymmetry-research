# Full-angle periodic deformations at the rotational exceptional seed

Evidence: **LEMMA, written proof**, using X17's accepted complete local
classification of V(B) at the specified seed. This is a separate global
periodicity result. It does **not** settle the unrestricted local-germ or
finite-jet question in the X19 mission.

Let R>0, z!=0 and let D be a connected open patch in the (R,z) half-plane.
Work on the full angular cylinder D times S^1. Shrinking D is permitted;
we assume it contains a two-dimensional open set, rather than only a
curve. On its universal cover use

    rho=sqrt(R^2+z^2), c=z/rho,
    chi0=phi+asinh(z/R), K=partial_phi, B0=grad chi0.

The Euclidean field B0 and witness K are single valued. Potentials are
allowed their physically appropriate constant monodromy in phi. Thus an
admissible potential variation has the form

    f=C phi+f_per(R,phi,z),

where C is constant and f_per is 2pi-periodic in phi. This condition is
equivalent to the gradient variation being single valued and closed on
the full cylinder, after shrinking D to a simply connected patch.

## 1. All periodic linearized witness variations are Killing

**Lemma 1.** Let (f,v) solve the full linearization of the normalized
vacuum witness equations at (chi0,K), with v single valued and f of the
displayed constant-monodromy form. Then v is a Euclidean Killing field.
In particular all three non-Killing modes in X17 are excluded by this
global hypothesis, even though they are legitimate local analytic modes.

**Proof.** The linearized equations are

    Delta f=0, div v=0, S_v B0=0, partial_phi f=-B0.v.

By X17 `rotation_spectrum.md`, Theorem 2, every local solution of the
middle two equations is a constant combination of the six Euclidean
Killing fields and three invariant extra fields. Their contractions with
B0 can be chosen to be

    h1=rho^(-3) Y1(c), h2=rho^(-3) Y2(c),
    h3=2 log(R/R0)-3,

where Y1,Y2 form a fundamental pair of the Legendre equation

    (1-c^2)Y''-2cY'+6Y=0.

These modes and the Killing fields are analytic on an appropriate
connected full-angle subdomain. Uniqueness of the constant decomposition
on overlaps makes its coefficients constant throughout that domain.
The average over phi of B0 contracted with a transverse translation or
rotation is zero. The two axial Killing contractions are

    B0.partial_phi=1, B0.partial_z=1/rho.

Average the last linearized equation over the angle. Since the derivative
of f_per has zero average, constants alpha,beta,gamma and a Legendre
solution A satisfy

    -C=alpha+beta/rho+A(c)/rho^3
           +gamma[2 log rho+log(1-c^2)-2 log R0-3].        (1)

The change (R,z) to (rho,c) is a local diffeomorphism for R>0. At a fixed
c, the functions 1,rho^(-1),rho^(-3),log rho are linearly independent
on every open radial interval. For example, applying rho*d/drho to a
linear relation and differentiating in log rho separates the distinct
exponents 0,-1,-3 and its one generalized zero mode. Equation (1)
therefore gives beta=gamma=0 and A(c)=0 throughout a c-interval.
Independence of Y1,Y2 sets both Legendre coefficients to zero. Only
Killing components remain. QED.

The axial translation component also vanishes in this linearized
category. Axial rotation changes the constant circulation C; transverse
Killing variations describe moving the rotation axis. The conclusion
needed below is simply S_v=0.

## 2. Formal parameter families are rigid under the same global hypothesis

**Theorem 2.** Let

    chi(epsilon)=C(epsilon) phi+H(epsilon;R,phi,z),
    u(epsilon)=K+sum_(j>=1) epsilon^j u_j,

be a formal power series in epsilon, whose coefficients are analytic
spatial fields on a full-angle neighborhood as above, with H coefficientwise
2pi-periodic and C a scalar formal series. Assume C(0)=1, H(0)=asinh(z/R),
and assume the full normalized witness equations hold coefficientwise.
Then every coefficient of S_u is zero: the entire formal witness is a
formal Euclidean Killing field. Consequently every jointly analytic
parameter family satisfying these hypotheses is Euclidean-symmetric
for all sufficiently small parameter values.

**Proof.** Suppose the formal strain is nonzero, and let m be its first
nonzero parameter degree. Then the coefficients u_j for j<m are Killing
fields. Their sum defines a formal affine Killing field K_<m, modulo
epsilon^m, with rotational vector nonzero at epsilon=0.

Perform a parameter-dependent formal Euclidean change of spatial
coordinates to align this rotational vector with the z-axis and remove
the perpendicular translational component. This standard normalization
can be constructed algebraically: divide by the formal unit |Omega|,
choose a formal orthogonal frame with first axis Omega/|Omega|, and
translate by Omega cross t/|Omega|^2 to remove t perpendicular to Omega.
Every denominator has a nonzero constant term. In the resulting
coordinates,

    u=a(epsilon) partial_phi+b(epsilon) partial_z
          modulo epsilon^m,
    a(0)=1, b(0)=0.                                  (2)

These operations preserve the witness equations, the vanishing order of
strain, and constant potential monodromy. They can be interpreted on a
slightly smaller full-angle domain: axes moved a sufficiently small
amount do not cross that domain or change its loop winding. Equivalently
one can use their coefficientwise Taylor expansions there. A change of
angular branch adds a periodic function to phi; it changes neither the
constant-monodromy condition nor angular averaging.

For every order below m, average u(chi)=1 over phi using (2):

    a C+b partial_z(average_phi H)=1 modulo epsilon^m.   (3)

If b has a first nonzero coefficient b_j with j<m, the order-j
coefficient of (3) is

    constant+b_j/rho=0,

because partial_z H0=1/rho and all earlier b coefficients vanish.
This is impossible on an open (R,z) patch unless b_j=0. Induction gives
b=0 modulo epsilon^m. Thus a C=1 modulo epsilon^m.

Apply the parameter-dependent constant rescaling

    chi -> a chi, u -> u/a.

It preserves Delta chi=0, div u=0, S_u grad chi=0 and u.grad chi=1,
and preserves the vanishing order m of the strain. We now have

    u=K+epsilon^m v+O(epsilon^(m+1)).                   (4)

The coefficients chi_j for j<m satisfy partial_phi chi_j=0 by the
normalized dot equation, so they are periodic axisymmetric harmonic
functions. At order m the witness equations contain no lower witness
variations, and reduce exactly to

    Delta f=0, div v=0, S_v B0=0, partial_phi f=-B0.v,

with f=chi_m retaining the constant-monodromy form. Lemma 1 therefore
implies S_v=0, contradicting the definition of m. No first nonzero
formal strain degree exists, which proves the formal assertion.

For a jointly analytic parameter family, the identically zero parameter
Taylor series of the strain represents the strain itself near epsilon=0.
Hence S_u vanishes there and u is Euclidean Killing at every sufficiently
small parameter value. The normalization u.grad chi=1 makes this Killing
field nonzero. QED.

## 3. Why this does not close the local higher-contact gap

On a simply connected local angular patch, f=-phi*h is a legitimate
harmonic function for each invariant h above. There is no angular average
condition, so Lemma 1 fails exactly where the X19 local problem permits
these modes. Analyticity on a small spatial ball does not imply single
valued continuation around the axis. No periodicity assumption may be
silently imported into the finite-jet problem.

Even without this global obstruction, the complete infinitesimal spectrum
does show that the first non-Killing strain coefficient of any parameter
family is a combination of those three invariant modes. It does not
control higher coefficients in a drifting symmetric background. In local
Lyapunov-Schmidt coordinates (s,a), where a is the three-dimensional normal
amplitude, the residual has the form

    F(s,a)=M(s)a+Q_s(a,a)+higher powers of a, M(s0)=0.

For a(epsilon)=epsilon^m a0+... with m>1, terms involving higher derivatives
of M(s(epsilon)) can appear at order 2m and compete with Q_s0(a0,a0).
The independence of the six pure quadratic monomials modulo the FIRST
mixed derivatives at s0 does not eliminate those terms. Semisimplicity of
Lie_K on V(B0) only classifies homogeneous solutions of the linearized
spatial PDE; it does not remove resonant polynomial-in-phi terms in the
inhomogeneous equations for higher parameter coefficients.

Thus this note supplies an exact result for full-angle, single-valued
families, and an explicit explanation of its limit. It supplies no
unrestricted local-germ rigidity theorem, no finite-stage Z_L=N_L result,
and no non-symmetric field or compact toroidal equilibrium.
