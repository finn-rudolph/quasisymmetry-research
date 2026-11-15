# X18: exact MHS transfer and the two-level tail family

Evidence: **LEMMA, written proof over the reals**. This note concerns
M19's Cartesian one-system and its weighted stages. It is not a claim
that finite jets extend to fields. Profiles C and D are both free; the
symmetric locus means actual Euclidean magnetic symmetry, with
u=a(p)K for a nonvanishing flux multiplier a and a nonzero Killing
field K. Literal u-Killing symmetry is only its a=constant sublocus.

Throughout this note B(0) != 0, dp(0) != 0, C(0) != 0, G(0) != 0.
The rank-two condition dF wedge dG != 0 is needed for the unique
symmetric-family reconstruction used in `symmetric_geometry.md`.
The transfer calculation itself does not use that last condition.

## 1. Exact transfer at every flux-scaled Killing second jet

**Lemma T.** Let L >= 6, and let the lower data be the jet of a
symmetric one-system solution with u=a(p)K, a != 0, K Killing,
C(0) != 0 and G(0) != 0. The transfer from the level-(L-1) symbol
kernel to the genuine level-L conditions has rank exactly L-3.
Its image consists of all homogeneous degree-(L-4) polynomials
constant in the B(0) direction.

This remains true when the pressure-normalized strain S_u(0) is
nonzero. Thus the sampled M19 suggestion “rank L-1 whenever S_u != 0”
is not valid on this special nonzero-strain sublocus.

**Proof.** The physical similarities

    B_new(x)=b B(sx),  p_new(x)=b^2 p(sx),
    C_new(t)=b^2 s C(t/b^2),  D_new(t)=s D(t/b^2)

preserve the one-system and all weighted truncations, with
u_new(x)=bs u(sx). Choosing positive b,s and a rotation puts

    B0=e_z,  grad p0=e_x,  c=C(0),  u0=(0,-1,c).

Write B=e_z+Ax+..., p=x+p2+..., D(0)=d, and U=grad u(0), with
A_ij=partial_j B_i. Force balance, divergence, and Q at degree zero
imply

    tr A=0,  A23=A32=c A33,
    A31=A13-1,  A21-A12=-(c+d).                    (1)

Moreover u=a(p)K implies

    U=Omega+lambda u0 tensor e_x,
    Omega^T=-Omega,  lambda=a'(0)/a(0).             (2)

In particular U23=A11+(1+c^2)A33, as follows also by differentiating
the algebraic formula for u. The second jet of p obeys
partial_z p2=-(Ax)_1; this is the degree-one E3 equation.

Put n=L-1. A level-n kernel element has magnetic increment b of
degree n-1, pressure increment q of degree n, and profile increments
gamma=delta c_(n-1), delta=delta d_(n-2). Its equations are

    curl b=-delta x^(n-2)e_z,  div b=0,
    (u0.grad)b3=0,  partial_z q=-b1.                (3)

Every such b can be written uniquely up to the indicated harmonic
choices as

    b=grad h+delta b*,
    b*=(0,-x^(n-1)/(n-1),0),
    Delta h=0,  (u0.grad)partial_z h=0.             (4)

The harmonic space in (4) has dimension four. More explicitly
h=h_B+h_u, where h_B is harmonic and independent of z, and h_u is
harmonic and independent of u0. To prove this decomposition, apply
partial_z to h. Its result is harmonic and independent of u0. On
homogeneous u0-invariant harmonic polynomials, partial_z is an
isomorphism from degree n to degree n-1 for n>=2: use coordinates
(x,t=cy+z), where the harmonic equation is
partial_xx+(1+c^2)partial_tt=0, and the only t-independent homogeneous
harmonic of degree n>=2 is zero. Subtract the unique h_u preimage;
the remainder is h_B. Both spaces have dimension two.

One may choose a harmonic q0 with partial_z q0=-partial_x h.
For h_B take q0=-z partial_x h_B. For h_u use surjectivity of
partial_z between homogeneous harmonic spaces. Every q is then
q=q0+psi(x,y), where psi is arbitrary homogeneous degree n.
Thus Delta q is independent of z, also directly from (3):
partial_z Delta q=-Delta b1=0.

We compute the transfer without appealing to sampled ranks. At level
n+1, let v be the degree-(n-1) increment in u, e the E1 increment,
and r the Q increment. Direct differentiation of u=(CB+grad p x B)/F
gives

    v=(c b1+q_y, c b2-q_x+b3,
       b2-c b3+gamma x^(n-1)),
    e=v+d b+delta[x^(n-2)Ax+(n-2)x^(n-3)p2 e_z],
    r=v.grad F0+2(u0.grad)((Ax).b)+2(Ux).grad b3.     (5)

The E2 increment is zero. M19's proved compatibility functional is
therefore

    T=Delta r+2(u0.grad)(e_z.curl e).               (6)

For clarity the cancellations proving the image assertion are
recorded. From (1),

    grad F0=2(A31,c A33,A33),
    e_z.curl e=-Delta q
       +delta[(n-2)x^(n-3)(Ax)_2-2(c+d)x^(n-2)].    (7)

The second term in r gives

    Delta[2(u0.grad)((Ax).b)]
      =4(u0.grad)(A:Hess h)
       -2 delta(n-2)U23 x^(n-3).                   (8)

Its last summand cancels the corresponding delta term from (7).
The last term in r has Laplacian

    4 U:Hess b3=4 lambda(u0.grad)partial_x b3=0,    (9)

because Omega is skew and (3) holds. This is precisely the reason
that flux-scaling strain does NOT increase the transfer rank.
Finally the q-dependent pieces of Delta(v.grad F0) and (7) combine
to w.grad Delta q, since partial_z Delta q=0. Altogether

    T = w.grad Delta q + 4(u0.grad)(A:Hess h)
        + 2 A33(n-2)[(n-1)gamma-(1+c^2)delta]x^(n-3),
    w=(-2c A33, 2 A13, 0).                         (10)

Every term is independent of z. For h_u the middle term vanishes;
for h_B it is manifestly independent of z. On the pressure-stream
subspace b=gamma=delta=0, q=psi(x,y), formula (10) reduces to
w.grad Delta psi. Here G0=2A33, so C0 G0 != 0 implies w_x != 0.
The two-dimensional Laplacian maps homogeneous degree n polynomials
onto degree n-2, and a nonzero directional derivative maps those
onto degree n-3. Hence the stream part is already onto the entire
space P_(n-3)(x,y), of dimension n-2=L-3. This proves both the upper
and lower rank bounds. QED.

M19's complete symbol theorem gives dim K_j=j+7. Lemma T consequently
gives dim ker T_L=(L+6)-(L-3)=9 at symmetric data. These are nine
penultimate-level directions, not the seven “older fiber” directions
in M19's generic nonsymmetric multi-stage elimination count. The
latter count does not enter this two-level construction.

Supplementary exact audit: `check_transfer.py` constructs rational
Z2 data with C0=2, G0=14 and lambda=0 or 1, then compares formula
(10) with Ccal_L times the independently assembled Cartesian Jacobian
on EVERY symbol-kernel column. All sixteen combinations of L=6..9,
lambda=0,1 and primes 32003,32009 pass, including exact finite
differences, rank L-3 and absence of B0-dependent output monomials.
Outputs are `runs/transfer_check.json` and `.txt`. These sampled
checks supplement, and are not substitutes for, the all-level proof.

## 2. The exact two-level affine bundle

Let Sym_m be the image of jets of actual symmetric one-system germs,
with all data retained through M19 level m. On the regular patch used
here, `symmetric_geometry.md` proves that it is a smooth analytic
embedded manifold, of dimension 4m+5, and that Sym_L -> Sym_(L-2)
has local analytic sections. These facts concern the full magnetic
symmetry family u=a(p)K, with free pressure profile, rather than the
literal Killing-witness subfamily.

**Lemma N.** For L >= 6, locally over Sym_(L-2) on the above patch,

    N_L={z in Z_L : pi_(L-2)z in Sym_(L-2)}

is a smooth embedded analytic affine bundle, with fiber dimension
L+16 and total dimension

    dim N_L=5L+13.                                  (11)

**Proof.** Choose a local analytic symmetric extension section sigma
from Sym_(L-2) to Sym_L. Every stage-(L-1) extension of a base b differs
from sigma(b) in its level-(L-1) coefficients by an element k of the
symbol kernel K_(L-1), of dimension L+6. The level-L equations are
affine in this k and the new level-L coefficients y: each altered
coefficient has level at least L-1, and products of two such increments
have level at least 2L-3>L. This is M19's weight count; inverse F is
legitimate on the open set F0 != 0 and has the same truncation property.

The sole obstruction to the new y is T_L k=0, by M19's proved complete
compatibility theorem. Lemma T gives a nine-dimensional kernel.
For each k in this kernel, the equation for y has an affine solution
space modeled on K_L, of dimension L+7. Symbol and transfer have
constant rank, so local analytic right inverses, kernels and particular
solutions can be chosen. The resulting parametrization is

    (b,k,h) -> sigma(b)+k+y_particular(b,k)+h,
    k in ker T_L(b), h in K_L(b).

Successive projections recover b, then k, then h, proving embedding
and identifying the image with ALL the stated solutions. Its dimension
is [4(L-2)+5]+9+(L+7)=5L+13. QED.

## 3. Conditional exact-rank rigidity

Let n_L denote the number of Cartesian unknowns with p0 omitted:

    n_L = binom(L+3,3)-1 + 3 binom(L+2,3) + 2L-1.

Let J_L be the Jacobian of all M19 stage-L equations.

**Theorem R.** At a symmetric jet s under the preceding hypotheses,

    rank J_L(s) <= n_L-(5L+13).                      (12)

If equality holds, some ambient neighborhood V of s satisfies
Z_L cap V=N_L cap V. Thus every nearby stage-L zero has symmetric
projection through level L-2. A rational seed can certify the equality
by a nonzero minor modulo one good prime: Lemma N supplies the
characteristic-zero upper rank bound, so the modular minor supplies
the matching rational lower bound.

**Proof.** The tangent of the exact family N_L lies in ker J_L, giving
(12). If equality holds, choose n_L-(5L+13) independent equation rows.
Their common zero set is a smooth (5L+13)-dimensional manifold M near
s by the implicit-function theorem. The embedded inclusion
N_L subset Z_L subset M has equal dimensions, so N_L contains an
open neighborhood of s in M. Shrink V to obtain the conclusion. QED.

**Corollary G (actual germs).** Under the rank hypothesis, every smooth
one-system solution whose stage-L jet is sufficiently near s is
Euclidean-symmetric on a neighborhood. The same conclusion holds for
formal solution germs with the specified finite jet.

**Proof.** Since C0 != 0, define the flux function

    beta(p)=(C'(p)-D(p))/C(p),
    a(p)=exp(integral_0^p beta(t) dt),  K=u/a(p).

For a symmetric germ u=a_sym(p)K_sym, the identity
2 S_u B=(C'-D)grad p gives beta=a_sym'/a_sym, and consequently

    H:=S_u-beta(p) sym(u tensor grad p)=0.            (13)

This identity only uses low retained derivatives. By Theorem R,
the jets centered at every sufficiently nearby point of a smooth
solution satisfy (13). When recentering, replace p by p-p(x_base)
and replace each profile by its translate in its scalar argument;
this preserves the p0=0 convention and the one-system. Thus

    S_K=a^(-1)[S_u-beta sym(u tensor grad p)]=0.

The Euclidean Killing equation implies K is one affine Killing
field on the neighborhood. It is nonzero because u0 != 0. Since
B(p)=0 and [u,B]=0, also [K,B]=0. This is the claimed actual
Euclidean magnetic symmetry, even when S_u itself is nonzero.

For formal germs, Theorem R identifies the local analytic zero set
with the smooth manifold defined by independent equation rows.
Each component of H vanishes on this manifold and therefore lies
in its local analytic ideal (use those independent equations as
analytic transverse coordinates and the integral form of Hadamard's
lemma). Substitute a formal translation of the solution jet into
these analytic ideal identities; their equation coefficients vanish
formally. Hence (13) holds as a formal identity. Formal integration
of beta and the same differentiated Killing identity give one
affine formal K and [K,B]=0. No convergence of the formal solution
is asserted. QED.

## 4. Normal tails and the older-fiber count

The symmetric extension Sym_(L-1) -> Sym_(L-2) has four-dimensional
fibers. Lemma T's nine-dimensional kernel therefore leaves exactly
five nonsymmetric penultimate-level directions modulo symmetric
extensions. These are exact finite tails: every one is completed at
stage L by Lemma N, while its entire stage-(L-2) projection is
symmetric. Their existence does not give a nonsymmetric field germ.

If Theorem R's rank equalities hold at both stages L-1 and L, then the
derivative of M19's complete genuine-condition map [Phi]_(L-4),
restricted to T Z_(L-1), has rank

    dim T Z_(L-1) - (dim T Z_L-dim K_L)
      = (5L+8)-[(5L+13)-(L+7)] = L+2.              (14)

Indeed the kernel is precisely the image of the linearized extension
equations, by completeness of the compatibility map. The newest
transfer accounts for L-3 of this rank; the remaining five arise from
older fiber directions. This is a statement AT these regular symmetric
points, and differs from M19's seven-extra-directions observation at
generic nonsymmetric data. On the normal quotient by
T Sym_(L-1), of dimension (5L+8)-(4L+1)=L+7, the surviving kernel has
dimension five, exactly the tails just described. At L=10 and L=11,
(14) gives respectively ranks 12 and 13 whenever the consecutive
rank certificates hold.

## 5. Exact scope and remaining gaps

- The result covers regular pressure, C0 != 0, G0 != 0, rank two.
  C0=0 is not included: stream surjectivity needs an independent
  curvature condition there, and symmetric-family reconstruction may
  require another regular chart.
- Lemma T is a new all-level proof; it is not based on M19's sampled
  transfer ranks. The normal form calculation exhibits why those
  generic ranks cannot be imported into this special locus.
- The rank equality in Theorem R is a separate finite computation;
  this document does not claim that it holds at any seed or at every
  symmetric point. If it fails, the exact N_L family and upper bound
  remain valid, but nonlinear rigidity does not follow from them.
- The symmetric-family dimension and projection facts are explicitly
  delegated to `symmetric_geometry.md`. If its final convention for
  retained symmetric jets differs, (11)-(12) must be adjusted rather
  than counting top profiles twice.
