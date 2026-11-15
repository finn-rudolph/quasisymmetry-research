# X27 pressure symmetry-line reduction

Evidence: Propositions P1--P3 below have complete characteristic-zero
proofs. The accompanying symbolic check is exact over Q with six symbolic
low-jet parameters and `C(0)=3/4`. No invariant stage-11 or stage-12 MHS
solution is asserted, and no all-components elimination has been performed.

Sources: M19's accepted complete compatibility functional and X24's
accepted full first-transfer formula, `swarm/X24/transfer_derivation.md`,
Section 1. The restriction to a symmetry line is derived here. X24 states
its general transfer theorem on `G0 != 0`, whereas the algebraic formula
extends to the present `G0=0` locus: its proof uses only second-jet identities
and divides by neither `G0` nor any component of `DB`. Equivalently it is a
rational identity with denominators powers of `F0,C0`; those are units here.

## P1. Complete invariant second-jet normal form and normalized strain

Take the involution `I(x,y,z)=(x,-y,-z)`, with `p(Ix)=p(x)` and
`B(Ix)=-I B(x)`. Work at a fixed point with `B0=e_z, dp0=e_x`,
`c=C(0) != 0`, and put `d=D(0), c1=C'(0)`. Let

    alpha=A12, delta=A31, beta=delta+1, gamma=alpha-c-d,
    A=DB(0)=[[0,alpha,beta],[gamma,0,0],[delta,0,0]],
    p2=(r x^2+q y^2-2 alpha yz-beta z^2)/2.             (P1)

Then `(alpha,delta,d,c1,r,q)` are exactly the six free level-two
parameters at this fixed first jet. Define

    u0=(0,-1,c), kappa=(c1-d)/c,
    H=sym Du(0)-kappa sym(u0 tensor e_x),
    t=[c(alpha+gamma)+q-r+delta+(c1-d)/c]/2.

The normalized strain has the exact form

    H=[[0,t,0],[t,0,0],[0,0,0]].                        (P2)

Here `H=a(0) sym D(u/a)(0)` with `a'/a=(C'-D)/C` as in X24;
raw `sym Du` is not the symmetry defect for pressure equilibria.

Proof. Invariance permits only the displayed four off-diagonal entries
of A. At degree zero, `curl B+u+d B=0` gives
`A13-A31=1` and `A21-A12=-c-d`. Divergence and Q are odd, hence vanish
at the point. Differentiating `B(p)=0` gives
`p_yz=-alpha, p_zz=-beta`, with `p_xx=r,p_yy=q` free. These are every
level-two equation. Differentiating the algebraic witness formula yields

    Du(0)=[[0,c alpha+q,c beta-alpha],
           [c gamma-r+delta,0,0],
           [c1+gamma-c delta,0,0]].                   (P3)

Thus `S_xz=(c1-d)/2`, which is exactly canceled by
`kappa sym(u0 tensor e_x)`. The xy entry after this subtraction is t.
All diagonal and yz entries vanish by parity. This proves P1 and P2.

Consequences at the point:

    G0=0, grad F0=(2 delta,0,0),
    grad(p+F/2)_0=(beta,0,0).

Thus `dF wedge dG != 0` requires `delta != 0` but need not imply
`beta != 0`: the locus `delta=-1` is not removed by the rank-two guard.
X24's first strain degeneracy polynomial becomes

    4 c^2(1+c^2)t^2,                                  (P4)

strictly positive over the reals when `c t !=0`.

## P2. Exact parity counts at every level

For `n>=5`, the invariant level-n symbol kernel has dimension

    dim K_n^inv = floor(n/2)+5.                        (P5)

The invariant genuine stage-L conditions, for `L>=4`, have dimension

    j(j+1), j=floor((L-3)/2).                         (P6)

In particular their counts for L=4,...,12 are
`0,2,2,6,6,12,12,20,20` exactly, rather than by a sampled matrix rank.

Proof. X24's full kernel decomposition is

    b=grad h+epsilon(0,-x^(n-1)/(n-1),0),
    h=h_B(x,y)+h_u(x,cy+z),
    Delta h=0,
    q_n=q0+psi(x,y), Delta q0=0, d_z q0=-d_x h,

plus independent current-profile direction `gamma_n`. Invariance
requires h odd and q_n even under I. The two real harmonic spaces
`h_B,h_u` each have one odd dimension. Their intersection is zero
for n>=2. The planar psi is even in y and has `floor(n/2)+1` dimensions;
both profile directions are allowed. This proves (P5).

The compatibility scalar Phi is odd under I. On homogeneous degree
`m=L-4`, for every odd k=b+c there are k+1 monomials
`x^(m-k)y^b z^c`. Summing `2+4+...+2j` gives j(j+1). M19's complete
symbol-cokernel identification is equivariant under I. Taking fixed
subspaces preserves exactness in characteristic zero, by averaging
with `(1+I)/2`. Thus these are all genuine invariant conditions, proving
(P6), rather than only an upper bound from parity.

## P3. Complete real invariant first-transfer rank, including a missed locus

Assume the second jet (P1), real `c!=0`, and set
`n=L-1>=5`, `m=L-4>=2`. The transfer into invariant degree-m genuine
conditions has rank

    beta != 0: floor((m+1)/2)+1_{t != 0};
    beta = 0:  1_{alpha+gamma != 0}+1_{t != 0}.         (P7)

Hence the generic counts `2,3,3,4,4,5,5` at L=6,...,12 are exact on
`beta*t != 0`. At `beta=0`, even with nonzero normalized strain, the
rank is at most two at every level. This is a genuine additional
pressure stratum on a symmetry line. General-U reasoning that the
stream vector is nonzero does not apply there.

Proof. Specialize X24's full transfer to (P1). Its term proportional
to A33 vanishes, and its stream vector is `(0,2 beta,0)`. Thus

    T(q_n,h,gamma_n,epsilon)
      =2 beta d_y Delta q_n
        +4(u0.grad)(A:Hess h)+4 H:Hess(d_z h).         (P8)

Neither current-profile symbol has nonzero transfer on this invariant
second jet. For the pressure-stream psi, the map is
`2 beta d_y Delta psi`. If beta!=0 it is onto odd-in-y homogeneous
degree-m polynomials in x,y: the Laplacian is onto homogeneous
degree-(n-2) polynomials and remains onto after averaging for even y;
then d_y is onto the odd target (integrate in y). This target has
`floor((m+1)/2)` dimensions.

The odd `h_B` space is generated by `Im(x+i y)^n`. Since q0 is harmonic
and `d_z h_B=0`, its output is

    -4(alpha+gamma) d_x d_y^2 h_B.                    (P9)

This is planar and odd, and the displayed derivative is nonzero for
every n>=5. So it is absorbed by streams when beta!=0, whereas at
beta=0 it contributes exactly one dimension iff alpha+gamma!=0.

For `h_u`, let `rho=sqrt(1+c^2)` and
`zeta=i rho x+c y+z`. The complex harmonic generators are
zeta^n and its conjugate. Only one real combination is odd under I:
Re zeta^n for n odd, Im zeta^n for n even. The middle term in (P8)
vanishes because u0 annihilates h_u. Its transfer is the corresponding
real combination of

    8 i c rho t n(n-1)(n-2) zeta^m.                  (P10)

For real c!=0 this is nonzero iff t!=0. For m>=2 it is not planar:
differentiate in z, then use independence of zeta^(m-1) and its
conjugate. It therefore contributes one independent dimension. These
exhaust the kernel components, proving both cases of (P7). QED.

The statement above is over the reals. Finite fields or complex
elimination need extra localization and characteristic restrictions;
for example `1+c^2=0` changes the harmonic splitting. No claim that
the real and complex rank strata coincide is made.

## Reproduction and scope

`pressure_transfer_check.py` independently assembles the level coupling
before applying M19's compatibility functional, compares it to (P8),
and checks output parity on a complete invariant symbol basis at n=5,6.
All fifteen columns agree identically with the six parameters in (P1)
left symbolic and c=3/4. Output:
`runs/pressure_transfer_check.txt`. The run finished successfully.

These results clarify a required stratification of invariant MHS stage12.
They do not decide that nonlinear variety. In particular a generic
dimension count on beta!=0 cannot exclude components in beta=0, nor
does nonzero normalized strain of a finite jet construct an actual
nonsymmetric field. The conditional symmetry-line arguments for vacuum
also do not automatically transfer to pressure because normalized strain,
not raw strain, is the relevant tensor.

## P4. The total-pressure-critical stratum is nonempty already on Z6

This is an exact rational finite-jet certificate, not an existence
statement for fields. The point saved in `runs/pressure_beta0_Z6.json`
satisfies every M19 row through stage6, has `beta=0`, and has

    C0=1, D0=C1=0, alpha=0, delta=-1, r=q=0,
    Hxy=-1, grad F=(-2,0,0), grad G=(0,4,4).

Thus its `dF wedge dG` and normalized strain are nonzero. The first
three levels can be given compactly:

    p = x + 2xyz + 2xz^2 + O_4,
    Bx = -2xy-4xz + O_3,
    By = -x-x^2+2yz+z^2 + O_3,
    Bz = 1-x-3x^2+y^2+2yz+z^2 + O_3,
    C(p)=1+O(p^3), D(p)=O(p^2).

The O terms here denote omitted homogeneous Taylor degrees, not an
asserted convergent extension. Exact rational coefficients through
stage6, including the higher profile coefficients, are in the JSON.

Certificate proof. `pressure_beta0_jet.py` uses M19's original residual
formula with a replacement ring whose entries are exact SymPy integers
and rationals. At level3 the invariant matrix has size 10x16 and six
free parameters; the first zero-free-parameter solution gives the
displayed third jet. Holding it fixed, all equations of levels4--6
are affine in those levels by M19's weight bound: two level-four
unknowns have weight6, greater than the maximal equation weight5.
The exact affine matrix has size 100x108 with eighteen free parameters;
setting the returned free parameters to zero produces the saved jet.
The script then evaluates every original row, including all parity-zero
and syzygy rows, and checks that every entry through level6 is the exact
rational zero. Differentiating the same rational fields gives the
displayed gradients and strain. This proves the finite certificate.

Command: `swarm/sw run X27 swarm/X27/pressure_beta0_jet.py 6`.
Saved output: `runs/pressure_beta0_Z6.txt`. A separate Z4 certificate
is saved as `runs/pressure_beta0_Z4.json`.
