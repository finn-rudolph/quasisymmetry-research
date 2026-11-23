Last updated 2026-11-22 21:18 by X41 (Codex), structural assistant

# Explicit parameter containers on the four original guard lines

Evidence: exact rational identities and univariate resultants, with a written implication proof below. The original-source chains and generic finite/properness certificates have passed independent Singular replay (`guard_generic_finiteness.md`). Independent replay of these additional explicit-container arithmetic certificates is requested. No root of a container is asserted to be an actual resonance.

Fix r in {-16,-8,2,8}, h=tau!=0, g=r*tau and z=tau^-2. The invertible weighted original-source change uses A=a2/tau^3, B=a3/tau^5 and the line-specific normal offsets recorded in `guard_offsets_<line>.json.gz`. The objective here is to contain every FULL original normalized stage-11 parameter by a nonzero rational polynomial W_r(z), including all finite exceptional fibres. No generic-z denominator is silently discarded.

## 1. Exhaustive cases

The source module certificate supplies a polynomial matrix M(A,B,z) whose product with the offset vector e vanishes at every original solution. All source operations divide only rational z units. If e=0, the exact constant terms of original rows give necessary plane resultants Z_i(A,z). `guard_explicit_container.py --stage zero` computes a nonzero z-resultant of two fixed linear combinations of these Z_i. It vanishes at every zero-offset solution. A leading-degree specialization can make a resultant vanish spuriously, but cannot make a common finite root give a nonzero resultant.

Suppose e!=0. Then every maximal minor of M vanishes, and hence the retained necessary B-resultants R_i(A,z) vanish. Their exact common gcd is q*L(A,z)^3, with q a nonzero rational number and the line-specific linear L listed in `guard_generic_finiteness.md`. Define U_i=R_i/(q*L^3) by exact polynomial division.

If L!=0 at the point, all U_i vanish. `guard_plane_factors.py` records and verifies exact factor products for each U_i. For each factor F of U_0, `guard_off_support.py` chooses another U_j having no positive-A-degree common factor with F. At a common zero, one factor G of that U_j vanishes. The stored nonzero Res_A(F,G), or the pure-z factor when applicable, therefore vanishes. The product over all recorded branches is a nonzero z-polynomial containing every off-L solution. Factor multiplicities need not be retained for this set-theoretic implication. This argument uses exact factor products, not an unproved irreducibility assertion.

It remains to handle e!=0 and L=0. Write L=D(z)A+C(z). Include D in the container. Away from its zeros, A=-C/D. Substitution into one necessary background polynomial, with the recorded power of D cleared, gives a cubic P(B,z). Its removed parameter content and its B-leading coefficient are both included in the container. Away from their zeros, P=0 remains necessary and has degree three.

Select n-1 original module rows, where n is the number of offsets, and form their exact cofactor vector w. Its pairing with each selected row is identically zero. Polynomial pseudo-division modulo P gives a reduced vector w_red with the single common identity

    lc(P)^k*w - c(z)*w_red = P*q_vector.

Both lc(P) and every removed parameter content c(z) are included in the container. The common exponent is essential: independent scaling of vector components would not preserve the kernel. The norm Res_B(P,w_red,j) of the selected free component is nonzero and also included. Away from its roots, w_red,j is nonzero at every P-root; therefore the selected rows have rank n-1 and their kernel is exactly the line spanned by w_red. Any full solution has e=delta*w_red with delta!=0.

The script substitutes this direction into two ORIGINAL shifted rows of offset degree two with zero constant term. They become

    delta*(q_1(B,z)+delta*q_2(B,z))=0,
    delta*(p_1(B,z)+delta*p_2(B,z))=0.

All A-clearing powers and aligned pseudo-reduction factors are recorded. On delta!=0 their compatibility requires H=q_1*p_2-p_1*q_2=0. No scalar leading coefficient is divided. Reduce H modulo P with the same guarded pseudo-division procedure and include the nonzero norm Res_B(P,H). This handles every remaining point on L. At any guarded exceptional fibre, the corresponding factor already vanishes, so that fibre is retained without a separate emptiness claim.

The zero-offset, off-L, and on-L cases exhaust all original normalized solutions. Thus the product of every recorded parameter factor is a nonzero necessary container.

## 2. Explicit representation and bounds

`guard_combine_container.py` removes only powers of z (z!=0), makes each factor monic, removes repeated factors by exact gcd with its derivative, and forms their squarefree least common multiple. Every gcd, removed repeated factor, and newly contributed factor is retained. The stored W is the product of `new_factor` entries in `factor_union_trace`; the native polynomial variable `x` in those strings means z. This is an explicit factored rational polynomial, avoiding an unnecessarily large expanded coefficient list.

All four completed degrees are 1338 for r=-16, 1336 for r=-8, 1313 for r=2, and 1336 for r=8. Each degree d yields at most 2d nonzero h-values because z=h^-2. These are coarse upper bounds with possible extraneous roots, not counts of actual resonant parameters.

## 3. Artifacts and scope

For each line, the exact artifacts are `runs/guard_explicit_<line>_core.json.gz`, `runs/guard_explicit_<line>_zero.json.gz`, `runs/guard_plane_factors_<line>.json.gz`, `runs/guard_off_support_<line>.json.gz`, and `runs/guard_container_<line>.json.gz`. Their generators are the correspondingly named scripts. JSON manifests, when used, name bounded compressed chunks and carry the full serialized SHA256.

The norm calculations are characteristic zero. The modular generic kernel computation is used only to select promising rows; all cofactors, reductions, norm nonvanishing and implication steps for W are checked again over Q. This explicit-container theorem does not require lifting a modular unit ideal. Classifying roots of W, or proving complete emptiness on a line, requires additional work with every leading/pivot degeneration retained.
