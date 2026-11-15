# X24 strain calculation: exact identities and the normalized MHS operator

Evidence: **proved algebraic identities**, with independent universal symbolic
checks in `strain_check.py`; `runs/strain_check.txt` records their output.
No assertion about convergence or existence follows from this calculation.

## Notation and hypotheses

Use M19's definitions

    F=B.B, g=grad p, J=curl B,
    u=(C(p) B+g cross B)/F,
    E=J+u+D(p)B, r=div B, t=E3/F=(B.g)/F, Q=u.grad F,
    Phi=[Delta,u.grad]F+2u.grad(|DB|^2+B.curl(u+DB)).

Here the product `D B` in the last curl means the scalar current profile
D(p) times B; to avoid confusion, in the rest of this note

    A_ij=partial_j B_i, h=(A+A^T)/2, Omega=(A-A^T)/2,
    S=sym(grad u), d=div u, e=[u,B], omega=curl u.

For symmetric tensors `:` is Euclidean Frobenius contraction;
`div S_i=partial_j S_ij`, and `S(X,Y)=X.SY`.
`O(k)` means vanishing of every Taylor coefficient of degree less than k.
The assertions hold for smooth jets of sufficient order or formal series.

## 1. Independent verification of M21 Lemma A

For harmonic chi, B=grad chi, h=Hess chi, and arbitrary u,

    Delta(u.grad F)
      =2 div(S grad F)+4 h:(B.grad)S
        +4 h:grad([u,B])-grad F.grad(div u).                 (1)

Proof. The commutator of the scalar Laplacian and transport gives

    Delta(u.grad F)-u.grad Delta F
      =2 div(S grad F)-grad F.grad(div u).                  (2)

Harmonicity gives Delta F=2h:h. For every pair of vector fields,
commutation of Lie derivatives of the Euclidean metric gives

    L_u h=L_B S+sym grad([u,B]).                            (3)

In the gradient case, contracting (3) with h cancels the two algebraic
terms `2 h^2:S`, and therefore

    h:(u.grad)h=h:(B.grad)S+h:grad([u,B]).

Substitution in (2) proves (1). The check script treats all independent
coefficients of a harmonic chi 3-jet and an arbitrary u 2-jet as symbols;
the difference in (1) expands exactly to zero. This verifies the identity,
not just a numerical sample.

## 2. A fully off-shell identity in the original pressure witness

For arbitrary smooth B,u,D with F nonzero, define E=J+u+DB and Phi as above;
at this point D may be any scalar field. Define the first-order linear
operator in S

    O(S)=2 div(S grad F)+4 h:(B.grad)S+8 tr(h S Omega)
         +2S(J,J)+4D S(B,J)+4S(B,omega)+4 B.curl(Su).        (4)

Then the exact identity is

    Phi=O(S)+R,                                            (5)

    R=-grad F.grad d+4h:grad e+2(J+DB).[u,E]
      +2 e.omega-2D^2 B.e-2d B.omega-2DF u.grad D.          (6)

Every coefficient in (4) is held fixed when calling O linear in the strain.
No symmetry, field equation, or normalization of C has been assumed in (5).

Proof. Equation (2) is general. Since `|A|^2=h:h+|J|^2/2`,

    2u.grad |A|^2=4h:(u.grad)h+u.grad |J|^2.

For general B, (3) now gives

    h:(u.grad)h=h:(B.grad)S+2 tr(h S Omega)+h:grad e.        (7)

The antisymmetric part of grad u drops out of its contraction with h^2.
Next, writing rho=[u,J],

    u.grad |J|^2=2S(J,J)+2J.rho,
    u.grad(B.J)=2S(B,J)+e.J+B.rho,
    rho=[u,E]-D e-(u.grad D)B.                             (8)

Finally `B.curl(u+DB)=B.omega+D B.J`. The elementary vorticity identity

    [u,omega]=2 curl(Su)-d omega

follows by taking the curl of
`(u.grad)u=2Su-grad(|u|^2)/2`. Consequently

    u.grad(B.omega)=2S(B,omega)+e.omega
                    +2B.curl(Su)-d B.omega.              (9)

Insert (7)--(9) into (2) and group terms. All terms involving
`(u.grad D)(B.J)` cancel, leaving (4)--(6). The script checks (5) at a
universal symbolic 2-jet of B,u and a universal scalar 1-jet of D; these
are all the derivatives appearing, so this is an exhaustive polynomial
identity check over Q.

For M19 jets X in Z_(L-1), put N=L-2. Then

    E,r,Q=O(N), E3=O(N+1).                                (10)

The exact identities

    F d=C r-g.E-Q+(C'+D+C/F)E3,
    e=-curl(tB)-Bd+ur,
    u.grad p=C E3/F                                      (11)

give `d,e=O(N)`, `[u,E]=O(N-1)`, and `u.grad D=O(N+1)`.
Thus R=O(N-1), and

    [Phi]_(L-4)=[O(S)]_(L-4).                             (12)

This already supplies an MHS strain form without the hypothesis C!=0.
It should not be used with `S!=0` as a test for absence of Euclidean
symmetry: the ordinary pressure witness can be a pressure-dependent
multiple of a Killing field.

## 3. The normalized strain operator: a simpler homogeneous formula

Assume C(0)!=0, and choose a nonvanishing scalar profile a(p) solving

    a'/a=(C'-D)/C,                                        (13)

with an arbitrary nonzero a(0). Put

    v=u/a(p), T=sym grad v, P=p+F/2.

Define

    L_(B,p)(T)
      =2 grad P.div T+2 B.grad(T:h)+2 T:(A A^T).            (14)

This is a first-order homogeneous linear differential operator in T.
In fully expanded form its two derivative terms and algebraic term are

    2 partial_i P partial_j T_ij
      +2 B_k h_ij partial_k T_ij
      +2 T_ij [B_k partial_k h_ij+(A A^T)_ij].

**Theorem S.** For every L>=4 and X in M19's Z_(L-1) with F0!=0,C0!=0,

    [Phi]_(L-4)=2 [a(p) L_(B,p)(T)]_(L-4).                (15)

Consequently the genuine conditions at stage 11 are exactly the degree-7
coefficients of (14), after multiplication by the invertible scalar 2a.
For a solution germ, T B=0 and div v=0, and L_(B,p)(T)=0 everywhere.
The equation is the contraction of flat linearized Ricci in the B direction.
The pressure correction to the vacuum expression is `2 grad p.div T`,
and the nonzero curl replaces `h^2` by `A A^T`; current-profile corrections
also enter the gauge profile (13).

### Proof of Theorem S

Write b=T B and delta=div v. Cartan's formula and the definition of u give

    2 S B=(C'-D)g+D t B-u cross E-e.                       (16)

Indeed `L_u B^flat=e^flat+2(SB)^flat`, while Cartan gives
`L_u B^flat=(J cross u)^flat+dC`; use J=E-u-DB and
`B cross u=g-tB`. From (13),

    2a b=D t B-u cross E-e-alpha E3 u,
    a delta=d-alpha u.grad p, alpha=(C'-D)/C.             (17)

Thus (10)--(11) imply b,delta=O(N).

For any vector field v on Euclidean space, T=sym grad v satisfies the
identically vanishing linearized Ricci equation

    0=-Delta T-Hess(tr T)+grad(div T)+(grad(div T))^T.

Contract it with B twice and use b=T B. Product differentiation gives the
exact identity

    2(AB).div T+2B.grad(T:h)+2T:(A A^T)
       =-Delta(B.b)+2Delta B.b+4 A:grad b
         -Hess(delta)(B,B)+2B.grad(div b).                (18)

For example `B.div T=div b-T:h` and
`B.(Delta T)B=Delta(B.b)-2Delta B.b-4A:grad b+2T:(A A^T)`;
these two identities verify all signs in (18).

Force balance with its residual reads

    AB=grad P+E cross B-tB.                               (19)

Since b,delta,E=O(N), the degree-(N-2) part of (18) is

    [L_(B,p)(T)]_(N-2)
      =[-B0.Delta b+2(B0.grad)div b
                    -(B0.grad)^2 delta]_(N-2).           (20)

All coefficients multiplying differentiated residuals can now be frozen
at the base point. Write B=B0, u=u0, F=F0, C=C0, g=g0 in just this frozen
calculation, and let E_N,r_N,q_N,d_N,e_N be the degree-N residual parts.
The identities needed are

    g=B cross u, C=B.u,
    F d_N=C r_N-g.E_N-q_N,
    e_N=-grad(t_(N+1)) cross B-B d_N+u r_N,
    2a0 b_N=-u cross E_N-e_N, a0 delta_N=d_N.              (21)

Substitution of (21) into twice a0 times (20) yields

    2a0 [L_(B,p)(T)]_(N-2)
      =Delta q_N-2(u.grad)[(B.grad)r_N-B.curl E_N]
        +2g.grad(div E_N).                               (22)

The last term vanishes: M19's exact syzygy I1 gives div E=O(N),
so div E_N=0. The first two terms are [Phi]_(N-2) by M19's I2.
For clarity, the vector identity used in simplifying (22) is

    (B.grad)(u.curl E)-(u.grad)(B.curl E)
      =(B cross u).(grad div E-Delta E).

The check script verifies (22) with all independent second derivatives of
E_N,r_N,q_N represented by symbols, and separately verifies that the
`grad t cross B` contribution cancels. Finally (18) implies
`L_(B,p)(T)=O(N-2)`, so
`[a L_(B,p)(T)]_(N-2)=a0[L_(B,p)(T)]_(N-2)`. This proves (15).

For an exact solution, (17) gives T B=0 and delta=0, and (18)--(19) give
(14)=0 directly. In the vacuum limit A=h and grad p=0, (14) becomes

    grad F.div T+2B.grad(T:h)+2T:h^2,

which is M21's `Lop_chi(T)`. This also checks the factor of two in (15).

## 4. Scope and cautions

* The normalized tensor T, not S_u, vanishes for a pressure-rescaled Killing
  witness. Equation (13) is locally available only where C!=0.
* Formula (15) is a statement on Z_(L-1); equation (5) is the fully off-shell
  identity. Replacing (15) by an unconditional pointwise identity would be
  incorrect.
* The operator (14) alone is not an equivalent field system. It is the
  genuine extension obstruction only together with all lower-stage rows.
* No finite-type conclusion or nonexistence theorem is asserted here.
