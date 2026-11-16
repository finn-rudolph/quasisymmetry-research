# All-eta lower divisor w=2y-2: certificate construction

**Historical partial plan, superseded by the completed exact proof in
`resume_d2_proof.md`.** The full D2 chart is now excluded over Q, independently
checked by `resume_d2_audit.py` (14.37 s) plus `audit_exception2_y1.py`.
Only the first projection needs degree preservation: a primitive common
factor divides that degree-preserved polynomial, so its own degree survives
modulo the prime. The remaining three costly degree kernels are unnecessary.

The rest of this file retains the earlier partial certificate plan.
This document records the proof structure, completed boundary arguments, and the
specific missing step. It does not yet assert emptiness of the full D2 ideal.

The source is `runs/scope_exception2_system.ms`, with variables
(sat,T,K2,K,p,y,x), eight unsaturated equations and sat*x*y-1. Its reversible
construction and physical hypotheses are in `scope_lower_exceptions.md` and
`scope_audit.md`. In particular x=nu^2,y=eta^4, and real physical data have x,y>0.
The source retains the entire profile-pivot divisor D=0. No argument below
silently divides that pivot.

## The y=1 branch is independently excluded

`cert_exception2_y1.py` specializes the source, proves the linear pressure pivot
nonzero by a degree-preserved modular Bezout identity, substitutes pressure,
proves the remaining linear K pivot nonzero by a second such identity, and
substitutes K. Two augmented geometric minors then give a third coprimality
identity. Only x and pivots proved nonzero are divided out. The independent
checker `audit_exception2_y1.py` passes all exact substitutions and three Bezout
identities. See `audit_exception2_y1.md` for its complete proof. Hence the rest
of this document may work with x*y*(y-1)!=0.

## Necessary bivariate equations without a D guard

Write the two profile compatibilities as F(p,x,y)=0 and H(K,p,x,y)=0, where F
is quadratic in p and H is linear in K. The six geometric equations are affine
in K2,T. For triples ijk let Mijk be the augmented3-by3 determinant of their
coefficient rows. Any original solution has Mijk=0, including all coefficient
rank drops. For ijk=012,013,014,023 define

    Gijk=primitive_units(Res_p(F,Res_K(H,Mijk))).

Here primitive_units removes only common powers of x,y,y-1 and nonzero rational
content. All resultants are raw Sylvester resultants, so neither the leading
K coefficient of H nor the leading p coefficient of F is inverted. The latter
can vanish at y=1, already separately excluded. `cert_exception2_prepare.py`
and `cert_exception2_clean.py` save exact polynomials and removed factors.

At H identically zero in K, these four projections impose too few constraints.
To retain that branch add the independent necessary polynomial

    Gpair=primitive_units(Res_p(F,Res_K(M012,M013))).

This is saved by `cert_exception2_geometry_pair.py`. It follows solely from two
geometric minors and F, so it does not discard the H-pivot branch. The five
(x,y)-degrees are (24,36),(26,38),(28,41),(27,38),(52,72).

Define Ri=Res_y(G012,Gi), for i=013,014,023,pair. Every source solution on the
current guard gives a common nonzero x root of all four Ri.

## Projection degrees: outstanding certification

The exact assignment bounds and modular computations give the following table.
The missing items are sufficiently large exact rational Toeplitz kernels that
prove the listed cancellations and the first resultant's x-power factor.

| i | Sylvester size | Degree bound | Modular degree | Needed degree correction | Lower valuation bound | Modular valuation |
|---|---:|---:|---:|---:|---:|---:|
|013|74|1848|1783|65|511|516|
|014|77|1992|1921|71|543|603|
|023|74|1884|1819|65|497|503|
|pair|108|3600|3404|196|1056|1086|

Only the first valuation needs to be certified: then H1=R013/x^516 and the
other three Hi=Ri have degree-preserved reductions, with H1_bar(0)!=0.
The gcd of their reductions is, up to a nonzero scalar,

    (3x-8)^2 B(x),
    B=22257x^3-60112x^2+64864x+17664.

The raw modular projections are stored with all modular x-powers removed.
Restoring the other three x-powers leaves this gcd unchanged because H1_bar
has nonzero constant term. Degree preservation would bound the characteristic-
zero gcd degree by5. The following exact facts would identify that gcd fully.

## Exact multiplicities of the known projected boundary factors

All five G(x,0) are divisible by B and3x-8, so B divides every Ri. B has distinct
roots: its reduction modulo32003 is irreducible of degree3, hence B is squarefree
and irreducible over Q. Thus this is an exact common factor, not a guessed lift
of the modular gcd.

Set c=8/3. Exact substitution gives y-valuations2,2,2,1,3 for the five G(c,y),
in their listed order. For R013,R014,Rpair the specialized Sylvester matrix
therefore has nullity at least2. Its polynomial deformation at x=c has determinant
divisible by (x-c)^2: multilinearity or constant invertible row operations give
this directly from the rank defect.

For R023, G023(c,y) has a simple root at y=0. Over Q[[t]], the formal implicit
function theorem gives a root y(t) of G023(c+t,y), with y(0)=0 and y(t)=O(t).
The first polynomial satisfies G012(c+t,y) in (t,y)^2; exact checks are
G012(x,0) divisible by (3x-8)^2 and its y-linear coefficient divisible by3x-8.
Hence G012(c+t,y(t))=O(t^2). Factor G023=(y-y(t))*Q(t,y) in Q[[t]][y].
Multiplicativity of the Sylvester resultant shows R023(c+t)=O(t^2), proving the
same squared factor. Polynomial division by a monic linear factor is valid
even if some other specialized leading coefficient vanishes.

Thus (3x-8)^2*B divides all Ri exactly, and also H1 since c and every root ofB
are nonzero. Once the degree bounds above are certified, the Q gcd is precisely
this degree5 polynomial up to scalar. No extra characteristic-zero roots can
then be inferred merely from modular coincidence.

## Neither exact boundary factor permits nonzero y

`cert_exception2_boundary_certificate.py` saves explicit finite-field Bezout
witnesses in `runs/cert_exception2_boundary_certificate.json.gz`.

At x=c, divide the known y^2 factors from G012(c,y),G013(c,y), clear rational
content, and obtain two integer polynomials whose degrees survive modulo32003.
Their stored modular Bezout identity equals1. Their characteristic-zero
resultant is therefore nonzero, so their only common root before division is
y=0, prohibited by the source guard.

For B(x)=0, work in the number field E=Q[x]/(B). Reducing G012 and G013 moduloB
gives exact y factors of powers1 and2. Divide those factors, obtaining polynomials
of degrees35 and36 in E[y]. At the prime32003, B remains irreducible of degree3;
its leading coefficient is nonzero and both y degrees are preserved. The stored
Bezout identity is1 in F_32003[x]/(B)[y]. The fixed-size Sylvester determinant of
the two E-polynomials therefore has nonzero reduction, hence is nonzero inE.
They are coprime overE and its algebraic closure. Before division, their only
common root is y=0, again prohibited. Rational coefficient denominators in these
remainders are powers of the leading coefficient22257, invertible at the prime.

Together these arguments would finish a full characteristic-zero exclusion once
the outstanding projection degree and valuation kernels are constructed and
verified. The modular solver's reported unit ideal alone is not being promoted
to that conclusion.
