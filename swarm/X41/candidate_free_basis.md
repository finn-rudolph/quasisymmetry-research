Last updated 2026-11-22 22:43 by X41 (Codex), structural assistant

# Global nine-element basis and exact shared-background criterion

Evidence: exact polynomial/lift and normal-form identities, with all parameter denominators factored and audited. Independent replay of these new artifacts is pending. The result concerns the constructed F/G family; the separate generic-completeness theorem identifies it with full stage10 only over the parameter function field.

Put S=Q[h,g,1/(g(6h+g)(2h-g))] and A=S[X,Y]/(F,G), with the exact F,G of `runs/quadratic_elimination.json`. Then A is globally free over S with ordered basis

    B = (1,X,X²,X³,X⁴,X⁵,Y,XY,X²Y).

This avoids the E41 guard of the single primitive coordinate X. It includes h=0 and the old ratio guards whenever the displayed S guard is nonzero.

## Exact relations and proof of the basis

`candidate_weighted_basis.py` computes three relations using the weighted order wt(Y)=2, wt(X)=1 with Y preceding X. Their leading terms are

    4608(6h+g) Y²,
    1179648(2h-g) X³Y,
    120795955200 g(2h-g)² X⁶.

The full three polynomials GG and an exact2-by3 lift TT are retained in `runs/candidate_weighted_basis.singcert`, with

    (F,G) TT = GG.

Every coefficient denominator in TT is a power of g. The three leading coefficients are units in S, so division by these relations expresses every monomial in terms of the nine displayed monomials. Thus there is a surjection S^9 -> A. The already established exact Bezout degree theorem gives dimension9 after tensoring with Q(h,g). The kernel of this surjection has rank zero and is a submodule of a free module over the domain S; hence it is zero. This proves the global basis without relying on an unverified specialization of a rational Groebner basis.

The same certificate contains the9-by9 matrices MX and MY of multiplication by X and Y in this ordered basis. Every column is checked by exact normal-form reduction, and MX*MY=MY*MX is checked exactly. The only denominators in these matrices are products of g,6h+g,2h-g, as independently factored in the obstruction-matrix manifest below.

## Genuine original stage11 obstruction matrices

Let H1,H2 be the genuine primitive original-forward remainders D[0,0,7] and D[6,0,1] from `runs/candidate_forward_reduce.json`. These are H_new, not the older h²-multiplied equations. The regular original-J reconstruction is established in `regular_reconstruction.md`; on g!=0, its stage11 conditions are exactly F=G=H1=H2=0 for this constructed family.

`candidate_obstruction_matrices.py` computes and checks their multiplication matrices M1,M2 in B. The stable artifacts are:

- `runs/candidate_weighted_basis.singcert`: ring, F/G, three relations, exact lift, MX and MY.
- `runs/candidate_obstruction_matrices.singcert`: HH1,HH2 and M1,M2, loaded after the preceding file.
- `runs/candidate_obstruction_matrices.json`: source hash, labels, basis order, and exact factorization of EVERY distinct coefficient denominator of the basis lift, MX,MY,M1,M2.

The second certificate is729KB. Its generation and all normal-form/denominator checks take2.3 seconds and27MB. It does not expand any determinant. All denominators factor only into the defining S guard; no h, E41, discriminant, or original ratio guard is introduced.

## Ten equations characterize a common background exactly

Define

    N(lambda)=det(M1+lambda*M2)=c0+c1*lambda+...+c9*lambda^9 in S[lambda].

For EVERY algebraically closed characteristic-zero specialization (h,g) with the S guard nonzero, there is a constructed stage11 resonance if and only if

    c0(h,g)=...=c9(h,g)=0.

Proof. The specialized algebra A_k has dimension9, possibly with nilpotents. It decomposes into local Artin algebras at its geometric background points x. Multiplication by any a has determinant equal to the product of its residue values a(x), each raised to the local algebra length. Consequently

    N(lambda)=product_x (H1(x)+lambda*H2(x))^(length A_x).

The polynomial ring k[lambda] is a domain. This product is the zero polynomial exactly when one factor is the zero polynomial, which is equivalent to H1(x)=H2(x)=0 at the SAME point x. This proves both implications and does not require an etale fibre or separate nonzero norms. Since N has degree at most9, its ten coefficients give the stated criterion. QED.

Clearing a common power of g(6h+g)(2h-g) from these coefficients preserves their common zero set on this chart. The excluded lines g=-6h and g=2h have their separately established degree8/7 and degree8 algebras and must not be silently evaluated using these9-by9 matrices. The criterion does not classify any additional noncandidate stage11 components.
