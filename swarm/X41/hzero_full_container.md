Last updated 2026-11-22 20:27 by X41 (Codex), structural assistant

# A finite parameter container for failure of the h=0 low formulas

Evidence: exact rational polynomial identities and resultants, with the hand proof below. The independent assistant has replayed the rank chain, coverage, W22 arithmetic, and W47 properness certificate; the consolidated audit records the checks. This document concerns the full normalized ORIGINAL stage-11 system on h=0,g!=0, rather than only the previously constructed family.

## 1. Unconditional coordinate changes

The exact source `runs/hzero_affine_probe.json.gz` reduces the original normalized system to 37 equations in S=v_s1, N=v_ni2, a2,a3 and parameter tau=g. Its four background pivots solve a4 through a7 and divide only nonzero rational numbers and powers of tau. The remaining a8 and homogeneous tail coordinate are reconstructed freely; no low-normal candidate formula is imposed by this reduction.

Make the invertible change

    S = 8*a2/tau + tau^2 - 6 + u,
    N = 7 - tau^2/2 - 8*a2/tau + v.

`hzero_offsets.py` substitutes this change into every original reduced row, clearing only rational*tau^k units. The resulting exact rows and labels are in `runs/hzero_offsets.json.gz`. In particular, their constant parts have not been discarded from the original system.

Select only the rows whose offset-constant part vanishes and whose total degree in u,v is at most two. Regard each as a row of coefficients of

    (u^2, u*v, v^2, u, v).

`hzero_offset_module.py` eliminates the quadratic columns by polynomial row combinations. Dividing a pair of polynomial coefficients by their exact gcd merely constructs polynomial multipliers; it does not invert that gcd on the solution set. The only contents removed from the resulting equations through these quadratic-column steps are 1 and tau. This is checked explicitly by `hzero_offset_factors.py`.

Consequently EVERY solution on tau!=0 satisfies four linear equations

    L_i(tau,a2,a3) * (u,v)^T = 0,   i=0,1,2,3.

Their sources are `initial_2`, `step_1`, `step_5`, `step_6` in `runs/hzero_offset_factors.json.gz`. The four coefficient vectors are stored there, with the full preceding operation trace in `runs/hzero_offset_module.json.gz`. No background polynomial has been inverted in obtaining them.

## 2. An exact finite projection for the rank-drop locus

Set

    z=tau^(-2), A=a2/tau^3, B=a3/tau^5.

After division by powers tau^(11,17,21,18), respectively, the four row vectors are polynomial vectors in Q[z,A,B]. Their exact weighted identities are recorded by `hzero_rank_locus.py` in `runs/hzero_rank_locus.json.gz`. Since tau!=0 these row divisions preserve the coefficient rank.

Let d_0,...,d_5 be the six two-by-two minors, in row-pair order

    (0,1),(0,2),(0,3),(1,2),(1,3),(2,3).

Remove their common individual powers of z and nonzero rational factors. Every point at which the four-row matrix has rank less than two still annihilates all six resulting minors. The following B-resultants therefore vanish at its (z,A) projection:

    R01 = Res_B(d_0,d_1),
    R02 = Res_B(d_0,d_2),
    R03 = Res_B(d_0,d_3).

Here and below the stored resultants have also had powers of z and rational units removed. Exact factorizations give

    R01 = c1*Q*P,
    R02 = c2*Q^2*R,
    R03 = c3*S*P,

where c1,c2,c3 are nonzero rational numbers. Q,P,R,S have respectively 8,173,85,35 terms, and A degrees 4,19,12,10. The factors and exact rational constants are stored in `runs/hzero_rank_container.json.gz`. The factorizations are replayed as exact polynomial equalities; irreducibility is unnecessary for the following argument.

At a common zero of these three products, either Q=0 or P=0. If Q=0, the third product forces S=0 or P=0. If Q!=0, the first two products force P=R=0. Thus every such point is in the union

    {Q=P=0} union {Q=S=0} union {P=R=0}.

The three univariate resultants

    W1(z)=Res_A(Q,P),
    W2(z)=Res_A(Q,S),
    W3(z)=Res_A(P,R)

are all nonzero. After removal of powers of z and rational units their degrees are 48,18,202. Any point of the displayed union annihilates at least one Wi. This implication is valid even where a leading coefficient vanishes: a specialized common affine root forces the Sylvester resultant to vanish. No converse or graph division is used.

Let W be the squarefree part of W1*W2*W3. The exact stored polynomial has degree 268, nonzero constant term, and factors of degrees 18,22,26,47,155. Therefore

    rank(L)<2  ==>  W(tau^(-2))=0.

This is a finite projection statement, not an incorrect assertion that a multivariate gcd of one makes an ideal the unit ideal. The explicit nonzero univariate resultant product is the certificate of finiteness.

**Theorem.** On the normalized original stage-11 h=0,g!=0 incidence, every point for which W(g^(-2))!=0 satisfies

    v_s1=8*a2/g+g^2-6,
    v_ni2=7-g^2/2-8*a2/g.

Every possible exception to these two formulas lies over at most 536 nonzero algebraic values of g. Indeed g^536*W(g^(-2)) is a nonzero polynomial, and the map g -> g^(-2) has two points over each nonzero root in characteristic zero.

## 3. Refinement to degree sixty-nine

Every rank-drop point also annihilates the opposite-pair resultant

    T(z,A)=Res_B(d_0,d_5).

Its primitive part is the 363-term polynomial stored as the last resultant in `runs/hzero_rank_elim.json.gz`. Form the additional univariate resultants Res_A(Q,T) and Res_A(R,T). After removing powers of z and rational units, their degrees are 68 and 301. For the three branches in Section 2, exact univariate gcds now give

    gcd(W1, Res_A(Q,T)) = W22,  degree 22,
    gcd(W2, Res_A(Q,T)) = 1,
    gcd(W3, Res_A(R,T)) = W47,  degree 47.

These computations are recorded in `runs/hzero_rank_refine.json.gz`. The two nonconstant gcds are squarefree and coprime. Let W69=W22*W47, normalized to be monic. It has nonzero constant term. A rank-drop point in {Q=P=0} must satisfy the first gcd; one in {Q=S=0} would contradict the second; and one in {P=R=0} must satisfy the third. Thus the stronger implication is

    rank(L)<2  ==>  W69(g^(-2))=0.

The theorem of Section 2 consequently holds with W69 in place of W, and with at most 138 exceptional nonzero g values. This uses only necessary resultant conditions and univariate gcds, so it does not presume a graph chart or invert any leading coefficient in the background variables. It also does not assert that either of the two surviving factors gives an actual original normalized resonance.

## 4. Relation to the original-forward emptiness theorem

`guard_hzero.md` proves emptiness of the regular-map F/G family for the NEW original-forward stage-11 equations on h=0,g!=0. The remaining coverage step is now supplied by `hzero_coverage.md`: four necessary rows of the original offset-zero affine system imply F0=G0=H1_new=H2_new=0, with only g inverted. The last two quotient identities are checked on the nonic graph and descend through its graph-exceptional fibres because the F0/G0 algebra is finite locally free over Q[g,g^-1]. The a4 through a7 maps also agree on F0=G0=0; in particular the stage-11 a7 pivot is explicitly checked. No coverage claim is inferred solely from the absence of a8 in the reduced residuals.

It follows that the FULL original normalized incidence satisfies

    Gamma11 intersect {h=0,g!=0}
      is contained in {(0,g): W69(g^(-2))=0}.

Thus its parameter projection on this line is finite, with at most 138 points before the further exclusion below. This does not assert any of these possible parameters actually occurs.

Nothing here addresses g=0 or asserts that W is the actual exceptional-parameter polynomial. Its roots may all be extraneous. The remaining constant-bearing original rows may eliminate some or all of them.

## 5. Reproduction and artifacts

Run, through `swarm/sw run X41`, the scripts `hzero_offsets.py`, `hzero_offset_module.py`, `hzero_offset_factors.py`, `hzero_rank_locus.py`, `hzero_rank_elim.py`, `hzero_rank_container.py`, and `hzero_rank_refine.py`, in that order. Each writes a bounded gzip JSON certificate and a short saved text log under `runs/`. The rank-container calculation took about 1.8 seconds and 35 MB; the degree-69 refinement took 9.7 seconds and 37 MB. All these runs finished; none invoked a Groebner solver. The result remains an exact claim until the arithmetic chain is independently checked.

The two other opposite-minor resultants were also tested by `hzero_rank_extra.py`; neither improves the degree-69 container. `runs/hzero_rank_extra.json.gz` records that negative result and the exact resultant/gcd computations. One auxiliary resultant is identically zero because its inputs have a common polynomial factor; no inference is made from that zero.

## 6. Exact exclusion of the degree-twenty-two factor

Write W69=W22*W47 as in Section 3. Work in the finite Q-algebra K22=Q[z]/(W22), without assuming it is a field. Every coefficient inverse used below carries a rational polynomial Bezout identity against W22, so the argument covers every root of W22 and does not exclude any coefficient-degenerate subcase.

On the branch {Q=P=0}, exact Euclidean division in K22[A] gives a monic gcd A-A0. The recorded division trace and unit normalizations prove that every common zero has A=A0. Substituting this value into all six original maximal minors and applying exact Euclidean division in K22[B] gives gcd B-B0. Thus every rank-drop point above this branch has these two stored coordinates.

At A0,B0 the four-row matrix L has a coefficient that is a unit in K22, with a recorded Bezout witness. The six minors vanish, so its kernel is exactly the rank-one module generated by the stored direction (du,dv). In weighted coordinates u=g^2*U and v=g^2*V, every possible offset therefore has the form

    (U,V)=delta*(du,dv).

This also checks the possible rank-zero issue: the displayed unit entry excludes it on all W22 roots, rather than merely at sampled roots.

Substitute A0,B0 and this direction into the ORIGINAL shifted equations, with their exact weights retained. Each equation becomes a polynomial in delta over K22 after division by an invertible power of g. The stored original row indices 0,1,3,4 already have gcd one in K22[delta]. Every Euclidean leading-coefficient inverse is again certified by a Bezout identity against W22. The full original normalized equations therefore have no solution on this branch. Row 2 vanishes identically and is explicitly retained in the trace; it is not used to infer a constraint.

The other rank-drop branch {P=R=0} projects into W47, which is coprime to W22. The {Q=S=0} branch was excluded in Section 3. It follows that no full original normalized h=0 solution lies over W22(g^(-2))=0.

**Sharper intermediate containment.** The full original normalized h=0,g!=0 parameter projection is contained in W47(g^(-2))=0, hence has at most 94 possible nonzero algebraic g values. The remaining factor is now excluded by the independently replayed finite-cover and properness argument in `hzero_w47_properness.md`. Consequently the full normalized original stage-11 incidence on h=0,g!=0 is empty over Qbar.

Run `hzero_rank_fibres.py --branch 22` for this certificate. `runs/hzero_rank_fibre22.json.gz` is a manifest: decompress and concatenate its four listed parts, verify the serialized SHA256, and parse JSON. All finite-algebra polynomial coefficients are stored in ascending z degree. The artifact contains the initial polynomials and every quotient in each Euclidean recurrence, final unit normalizations, coefficient Bezout witnesses, the original row labels/weights, and the final delta gcd one. The completed replay took about 10.2 seconds and 60 MB. A first final-save attempt failed only because a FLINT integer required JSON conversion; the successful replay includes the complete arithmetic and saved evidence.
