Last updated 2026-11-22 20:07 by X41 (Codex), structural assistant

# A finite parameter container for failure of the h=0 low formulas

Evidence: exact rational polynomial identities and resultants, with the hand proof below. Independent arithmetic replay is pending. This document concerns the full normalized ORIGINAL stage-11 system on h=0,g!=0, rather than only the previously constructed family.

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

`guard_hzero.md` proves emptiness of the regular-map F/G family for the NEW original-forward stage-11 equations on h=0,g!=0. To turn the present finite formula-exception container into a container for ALL original normalized h=0 resonances, one must also identify the offset-zero affine system with that original-forward family, allowing its genuine tail motion. The low nr2 and nr3 matching has already been checked in `runs/hzero_low_link.json`; the exact a8 motion is recorded in `tail_trade.md`. The remaining a4 through a7 matching and/or a direct reduced-ideal comparison must be checked before using this implication. The stage-10 free a7 motion makes a7 particularly important. No coverage claim is inferred solely from the fact that a8 is absent from the reduced residual equations.

Nothing here addresses g=0 or asserts that W is the actual exceptional-parameter polynomial. Its roots may all be extraneous. The remaining constant-bearing original rows may eliminate some or all of them.

## 5. Reproduction and artifacts

Run, through `swarm/sw run X41`, the scripts `hzero_offsets.py`, `hzero_offset_module.py`, `hzero_offset_factors.py`, `hzero_rank_locus.py`, `hzero_rank_elim.py`, `hzero_rank_container.py`, and `hzero_rank_refine.py`, in that order. Each writes a bounded gzip JSON certificate and a short saved text log under `runs/`. The rank-container calculation took about 1.8 seconds and 35 MB; the degree-69 refinement took 9.7 seconds and 37 MB. All these runs finished; none invoked a Groebner solver. The result remains an exact claim until the arithmetic chain is independently checked.
