# X25: all periodic strain modes of a toroidal Solov'ev family are Killing

Evidence: **LEMMA, complete proof with exact characteristic-zero polynomial
certificates, an elementary modulus-7 obstruction, and independent replay**.
The statements concern actual analytic fields extending to the circular
magnetic axis. They do not identify arbitrary local angular germs with
periodic fields and do not turn compatible finite jets into fields.

## 1. Statement and geometry

Fix any real c>0 and put

    psi=(R^2-1)^2+c R^2 z^2, I=1,
    B=(psi_z e_R+e_phi-psi_R e_z)/R,
    p=-(8+2c)psi, K=partial_phi.                 (1)

Here Delta_*psi=(8+2c)R^2, so (1) is an exact axisymmetric MHS
equilibrium. The meridional minimum at (R,z)=(1,0) has positive definite
Hessian diag(8,2c). For sufficiently small epsilon>0, the region
psi<epsilon around this minimum, revolved through a complete rotation,
is a solid torus with circular magnetic axis and compact nested regular
flux tori. All expressions are analytic since R is bounded away from zero.

Let Omega be a connected rotational neighborhood containing that entire
circular axis, for example any sufficiently small such solid torus.
Define

    V_Omega(B)={globally single-valued real analytic v on Omega:
                   div v=0, S_v B=0}.

**Theorem 1.** For every c>0,

    V_Omega(B) = the six-dimensional Euclidean Killing algebra. (2)

In particular no globally single-valued non-Killing strain mode extends
analytically to the axis of this family. This includes every angular
frequency, rather than a finite list of tested modes.

Every c>0 has open patches satisfying the mission regular hypotheses
arbitrarily close to the axis. Indeed at (R,z)=(1,0),

    F=1, (F_R,F_z)=(-2,0), G=0, (G_R,G_z)=(0,-4c),
    grad F cross grad G=-8c e_phi, C=P_psi I=-(8+2c).

Here P_psi denotes the flux derivative of pressure. These identities follow from (1):
the poloidal field vanishes on the axis, F begins with R^(-2), and
partial_z B_R=2c at the axis, so G_z=2c*(-2)=-4c. Thus the invariant
rank stays two nearby, and G=-4c z+O((R-1)^2+z^2) is nonzero on nearby
open patches. The positive definite flux minimum makes dpsi and dp
nonzero off the axis; C is the displayed nonzero constant. These are
the required dp!=0,C!=0,G!=0,dF wedge dG!=0 hypotheses. The strain
theorem itself needs none of them at the axis and continues through
its dpsi=G=0 locus.

## 2. Angular reduction and the easy frequencies

Use orthonormal cylindrical components. A complex Fourier mode is

    v=e^(lambda phi)(a(R,z)e_R+b(R,z)e_phi+w(R,z)e_z),
    lambda=i n, n in Z.

Put q=psi_R,r=psi_z. Multiplying the exact divergence/strain equations
by the nonzero R gives the four polynomial-coefficient operators

    E0=R(a_R+w_z)+a+lambda b,
    E1=2Rr a_R+(R b_R-b+lambda a)-Rq(a_z+w_R),
    E2=r(R b_R-b+lambda a)+2(a+lambda b)
                              -q(R b_z+lambda w),
    E3=Rr(a_z+w_R)+(R b_z+lambda w)-2Rq w_z.      (3)

This is exactly `pressure_modes.md`, Theorem 1, with I=1. In particular,
no parity restriction is imposed on a,b,w.

For n=0, `toroidal_analysis.md`, the exact invariant-axis certificate
argument, proves for every c>0 that the only invariant modes extending
to the elliptic axis are the axial translation and axial rotation.
Its two polynomial certificates are independently replayed in
`runs/invariant_axis_independent_audit.json`.

For n=+/-1, `pressure_modes.md`, Theorem 4, proves that every analytic
mode extending to the axis is Killing. Its proof uses no numerical
rank: any zero-value mode at a real poloidal null has a least
homogeneous term w_m=d(R-1)^m; twist compatibility yields the nonzero
coefficient ((m+1)psi_Rz+i n I0/R0), a contradiction. Thus each nonzero
frequency is determined by its axis value. For n=+/-1 the corresponding
two complex Killing fields span all admissible values, hence exhaust
the modes. The same value-injectivity will be used below for |n|>=2.

## 3. A necessary degree-four condition for every other frequency

Put x=R-1. Retain a,b,w through total degree four in (x,z), and retain
(3) through total degree three. There are 45 unknown Taylor coefficients
and 40 equation coefficients. Let M(c,lambda) be the resulting 40-by-45
matrix over Q[c,lambda]. The exact matrix prescription is:

- columns are (component,i,j), component=0,1,2 for a,b,w,
  i,j>=0, i+j<=4, ordered by (-i-j,component,-i);
- rows are (equation,i,j), equation=0,1,2,3 and i+j<=3,
  ordered first by equation, then total degree, then j;
- the matrix entry is the coefficient of x^i z^j in E_equation applied
  to the indicated single vector monomial.

All its entries are integers times powers of c,lambda. The complete
column and row labels are saved in `runs/nonzero_normal_D4.json`.
No divisions by c,lambda, or special parameter polynomials enter this
matrix definition.

Let y=(a0,b0,w0) be the three axis values and let M_H denote the 42 other
columns. Four exact polynomial row vectors omega_j satisfy

    omega_j M_H=0, omega_j M_value=N_j, j=0,1,2,3.       (4)

Their weights and all three-component rows N_j are retained as polynomial
strings in that JSON file. Direct substitution verifies EVERY column
of (4), as does an independent reconstruction of M from (3). In
particular N_0=(2,2lambda,0), the axis relation a0=-lambda b0.
After substituting this relation, the remaining three rows are a
3-by-2 matrix L(c,lambda) annihilating (b0,w0).

A nonzero mode must have nonzero axis value by the value-injectivity
lemma. Thus for lambda=i n, n!=0, it must make every 2-by-2 minor of L
zero. The three minors are, with the saved row ordering,

    64 lambda^2(lambda^2+1)^2 f1(c,lambda^2),
    16 lambda^2(lambda^2+1)^2 f2(c,lambda^2),
     8 lambda^2(lambda^2+1)^2 f3(c,lambda^2).       (5)

The f_i are the exact primitive integer polynomials under `minors` in
`runs/nonzero_elimination_D4.json`. Their respective bidegrees in (c,t)
are (6,3),(6,3),(7,4), where t=lambda^2. They are obtained by direct
2-by-2 determinants of the certified rows (4), not by a generic-rank
inference. Thus for |n|>=2, the nonzero factors in (5) can be divided
out, giving the necessary polynomial equalities

    f1(c,-n^2)=f2(c,-n^2)=f3(c,-n^2)=0.           (6)

One can reproduce (4)-(6) by the commands in Section 6. The early files
with `p0` or `p1` labels impose a parity ansatz and play NO role here;
the full `p-1` and `nonzero_normal_D4` calculations are unrestricted.

## 4. Eliminate c, then exclude every integer frequency with modulus seven

Take the pairwise resultants in c of the three f_i. Primitive
normalization removes only nonzero rational constants. Exact univariate
polynomial arithmetic gives

    gcd(Res_c(f1,f2), Res_c(f1,f3), Res_c(f2,f3))
                      = constant * t^4 H(t),     (7)

where H is the primitive integer degree-18 polynomial recorded in
`runs/nonzero_spectral_roots.json`. The three complete resultants and
their exact gcd are retained in `runs/nonzero_elimination_D4.json`.
For convenient structural checks, their factorizations are

    -t^4 H(t) A3(t), -t^4 H(t) A9(t), t^4 H(t) A7(t),

with degrees 3,9,7 in the displayed cofactors; their gcd is one over Q[t].
The polynomial H has leading coefficient 4966400 and constant coefficient
4067320909344439359835390057470948173414400. There is no use of floating
point in these identities.

If (6) held at any complex c and integer n, all three resultants would
vanish at t=-n^2. Their univariate gcd therefore vanishes there, by the
ordinary polynomial Bezout identity. For n!=0, (7) implies H(-n^2)=0.
But direct integer evaluation modulo seven gives

    n mod 7:       0  1  2  3  4  5  6
    H(-n^2) mod 7: 2  6  4  4  4  4  6.         (8)

Every residue is nonzero. Consequently H(-n^2) is a nonzero integer for
EVERY integer n. This contradicts the necessary condition and excludes
all |n|>=2, for every c, in particular every c>0. Neither positivity
of a large polynomial nor a claimed complete factorization over Q is
needed. Equation (8) is a modular obstruction to a hypothetical integer
root of an exactly derived characteristic-zero eliminant, not a modular
rank estimate.

Finally every globally single-valued analytic v on Omega has its ordinary
integer angular Fourier expansion, with analytic coefficients near the
axis. The coefficients satisfy (3). We have proved that n=0,+1,-1 are
exactly their Killing subspaces and every other coefficient is zero.
Thus v is a Euclidean Killing field, completing Theorem 1. QED.

## 5. Consequence for analytic-spatial parameter families

**Corollary 2.** Fix c>0 and a rotational solid torus Omega as above.
Suppose a formal one-parameter family of normalized MHS solutions is
defined on this same domain, every coefficient is a globally
single-valued spatially analytic field extending to its magnetic axis,
and its zeroth-order field and normalized witness are (B0,K) from (1).
Assume the normalized family obeys

    div k=0, S_k B=0, [k,B]=0,

coefficient by coefficient. Then S_k vanishes coefficient by coefficient:
every coefficient of k is a Euclidean Killing field. If the family is
jointly analytic in its parameter and position, every sufficiently
nearby member is magnetically Euclidean-symmetric on Omega.

**Proof.** Write k=K+sum_(m>=1)epsilon^m k_m. Suppose inductively that
S_(k_j)=0 for j<m. The coefficient of epsilon^m in S_k B=0 is then
S_(k_m)B0=0, because all earlier strain terms vanish. Also div k_m=0.
By Theorem 1, k_m is a Euclidean Killing field, so its strain vanishes.
Induction proves the formal statement. Joint analyticity turns the
vanishing coefficient series into actual S_k=0. Since k is near the
nonzero K, it is a nonzero Euclidean Killing field and [k,B]=0 gives
magnetic symmetry. QED.

For a jointly analytic family, its Euclidean symmetry is in fact a pure
rotation for all sufficiently small parameter values. Choose one compact
regular seed pressure torus strictly inside Omega. On its compact tubular
neighborhood the perturbed pressure is uniformly C1 close to the seed
pressure. The implicit function theorem, uniformly over the torus, then
constructs a nearby compact connected regular level surface of the
perturbed pressure as a graph over the original torus. The normalized
MHS witness preserves pressure and is tangent to this surface. Every
orbit on the surface is complete and bounded; a nonzero translation or
a screw with nonzero pitch has unbounded orbits. Therefore the nonzero
Killing witness is a pure rotation. These analytic families remain
axisymmetric, with the rotational axis allowed to vary.

The corollary allows free pressure/current profiles; its requirements
are on the normalized equations and global single-valued coefficients.
It excludes every formal parameter contact order within that class.
It does not assert a uniform finite-jet neighborhood for every c, does
not cover merely smooth parameter families flat at zero, and is not a
claim about wholly formal spatial germs or local nonperiodic angular
modes. Moving physical domains would require a justified common-domain
formulation; arbitrary non-Euclidean pullbacks cannot be silently used
because the strain equation employs the physical Euclidean metric.

## 6. Reproduction, audits, and scope

All commands use the X25 wrapper, with output inside X25/runs:

    SW_TIMEOUT=300 swarm/sw run X25 swarm/X25/solovev_nonzero_normal.py --degree 4 --parity=-1
    SW_TIMEOUT=300 swarm/sw run X25 swarm/X25/solovev_nonzero_eliminate.py
    SW_TIMEOUT=300 swarm/sw run X25 swarm/X25/check_nonzero_spectral_roots.py

The eliminator also checks the older singleton certificate, so reproduce
it first if its JSON artifact is absent:

    SW_TIMEOUT=300 swarm/sw run X25 swarm/X25/solovev_nonzero_modes.py --degree 4 --parity=-1

Independent replay reconstructs the unrestricted matrix and verifies
315 column identities across both certificate formats; see
`audit_nonzero_modes.py`, `runs/nonzero_modes_independent_audit.json` and
its accompanying output. The separate `audit_nonzero_elimination.py` independently reassembles the
normal minors and evaluates all three Sylvester determinants over Q[t],
then verifies their gcd with explicit polynomial Bezout identities and
the modulo-seven table. Every check passed; see
`runs/nonzero_elimination_independent_audit.json` and its text output.

The all-c conclusion is global periodic strain rigidity for this
specified toroidal family. It does not exclude all locally exceptional
axisymmetric germs, nor arbitrary tokamak-like equilibria, nor solutions
far from symmetry. The broader toroidal classification remains open.
