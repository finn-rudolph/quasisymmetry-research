Last updated 2026-11-22 20:24 by X41 (Codex), moving-family assistant

# A C-free necessary low-normal chart for stage 11

Evidence: exact rational polynomial identities, pending independent replay.
This is a statement on the original parameter chart

    h*g*(g+8h)*(g+16h)*(g-2h)*(g-8h) != 0.

It does not assert full two-parameter necessity or finiteness.

Set r=g/h,z=h^-2,A=a2/h^3,B=a3/h^5, and write the weighted low normals as

    R2=(r-4)/2+U,
    S=(8A+8-14r+r^3+8z-6rz)/r+V,
    R3=(24(r-4)A+3r^4-18r^3-18r^2+180r-96
        +z*(-16r^2+108r-96))/(12r)+W.

This is an invertible coordinate shift; no candidate formula is imposed.
The weighted ORIGINAL affine stage11 model has44 distinct residual rows.
`scaled_offsets_full.py` substitutes this shift into every row, multiplying
by a power of12r and removing only a recorded nonzero rational multiple
of powers of r and z. Its source and inverse weighted identities are in
`scaled_chart.md`. The exact shifted rows, labels, scalar factors, and
source hash are retained in `runs/scaled_offsets_full.json.gz`.

Twelve rows have zero offset-constant part and degree at most two in
U,V,W. Regard them as coefficient vectors of

    (U^2,U*V,U*W,V^2,V*W,W^2,U,V,W).

Run `scaled_offset_module.py --no-products --tag
scaled_offset_module_noprod`. The polynomial row operations eliminate
quadratic columns without any background division. For a pivot coefficient
p and another coefficient q, the multipliers p/gcd(p,q) and q/gcd(p,q)
are polynomials; the gcd is used only to construct multipliers, and is
not inverted on a solution. Every subsequent removed content is explicitly
restricted to the already inverted parameter factors
r,z,r+8,r+16,r-2,r-8 and rational constants. The exact operation trace
therefore proves necessary linear equations in U,V,W even where C=0.

Three resulting rows, with retained IDs row_2,row_3,row_23, form a
three-by-three coefficient matrix L. `scaled_offset_rank.py` checks

    det(L)=-r^2*(r+8)^2*K(A,B,r,z)/5511315456.

Here K has691 terms, degree7 in A,3 in B,15 in r and9 in z. The script
also checks termwise that it is, up to a nonzero rational scalar, the
weight22 transform of the largest factor in the previously recorded
`runs/offset11_linear_certificate.json.gz`. Thus this is the same K as
the earlier C*K chart certificate, with the C restriction removed.

The determinant is a parameter unit times K on the stated chart.
Consequently every original normalized stage11 solution satisfies

    K != 0  ==>  U=V=W=0.

Equivalently, any solution violating the three candidate low-normal
formulas must lie on K=0, including solutions on C=0. This deduction
uses one explicit invertible-minor identity, not an assertion that a
multivariate gcd equal to one makes an ideal the unit ideal.

The full module has eight linear consequences; all14 nonzero maximal
minors and their exact K quotients are retained in
`runs/scaled_offset_rank.json.gz`. Their common factor is
r^2*(r+8)^2*K up to a rational scalar. These additional minors may help
study finer rank strata, but the single displayed minor already proves
the implication above. No K factor has been divided out of an equation.

For comparison, pairwise proportional-quadratic differences alone give
ten linear equations of generic rank two (`scaled_offset_pairs.py`).
The stage10 module without products of linear equations also has generic
rank two. The additional third stage11 consequence uses the quadratic
column elimination. Thus the rank-three conclusion is specifically a
stage11 calculation.

This does not settle the K=0 locus. It is a hypersurface in four
background/parameter variables and its parameter projection could be
dense before the remaining original equations are applied. Constant-bearing
rows and the residual scalar offset must be retained in any further
analysis. The excluded parameter lines require their separately recorded
original reductions.

Reproduction: run `scaled_offsets_full.py`, then
`scaled_offset_module.py --no-products --tag scaled_offset_module_noprod`,
then `scaled_offset_rank.py`, each through `swarm/sw run X41`. The module
and determinant stages each take less than one second and45 MB; the full
shift takes approximately11 seconds and68 MB. No Groebner solver is used.
