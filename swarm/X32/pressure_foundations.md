# X32 pressure-model foundations and independent controls

Author: X32 pressure-audit helper. This note checks the formulas used in
the exact invariant model and proves two symmetric positive controls.
The formulas in Sections 1--3 reproduce accepted X27/X24 results; the
new elementary polynomial controls are proved in Section 4. No
nonzero-strain stage-12 solution or exclusion is claimed here.

## 1. Weighted levels and invariant rows

The involution is `I(x,y,z)=(x,-y,-z)`. Its action on fields is
`p(Ix)=p(x)`, `B(Ix)=-I B(x)`. Thus p, By, Bz have even transverse
degree and Bx has odd transverse degree. Both profile series are free.
The algebraic witness transforms as `u(Ix)=-I u(x)`, so E1 has the
same parity as B. E2, E3, Q and the compatibility scalar Phi are odd.

M19's weights are: p_k has level k; B_k and C_k have level k+1;
D_k has level k+2. Stage L retains E1,E2,Q through degree L-2 and
E3 through degree L-1. In particular stage 12 contains p through
degree 12, B through degree 11, C through profile degree 11 and D
through profile degree 10. Do not silently fix higher profile data.

If syzygy rows are removed, the M19 choice removes E1_z monomials
whose z exponent is positive. Their recovery uses the differentiated
one-system identity and lower equations. A final certificate should
always check all original rows, including the parity-zero and removed
syzygy rows; the independent control script does so.

## 2. Second-jet normal form and the correct strain

At `B0=e_z, dp0=e_x`, write `c=C(0)!=0`, `d=D(0)`, `c1=C'(0)`.
Every invariant level-two solution has

    beta=delta+1, gamma=alpha-c-d,
    DB(0)=[[0,alpha,beta],[gamma,0,0],[delta,0,0]],
    p2=(r*x^2+q*y^2-2*alpha*y*z-beta*z^2)/2.

Proof: parity permits only the four displayed magnetic entries and
the four displayed pressure-Hessian entries. The constant curl rows
give beta-delta=1 and gamma-alpha=-c-d. The linear B(p)=0 rows give
p_yz=-alpha and p_zz=-beta. The remaining rows add no restriction,
so `(alpha,delta,d,c1,r,q)` are exactly the six free parameters.

Directly differentiating `u=(CB+dp cross B)/F` gives

    Du(0)=[[0,c*alpha+q,c*beta-alpha],
           [c*gamma-r+delta,0,0],
           [c1+gamma-c*delta,0,0]].

The symmetry defect is

    H=sym Du - ((c1-d)/c)*sym(u0 tensor e_x), u0=(0,-1,c),
    H=[[0,t,0],[t,0,0],[0,0,0]],
    2*t=c*(alpha+gamma)+q-r+delta+(c1-d)/c.

This is `a(0)*sym D(u/a)(0)` where `a'/a=(C'-D)/C`.
The xz entry of raw sym Du is `(c1-d)/2`, so raw strain can reject
perfectly symmetric pressure equilibria. The xy correction has the
plus sign `+(c1-d)/(2c)`, since u0_y=-1. This is an easy sign trap.

Also `G0=0`, `grad F0=(2*delta,0,0)` and
`grad(p+F/2)_0=(beta,0,0)`. Rank two requires delta nonzero and
grad G nonzero; delta nonzero alone is not sufficient. The condition
beta nonzero is independent and must not be inferred from rank two.

## 3. Exact counts and transfer strata

For n>=5 the invariant symbol kernel has dimension `floor(n/2)+5`:
one odd harmonic direction in `(x,y)`, one odd harmonic direction
in `(x,cy+z)`, `floor(n/2)+1` pressure-stream directions and two
profile directions. These are independent because the two harmonic
spaces have zero intersection at homogeneous degree n>=2, and
the pressure-stream and profile components are independent of them.

At stage L>=4 the complete genuine conditions are the odd homogeneous
degree `m=L-4` part of Phi. Counting transverse degree k odd gives
`2+4+...+2*j=j*(j+1)` with `j=floor((L-3)/2)`. Thus L=4,...,12
gives `0,2,2,6,6,12,12,20,20`. Completeness follows by restricting
M19's equivariant cokernel isomorphism to invariant vectors; averaging
is exact in characteristic zero (and characteristic other than two).

M19's reported `dim Z6^inv=31` includes C0 as a free parameter:
`zcount.py` explicitly computes `dim3=1+k2+Nk.shape[1]`. With C0
fixed, the matching dimension is 30; after also fixing all six
second-jet parameters it is 24. This resolves the apparent one-unit
discrepancy with a fixed-normal-form model. The printed explanatory
`-1` in that script is inherited generic-case wording; in invariant
mode the stage-four scalar Phi0 is odd and identically absent.

X24's all-level transfer reduces at the invariant normal form to

    T=2*beta*d_y Lap(q_n)
       +4*(u0.grad)(DB(0):Hess h)
       +4*H:Hess(d_z h).

There is no G0 denominator in the identity, so its restriction to
G0=0 is legitimate even though X24's general rank theorem assumed
G0 nonzero. Both highest profile directions have zero first transfer
here because A33=0.

For real c nonzero and L>=6 the rank is

    beta!=0: floor((m+1)/2) + indicator(t!=0),
    beta==0: indicator(2*alpha-c-d!=0) + indicator(t!=0).

The proof is explicit: pressure streams give all odd-y planar degree-m
polynomials if beta!=0 and give zero if beta=0. The `(x,y)` harmonic
direction transfers to `-4*(2*alpha-c-d)*d_x*d_y^2 h`; the other
harmonic direction gives a nonplanar polynomial proportional to t.
With `rho=sqrt(1+c^2)` and `zeta=i*rho*x+c*y+z`, that last complex
coefficient is `8*i*c*rho*t*n*(n-1)*(n-2)*zeta^m`.

These real rank formulas must not be used unqualified over finite
fields: c, `1+c^2`, and the small differentiation denominators can
vanish. Rational c=1 and primes >12 avoid these particular problems.
For t=0 or beta=0 the generic pivots are invalid and must be replaced,
not cleared as if they were units. The beta=0 nonzero-strain point
saved by X27 proves that no universal incompatibility can occur at
or below stage6 on that stratum. Stage7 onward remains a genuine
question; a count alone supplies no contradiction.

## 4. Two exact symmetric polynomial controls on rank two

The following construction proves the controls at every Taylor order.
Fix real c, let `r2=1+c^2`, `tau=c*y+z`, and choose any polynomial
P(x,tau) satisfying

    P_xx+r2*P_tautau=-r2.

Set physical pressure p=P, C=c, D=0, and

    u=(0,-1,c),
    B=(-P_tau, c*(P_x-1)/r2, (P_x+c^2)/r2).

Assume P_x(0)=1 and P_tau(0)=0. Then B0=e_z and dp0=e_x.
The field is invariant under the involution whenever P is even in
tau. The formula is exactly `B=(u cross dp+c*u)/r2`. Consequently
B cross u=dp, B dot u=c and B(p)=0. Direct differentiation gives
div B=0 and curl B=`[(Delta p)/r2]*u=-u`. The identity
`(u cross dp+c*u)` also shows that the algebraic witness is u
where F is nonzero: from B cross u=dp, take dp cross B and obtain
`dp cross B=F*u-c*B`. Since p and B depend only on x,tau, u kills
F. Thus the full one-system and force balance hold exactly, and H=0
everywhere. There is a continuous translation symmetry, so these
are positive controls, not solutions of the research target.

### Control A: beta nonzero

Choose c=1 and `P=x+x^2-tau^2`. Then

    p=x+x^2-(y+z)^2,
    B=(2*(y+z),x,1+x), C=1, D=0.

Here `(alpha,delta,d,c1,r,q)=(2,1,0,0,2,-2)`, beta=2 and t=0.
Directly

    F=1+2*x+2*x^2+4*tau^2,
    G=(12+24*x)*tau,
    grad F0=(2,0,0), grad G0=(0,12,12).

Hence dF wedge dG is nonzero at the base point.

### Control B: beta zero

Choose c=1 and `P=x-x^2+x^3/3-x*tau^2/2`. Then

    p=x-x^2+x^3/3-x*(y+z)^2/2,
    B=(x*(y+z),-x+x^2/2-(y+z)^2/4,
                  1-x+x^2/2-(y+z)^2/4), C=1, D=0.

The Laplacian condition follows from
`P_xx=-2+2*x`, `2*P_tautau=-2*x`.
Here `(alpha,delta,d,c1,r,q)=(0,-1,0,0,-2,0)`, beta=0 and t=0.
The low terms are `F=1-2*x+3*x^2-tau^2/2+O_3` and
`G=-tau+O_2`; therefore

    grad F0=(-2,0,0), grad G0=(0,-1,-1).

This proves that beta=0 must retain genuine rank-two solutions on
the zero-strain stratum at every stage. An unguarded whole-beta=0
unit ideal would indicate a model error.

## 5. Independent reproduction

`validate_controls.py` imports only M19's non-executing Cart class and
uses a local exact-rational ring. It reloads X27's saved beta=0 Z6
certificate, then substitutes both polynomial controls at stage12.
It checks every original residual row, input parity, grad F, grad G,
rank two and the correctly normalized strain. It writes no files by
itself. The root lane controls execution to avoid overlapping heavy
jobs; command:

    swarm/sw run X32 swarm/X32/validate_controls.py

The analytic proofs above do not rely on a numerical or sampled-rank
computation. The script's actual output, once run by the root lane,
is the independent software validation record.
