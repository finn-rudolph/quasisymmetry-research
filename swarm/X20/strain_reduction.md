# X20: the full MHS linearisation reduces to the same strain system

Evidence: complete local analytic/formal proofs. No numerical claim occurs
in this note. A germ means a germ at a real point where the displayed
denominators and the symmetry generator are nonzero. All Euclidean vector
identities use `[v,B]=(v.grad)B-(B.grad)v`.

## 1. Normalize the pressure witness before taking its strain

Write the one-system as

    J=curl B=-u-D(p)B, div B=0, B.grad p=0,
    u=(C(p)B+grad p cross B)/F, F=B.B.

Assume C is nonzero locally. Choose a nonvanishing profile a(p) satisfying

    a'/a=(C'-D)/C,

and set dpsi/dp=1/a, P(psi)=p, k=u/a, I(psi)=C(p)/a(p).
Additive constants in psi and its constant scaling are harmless; fix them
once for any family under discussion. The standard one-system identities
give

    div k=0, [k,B]=0, (sym grad k)B=0,
    B cross k=grad psi, k.B=I(psi),
    curl B=-P'(psi)k-I'(psi)B.                    (1)

Here and below primes on P and I mean derivatives in psi. Indeed
I'=D and P'=a. Also 2(sym grad u)B=(C'-D)grad p, so dividing u by a
subtracts exactly its flux-scaling strain. Dividing preserves divergence
and the bracket because u(p)=B(p)=0. Conversely, the last line, div B=0,
and the cross/dot relations recover the original one-system after setting
p=P(psi), u=P'k, C=P'I and D=I'. Thus this is a normalization of the
equations, not a restriction to constant pressure profiles.

At a symmetric equilibrium k=K is a nonvanishing Euclidean Killing field.
Put ell=K.K. The background can be written

    B=(K cross grad psi+I(psi)K)/ell,
    K(psi)=0,
    ell div(grad psi/ell)
      +(K.curl K)I/ell+II'+ell P'=0.               (2)

These are X18's symmetric coordinates and generalized Grad-Shafranov
equation, with precisely the same signs.

For this fixed B define

    V(B)={v: div v=0, (sym grad v)B=0}.             (3)

Linearising the first line of (1) shows that every full linearised
solution has its normalized witness variation v in V(B). The coefficient
variation of B disappears from the strain equation because S_K=0.

## 2. A curl identity valid for non-vacuum B

For arbitrary fields v,B, with J=curl B and S_v=sym grad v,

    curl([v,B]+2 S_v B)=[v,J]+(div v)J.            (4)

Proof: `(L_v B^flat)^sharp=[v,B]+2S_vB`. Also
`d B^flat=i_J vol`. Apply L_v, use that L_v commutes with d and
`L_v vol=(div v)vol`, and identify the resulting two-form with its
curl vector. In particular every v in V(B) obeys

    curl[v,B]=[v,curl B].                         (5)

No curl-free or force-free hypothesis is used in (4)-(5).

## 3. Every strain mode lifts, including arbitrary zero and generalized modes

**Theorem 1.** At every local analytic symmetric MHS equilibrium (2),
every analytic v in V(B) is the normalized witness component of a full
analytic linearized one-system solution. The same is true for formal
germs. The profile variations can be taken to vanish: delta P=delta I=0.
Consequently the quotient of full linearized germs by tangent symmetric
germs is naturally V(B) modulo the six-dimensional Euclidean Killing
algebra. This statement imposes no spectral, periodicity, or polynomial
ansatz on v.

**Proof.** Use q=delta psi and b=delta B. With fixed profiles the equations
to be solved include

    div b=0,
    B cross v+b cross K=grad q,
    B.v+K.b=I'q,
    e:=curl b+P'v+P''qK+I'b+I''qB=0.             (6)

Choose flow coordinates for the nonvanishing analytic K and integrate

    Kq=-v(psi).                                  (7)

This has an analytic or formal local solution without a compatibility
condition. Its freedom is the addition of any K-invariant q0. Define

    b={K cross (grad q-B cross v)+(I'q-B.v)K}/ell.  (8)

Condition (7) says grad q-B cross v is orthogonal to K. Therefore (8)
satisfies the cross and dot equations in (6) exactly.

We first prove

    [K,b]+[v,B]=0.                               (9)

The cross relation of the background, regarded as a one-form, is
`dpsi=i_K i_B vol`. Since div v=0, its Lie derivative gives

    grad(v(psi))=[v,B] cross K-B cross [K,v].      (10)

Take Lie_K of the cross equation in (6). Because K is Killing, it
preserves the cross product and gradients. Using (7) and (10) gives
`([K,b]+[v,B]) cross K=0`. For the parallel component, Lie_v of
`K.B=I(psi)`, together with S_vB=0, gives

    K.[v,B]-B.[K,v]=I'v(psi).                    (11)

On the other hand Lie_K of `K.b=I'q-B.v`, using [K,B]=0 and K(psi)=0,
gives `K.[K,b]=-I'v(psi)-B.[K,v]`. Adding (11) proves the parallel
component of (9); thus (9) holds.

Take curl of the cross equation in (6). The formula
`curl(B cross K)=B div K-K div B+[K,B]`, its linearisation, div v=0,
and (9) give `K div b=0` as a vector equation. K is nonzero, so div b=0.
Taking its dot product with B also gives

    Bq+b(psi)=0.                                 (12)

Next (9) and S_vB=0 imply
`L_v B^flat+L_K b^flat=0`. Apply Cartan's formula and differentiate the
dot equation in (6). Substituting J=-P'K-I'B and the cross equation gives

    0=J cross v+(curl b) cross K+grad(I'q)
      =(curl b+P'v+I'b+I''qB) cross K
      =e cross K.

Hence e=cK for an analytic/formal scalar c. Direct divergence, using
div v=div b=0, (7), (12), K(psi)=B(psi)=0, gives div e=0. Since K is
divergence-free, this says Kc=0.

It remains to remove this one invariant scalar residual. Add a
K-invariant q0 to q and the corresponding symmetric variation

    b0=(K cross grad q0+I'q0K)/ell

to b. Differentiating (2) shows that c changes by L q0, where

    L q0=div(grad q0/ell)
       +[(K.curl K)I'/ell^2
          +(I'^2+II'')/ell+P'']q0.                (13)

All coefficients are K-invariant. In local quotient coordinates, L
restricted to invariant functions is a scalar second-order operator
with positive definite principal matrix. In particular it has a real
noncharacteristic coordinate direction. Cauchy-Kowalevski solves
`Lq0=-c` locally with analytic zero Cauchy data on a chosen transverse
curve. The coefficient recursion gives a formal solution in the formal
category. Then e=0, proving (6). Equations (9), div v=0 and S_vB=0 supply
the other normalized witness equations. Through the normalization in
Section 1 this is a full linearized original one-system solution.

For the quotient assertion, variations with v=0 are precisely the
linearized symmetric representation (2), allowing profile variations.
Every Killing v can occur as the variation of the Killing generator
in that representation: noncharacteristic Cauchy data for (2) extend
analytically under a small change of K and the profiles, and then
differentiation produces the required symmetric variation. Conversely
every tangent symmetric variation has Killing normalized v. Surjectivity
already proved, followed by these kernel statements, proves the quotient
claim. QED.

The use of Cauchy-Kowalevski is solely a local analytic existence argument
for the scalar linearized quotient equation. It asserts neither a
global periodic lift nor any nonlinear extension of a nonsymmetric mode.

## 4. Nonzero modes have a direct formula

**Corollary 2.** If v belongs to V(B) and `[K,v]=lambda v`, lambda !=0,
then a full linearized solution with fixed profiles is

    q=-v(psi)/lambda, b=-[v,B]/lambda.             (14)

Both q and b have the same Lie_K eigenvalue lambda. Conversely every
joint nonzero eigenmode of the full linearized equations satisfies (14).

Proof: (10)-(11) prove the cross/dot equations directly. Divergence of
the bracket vanishes. Formula (5), followed by Lie_v of
`J=-P'K-I'B`, proves e=0. The converse follows from the linearized
identities k(psi)=0 and [k,B]=0. This is exactly X15 LM3 with the
curl-free assumption removed. Nonzero profile variations are invariant
and cannot occur in a nonzero eigenmode. QED.

## 5. Consequence for a nonlinear family, and the finite-type limitation

**Corollary 3.** Suppose V(B0) consists only of Euclidean Killing germs.
Then any formal parameter family of normalized exact MHS solutions
based at (B0,K) has identically zero witness strain, coefficient by
coefficient. A jointly analytic family is therefore symmetric near the
base parameter.

Proof: if m is the first coefficient whose normalized witness has
nonzero strain, `S_k B=0` gives `S_(k_m)B0=0` because all earlier strain
coefficients vanish. Also div k_m=0. Thus k_m belongs to V(B0), a
contradiction. Equivalently use induction, so no existence of a least
nonzero coefficient needs to be assumed. Vanishing Taylor coefficients
give actual vanishing for a jointly analytic family. A normalized
witness with zero strain is a nonzero Killing field; its bracket with B
vanishes by (1). QED.

This does not decide merely smooth families flat in their parameter,
or prove a uniform neighborhood theorem of X18's finite-rank kind.
It is useful because it identifies the exact transverse equation, with
the pressure carried entirely by the coefficients of B.

No general finite-type theorem for V(B) with nonzero curl B is claimed
here. X17's vacuum finite-type proof uses harmonicity of B.v, which is
not available: the exact identity is

    Delta(B.v)=2 div(S_vB)-B.grad(div v)
                  +(curl B).(curl v)+v.Delta B.

The last two terms must be retained. Theorems 1-2 eliminate the lifting
obstruction, but do not themselves bound the dimension of V(B) or
classify every exceptional symmetric profile.

### A conditional scalar reconstruction that retains the pressure terms

There is nevertheless an exact two-scalar differential reduction. Put

    H=F+2p, A=grad H, Cvec=grad G-A cross J,
    Wtilde=B.(A cross Cvec).

Assume Wtilde != 0, a separate condition not identified here with U.
Let E_h,E_H,E_G be the Euclidean vector fields dual to the three
covectors B.flat,A.flat,Cvec.flat, respectively:

    E_h=(A cross Cvec)/Wtilde,
    E_H=(Cvec cross B)/Wtilde,
    E_G=(B cross A)/Wtilde.

For a scalar h define

    V_h=h E_h+2B(h)E_H
          +(A.grad h+2B^2(h))E_G.                 (15)

Then contraction v -> h=B.v is a bijection

    V(B) <-> {h : P(h)=0, div V_h=0},             (16)
    P(h)=([V_h,B]-grad h-J cross V_h).Cvec.

Proof: for arbitrary v the exact gradient identity is

    grad(B.v)=[v,B]+2S_vB-J cross v.

When S_vB=0 and force balance holds, it gives
`v(H)=2B(h)` because B cross J=-grad p. Also B(H)=G. Therefore

    v(G)=A.grad h+v.(A cross J)+2B^2(h),

which gives (15). Conversely (15) ensures B.V_h=h and
V_h(H)=2B(h). If r=[V_h,B]-grad h-J cross V_h, the general gradient
identity gives r=-2S_(V_h)B. The identity
`B(h)=V_h(H)/2+S_(V_h)(B,B)` proves r.B=0. Differentiating
V_h(H)=2B(h) along B and using the prescribed contraction with Cvec
proves r.A=0. Hence r=P(h)E_G. Thus P(h)=0 is exactly the strain
equation, and div V_h=0 supplies the remaining equation. The principal
degree-three symbol of P is -2(B.xi)^3, just as in vacuum. QED.

The scalar divergence equation still has order three. The displayed
Laplacian identity has the nonzero current terms, so this reduction alone
does not supply X17's elliptic symbol or its order-nine finite-type bound.
For the pressure rotation seed in Section 6, H=2/R^2 and at the specified
point A=(-1/2,0,0), Cvec=(3/2,0,-2), Wtilde=-1/2, so (15)-(16) apply.

## 6. Independent audit of the pressure rotation exception

The separate file `pressure_exception.md` gives the construction and its
provenance. The following hand calculation independently verifies its
core formulas. In cylindrical coordinates put

    t=sqrt(4z^2-2R^2)>0, K=partial_phi,
    psi=t/2, I=1, p=-3/(2t^2),
    B=(2z/(Rt),1/R,1/t).

Here t_R=-2R/t, t_z=4z/t. Thus div B=0,
`curl B=-(6/t^3)K`, `B cross K=grad psi`, `K.B=1`, and
P'(psi)=6/t^3. All of (1)-(2) hold exactly.

Let eta satisfy eta_R=-4z/(Rt), eta_z=4/t, which is integrable because
both mixed derivatives equal 8R/t^3. Put

    v=R e_R+R eta e_phi-2z e_z.

Its divergence is 1+1-2=0 and its strain matrix in the orthonormal
cylindrical frame is

    [[1, R eta_R/2, 0],
     [R eta_R/2, 1, R eta_z/2],
     [0, R eta_z/2, -2]].

Multiplication by B gives zero componentwise, using t^2=4z^2-2R^2;
the diagonal entries prove v is not Killing. Thus Theorem 1 gives a
full all-order analytic linearized MHS mode, not just a solution of a
necessary strain subsystem.

For the U guards, F=2/R^2+3/t^2 and B(t)=0 give
G=-8z/(R^4t). At (R,z)=(2,-3/2), t=1,

    G=3/4,
    (F_R,F_z)=(47/2,36), (G_R,G_z)=(3/2,4),
    grad F cross grad G=-40 e_phi,
    (grad F cross grad G).B=-20.

Therefore this pressure equilibrium lies on U. Also dp!=0 and C=P'I
is 6 at that point. Every X18 rank criterion fails there, because the
nonzero base strain is independent of the symmetric-tail tangent family
at every retained stage. This is an exceptional symmetric seed with a
linearized nonsymmetric mode. It is not a nonsymmetric exact field or
a nonlinear branch.
