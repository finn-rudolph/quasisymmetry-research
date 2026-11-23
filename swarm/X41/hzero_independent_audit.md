Last updated 2026-11-22 20:29 by X41 (Codex), independent assistant

# Independent audit of the full normalized h=0 exclusion

**Established, exact certificate evidence with the proof below:** the original
stage-11 system has no solution with h=0, g!=0 and v_s0=1 over Qbar.
This is a statement about the normalized incidence Gamma11. It does not
assert full Jacobian rank on h=0: invisible homogeneous tail directions
are retained in the original reduction and can give other kernel vectors.

## Source and necessary rank container

The source is the unconditional 37-row h=0 affine reduction from the
original saved J_L11, using only nonzero rational and g-power pivots.
`check_hzero_rank.py` checks the stored original-J/source hashes and
every recorded pivot/content guard; it independently replays all 37
offset substitutions, the polynomial row-operation trace through the
three quadratic offset columns, the four linear offset consequences,
all six minors, the resultant identities and branch refinements.
No candidate formula is imposed in these identities.
The original-J exporter and its initial high-normal elimination are
not independently reimplemented by this checker; the explicit replay
starts at the unconditional 37-row artifact and audits its provenance.

Write S=8a2/g+g^2-6+u, N=7-g^2/2-8a2/g+v and
z=g^-2, A=a2/g^3, B=a3/g^5. The four necessary linear equations in
(u,v) have rank two unless the squarefree polynomial
W69(z)=W22(z)W47(z) vanishes. Both factors have nonzero constant term.
The branch refinement follows necessary resultants and UFD factor
cases; it never uses a gcd-one assertion as a multivariate unit-ideal
assertion. This entire replay passed in 8.53 seconds with 61 MB peak RSS.

When the four-by-two matrix has rank two, u=v=0. The independently
replayed `check_hzero_coverage.py` identities give the necessary
F0=G0=H1_new=H2_new=0 system from four actual source rows with rational
unit contents. The two stage-11 identities first hold after graph
localization and descend because the F0/G0 algebra is finite locally
free of rank nine over Q[g,g^-1], hence base-torsionfree. Its graph
resultant is a nonzero polynomial in g. This descent remains valid at
all graph-exceptional fibres. The NEW H polynomials are essential;
legacy H acquired an h^2 factor and cannot be used on this line.
The independent `check_exceptional_lines.py --hzero-original` norm,
Bezout, vertical-fibre and nilpotent-unit replay proves this necessary
four-core system empty. Thus any remaining original solution must
belong to W22 or W47.

## W22: exact finite-algebra exclusion

`check_hzero_fibre22.py` independently replays all arithmetic in
Q[z]/(W22) using Singular polynomial operations, without a Groebner
calculation or an irreducibility assumption. Its 21 coefficient-unit
Bezout identities and nine Euclidean traces force A=A0 and B=B0 from
the branch equations and all six minors. A matrix pivot is a unit,
so every offset lies along the stored single kernel direction.
Substituting this direction times delta into original shifted rows
0 through 4 gives polynomials whose explicitly replayed gcd is 1.
This excludes the entire branch. It passed in 204.72 seconds at
33 MB peak RSS. Manifest: `runs/check_hzero_fibre22.json`.

## W47: finite base, special fibre and properness

`check_hzero_fibre47.py` independently replays the stored certificate
at p=65521. Every one of its 13,102 parsed rational source/certificate
coefficients has p-unit denominator. The branch polynomial is monic
of degree 47 and has p-unit constant term. Set Rbase=Z_(65521) and
C0=Rbase[z]/(W47). Thus C0 is finite free, with z invertible.

The degree-12 A polynomial R has leading coefficient
26388279066624*(4-z). Its verified modular inverse makes that
coefficient a unit in C0: the finite module C0/(coefficient) has zero
reduction and is zero by Nakayama. Normalize R to monic and form C1.
The selected minor d0 has B degree 3. Its leading coefficient has
verified resultant norm a unit modulo (p,W47), hence is a unit in
C1/p and, by the same finite-module argument, in C1. Its monic
equation gives a finite free cover of rank 47*12*3=1692.
Quotient this cover by P and all six minors to obtain a finite
Rbase-algebra C carrying every characteristic-zero W47 rank-drop
point. No flatness of this final quotient is needed.

The independent special-fibre replay checks all 28 coefficient-unit
Bezout witnesses, all nine Euclidean traces including remainder
scales, all minor substitutions and the linear matrix. They force
A=A0 and B=B0 in C/pC. The chosen matrix pivot is a unit there,
and therefore in C by Nakayama. Since all minors vanish, every
offset is a unique multiple delta of a regular kernel direction
over C. This statement covers the entire base, including potential
rank-zero points, because the pivot-unit check holds on the whole
special quotient.

The original shifted rows 0 through 4 give delta polynomials over C.
Their special-fibre Euclidean certificate gives the unit ideal in
the affine delta chart. Homogenize each equation separately in
P^1_C. Row 0 has degree at most 2 before all specializations, and its
degree-2 specialized coefficient has an independently checked
inverse modulo W47. Thus its degree remains 2 and this equation
excludes the point at infinity on the entire special base.
There is consequently no geometric special-fibre point of this
closed projective scheme. Its map to Spec(Rbase) is proper, because
C is finite over Rbase. A nonempty generic fibre would have closed
image containing the closed point, a contradiction. Hence the
characteristic-zero W47 branch is empty.

This is a properness argument with a verified finite base and both
projective charts, not an inference from an arbitrary modular affine
unit ideal. The replay passed in 0.403 seconds at 23 MB peak RSS.
Manifest: `runs/check_hzero_fibre47.json`. Each checker injects and
rejects a nonzero constant fault; generated inputs and logs have
hashes in the corresponding manifests and each file is below 2 MB.

The rank-two case, W22 and W47 exhaust the necessary source cases.
Their exclusions prove the full normalized h=0,g!=0 assertion.
The g=0 locus, full necessity away from h=0, and any real-root
classification are separate questions.
