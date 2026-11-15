# Complete infinitesimal spectrum at the rotational exceptional seed

Evidence: written analytic/formal proofs, with the final full-space
classification using the parent's separately certified exact rational
rank J11=951 (`runs/rotation_quadratic_L11.json`). The invariant-mode classification is purely analytic
and does not use a rank calculation. It was independently derived by
the X17 translation and structural subagents in different coordinates.

Use cylindrical radius R, spherical radius rho=sqrt(R^2+z^2), and

    t=asinh(z/R), c=tanh t=z/rho,
    chi=phi+t, K=partial_phi.

Work on R>0,z!=0 with a local branch of phi. As proved in
rotation_invariant.md,

    F=2/R^2, G=4z/(R^4 rho),
    W=det(grad F,grad G,B)=16/(R^6 rho^3),

so this background lies on U. In coordinates (rho,t,phi), put

    m=rho^2 sech^2 t=R^2,
    g=d rho^2+m(dt^2+d phi^2),
    B=m^(-1)(partial_t+partial_phi).                 (1)

## 1. Classification of all rotation-invariant V(B) members

**Theorem 1.** Every local analytic or formal v satisfying

    [K,v]=0, div v=0, (sym grad v)B=0

has the following form, with constants a,b,d:

    v^rho=2a tanh t+2b rho tanh t+C(t)/rho^2,
    v^t=2a/rho+3b,
    v^phi=-2b log R+C'(t)cosh^2(t)/(3rho^3)+d,       (2)

where C is an arbitrary solution of

    (cosh^2(t) C'(t))'+6C(t)=0.                    (3)

Consequently the invariant space has dimension five: two axial
Killing fields and three independent non-Killing directions.

**Proof.** Write v=P partial_rho+Q partial_t+V partial_phi, with all
coefficients independent of phi. The components of (L_v g)B=0 are

    P_t/m+Q_rho+V_rho=0,
    2P/rho-2tanh(t)Q+2Q_t+V_t=0,
    2P/rho-2tanh(t)Q+V_t=0.

Subtracting the last two equations gives Q_t=0, hence Q=Q(rho).
The divergence equation becomes

    P_rho+2P/rho-2tanh(t)Q=0.

Thus the other two equations can be written

    V_t=P_rho,
    V_rho=-Q_rho-P_t/m.                            (4)

Choose I(rho) with I'=rho^2 Q. Integrating the divergence equation
gives

    P=[2tanh(t)I(rho)+A(t)]/rho^2.

Compatibility of (4) gives

    P_rho rho+partial_t(P_t/m)=0.

Substitution and multiplication by rho^4 yield

    2tanh(t)[rho^2 I''-4rho I'+6I]
       +6A+(cosh^2(t)A')'=0.                       (5)

Differentiating in rho shows that the bracket in (5) is a constant
k. Its Euler equation has the complete solution

    I=a rho^2+b rho^3+k/6.

Put C=A+(k/3)tanh t. Equation (5) becomes exactly (3), and the
formulas for P and Q in (2) follow. Integrating the second equation
of (4), and using (3) in the first, gives

    V=-2b log rho+C'cosh^2(t)/(3rho^3)
          +2b log cosh t+d,

which equals (2), since R=rho sech t. Every step is reversible, so
these formulas also suffice. The same calculation is valid in
formal power series around any rho>0 and finite t.

The a direction equals 2a partial_z, and d is axial rotation.
The two-dimensional C solution space and the b direction are
independent modulo these: their rho-dependences in (2) are distinct
powers or a logarithm. This proves the dimension statement. QED.

## 2. Relation to the two Legendre modes and the third logarithmic mode

Writing c=tanh t, equation (3) is

    (1-c^2) C_cc+6C=0.

Let Y=C_c/3. Then Y solves

    (1-c^2)Y''-2cY'+6Y=0,

and C=-(1-c^2)Y'/2. Formula (2) with a=b=d=0 therefore gives exactly
the two modes in rotation_invariant.md:

    v_rho=-(1-c^2)Y'/(2rho^2), v_theta=0,
    v_phi=sin(theta)Y/rho^2, h=B.v=Y/rho^3.          (6)

Take b=1 and a=C=d=0. In orthonormal cylindrical components this
third mode is

    v_R=-Rz/rho,
    v_z=(3R^2+2z^2)/rho,
    v_phi=-2R log R,
    h=B.v=3-2log R.                                (7)

One may replace log R by log(R/R0) by adding a Killing rotation;
this makes all Taylor coefficients rational at a rational R0,rho0
such as (R0,z0,rho0)=(3/5,4/5,1).

Theorem1 already verifies div v=0 and S_v B=0 for (7). Its contraction
h is harmonic away from the cylindrical axis. Furthermore phi is
harmonic and grad phi.grad h=0. Thus

    f=-phi h

is harmonic and Kf=-h, so (f,v) solves the full linearized normalized
witness system. The same argument applies to (6). All three are
actual analytic low-order modes, not finite-jet tails.

The three modes are independent modulo Killing fields even though
the base strain has only two independent components. A combination
can have zero base strain without being Killing as a germ. This is
why a base-strain rank test alone sees only two of the three extra
linearized directions.

## 3. Transverse Hessian condition and the complete V(B) space

The finite-type theorem in spectral_limits.md applies to this
background on U. To check its only additional hypothesis, use the
orthonormal spherical frame (e_rho,e_theta,e_phi). Put

    A=1/(rho^2 sin theta), D=cos theta/(rho^2 sin^2 theta).

Then

    Hess chi=[[0,A,-A],[A,D,-D],[-A,-D,-D]],
    B=(e_phi-e_theta)/(rho sin theta).

In B-perpendicular the orthonormal basis
(e_rho,(e_theta+e_phi)/sqrt(2)) restricts Hess chi to

    [[0,0],[0,-D]].

Its tracefree part is nonzero exactly when cos theta!=0, which is
the present G!=0 condition. Thus every formal member of V(B) is
analytic, is determined by its eight-jet, and dim V(B)<=36.

Now use the parent's exact rational rank certificate

    rank J11=951=1001-(47+3).                       (8)

The three explicit modes above, together with X15's 47-dimensional
N11 tangent, supply the characteristic-zero upper rank bound. Their
independence after projection through stage9 follows either from
Theorem1's formulas or from eight-jet injectivity and their germ
independence modulo Killing fields. The independent exact-Q row reduction
in `rotation_quadratic.py --level 11` proves equality directly; it also
reproduces the earlier modular rank.

**Theorem 2.** Using the separately reproduced exact rank (8),

    V(B)=Euclidean Killing fields
           direct-sum span{the two modes(6), the mode(7)}.        (9)

**Proof.** Apply spectral_limits.md Corollary6 with m=3,L=11. Every
formal V(B) member lifts to a full linearized solution. Equality in
(8) makes the explicit N11 tangent plus those three modes all of
the Jacobian kernel. Project through stage9, then use eight-jet
injectivity to recover the full germ. QED.

The Lie_K spectrum is therefore complete: eigenvalue zero has
complex multiplicity five (the two axial Killing fields and the
three extra invariant modes); eigenvalues +i and -i each have
multiplicity two from the other four Killing fields. The operator
is diagonalizable: the Euclidean Killing representation of a pure
rotation is semisimple, and all three added modes are invariant.
There are no further nonzero modes or generalized modes at this
specific background.

## 4. Scope

The invariant classification in Theorem1 is a hand proof for this
one explicit rotational background. The full-space classification
uses (8). Neither supplies a nonlinear branch. The three-dimensional
normal mode space has a separate quadratic and higher-order
compatibility problem; the one-normal-variable division proof for
the Gaussian translation seed does not automatically extend here.
No classification of every rotational or screw profile is asserted.
