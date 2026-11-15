# Witnesses on the rank-one vacuum / constant-Beltrami stratum

This note gives sufficiency results for the reduced magnetic problem.
It does NOT prove that its magnetic solutions all have Euclidean symmetry.
Let b=B.B, G=B(b)!=0 and suppose G=g(b), with div B=0.

## Vacuum

Suppose curl B=0 and write B-flat=dchi locally. Put

    N=B cross grad b,  Y=N/G,
    eta=chi-integral b/g(b) db.

Assume N!=0. Then div Y=0, [B,Y]=0, and B cross Y=grad eta.
Consequently eta is a regular common first integral, and all local
normalized vacuum witnesses exist and depend on one arbitrary function.

Proof. div N=grad b.curl B=0. Since N(g(b))=0, div Y=0.
The vector identity

    curl(N cross B)=[B,N]-B div N

and N cross B=b grad b-G B give [B,N]=g'(b)N, hence [B,Y]=0.
Also B cross Y=B-(b/G)grad b=grad eta. N!=0 implies d eta!=0.
Use commuting-flow coordinates (b,eta,t) with B=G partial_b and
Y=partial_t. The cross-product identity fixes the oriented volume
exactly as mu=-G^(-1) db d eta dt. Because
chi=eta+integral b/G db, the conditions u(b)=0 and u(chi)=1 give

    u=partial_eta+f(b,eta,t)partial_t.

Commutation with B forces f_b=0 and divergence forces f_t=0.
Therefore all witnesses are u=partial_eta+F(eta)partial_t.
Vacuum plus u(chi)=1 gives L_u B-flat=0; commutation then gives
S_u B=0. Their cross product with B is closed, supplying local psi.
If N=0, dchi is proportional to db, so u(b)=0 contradicts u(chi)=1;
no normalized witness exists. QED.

If a magnetic Killing field K has I=K.chi!=0, a more direct complete
formula is

    u=K/I+F(eta)Y.

Indeed I is constant, K is an existing normalized witness, and the
difference of any two witnesses is fY; commutation and divergence
force f=F(eta). For rotation/screw symmetry this reduces the remaining
classification to the two-dimensional magnetic equations Q=0,
I=constant and G=g(b) in X7 theorem.md Lemma 4. It is not necessary
to solve another witness PDE after solving that magnetic system.

## Constant nonzero Beltrami parameter

Suppose curl B=lambda B, lambda a nonzero constant. Work on an open
patch where N!=0. Such patches are dense: N cannot vanish on an open
set, since B-flat proportional to db there would imply B.curl B=0.
At a point where N=0, u(b)=0 and u.B=C!=0 are incompatible, so that
point cannot support the regular witness considered here. Define Y=N/G.
Exactly as above,

    div Y=lambda,      [B,Y]=0.

To check the bracket, now div N=lambda G and
curl(N cross B)=g'N-lambda G B; the two B terms cancel.
In commuting-flow coordinates for B,Y, choose any local nonzero
solution C of

    B(C)=0,           Y(C)=lambda C.

For example, if Y=partial_t and eta is the common invariant, then
C=exp(lambda t)F(eta). Define

    u=[C B+(1/lambda)B cross grad C]/b,
    psi=-C/lambda.

These are ALL strong QS witnesses with nonzero C for this B.

Proof. B(C)=0 gives u.B=C and B cross u=-grad C/lambda=grad psi.
Moreover

    u(b)=[C G-(N(C)/lambda)]/b=0,
    div u=-u(b)/b=0,
    L_u B-flat=(curl B cross u)-flat+dC=0.

The last identity preserves d(B-flat)=lambda i_B mu. Since u also
preserves mu, it implies [u,B]=0; then S_u B=0. Conversely strong
QS gives dC=-lambda dpsi and the algebraic expression for u above.
Its b-invariance gives Y(C)=lambda C, proving completeness. QED.

Thus any constant-Beltrami field on this regular invariant-rank-one
stratum admits local strong-QS witnesses. A magnetic Killing field is
an additional restriction on B, not needed for this construction. No
nonzero-lambda magnetically symmetric example with G!=0 was found in
X7, and no nonexistence result for that magnetic PDE is asserted.

## Search consequence

A lower bound on |grad b cross grad G| excludes transverse S_b, but
also excludes potentially nonsymmetric rank-one fields. It is a useful
restricted-stratum guard, NOT a complete or exact deflation of magnetic
symmetry. The B-only six-column Killing matrix is the direct finite-jet
test. Global topology and single-valuedness are absent from these local
constructions.
