Last updated 2026-11-22 22:41 by X41 (Codex), independent assistant

# Independent A18 off-T finiteness audit

Evidence: independently replayed exact identities and a reviewed global
factor/degree proof. Formal referee grading remains separate.

`check_A18_finiteness.py` passes in1.91s/45MB using Singular arithmetic,
independently of the source FLINT computations. It verifies all fourteen
original necessary matrix rows after A=-N/D, with their common D-clearing
powers and only the stated original parameter/D units removed. The source
matrix is hash-linked to `check_scaled_offset_module_cubic.json`.

Every minor used by the four resultant pairs is recomputed from the actual
restricted source rows. Its removed common factor is checked to contain only
allowed chart units. All coefficient-level compactification identities
F(B)=Fc(D^2 B), all leading-coefficient pseudodivisions by the common compact
quadratic, the true quadratic leading coefficient, and the Lambda multiples
are checked exactly. The checker verifies gcd(N,D)=1, gcd(lc(Fc),Lambda)=1,
gcd(D,Lambda)=1, and the exact relation between D*T(-N/D) and Lambda.

All eight resultant pencils are independently recomputed directly from their
exact source cofactor polynomials. Their saved integer row scalings are
accounted for; these are nonzero constants on each pencil. Every assignment
dual inequality is checked from source monomial support. Each quotient by
the proved global D and Lambda factors is an exact polynomial division.
Both four-pencil gcds are nonzero constants, and an actual quotient degree
attains its global bound in each direction. The complete report and replay
artifacts are indexed in `runs/check_A18_finiteness.json`.

The proof in `scaled_offset_A18_finiteness.md` is sound. Over the DVR at any
irreducible factor of Lambda, lc(Fc) is a unit. The monic quadratic algebra
is finite free of rank two. The checked pseudoremainder makes each Gc a
multiple of Lambda in that algebra, so its norm is divisible by Lambda^2,
with multiplicities included. This proves global polynomial divisibility;
no conclusion is inferred merely from slice factors. The D scaling identity
supplies the other global factor.

A positive-z common factor of the global quotient resultants would retain
its degree at r=6 because one quotient attains the global z-degree bound.
It would contradict the checked pencil gcd1. Any remaining common factor
depends only on r and is excluded by the z=1 gcd1. Hence their common
parameter zero set is finite. The exact T-link makes Lambda nonzero on the
current off-T chart, so division by Lambda introduces no missing off-T curve.

The case D=0 is retained: E=D*A+N=0 then gives D=N=0, a finite parameter
intersection by their exact coprimality. It is not declared empty. This
establishes finite parameter projection for full necessary rank drops on
E=A18=0,T!=0 under the original parameter guard, including rank-one charts.
No exact exceptional-point count or emptiness is asserted.
