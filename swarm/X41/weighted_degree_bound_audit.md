Last updated 2026-11-22 20:56 by X41 (Codex), independent assistant

# Independent review of the weighted constructed-locus bound

The argument in `constructed_degree_bound.md` is valid with its explicit
premise that the g!=0 four-core scheme has finite support. That premise
is supplied by the earlier finite parameter container and finite F/G
background fibres, with the exceptional h=0, g=2h and g=-6h cases
treated separately. It concerns only the constructed locus.

The map a2=u^3,a3=v^5 is finite free of rank15 over the full original
polynomial ring. After base change to any finite subscheme, including
nonreduced schemes or points on a2*a3=0, its length is exactly multiplied
by15. Thus ramification does not create an exception to the count.
The inverse-image points with g!=0 remain isolated: their local base
scheme is zero-dimensional and the map is finite. Components contained
in g=0 cannot pass through these points.

At each isolated point the ambient four-variable local ring is regular,
and the four equations generate a maximal-primary ideal. They form a
system of parameters and hence a regular sequence. Their local scheme
length is therefore the usual isolated intersection multiplicity counted
by the Bezout inequality. The isolated-zero Bezout bound remains valid
if other components occur elsewhere or at infinity. It gives
15*M<=11*14*16*16=39424 and the integer bound M<=2628.

The separate-parser replay `check_weighted_degree_bound.py` verifies
every source monomial's covered degree and retains an actual nonzero
top monomial for each degree11,14,16,16. The monomial substitution is
injective on exponent vectors, so distinct source terms cannot cancel
after the cover. Its manifest is `runs/check_weighted_degree_bound.json`.

Each distinct constructed parameter pair has at least one background
point, while length counts all such points with multiplicity. Combined
with the independently checked distinct lifts, the claimed bound
1612<=number of distinct constructed pairs<=M<=2628 follows. This
neither bounds unresolved extra full-incidence components nor proves
completeness of the degree806 p-adic RUR subset.
