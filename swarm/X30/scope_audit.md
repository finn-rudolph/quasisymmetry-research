# X30 scope audit and two elementary extensions

This file contains written proofs and a scope audit. It does not assert that
the all-eta algebraic system is empty. The audit concerns the necessary
formal P5 conditions of X28, rather than existence of convergent fields.

## 1. Exact hypotheses inherited from X28

The generic eta=-1 system uses B0=1, psi=r^2/2, axis speed and base radius
g=1, a circular base with sigma0=0, stellarator symmetry, and a nonzero
first curvature variation normalized to cos(2 phi). The first torsion
variation is z cos(2 phi). It retains the constant epsilon-zero equations,
the epsilon mode-2 equations, and the epsilon-squared mode-4 equations.
The first axis variation has no other nontrivial Fourier modes.

The generic algebra uses nu*z*(z-nu) != 0. Its row reduction and saturation
do not discard the secondary quadratic rank-drop divisor H. The separate
z=nu and z=0 arguments in X28 are necessary to cover every real z. In the
z=0 proof, the factor 10 nu^2+1 is inverted; this is valid over the real
domain but does not give a corresponding statement for every complex nu.
Thus combining a complex generic unit-ideal result with those arguments
gives an all-real statement, not automatically an all-complex statement.

Beta is on the phi-independent particular branch through radial degree3,
with its flux-function means fixed by the Boozer gauge. It is forced by
m nu not in Z for m=1,2,3. The degree4 resonance is immaterial to the
exhibited C5 obstruction, which depends only on beta through degree3.
At other resonances extra homogeneous beta terms must either be retained
or separately ruled out. Sections 3 and 4 below give two such restrictions.

Scalar-profile variations and second-order axis modes other than mode4
cannot repair the retained quadratic mode4 equations: the base has toroidal
mode0, so its linearization preserves toroidal Fourier modes. Products of
two first-order mode2 terms are the only retained nonlinear contributions
to mode4. First-order scalar changes have mode0 and their products with
mode2 terms have mode2. This argument requires the stated pure first-mode
support; mixed first-order axis harmonics can create additional mode4
terms and are not covered.

The scalar equations do not enforce closure of every prospective axis.
Allowing arbitrary k2,t2 only enlarges the necessary solution set. Thus
inconsistency remains an obstruction to a closed axis, while consistency
alone would not construct one. Similarly, the missing quadratic mean
equations and terminal completion cannot repair an inconsistent mode4
sector. Formal coefficients must not be called exact spatial fields.

## 2. Lemma: eta sign is a gauge, its magnitude is not removed by scaling

Consider the exact coordinate change theta_new=theta_old+pi, leaving phi,
psi and all physical fields unchanged. A homogeneous transverse polynomial
of degree k changes by (-1)^k. Consequently B1=eta cos(theta_old) becomes
B1=-eta cos(theta_new); every odd B_k and odd geometric coefficient changes
sign, every even coefficient is unchanged, and nu and scalar flux profiles
are unchanged. Coordinate differentiation, dot products and determinants
are covariant under this constant angle shift, so all Boozer equations and
their formal truncations are preserved. The Frenet axis, its curvature and
torsion, stellarator symmetry, and Fourier support in phi are unchanged.
The map is its own inverse. Therefore any exclusion proved for eta=-1
under X28's hypotheses also holds for eta=+1. More generally the solution
sets at eta and -eta are canonically equivalent. QED.

This does not allow setting an arbitrary nonzero eta to -1. At the unit
circle with sigma0=0, the first transverse section is the ellipse

    V1(theta)=(eta cos(theta), eta^(-1) sin(theta), 0).

Its semiaxes are |eta| and |eta|^(-1); their unordered ratio is
max(eta^2,eta^(-2)). This ratio is invariant under Euclidean motions and
uniform spatial dilation. The eta=+/-1 section is circular, whereas every
|eta| != 1 section is noncircular. Hence no such spatial similarity or
angle-origin gauge can send general eta to +/-1 while retaining the
normalized physical problem. The invariant gives an obstruction to the
suggested normalization; it is not a full classification of every
coordinate freedom.

## 3. Lemma: moving-transform families force the particular beta branch

Let epsilon vary in an interval, and consider a continuous family of
smooth periodic beta coefficients through radial degree3, smooth enough
that the magnetic differential equations hold coefficientwise. Suppose
the QS strength coefficients and scalar profiles are phi-independent,
nu(epsilon) != 0, and the usual flux-function beta means are gauge-fixed.
Let

    D={epsilon: m nu(epsilon) is not an integer for m=1,2,3}.

If D is dense in the parameter interval, every beta coefficient through
degree3 equals the phi-independent particular solution on the entire
interval, including its resonant parameter values.

Proof. At each epsilon in D, the m-th poloidal Fourier coefficient of a
difference of two solutions satisfies

    h_m'(phi)+i m nu(epsilon) h_m(phi)=0.

Periodicity gives

    [exp(-2 pi i m nu(epsilon))-1] h_m(0)=0.

For m != 0 with |m|<=3 the bracket is nonzero. Hence the homogeneous
coefficient vanishes. For m=0, h_0 is constant and its flux mean is fixed.
At degree1 the forcing is phi-independent, so this proves uniqueness of
the particular solution. Induction gives the same assertion at degrees2
and3: lower beta coefficients, the shear profiles and the strength data
are then phi-independent, and so is the next forcing. Thus the difference
vanishes for every epsilon in D. Continuity extends the equality to its
closure, which is the whole interval. QED.

If nu(epsilon) is a nonconstant real-analytic germ, D is dense in a
sufficiently small interval. Indeed nu is bounded there, so only finitely
many integer values m nu can occur for 1<=m<=3; each equality is the zero
set of a nonzero real-analytic function and has no interior. This proves
that resonances at an isolated base parameter do not automatically provide
extra beta directions in analytic families with changing transform.
The lemma does not exclude families whose transform is identically
resonant on an interval.

## 4. Formal version of the moving-transform lemma

Work in C[[epsilon]]. Suppose nu(epsilon) is a nonconstant formal series
with nu(0) != 0, and the coefficients of a formal beta family are smooth
2pi-periodic functions of phi. Under the same phi-independent input and
flux-mean hypotheses, its degree<=3 coefficients equal the particular
branch as formal series.

Proof. Use the degree induction from Section 3. For each m != 0,
the general homogeneous solution is

    h_m(phi,epsilon)=a_m(epsilon) exp[-i m nu(epsilon) phi].

This exponential is interpreted as the ordinary exponential of its
constant term times a formal exponential of the positive-order part.
Periodicity imposes

    a_m(epsilon) [exp(-2 pi i m nu(epsilon))-1]=0.

If m nu(0) is not an integer, the bracket is a unit. If m nu(0) is an
integer, nonconstancy of nu ensures that the bracket has a nonzero leading
coefficient in some positive epsilon degree. In both cases it is a nonzero
element of the integral domain C[[epsilon]], so a_m=0. The m=0 mean is
fixed. The induction finishes exactly as before. QED.

This is a statement about complete formal epsilon families. A finite
epsilon truncation can contain apparent resonant terms whose failure
first appears beyond the truncation, so nonconstancy must not be used to
discard them in an unrelated finite-order existence calculation.

## 5. General mode and asymmetric Riccati checks (algebraic identities)

For any integer n>=1, put e=eta, and retain

    kappa=1+epsilon cos(n phi)+epsilon^2 k2 cos(2n phi)+...,
    tau=epsilon z cos(n phi)+epsilon^2 t2 cos(2n phi)+...,
    sigma=epsilon s1 sin(n phi)+epsilon^2 s2 sin(2n phi)+... .

With I2=nu(1+e^4)/(2 e^2), the coefficients of the pressure Riccati equation

    sigma'+nu(1+sigma^2+(e/kappa)^4)
      +2(tau-I2)(e/kappa)^2=0

in epsilon cos(n phi) and epsilon^2 cos(2n phi) give exactly

    s1=[2nu(e^4-1)-2e^2 z]/n,
    s2=[nu(3-7e^4+s1^2)/2+2e^2 z
         +2nu(e^4-1)k2-2e^2 t2]/(2n).

These formulas follow by expanding kappa^-2=1-2epsilon C+
epsilon^2(3C^2-2k2 C2) and kappa^-4=1-4epsilon C+
epsilon^2(10C^2-4k2 C2), using C^2=(1+C2)/2 and
sin^2(n phi)=(1-C2)/2. They match X28's formulas with its hard-coded n=2.
Changing n in the Fourier derivative therefore requires no change in
these two displayed recursions, but all later algebra must still be redone.

For an asymmetric constant base sigma=s, the circular current becomes
I2=nu(1+s^2+e^4)/(2e^2). A first variation with curvature cos(n phi) and
torsion z cos(n phi) instead gives

    sigma1'+2nu s sigma1=A cos(n phi),
    A=2nu(e^4-1-s^2)-2e^2 z.

For real data n>=1, its unique periodic solution is

    sigma1=A[2nu s cos(n phi)+n sin(n phi)]/[n^2+4nu^2 s^2].

Direct differentiation proves the equation; uniqueness follows since the
real monodromy is exp(-4pi nu s), except at s=0 where the constant
homogeneous mode is fixed by the specified initial/mean sigma convention.
This statement concerns the prescribed oscillatory component: at s=0 an
independent mean change of sigma is a scalar base variation. The presence
of both sine and cosine terms for s!=0 shows why merely retaining the
stellarator-symmetric scalar strength coefficients does not cover general
asymmetric bases.

## 6. Lemma: a pure highest-mode obstruction also excludes mixed lower modes

Let a toroidal-translation-invariant base solve an analytic formal
coefficient system whose products and derivatives respect toroidal Fourier
grading. Suppose a first perturbation has finite Fourier support |m|<=n,
and its top positive mode n has exactly the curvature/torsion amplitudes
used in a pure-mode obstruction. The first-order scalar profile changes
have mode0. Assume the phi-independent beta branch and the same symmetry
and gauges used to obtain that obstruction. If the pure-mode calculation
has no quadratic extension in mode2n, neither does this mixed first
perturbation, regardless of its lower first Fourier modes or arbitrary
second-order corrections.

Proof. Write the formal equations through second order as

    L h1=0,
    L h2 + (1/2) Q(h1,h1)=0,

where L is the base linearization and Q its second derivative. Because
the base has mode0, L preserves Fourier mode. The projection of the
first equation onto mode n is exactly the pure-mode first equation.
Fourier grading gives Q(h1_m,h1_k) in mode m+k. Under |m|,|k|<=n, equality
m+k=2n forces m=k=n. Therefore the mode2n projection of the second
equation is exactly the pure top-mode quadratic equation with the mode2n
component of h2 free. Lower Fourier components do not contribute. The
pure-mode incompatibility gives the contradiction. QED.

For X28's n=2 result this allows arbitrary first Fourier modes0,1 in
addition to mode2, provided there are no first modes above2 and the mode2
curvature amplitude is nonzero and normalized as before. The same proof
also accommodates first-order scalar changes of eta,nu,P and all higher
flux profiles, since they have mode0. It does not cover a top torsion
mode with zero top curvature amplitude, infinite Fourier support, or a
mixed pair with modes above n whose sum could equal2n. In the reduced
hierarchy all first-order geometry inherits the axis support, since its
recurrence has constant base coefficients and the particular beta has
mode0. Thus the Fourier argument applies to the reduced axis system as
well as the unreduced equations.

## 7. All-eta rescaling without triangular exceptional divisors

Define y=eta^4, x=nu^2 and normalized scalar variables by

    P=eta^2 p,       z=nu w/eta^2,
    b20=eta^2 c20,   b2c=eta^2 c2c,
    b31=eta^3 c31,   b33=eta^3 c33,
    b40=eta^4 c40,   b42=eta^4 c42,   b44=eta^4 c44,
    j=eta^2 nu J,    I4=nu K,        P2=eta^4 Q,
    k2=K2,          t2=nu T/eta^2.

These substitutions are invertible after choosing nonzero eta,nu. They
introduce no guards beyond eta*nu != 0. In particular w=0 and every
triangular elimination divisor remain present. Over the reals the
parameter domain is exactly x>0,y>0; either sign choice of eta and nu
recovers original variables. Complex nonzero x,y also admit such roots.

Why eta^4 is the useful variable: set U=eta*u,V=eta*v and scale the
Frenet binormal component to Ytilde=eta^2*Y, leaving X,Z unchanged.
The Euclidean quadratic form becomes X^2+Ytilde^2/y+Z^2. In the frame
connection, tau Y=(nu/y) times the normalized torsion polynomial times
Ytilde, whereas eta^2 tau X=nu times that polynomial times X. Curvature
is unchanged. The normalized sigma is nu times a rational expression in
y,w,K2,T. The strength series has coefficients c20,c2c,..., and

    I2/eta^2=nu(1+y)/(2y),
    G2/eta^2=-x(1+y)/(2y)-p/2,
    j/eta^2=nu J,     I4/eta^4=nu K/y,    P2/eta^4=Q.

The normalized beta is beta/eta^2. Thus the complete recurrence can be
written with eta appearing only through y after removing harmless
overall eta powers from each homogeneous coefficient equation. Simultaneous
nu reversal, torsion/sigma reversal, and v reversal preserves the real
stellarator-symmetric system; each scalar equation has a definite nu
parity. Removing its common nu power therefore leaves powers of x=nu^2.

`scope_normalize_raw.py` implements this as an exact coefficient map on
the original equations, rather than inferring parity from a sample. For
each of the17 retained sectors it first confirms that the source
denominator has only eta and nu factors. It applies the integer exponent
map above to every numerator monomial, verifies that the residual eta
exponents are multiples of4 and residual nu exponents are even, and
removes only nonzero rational content and common eta/nu monomials.
Adjoining sat*x*y-1 gives a polynomial system retaining the same zeros
on the declared domain. Its expanded msolve input uses no parentheses.
The procedure's success is conditional on its checks passing; this file
alone does not claim that the generated system has been solved or even
that the raw all-eta source computation has completed.
