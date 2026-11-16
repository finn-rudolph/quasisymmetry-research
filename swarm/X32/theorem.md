# X32 pressure-invariant finite jets: exact reduction and scope

## 1. A polynomial system equivalent at every finite stage

Fix characteristic zero (or characteristic not 2 with the displayed scalar
normalizations defined), B(0)=e_z, p(0)=0, dp(0)=e_x, C(0)=c!=0.
Let I(x,y,z)=(x,-y,-z), p(Ix)=p(x), B(Ix)=-I B(x).
Use M19's weights: p_k has level k, B_k and c_k have level k+1,
and d_k has level k+2. Set F=B.B and N=C(p)B+grad p cross B.
The complete stage L consists of

    [F curl B + N + D(p) F B]_d = 0,  d <= L-2,
    [div B]_d = 0,                   d <= L-2,
    [B.grad p]_d = 0,                d <= L-1,
    [N.grad F]_d = 0,                d <= L-2.

These are polynomial equations in exactly the same finite coefficients as
M19's original stage L, and define exactly its zero scheme. No solution
component is removed by clearing denominators.

Proof. F has constant coefficient 1. In each finite Taylor ring multiplication
by F is a lower triangular linear map on coefficient lists, with diagonal
entries 1, hence invertible over the coefficient ring itself. The first and
last rows above are precisely F times E1 and Q respectively. Each degree
coefficient differs from its original coefficient by a sum of lower-degree
coefficients times coefficients of F. Induction on degree proves equality
of the two generated ideals, including over rings with nilpotents. The
other rows agree unchanged. Invariance makes E1x odd and E1y,E1z even in
(y,z), and div B, B.grad p, N.grad F odd; their opposite-parity rows are
identically zero, so deleting only those rows preserves the ideal. QED.

## 2. Complete constant-symbol elimination

At fixed c and every level L>=3, the terms linear in the new coefficients
are

    E1_top = curl b + epsilon x^(L-2)e_z,
    E2_top = div b,
    E3_top = q_z + b_x,
    Q_top  = 2(-d_y+c d_z)b_z.

Here q is homogeneous degree L, b homogeneous degree L-1,
epsilon=d_(L-2), and c_(L-1) is also retained (its top column is zero).
The normalizations are those above; q and b obey the invariant parity.
`symbol.py` assembles every column and every invariant row directly.

Proof of the displayed symbol. In a weight-L row, a new coefficient can
multiply only level-one data. The derivative part of E1 gives curl b;
D(p)B contributes epsilon x^(L-2)e_z. The algebraic witness first sees
p_L and c_(L-1) one degree later, and B_(L-1) one degree later. The
remaining three formulas follow by differentiation at B0=e_z,
dp0=e_x, u0=(0,-1,c). Multiplication by F changes the top symbol only
by lower equations times lower coefficients; with fixed lower solution
jets, the cleared and original symbols agree. Direct degree counting in
the cleared formulas gives the same result. QED.

Let A be that matrix. Rational row reduction of [A|Id] supplies an
invertible row transformation T. The last rows of T A vanish and
therefore give ALL conditions for extension, while the pivot rows express
the pivot coefficients in terms of the remaining coefficients. No
rank assumption on the second or higher jet is used: A depends only on c.

In `mhs_model.py` every symbol-free coordinate is introduced. An equation
is substituted only when it is affine in a coordinate with constant
nonzero coefficient. Such a substitution is an isomorphism of the quotient
coordinate rings; remaining equations and every reconstructed jet
coefficient undergo the same substitution. Constant row-span operations
preserve the ideal. An unused polynomial-ring variable is removed only
when it is absent from all reconstructed coefficients and equations.
Consequently the stage-by-stage model retains every completion of its
specified second jet, including exceptional strata beta=0 or t=0.
At the last stage, testing only the entire symbol cokernel is equivalent
to existentially quantifying ALL last-level coefficients. Finite stages
assert only finite jets, not formal or convergent fields.

## 3. Controls and empirical algebraic results

See `pressure_foundations.md` for exact polynomial symmetric controls,
and the validation logs for independent M19 residual comparisons.
Computational outcomes and any exclusions will be listed with their
arithmetic field and fixed low data; no general nonexistence statement
follows from a finite list of slices.

## 4. Complete zero-strain second-jet stratum (Theorem Z)

Every real second jet in X27's invariant normal form with c!=0 and
normalized t=0 has an invariant analytic Euclidean-symmetric MHS
continuation. If delta!=0 the continuation can be chosen rank-two.
All six low parameters and the low profile data are unrestricted subject
to t=0. In particular beta=0 is included. Complete characteristic-zero
proof: `zero_strain_theorem.md`; independent proof audit:
`zero_strain_audit.md`. This is existence of at least one continuation;
zero strain at one point does not force every continuation to be symmetric.

## 5. Exact real exclusion of a pressure-degenerate third-jet boundary

Fix (c,alpha,delta,d,c1,r,q)=(1,1/2,-1,0,0,0,0), so beta=0,
2alpha-c-d=0 and t=-1/2. Let A=p_xyy(0)/2, K=(B_y)_yy(0)/2,
and W=B0.(grad F cross grad G). Every invariant stage-five completion
must satisfy

    P=W^2-12WA+40WK+64K^2-3W+8A-32K+3=0.

This identity uses no W inverse. In the original M19 equations, after
the full stage-four solve, Phi_z-Phi_y=P/2. Both original Phi formulas
agree exactly, with every fourth-level coefficient still free. The
independent rational derivation is `beta0_sub_certificate.py`, successful
output `runs/beta0_sub_certificate.txt`; the complete proof and physical
third-jet coordinates are `beta0_sub_boundary.md`.

At W=2/3, P=64(K-1/24)^2+4/3>0 for real K. Thus that boundary has no
real invariant stage-five jet. This is a characteristic-zero real
exclusion, not a complex/Q-unit-ideal statement and not exclusion of
the entire fixed second jet. The complement W!=2/3 remains undecided.

## 6. Exact removal of automatic curl rows

`syzygy_reduction.md` proves finite-stage ideal equivalence after omitting
only E1*_z monomials with positive z exponent, where E1*=F E1 and Q*=F Q.
The exact identity is

    F div E1* = -Q* + (grad F-grad p).E1*
      +(FC+F²D)E2 +(F C'+F D+C+F²D')E3.

Since F0=1, induction in Taylor degree reconstructs each omitted z row
from retained x/y rows and lower equations, dividing only by a positive
integer <=L. Thus all columns remain free and no branch is localized.
At stage12 the symbol is174x165, rank154 and genuine cokernel dimension20.
The exact-Q original-row audit through stage6 and the off-shell reconstruction
checks at32003/32009 pass (`runs/syzygy_audit.json`). Computational results
from the smaller generator must still be recorded separately; removing
redundancy alone is not an exclusion theorem.
