Last updated 2026-11-22 21:01 by X41 (Codex)

# A weighted upper bound for the finite constructed locus

Evidence: exact source-degree check and the Bezout argument below; independent
degree and proof audit passed (`weighted_degree_bound_audit.md`). This concerns the finite four-core construction, not unresolved
extra components of the full original normalized incidence.

Let Z be the affine scheme cut out by F,G,H1new,H2new in(a2,a3,h,g), restricted
to g!=0. `regular_reconstruction.md` and `conditional_container.md`, with the
separate h=0 and g=2h checks, establish that Z has finite support. The finite
flat F/G background construction and the explicit exceptional-line treatment
also make its background fibres finite; hence Z itself is zero-dimensional.
Every local algebra therefore has finite length. Write M for their total
length over Qbar, including multiplicity.

Make the finite free Kummer substitution

    a2=u^3,    a3=v^5,

leaving h,g unchanged. Its coordinate ring is free of rank15 over the original
polynomial ring, with basis u^i*v^j, 0<=i<3,0<=j<5. This remains true at a2=0
or a3=0; ramification changes reducedness, not module rank. Its base change to
the finite scheme Z consequently has total length15*M.

Direct inspection of every source monomial gives ordinary total degrees

    degree(F after substitution)=11,
    degree(G after substitution)=14,
    degree(H1new after substitution)=16,
    degree(H2new after substitution)=16.

The input/source hash and all four exact maxima are in
`runs/weighted_degree_bound.json`. No artificial inverse variable is included
in this degree calculation: the g!=0 points are isolated points of the four
affine equations themselves. The ordinary Bezout bound for isolated affine
zeros, including their intersection multiplicities, gives

    15*M <= 11*14*16*16 = 39424.

This bound remains valid if other components occur on g=0 or at projective
infinity: only the isolated local intersection multiplicities are being
counted. Since M is an integer,

    M <= 2628.

Together with the independently checked1,612 distinct Hensel lifts in
`parameter_lifts.md`, this proves

    1612 <= number of distinct constructed parameter pairs <= M <= 2628.

The first inequality uses that those lifts have distinct parameter reductions;
the middle inequality holds because each projected parameter point has at
least one point of Z. There may be several background points over one parameter
pair, which can only strengthen the middle bound. Neither inequality presumes
that every full original solution lies in Z.

This gives a numerical upper bound from the weighted orders requested in the
continuation, without a large elimination. It does not establish that the
constructed locus has length1,612, nor that full Gamma11 is finite. Any eventual
rational RUR must still be checked for completeness.
