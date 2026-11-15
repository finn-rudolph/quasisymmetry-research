# Regular screw-axis backgrounds

Prepared by the X17 screw subagent. Evidence below is a direct algebraic
proof; rank results, if later obtained, must be recorded separately.

## An exact rational seed family including the screw axis

Let c be real and nonzero, q real, and

    K=c(-y partial_x+x partial_y)q+c partial_z.

For m>=1, set w=x+i y, r2=x²+y² and

    A_m(r2)=sum_{j>=0} [(m²q²)^j m!/(4^j j!(m+j)!)] r2^j,
    P_m=w^m exp(-i m q z) A_m(r2).

Then Re P_m and Im P_m are harmonic and annihilated by K. Consequently

    chi=z/c+sum_m (a_m Re P_m+b_m Im P_m)

is an exact symmetric vacuum witness with u=K, for finite real mode sums.
The series converge everywhere; finite Taylor coefficients are rational
when c,q,a_m,b_m are rational. The finite sums are enough for arbitrary
prescribed finite-order screw-axis quotient jets (one sine and one cosine
coefficient per positive azimuthal order).

Proof: L=-y partial_x+x partial_y obeys L(w^m)=i m w^m. Thus
(q L+partial_z)P_m=0 and K chi=1. Further,
Delta_xy(w^m r2^j)=4j(m+j)w^m r2^(j-1), while
partial_zz exp(-imqz)=-m²q² exp(-imqz). The recurrence

    A[j+1]/A[j]=m²q²/[4(j+1)(m+j+1)]

therefore proves Delta P_m=0 term by term. The ratio test proves
convergence, permitting differentiation. K is Killing, so these two
identities imply div K=0 and [K,grad chi]=0. For completeness of finite
axis-regular quotient jets, a homogeneous polynomial on the xy-plane
is a sum of harmonic modes times powers of r2, and the elliptic equation
Delta_xy f+q² L² f=0 determines each higher radial coefficient by this
same recurrence. The only regular m=0 solution is a constant, omitted
from chi.

`swarm/X17/screw_axis.py` constructs the exact finite jet without
trigonometric or Bessel evaluation. `seed` verifies harmonic assembly
and every retained witness equation modulo its requested prime.

This family is a useful test of an overlooked geometric stratum: the
base point lies on the screw axis, where cylindrical coordinates are
singular, but the witness and Cartesian potential are analytic. It
makes no assertion of an exceptional rank loss or of nonsymmetric fields.

## Independent audit of the exceptional translation mode

This section follows the concrete background supplied by the translation
subagent. Let w=a+i b be the local inverse of

    zeta=integral_(1+i)^w exp(-(t²-(1+i)²)/2) dt,

with physical zeta=x+i y. Set A=exp(a²-b²). The Cartesian Euclidean
metric in the analytic coordinates (a,b,z) is

    g=A^(-1)(da²+db²)+dz².

The background chi0=a+z and K=partial_z satisfy the vacuum witness
system. The variation found by the translation subagent becomes

    v=-(b/2)partial_a-(a/2)partial_b+b partial_z,
    f=-(z b)/2.

The transverse part of v annihilates A, and direct Lie differentiation
therefore gives the only nonzero entries of L_v g:

    (L_v g)_(ab)=-A^(-1),   (L_v g)_(bz)=1.

Since B0=grad chi0=A partial_a+partial_z, contraction vanishes:
(L_v g)(B0,.)=0. The metric volume is A^(-1) da db dz, so

    div v = partial_a(-b/2)+partial_b(-a/2)+partial_z b
             -v(log A)=0.

Finally B0.v in metric contraction is dchi0(v)=b/2, while
K f=-b/2. Both a,b are planar harmonic, so chi0 and f are harmonic.
This independently verifies every linearized equation. At a=b=1,
A=1 and z=0, it agrees with the Cartesian strain displayed by the
translation agent. This is a non-Killing LOW-order mode, not a finite tail.

## Restricted nonlinear obstruction for the affine-z continuation

**Lemma.** On the same inverse-Gaussian chart, let h(x,y) be any planar
harmonic function and c,d real constants with d!=0. The harmonic
potential

    chi=h(x,y)+z(c+d b(x,y))

cannot admit a normalized witness satisfying E on a neighborhood where
a!=0. In particular the tempting exact harmonic continuation of the
linearized mode with h=a does not give a branch of exact solutions.

**Proof.** Write B=grad chi, F=|B|², G=B(F), J=B(G). For every witness
solution, u(F)=u(G)=0 and [u,B]=0, hence also u(J)=0. Since u(chi)=1,
u is nowhere zero. Thus the necessary determinant

    T=det(grad F,grad G,grad J)

vanishes identically. This necessity needs no division by G or W.

For the displayed chi, F,G,J are polynomials in z, respectively of
degree at most 2,3,4. Their leading coefficients depend only on the
coefficient d b of z, and not on h or c. Since

    |grad b|²=A,    grad b acting on a scalar=A partial_b,

these leading coefficients are

    F2=d² A,
    G3=-2 b d³ A²,
    J4=(8b²-2)d⁴ A³.

Compute T as a covector determinant. The coordinate change obeys

    da wedge db wedge dz=A dx wedge dy wedge dz.

Its z^8 coefficient is therefore A times

    det [[partial_a F2,partial_b F2,2F2],
         [partial_a G3,partial_b G3,3G3],
         [partial_a J4,partial_b J4,4J4]].

Using A_a=2aA and A_b=-2bA, factor d^9 A^6 from this determinant.
The remaining three rows are

    (2a, -2b, 2),
    (-8ab, 8b²-2, -6b),
    (a(48b²-12), 28b-48b³, 32b²-8).

Add 4b times row 1 to row 2, and subtract (24b²-6) times row 1
from row 3. The last two rows become (0,-2,2b) and
(0,16b,4-16b²), so the determinant is -16a. Consequently

    [z^8] T=-16 a d^9 A^7.

This is nonzero wherever a!=0 and d!=0. A polynomial in z that
vanishes on a local interval has every coefficient zero, which
contradicts this coefficient. QED.

This is a restricted ansatz exclusion, not a second-order obstruction
for unrestricted deformations. The determinant used here first detects
a ninth power of the affine-family parameter in its highest-z term;
lower coefficients may obstruct sooner. Arbitrary harmonic corrections
at order two or higher are not covered by this lemma.

**Corollary (all affine-z formal continuations of this tangent are
excluded).** There is no formal parameter family of E solutions whose
potential has the form

    chi_t=h_t(x,y)+z k_t(x,y),
    chi_0=a+z,   [t]chi_t=-z b/2,

even allowing arbitrary planar harmonic higher coefficients in h_t,k_t.

Proof: For any planar harmonic k define

    P=|grad k|², Q=grad k . grad P, R=grad k . grad Q,
    C(k)=det [[P_x,P_y,2P],[Q_x,Q_y,3Q],[R_x,R_y,4R]].

The same leading-z argument proves [z^8]T=C(k), independently of h.
The expression C is a differential polynomial homogeneous of degree 9
in derivatives of k, with no dependence on the additive constant of k.
Indeed the three rows have degrees 2,3,4. Here

    k_t=1-t b/2+O(t²),

so C(k_t)=(-t/2)^9 C(b)+O(t^10). The lemma gives
C(b)=-16aA^7, nonzero near a=1. Therefore the required identity T=0
fails at parameter degree 9. This argument works for formal series and
a fortiori for analytic parameter families. It does not constrain a
general family whose higher coefficients acquire quadratic or higher
z dependence.
