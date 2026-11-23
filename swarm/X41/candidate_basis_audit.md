Last updated 2026-11-22 23:00 by X41 (Codex), independent assistant

# Independent global candidate-basis and obstruction-matrix audit

Evidence: exact fresh symbolic replay, independent native arithmetic controls,
and a reviewed module/norm proof. Formal referee grading remains separate.

`check_candidate_basis.py` loads the retained certificates and checks their
literal F,G against `quadratic_elimination.json` and their HH1,HH2 against
the genuine original-forward remainders in `candidate_forward_reduce.json`.
It verifies the exact two-by-three ideal lift and the three actual leading
terms stated in `candidate_free_basis.md`. Every denominator occurring in
every relation/lift/matrix coefficient is matched to an independently
verified factor product using only g,6h+g,2h-g; the lift uses only g.

Every one of the36 multiplication columns for X,Y,H1,H2 is checked by exact
polynomial reduction using the lifted relations. A zero remainder supplies
membership whether or not one assumes a Groebner basis; the free-module
argument supplies uniqueness. The X/Y commutator and an injected bad column
are also checked. The symbolic replay passed in1.71s/28MB, without a new GB.
Its report is `runs/check_candidate_basis.json`.

`check_candidate_basis_native.py` supplies a second arithmetic engine: a
native Python AST interpreter and sparse bivariate polynomial implementation,
without FLINT, SymPy or Singular. At h=1,g=6 and each of65521,65519 it checks
all three exact lift columns, all36 multiplication columns, the leading
monomials and fault rejection. Both controls pass. They supplement the global
symbolic certificate, not a global conclusion inferred from slices. Their
report is `runs/check_candidate_basis_native.json`.

The proof of global freeness over
S=Q[h,g,1/(g(6h+g)(2h-g))] is sound. The unit-leading relations with monomials
Y²,X³Y,X6 reduce every monomial to the nine displayed standard monomials,
giving S9 -> A. The already established generic dimension9 makes its kernel
rank zero. As a submodule of a free module over the domain S, this kernel is
torsionfree and therefore zero. Neither a rational GB specialization nor a
flatness assumption is used to obtain the basis.

The shared-background criterion is also valid at nonreduced fibres. After
an algebraically closed specialization in the S chart, multiplication by
H1+lambda*H2 has determinant equal to the product of its residue values,
with each background point repeated by its local Artin length. Since the
polynomial ring in lambda is a domain, that product is identically zero
exactly when H1 and H2 vanish at the same background point. Thus the ten
coefficients of the degree-at-most-nine determinant give precisely the
constructed incidence on this chart. Separate norm zeros at different
backgrounds are not confused. The excluded lines require their separate
models, and this criterion does not classify noncandidate components.
