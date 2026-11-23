Last updated 2026-11-22 20:34 by X41 (Codex)

# The nine constructed resonances form a divisor on a genus-one curve

Evidence: exact polynomial identities and the hand proof below. Independent
Singular arithmetic replay passed (`check_resonance_elliptic.py` and its saved
log), and the divisor argument was independently audited. The statement concerns the constructed F/G family; full
low-normal necessity remains separate.

Write X=a2,Y=a3 and F=cY^2+b(X)Y+f(X), with
c=-4608(6h+g). Define

    D(X)=b(X)^2-4c*f(X).

The exact95-term quartic D has leading coefficient24576^2. Its discriminant
Delta is the285-term parameter polynomial stored in
`runs/resonance_elliptic.json`. That file also gives the binary-quartic invariants
I,J and verifies both Delta=(4I^3-J^2)/27 and the defining resultant identity
Res_X(D,D_X)=24576^2*Delta. In particular Delta(1,6)!=0.

Assume g(6h+g)(2h-g)*Delta!=0 in characteristic zero. The substitution

    w=2cY+b(X)

identifies the affine cubic F=0 with w^2=D(X). Since D is squarefree of degree
four, this is a smooth genus-one curve after projective completion. One can
also check smoothness at the two points at infinity of the original plane
cubic directly. Put

    alpha=49152h^2-88576hg+30464g^2-16384,
    P=[0:1:0],    Q=[1:alpha/24576:0].

The top form F3=X^2*(alpha*X-24576Y) shows that these are its only points at
infinity. At P, the Z derivative is c!=0; at Q, the Y derivative is -24576!=0.
Thus the projective plane cubic E is smooth everywhere. In particular P and Q
are rational over the parameter field, and P may be chosen as the identity of
its elliptic-curve group law. No explicit Weierstrass change of variables is
needed for the following statement.

The line Z=0 cuts E in the divisor2P+Q. The exact local calculation in
`parameter_structure.md`, Section3, shows that the homogenized quartic G has
intersection multiplicity exactly3 at P. At Q it does not vanish, since
G4=614400*g^2*X^4. Consequently the rational function given by the affine
polynomial G on E has pole divisor

    4*(2P+Q)-3P = 5P+4Q.

Its zero divisor R is the affine scheme F=G=0 and has degree9, including
multiplicity. More precisely,

    div_E(G)=R-5P-4Q.

This gives a geometric description of how the nine backgrounds move. They are
the nine zeros of a rational function with prescribed poles of orders5 and4
at the two distinguished points of the resonance cubic. In the elliptic-curve
group law with identity P, their sum, counted with multiplicity, satisfies

    sum of the nine resonance points = 4Q.

Indeed R-9P is linearly equivalent to4(Q-P), and the usual identification of
degree-zero divisor classes with E gives the formula. This does not say that
the nine points are individually torsion points. The generic S9 monodromy in
`nonic_motion.md` is compatible with an unordered divisor satisfying this sum
relation.

The smoothness guard Delta concerns the underlying stage9 cubic. It is distinct
from the branch locus of the degree-nine stage10 cover, which is where the
quartic section has a multiple affine zero on this cubic. It is also distinct
from the E41 graph-coordinate guard. The finite-flat rank-nine theorem remains
valid at singular cubic fibres where g(6h+g)(2h-g)!=0; the elliptic group-law
interpretation above is asserted only on Delta!=0.

This supplies an interpretation of the constructed stage9-to-stage10 pattern,
not a proof that all original normalized resonances lie on this component.
The stage11 equations impose two further functions on its degree-nine zero
scheme, as analyzed in `regular_reconstruction.md` and
`conditional_container.md`.

Reproduce the exact polynomial checks with
`swarm/sw run X41 swarm/X41/resonance_elliptic.py`. The run takes about0.03seconds
and33MB and writes a32KB JSON artifact and a short log. No Groebner calculation
or parameter sampling is used except the exact(1,6) specialization to witness
that the displayed discriminant polynomial is nonzero.
