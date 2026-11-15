# X18: from a finite symmetric lower projection to germ rigidity

Evidence: **LEMMA, hand proof**, conditional only on the finite-neighborhood
statement proved by the rank/tail argument in `theorem.md`.

Assume the full M19 one-system, dp(0)!=0, C(0)!=0, and sufficient smoothness
for the retained stage-L derivatives to be continuous. Let m=L-2>=4.
Suppose an ambient neighborhood V in the unnormalized stage-L jet space
has the property that every stage-L solution jet in V projects to
Sym^mag_m as defined in `symmetric_geometry.md`. Every actual smooth
solution germ whose stage-L jet belongs to V is locally Euclidean-symmetric.
The same assertion holds for formal germs, without assuming convergence.

## The intrinsic condition determined by the lower jet

Put S_u=sym(Du), g=grad p, and define

    beta(p)=(C'(p)-D(p))/C(p),
    H=2 S_u-beta(p)(u tensor g+g tensor u).              (1)

The tensor H at the base point depends only on stage-2 data:
B0,B1,p1,p2,c0,c1,d0. It is analytic in finite-jet coordinates wherever
F0!=0 and c0!=0. For every symmetric germ u=a(p)K,

    2 S_u=a'(p)(K tensor g+g tensor K),
    C'-D=(K.B)a',  C=a(K.B),

so beta=a'/a and H=0. Hence the finite lower-projection statement forces
H(0)=0 for every stage-L zero in V.

## Smooth germs

For each nearby spatial point y, use the centered pressure

    p_y(x)=p(y+x)-p(y),
    C_y(q)=C(q+p(y)),  D_y(q)=D(q+p(y)),

and B_y(x)=B(y+x). This recentering keeps the convention p_y(0)=0
without altering the physical equations. Their stage-L jets depend
continuously on y, so remain in V after shrinking the physical
neighborhood. Applying the finite statement at each y proves H(y)=0.

Define the nonvanishing profile a by

    a'(q)=beta(q)a(q),  a(0)=1,

and put K=u/a(p). Direct differentiation gives

    2 sym(DK)=H/a(p)=0.

Thus K is a Euclidean Killing field. The usual differentiated Killing
identities imply D^2K=0, so K(x)=v+Omega cross x. It is nonzero because
u(0)!=0. Furthermore B(p)=0 and [u,B]=0 imply

    [K,B]=(1/a)[u,B]-B(1/a)u=0.

Thus K is an actual local Euclidean symmetry of B. No reconstruction of
K separately at different spatial points and no curve-independence
argument is needed.

## Formal germs

The implicit-function proof supplies independent equation components
f_1,...,f_r with independent differentials at the seed and identifies
their local zero manifold M with the full stage-L zero set near it.
Every component H_ij vanishes on M. Choose local analytic submersion
coordinates whose first r coordinates are the f_k. Analytic division
by these coordinate functions, or the integral form of Hadamard's
lemma, yields analytic functions A_ijk on a possibly smaller neighborhood
such that

    H_ij(z)=sum_k A_ijk(z) f_k(z).                        (2)

This local ideal identity holds near any chosen base jet in the shrunken
neighborhood. For a formal solution germ, form its formally translated,
pressure-recentered stage-L jet z(y). Its constant term belongs to that
neighborhood. Composition of every analytic A_ijk with z(y) is well-defined
as a formal power series around that constant term. Every f_k(z(y))
vanishes because the full differential equations hold formally. Equation
(2) therefore gives H=0 as a formal spatial series.

Since C(0)!=0, beta is a well-defined formal one-variable series; the
formal ODE a'=beta a with a(0)=1 has a unique invertible solution.
Then K=u/a(p) satisfies the Killing equations formally. Their elementary
algebraic prolongation D^2K=0 makes K an affine Killing polynomial, and
[K,B]=0 follows as above. The formal B need not converge; the conclusion
is its invariance under a nonzero actual affine Euclidean Killing field.

The proof uses an unnormalized ambient neighborhood. If a numerical or
exact rank computation uses a normalized slice instead, the independent
normalization parameters and covariance must first be restored, or the
moving-base jets must be normalized analytically into the same slice.
The condition C(0)!=0 is substantive for the intrinsic formula (1);
this note makes no claim at the C=0 stratum.
