# X25: exact angular-mode criterion and a global zero-mode obstruction

Evidence: **LEMMA, complete analytic identities and proofs**. No numerical
calculation is used. These statements concern actual fields, not finite jets.
They do not prove finite type for the pressure strain system and do not
identify local exceptional germs with globally single-valued modes.

## 1. Setting and the exact Fourier equations

Let D be a connected meridional domain with R>0 and let
Omega=D times S^1 be its surface of revolution. Assume an analytic
axisymmetric MHS equilibrium

    K=partial_phi=R e_phi,
    B=(psi_z e_R+I(psi)e_phi-psi_R e_z)/R,
    p=P(psi), I!=0,
    psi_RR-psi_R/R+psi_zz+I I'+R^2 P'=0.          (1)

The strain system is

    V(B)={v: div v=0, S_v B=0}, S_v=sym(Dv).     (2)

For a complex angular mode, write

    v=exp(i n phi)(a(R,z)e_R+b(R,z)e_phi+c(R,z)e_z),
    r=psi_z, q=psi_R.                           (3)

The components in (3) are physical orthonormal cylindrical components;
thus Lie_K v=i n v. Define

    T=b_R-b/R+i n a/R,
    U=b_z+i n c/R,
    d=a_z+c_R.

**Theorem 1 (exact mode criterion).** The mode (3) belongs to V(B) if and
only if the following four equations hold identically on D:

    a_R+(a+i n b)/R+c_z=0,
    2r a_R+I T-q d=0,
    r T+2I(a+i n b)/R-q U=0,
    r d+I U-2q c_z=0.                           (4)

Together with (1), this is an explicit first-order linear PDE criterion
on the Grad-Shafranov data for an angular strain mode. The dependence on
P occurs through its restriction on psi and I in (1), not as an extra
term in (4).

**Proof.** The cylindrical strain matrix is

    S_v/exp(i n phi)=
      [[a_R, T/2, d/2],
       [T/2,(a+i n b)/R,U/2],
       [d/2,U/2,c_z]].

Its trace gives the first equation of (4); multiplication by
R B=(r,I,-q) gives the other three. These are all equations in (2), so
the criterion is necessary and sufficient. QED.

For n!=0 there is an equivalent system for just the two meridional
unknowns a,c. Put

    A=a_R+a/R+c_z,
    M11=r^2+I^2, M12=-rq, M22=q^2+I^2.

Then the mode is determined by b=i R A/n and the three equations

    M11 a_R+M12(a_z+c_R)+M22 c_z=0,
    2r a_R-q(a_z+c_R)
       +(i I/n)(R A_R+n^2 a/R)=0,
    r(a_z+c_R)-2q c_z
       +(i I/n)(R A_z+n^2 c/R)=0.               (5)

To verify equivalence, the divergence equation determines b as stated.
Then T=(i/n)(R A_R+n^2 a/R) and
U=(i/n)(R A_z+n^2 c/R). The last two equations of (5) are the radial and
axial strain equations. Substituting their determined T,U into the
remaining toroidal equation gives precisely the first equation of (5),
after multiplying by the nonzero I. No condition is lost. Although
M is positive definite over real data, this alone does not make (5) a
coercive scalar elliptic problem or impose a boundary condition.

For n=0 put b=R eta. The exact equivalent criterion is

    a_R+a/R+c_z=0,
    (r^2+I^2)a_R-rq(a_z+c_R)+(q^2+I^2)c_z=0,
    eta_R=(-2r a_R+q(a_z+c_R))/(I R),
    eta_z=(-r(a_z+c_R)+2q c_z)/(I R).            (6)

Thus a,c must solve the first two first-order equations and the explicit
second-order compatibility equation

    partial_z[(-2r a_R+q(a_z+c_R))/(I R)]
      =partial_R[(-r(a_z+c_R)+2q c_z)/(I R)].    (7)

On a simply connected D, (7) is sufficient to recover eta up to a
constant. On a non-simply-connected D, the one-form specified by (6)
must in addition have zero periods. These topological conditions are
not automatically supplied by a local strain calculation.

## 2. Completeness, and what single-valuedness actually implies

Every analytic globally single-valued v on Omega has the ordinary angular
Fourier expansion (3) summed over n in Z. On compact subsets of D the
series, and every fixed finite set of its derivatives, converge locally
uniformly. This follows from analyticity in phi and compactness of S^1,
or from ordinary smooth Fourier estimates when only finitely many
spatial derivatives are needed. The coefficients of (2) in the cylindrical
frame are phi-independent, so Fourier projection commutes with the
system. Every coefficient therefore satisfies (4).

The complexified Euclidean Killing space has only modes 0,+1,-1:

    n=0:  (a,b,c)=(0,R,0), (0,0,1);
    n=1:  (a,b,c)=(1,i,0), (z,i z,-R);
    n=-1: the complex conjugates of the n=1 pair.

These are axial rotation, axial translation, the two horizontal
translations and the two rotations about horizontal axes. Therefore a
globally single-valued V(B) field is non-Killing if and only if at least
one of its Fourier coefficients is outside the indicated Killing
subspace for its mode. If every coefficient is Killing, all coefficients
except these six vanish and the sum itself is a Killing field.

This is a complete integer-mode test for GLOBAL single-valued fields,
without assuming finite type. It is not a finite list of frequencies:
no bound on n or finite dimensionality of V(B) follows from the Fourier
argument. Conversely solving (4) for one integer n globally on D supplies
an actual globally single-valued mode (its real or imaginary part gives
a real one), not merely a finite jet.

A local analytic germ defined only for a small interval in phi need not
extend around the circle. Its Lie_K spectrum, if any finite-dimensional
spectrum has been justified, need not consist of integers and can have
Jordan terms. Consequently excluding all globally single-valued modes
would not by itself exclude local exceptional germs or prove X18's
finite-stage rank criterion at a point. A global extension theorem would
be a separate necessary step in such an argument.

## 3. An invariant mode tangent to regular flux surfaces is Killing

**Theorem 2.** Suppose (1) holds on a connected analytic region and
I!=0. Let v in V(B) be rotation invariant and satisfy v(psi)=0. If at
some point dpsi!=0 and G=B(|B|^2)!=0, then

    v=c K                                                     (8)

throughout that region, for one real constant c. The same local result
holds for smooth fields on a regular patch where dpsi and G are nonzero.

**Proof.** Work first on a regular patch. The independent vectors B,K
span the tangent planes of psi, so v=alpha B+beta K. All coefficients
are invariant under K. From div v=div B=div K=0, one gets B(alpha)=0.
An invariant scalar annihilated by the nonzero meridional part of B is
a function of psi, so alpha=alpha(psi) locally.

Write F=|B|^2. Force balance implies

    (B.grad)B=grad(p+F/2),
    2 S_B B=grad(F+p).

Since K is Killing, the product rule for strain gives

    0=2 S_v B
     =alpha grad(F+p)+F grad alpha
           +I grad beta+(B beta)K.              (9)

Take the dot product with K. All gradient terms are invariant and hence
orthogonal to K; thus |K|^2 B(beta)=0. Therefore beta=beta(psi) locally.
Taking (9) along B gives alpha G=0. By hypothesis G!=0, alpha=0.
Equation (9) now reduces to I beta'(psi) grad psi=0; I and dpsi are
nonzero, so beta is constant. This proves (8) on the patch. For analytic
fields the equality with this single affine Killing field extends across
the connected region by the analytic identity theorem. QED.

No compactness assumption was needed. Tangency is essential: the known
hyperboloidal invariant non-Killing mode has v(psi)!=0 and is not excluded.
In particular, dropping tangency from Theorem 2 is not justified by
compactness of a flux surface.

## 4. A zero-mode obstruction for globally periodic linearized MHS fields

Use X20's normalized equations

    k(psi)=0, div k=0, S_k B=0,

at a symmetric equilibrium with k=K. Let (b,v,q,delta P,delta I) be an
actual globally single-valued linearized normalized solution, where
q=delta psi and v=delta k. The profiles may vary freely.

**Corollary 3.** Under the assumptions of Theorem 2, the angular average
v_0 of v is a constant multiple of K. Thus every globally periodic
infinitesimal symmetry-breaking mode has a nonzero angular frequency.

**Proof.** Linearizing k(psi)=0 gives

    Kq=-v(psi).                                  (10)

Integrate around the full rotation circle. Global single-valuedness of q
makes the average of Kq zero, so v_0(psi)=0. Linearizing div k=0 and
S_k B=0, using S_K=0, proves v in V(B). Rotational averaging preserves
that system, so v_0 in V(B). Theorem 2 now gives v_0=cK. QED.

This is a statement about full periodic linearized solutions, stronger
in its hypotheses than membership in V(B). X20's local lifting theorem
solves (10) on a local angular interval and therefore cannot remove its
periodicity compatibility condition. In particular a rotation-invariant
non-Killing V(B) field with v(psi)!=0 has no globally periodic lift,
though it always has X20's local analytic lift.

For nonzero integer n, X20's explicit lift

    q=-v(psi)/(i n), b=-[v,B]/(i n)

is globally single-valued whenever the strain mode is. Thus for global
linearized fields on such a rotational region the unresolved sector is
exactly the nonzero integer modes in (4), modulo the n=+/-1 Euclidean
Killing variations. This is not a nonlinear existence claim.

## 5. Scope of the reduction

Equations (4)-(7) are a precise differential criterion for actual
single-valued strain modes on specified axisymmetric GS data. They do
not decide whether a non-Killing mode can occur for nested compact tori.
The zero-mode theorem removes invariant transverse modes from the full
global periodic linearized problem, but cannot be substituted for a
classification of V(B) or local rank regularity. No general pressure
finite-type theorem, extension across the magnetic axis, or spectral
bound is asserted here.

## 6. Nonzero modes at a magnetic axis: value determination and n=+/-1

The following result is independent of force balance. It uses the real
axisymmetric divergence-free flux representation in (1), with analytic
psi,I, R0>0 and I0=I(psi(R0,z0))!=0. Suppose

    psi_R(R0,z0)=psi_z(R0,z0)=0.                  (11)

Thus the circle over (R0,z0) is a poloidal null with nonzero toroidal
field. A positive definite flux Hessian gives an ordinary elliptic
magnetic axis, but is not needed for this result. The analytic mode
coefficients are required to extend to this point; a mode defined only
on a punctured meridional annulus is outside the statement.

**Theorem 4.** For every nonzero real n (in particular every nonzero
integer angular frequency), a complex analytic mode satisfying (4) is
uniquely determined by its value at the poloidal null. Consequently its
complex solution space has dimension at most two. For n=+1 and n=-1
this space is exactly the respective two-dimensional Euclidean Killing
space displayed in Section 2. The same value-uniqueness conclusion
holds for formal Taylor solutions at the null; convergence of arbitrary
formal solutions for other n is not asserted.

**Proof.** Subtract two solutions with the same value. Assume their
difference is nonzero and has zero value, and let m>=1 be the smallest
nonzero total degree among all three coefficient functions a,b,c. Put
x=R-R0,y=z-z0, and write homogeneous terms as a_m,b_m,c_m. At the null,

    q=alpha x+beta y+O(2),
    r=beta x+gamma y+O(2),
    alpha=psi_RR, beta=psi_Rz, gamma=psi_zz

with real alpha,beta,gamma. The degree m-1 radial and axial equations
in (4) are respectively I0 partial_x b_m=0 and
I0 partial_y b_m=0. Since b_m is homogeneous of positive degree, b_m=0.
Then the degree m toroidal equation in (4) is 2I0 a_m/R0=0: all terms
T and U of degree m-1 have just vanished, and r,q start at degree one.
Hence a_m=0. The degree m-1 divergence equation now gives
partial_y c_m=0, so

    c_m=d x^m, d!=0.                              (12)

Here d may be complex. Let b_(m+1) denote the next homogeneous toroidal
coefficient. The degree m radial and axial equations give

    partial_x b_(m+1)
        =(m d/I0)x^(m-1)(alpha x+beta y),
    partial_y b_(m+1)
        =-(m d/I0)x^(m-1)(beta x+gamma y)
                           -(i n d/R0)x^m.       (13)

Terms from variations of 1/R or I have strictly higher degree, since
all relevant lower b and a terms are zero. Equality of mixed derivatives
in (13) yields

    0=m d [ ((m+1)beta/I0+i n/R0)x^(m-1)
                +(m-1)gamma/I0*x^(m-2)y ].       (14)

For m=1 the second term in brackets is absent. The coefficient
(m+1)beta/I0+i n/R0 has nonzero imaginary part because the background
and n are real, n!=0 and R0>0. Equation (14) contradicts d!=0. Thus
the difference vanishes as a formal series and, in the analytic case,
as a germ. Analytic continuation gives uniqueness on any connected
common meridional domain.

At the null the zeroth-order toroidal equation gives a0+i n b0=0;
therefore the value lies in a two-dimensional complex subspace. The
value-injectivity just proved gives the dimension bound. At n=1 the
Killing modes (1,i,0) and (z,i z,-R) have values at the null whose
(a,c) pairs are (1,0) and (z0,-R0). They span that value subspace since
R0!=0. Every mode therefore equals the Killing combination having its
value. Complex conjugation gives n=-1. QED.

For single-valued global analytic fields on a solid torus with such a
circular axis, Theorem 4 excludes non-Killing n=+/-1 strain modes. In
the FULL periodic linearized problem Corollary 3 also excludes a
non-Killing n=0 part. Hence its possible symmetry-breaking frequencies
are confined to |n|>=2. Each such frequency has at most two complex
analytic strain modes and is fixed by its axis value; higher
compatibility can reduce that number. No argument here excludes those
remaining frequencies, bounds their number, or turns their finite jets
into actual fields.

### Restricted control: a purely toroidal field

For B=I0 e_phi/R with constant I0!=0, equations (4) reduce, at n!=0, to

    a=-i n b, b_R=(1-n^2)b/R,
    c=i R b_z/n, b_zz=n^2(1-n^2)b/R^2.

Differentiating the last equation in R and comparing with two z
derivatives of the preceding b_R equation gives

    2 n^2(1-n^2)b/R^3=0.

Thus only n=+/-1 modes survive, and these are the Killing modes. At n=0,
however, c may be any function of R, while a=0 and b is a constant
multiple of R. Hence this degenerate field has infinitely many invariant
strain modes. It has G=0 and no regular poloidal flux geometry, so it is
outside the mission's U hypotheses. Arbitrary poloidal-gradient terms
enter mixed compatibility at a genuine magnetic axis; the factor above
has not been proved to survive that generalization. This calculation is
a restricted exact control, not a frequency bound for nested-torus data.

The independent algebraic audit of Theorem 4 is
`swarm/X25/pressure_modes_audit.md`. In particular the formal n=+/-1
spaces are also exactly Killing: match their axis values by the two
actual Killing modes and use formal uniqueness. These particular
formal modes therefore converge.
