# Constant unimodular generator reduction

Let f be a column of m polynomials over Q and let D be a diagonal matrix
of nonzero rational entries clearing and primitively normalizing the
coefficient denominators. Let A be the matrix whose ith row lists the
coefficients of (D f)_i in one common finite monomial list. Suppose an
integer matrix U has determinant+-1 and B=U A exactly. Then U is invertible
over Z, hence over Q, and the rows of B and A span exactly the same
Q-vector space of polynomials. In particular they generate the same ideal.

Any zero rows of B can be removed without changing this span. Multiplying
each retained row by a nonzero rational and permuting rows also preserves
the span. Consequently the source and final ideals in Q[x] are equal;
base extension preserves equality over any characteristic-zero field.
This preprocessing neither adds guards nor removes algebraic branches.

LLL selects U for smaller coefficients but plays no role in the proof.
The generator checks U*A=B and det U=+-1 with exact integers. The separate
verifier calls no LLL algorithm: it reconstructs every linear polynomial
combination U*(D f), checks each final rational scaling, confirms all
omitted rows vanish, and recomputes det U. Thus correctness depends only
on saved exact arithmetic identities, not on LLL numerical heuristics.

A shorter coefficient representation is not a unit-ideal certificate.
A successful subsequent certificate for the reduced ideal transfers to
the original ideal by these explicit identities. A timeout or failed
reduction yields no mathematical exclusion.
