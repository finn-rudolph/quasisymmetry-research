# The symmetric locus of vacuum witness jets

Evidence level: **LEMMA, elementary proof over the reals**. No numerical
calculation is used here. The assertions concern finite jets and local analytic
germs, not toroidal domains. This note was prepared by the X15 geometry subagent.

Write

    E: Delta chi = 0, div u = 0, [u,grad chi] = 0, u.grad chi = 1,
    F = |grad chi|^2, G = grad chi.grad F.

Stage L uses chi through degree L, with its constant suppressed, and u through
degree L-1, with the truncations in M16. For L >= 3 let Sym_L denote precisely
the subset of stage-L solutions for which the entire retained u-jet is a
Euclidean Killing jet. This is a narrower condition than merely S_u(0)=0.
Let U denote G(0) != 0 and dF(0) wedge dG(0) != 0.

## 1. Parametrization and extension of the Killing locus

**Lemma 1.** On the open set u(0) != 0, Sym_L is a smooth real analytic
manifold of dimension 2L+6. Every point of Sym_L is the truncation of a local
analytic solution with u Killing. For a fixed Killing field K, the fiber of
chi-jets has dimension 2L. Its intersection with U is open.

**Proof.** A Killing field in Euclidean three-space has the form

    K(x) = v + Omega cross x,

with six real parameters. The Killing equations for a polynomial jet imply
that its terms of degree >= 2 vanish: differentiate
partial_i K_j + partial_j K_i = 0, and combine the three resulting identities
to obtain partial_i partial_j K_k = 0. Thus this description applies also to
the entire retained Killing jet when L >= 3.

For a Killing field,

    [K,grad chi] = grad(K chi),   div K = 0.

Consequently the stage-L witness equations reduce exactly to

    Delta chi = 0 through degree L-2,
    K chi = 1 through degree L-1.                         (1)

The bracket equations add nothing. Since K(0) != 0, choose analytic local
flow coordinates (y1,y2,t), with K=partial_t. The Euclidean metric expressed
in these coordinates is independent of t because K is Killing. Hence

    chi = t + f(y1,y2),

and the harmonic equation is an analytic linear second-order equation

    A^{ab}(y) f_ab + b^a(y) f_a = q(y),                   (2)

whose 2 by 2 principal matrix A is positive definite. The right side is
-Delta t and is independent of t. The same reduction applies exactly to
finite jets satisfying (1), because K chi-1=O(|x|^L) says that the L-jet of
chi-t is independent of t.

After choosing y2 as a noncharacteristic coordinate, the coefficients of
f(y1,0) through degree L and of f_y2(y1,0) through degree L-1 determine
all coefficients of the degree-L jet by (2). There are (L+1)+L=2L+1 such
coefficients. Removing the constant of chi leaves 2L. Conversely, every
such choice is realized by analytic Cauchy data (choose polynomials with
the prescribed jets), and the analytic Cauchy-Kowalevski construction
solves (2) locally. Thus no further finite-jet restrictions occur.

The choices and the noncharacteristic reduction depend analytically on
K in a neighborhood of any fixed K with K(0) != 0. The fixed-K solution
sets therefore form an affine bundle of rank 2L over a six-dimensional
open subset of the Killing algebra. This proves the dimension and local
smoothness, including at pure rotations and translations. The conditions
defining U are strict inequalities in the third jet, so they are open. QED.

An equivalent formal proof uses the commutator [Delta,K]=0 to verify
compatibility in (1); its scalar symbol has two free coefficients at each
positive degree. The analytic argument additionally proves that every
finite symmetric jet extends to an analytic symmetric germ.

## 2. Explicit quotient equations

These formulas describe all Killing fields after a Euclidean change of
coordinates. Translating coordinates here classifies K; it is not an
additional quotient in the dimension calculation below.

**Translations.** If K=c partial_z with c != 0, then

    chi = z/c + f(x,y),       f_xx+f_yy=0.

**Rotations and screws, away from the screw axis.** If

    K=omega(partial_phi+h partial_z),   omega != 0,
    zeta=z-h phi,

then

    chi=phi/omega+f(R,zeta),
    f_RR+R^{-1} f_R+(1+h^2/R^2)f_zetazeta=0.              (3)

The angular coordinate is a local branch; no periodicity or global
single-valuedness claim is made. Pure rotations have h=0. A pure rotation
cannot vanish at the base point since K chi=1.

**Screws at their axis.** When K=omega partial_phi+c partial_z with c != 0,
set q=omega/c and use the nonsingular invariants

    X=x cos(qz)+y sin(qz),
    Y=-x sin(qz)+y cos(qz),
    t=z/c,                L=-Y partial_X+X partial_Y.

Then all local solutions are

    chi=z/c+f(X,Y),        (partial_XX+partial_YY+q^2 L^2)f=0.              (4)

The principal matrix is I+q^2 (J(X,Y))(J(X,Y))^T, hence positive definite
also at X=Y=0. Thus no spurious exclusion of screw-axis base points is
introduced by the cylindrical formula (3).

## 3. The five-dimensional gauge quotient

**Lemma 2.** The connected five-dimensional gauge group used by M16
(three rotations about the base point, spatial scaling, chi scaling)
acts freely on Sym_L cap U. Consequently

    dim ((Sym_L cap U)/gauge) = 2L+1.

At stage 9 the dimension is 19. The pure-rotation stratum has dimension
18 after gauge; the translation stratum has dimension 16 after gauge.
The full symmetric locus remains smooth at both strata, with dimension
19 there as well.

**Proof.** On stage-L solutions, L >= 3, the elementary identities

    u(F)=B.grad(u.B-1)+B.[u,B],
    u(G)=[u,B](F)+B(u(F))

give u(F)(0)=u(G)(0)=0. If u(0) were parallel to B(0), u.B=1 would imply
u=B/F at the point, contradicting u(F)=0 and G != 0. Thus u(0),B(0) are
linearly independent.

Use the convention

    chi(x) -> mu lambda^{-1} chi(lambda R^{-1}x),
    u(x)   -> mu^{-1} R u(lambda R^{-1}x),

with lambda,mu>0 and R in SO(3). The norm of B(0) fixes mu for a
stabilizer, so mu=1. The two independent vectors B(0),u(0) then fix R=I.
Finally G(0) is multiplied by lambda, so G(0) != 0 fixes lambda=1.
The action is free, and its five dimensions subtract from Lemma 1.

Among Killing fields with Omega != 0, pure rotations satisfy the single
independent equation v.Omega=0; screws with nonzero pitch form the
complement. Translations satisfy Omega=0 and have three parameters.
The fibers of chi-jets always have dimension 2L, and all three types are
preserved by the gauge action. This gives 2L for the rotation quotient
and 2L-2 for the translation quotient. These are stratum dimensions,
not dimensions of the full symmetric locus near those points. QED.

## 4. The magnetic jet determines the symmetric witness on U

**Lemma 3.** For L >= 3, the projection from Sym_L cap U to the chi L-jet
is injective. In particular the same dimension 2L+6 describes its image
in magnetic-potential jets (with chi's constant omitted).

**Proof.** Let two Killing jets K,K' solve the same chi-jet, and put
D=K-K'=d+Omega cross x. From the preceding identities at the point,

    d.B=0,   d.grad F=0,   d.grad G=0.

The three covectors B,grad F,grad G are independent: grad F,grad G are
independent on U, their common annihilator contains K(0), and K.B=1.
Hence d=0. Differentiate D chi=0 once and D(F)=0 once. The stage-L
equations justify both derivatives for L >= 3. At the point they give

    Omega cross B=0,       Omega cross grad F=0.

The vectors B and grad F are independent: if grad F=a B, then K(F)=0
and K.B=1 force a=0, contradicting G != 0. Therefore Omega=0. QED.

The inverse is locally analytic: K(0) is reconstructed by the invertible
3 by 3 system K.B=1, K(F)=K(G)=0, and Omega by the two cross-product
systems in this proof. This makes the projected symmetric locus a
locally embedded smooth manifold, rather than only an injectively
parametrized set.

## 5. Nonempty strata and useful exact seeds

Every stratum above meets U. For translations use, at the origin,

    K=partial_z,
    chi=z+x+2y+(x^2-y^2)/2.

Then G=-6, grad F=(2,-4,0), grad G=(4,8,0), and
W=det(grad F,grad G,B)=32. Thus all required units are nonzero.

For rotations use K=partial_phi and

    chi=phi+z^2-R^2/2

at R=z=1. Here G=16 and W=-64. This lies in the explicit screw family

    K_h=partial_phi+h partial_z,
    chi_h=phi+(z-h phi)^2-R^2/2-h^2(log R)^2.              (5)

Indeed the radial Laplacian of (log R)^2 is 2/R^2, so (3) verifies
Delta chi_h=0 exactly, and K_h chi_h=1. The units persist for small h.
Formula (5) exhibits the pitch direction which must be included when
linearizing the full symmetric locus at a rotation seed.

## 6. Scope: finite tails must be kept separate

Lemma 1 concerns u Killing in every retained degree. A stage-L jet
which has S_u(0)=0, or whose low-degree projection agrees with a
symmetric germ, need not belong to Sym_L. In particular symbol-kernel
directions in the highest retained degrees can alter u without
altering the low jets, and may survive one or more subsequent stages.
They are not excluded by any assertion here.

Therefore a claim that a neighborhood of Sym_9 contains no
non-symmetric stage-10-extendable 9-jets must explicitly handle these
tail directions. A theorem concerning projected lower jets or genuine
analytic germs would be a different statement. Dimension 19 is the
dimension of the literal Killing locus modulo the specified gauge,
not the dimension of all extendable finite jets near it.

## 7. Exact tail family and a conditional finite-rank rigidity theorem

This section independently audits the family construction proposed by the
parent X15 agent. Its only external ingredient is M18 Lemma 2: on U, at
S_u(0)=0, the level-L transfer from K_{L-1} to the genuine level-L
conditions has rank L-3 for L >= 6. Here K_n is the level-n symbol
kernel, of dimension n+5. All dimension assertions below therefore use
the proved real transfer theorem, not sampled numerical ranks.

**Lemma 4 (the exact tail family).** For L >= 6, the subset

    N_L = {z in Z_L : pi_{L-2}(z) in Sym_{L-2} cap U}

is locally a smooth affine bundle over Sym_{L-2} cap U. Its fiber has
dimension (7)+(L+5)=L+12 and

    dim N_L = 3L+14.

Its projection to stage L-1 has dimension 2L+9, with a seven-dimensional
fiber over Sym_{L-2}. The literal symmetric locus Sym_{L-1} has only
a two-dimensional fiber over Sym_{L-2}, leaving five nonsymmetric
highest-level directions.

**Proof.** By Lemma 1 choose an analytic symmetric extension section
s -> s_hat from Sym_{L-2} to Sym_L. Every possible extension of s to
stage L-1 is uniquely s_hat+delta, where delta lies in K_{L-1}.

The stage-L equations, relative to s_hat, depend affinely on delta
and on the new level-L variables y. Indeed, products of two
level-(L-1) increments first have equation level 2L-3>L. Products with
a level-L increment occur at still higher levels. Consequently the
only obstruction to solving for y is the *linear* transfer condition

    T_L delta=0.

At the symmetric lower jet, M18 Lemma 2 gives rank(T_L)=L-3. Thus

    dim ker(T_L) = dim K_{L-1}-(L-3) = (L+4)-(L-3)=7.

For each such delta, the level-L equation has an affine solution
space modeled on K_L, of dimension L+5. The symbol and transfer have
constant ranks locally, so their kernels and particular solutions
can be chosen analytically. Since the base has dimension
2(L-2)+6=2L+2, this proves the formula. Injectivity and immersion
follow from the successive projections to levels <=L-2, L-1, and L.

The same argument characterizes *all* points over the symmetric
lower locus, not just an arbitrarily selected subfamily. Finally
Lemma 1 gives a two-dimensional symmetric extension fiber at every
new level. QED.

**Corollary 4a (literal stage-10 rigidity is false).** Every point of
Sym_9 cap U is approached by nonsymmetric stage-9 jets which extend
exactly to stage 10, while their jets through level 8 agree with a
symmetric germ. There are five independent transverse tail directions
of this kind modulo Sym_9, even though all their low-order strains,
including S_u(0), vanish.

**Proof.** Apply Lemma 4 with L=10 and hold the stage-8 base fixed.
The seven-dimensional extendable level-9 fiber contains the
two-dimensional symmetric fiber. Choosing a direction outside the
latter gives an exact affine branch with arbitrarily small parameter.
The non-Killing part resides entirely at level 9; its lower jet is
unchanged. QED.

Thus any useful near-symmetry rigidity result must concern lower
projections, or actual germs, rather than the literal full stage-9
Killing locus alone.

**Lemma 5 (an exact rank converts the tail family into local rigidity).**
Let s be a symmetric real stage-L jet on U, L >= 6. If

    dim ker D E_L(s) = 3L+14,                            (6)

then some neighborhood V of s satisfies

    Z_L cap V = N_L cap V.

In particular every solution jet in V has a symmetric projection
through level L-2. There is no nonlinear branch that changes that
lower projection inside V.

**Proof.** Let n be the number of ambient unknowns, and put
r=n-(3L+14). Select r equations with linearly independent gradients
at s, using (6). Their common zero set M is, by the implicit function
theorem, a smooth manifold of dimension 3L+14 near s. We have

    N_L subset Z_L subset M.

By Lemma 4, N_L is an embedded manifold of exactly the same
dimension as M. Its inclusion in M is locally a diffeomorphism,
so it contains a neighborhood of s in M. Shrinking V proves the
claim. This argument does not infer nonlinear rigidity merely from
a tangent-kernel count: the exact family N_L supplies the requisite
full-dimensional zero set. QED.

For a rational seed s, (6) can be established by a rank calculation
modulo one good prime: a nonzero rank-r minor modulo p is nonzero
over Q, while Lemma 4 forces the opposite rank inequality. No
multi-prime extrapolation or unproved rank reconstruction is needed.
The actual seed, denominator check, and modular rank output must
nevertheless be supplied as part of the certificate.

**Corollary 5a (local rigidity of genuine fields).** If the rank
hypothesis (6) holds, then every smooth solution germ of E whose
stage-L jet at the base point belongs to a sufficiently small
neighborhood of s is Killing on a neighborhood of its base point.

**Proof.** Choose V as in Lemma 5. The stage-L jets of a smooth
solution at nearby points, expressed in the fixed Cartesian frame,
remain in V by continuity. Lemma 5 applies at every such point and
sets the base-point strain to zero. Thus S_u=0 throughout a
neighborhood, and the elementary differentiated Killing identities
used in Lemma 1 imply that u is one affine Killing field there. QED.

This last conclusion is a theorem about solution germs conditional
on a specified exact finite-rank certificate. It does not assert
that (6) holds at every symmetric seed; the exceptional symmetric
data remain to be analyzed separately.
