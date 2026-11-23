Last updated 2026-11-22 23:24 by X41 (Codex), moving-family assistant

# Ten explicit exact equations for the constructed stage11 parameter set

Evidence: exact rational identities and interpolation certificates, independently
replayed in `constructed_norm_audit.md`. This is an exact shared-background criterion for the
constructed family, not a claim that full Gamma11 has no nonzero-offset points.

Put r=g/h,z=1/h^2 and restrict to

    z*r*(r+6)*(r-2) != 0.

For j=0,...,9, let P_j(r,z) be `primitive_quotient` in the bounded artifact
`runs/constructed_norm_integer_lj.manifest.json` and its recorded part file.
Then the constructed normalized stage11 resonance exists at(h,g) if and only if

    P_0(r,z)=...=P_9(r,z)=0.

The equations are now explicit integer polynomials, rather than implicit large
resultants. Their coefficients are fully retained. P_0 has bidegree(124,56)
and4,030 terms. P_5 has bidegree(127,56) and4,200 terms. The other eight P_j
have bidegree(128,56) and4,257 terms. Their
exact normalizations and every factor removed are retained in the artifacts.

## Source and proof

The global free rank9 F/G algebra and original H1new/H2new multiplication
matrices are established in `candidate_free_basis.md`. The exact weighted
change and row/column multipliers are recorded in
`runs/constructed_scaled_matrices.json.gz` and
`runs/constructed_matrix_content.json.gz`. Write K1,K2 for the two integer
matrices in the latter source. Each differs from the true multiplication
matrix only by shared invertible diagonal row and column operations, on the
displayed guard. Thus

    det(K1+j*K2)=0  iff  det(M_H1+j*M_H2)=0.

The determinant pencil has lambda-degree at most9. It is identically zero if
and only if its evaluations at the ten distinct integers0,...,9 vanish.
By the local-Artin-factor norm argument in `candidate_free_basis.md`, this is
equivalent to a common H1new/H2new zero in the SAME background point of the
F/G algebra. This argument includes nonreduced background fibres.

`constructed_norm_integer.py` computes each determinant exactly. The source
matrix row/column assignment inequalities are checked directly, giving the
GLOBAL bounds degree_r<=183 and degree_z<=56. The script takes184 exact
Z[z] determinant pencils at consecutive r=20,...,203, uses exact rational
Newton interpolation, and verifies that every resulting coefficient is an
integer. Hence the reconstructed polynomial is the actual determinant; no
degree is inferred from a numerical or modular sample.

Every polynomial is then checked at three EXTRA exact values r=1,6,1234 and
compared coefficient by coefficient modulo65521 to the independently computed
finite-field determinant interpolation. The actual raw bidegree is(182,56).
Exact repeated division gives

    det(K1+0*K2) = c_0 * r^15*(r+6)^16*(r-2)^27 * P_0,
    det(K1+5*K2) = c_5 * r^11*(r+6)^16*(r-2)^28 * P_5,
    det(K1+j*K2) = c_j * r^11*(r+6)^16*(r-2)^27 * P_j,  j=1,2,3,4,6,7,8,9,

where each nonzero integer c_j is the saved `constant_content`. Each complete
factorization is checked by exact multiplication back to the raw determinant.
All removed parameter factors are units on the stated chart. This proves the
equivalence with the ten P_j equations.

The entire run finished in74.6seconds with121MB peak RSS. Its log is
`runs/constructed_norm_integer.txt`; a compact index is
`runs/constructed_norm_integer_summary.json`. Samples are checkpointed in
separate per-j manifests. Every file part is at most1.2MB and carries a SHA256;
the manifest also hashes the concatenated compressed and decompressed JSON.
The loader in `constructed_norm_integer.py` verifies all these hashes.

## Exceptional charts and scope

The constructed family is already known empty at h=0,g!=0, at g=-6h,h!=0,
and at g=2h,h!=0 by the separate exact proofs cited in `parameter_cases.md`.
Thus these equations, together with z=1/h^2 and g=r*h, locate the entire
constructed family over the requested g!=0 domain. The additional old ratio
guards do not occur in this free9 criterion. Extra full-incidence branches
with nonzero low-normal offsets remain the separate finite sets in the full
Gamma finiteness proof.

This explicit characterization does not yet count all geometric roots, prove
that their number is1,612, or make a properness assertion over Z_(65521).
The finite-O/completeness gates are stated in
`constructed_integrality_strategy.md`. New modular solves of this small
parameter-only model must still be independently certified and must not be
silently promoted to characteristic-zero counts.
