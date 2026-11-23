Last updated 2026-11-22 22:04 by X41 (Codex), moving-family assistant

# Finiteness of the nonzero-offset T branch

Evidence: exact identities, exact rational pencil certificates, finite modular
algebras, and written proofs. The pencil/source/norm/q-adic chain is undergoing
independent replay; the newly added Qc, Lambda and chart-cover checks still
require their own replay. This statement is restricted to T=0. Full
rank-drop necessity of T=0 remains open.

On the original weighted parameter chart

    z*r*(r+8)*(r+16)*(r-2)*(r-8) != 0,

consider actual original normalized stage11 incidences with a nonzero
low-normal offset (U,V,W) and with

    T = 16*(2r-3z+6)*A
        -497r³-30r²z+2076r²+27rz²+112rz-1656r-60z²-16z+224 = 0.

**Lemma.** The parameter projection of this T branch is finite over an
algebraic closure of Q. The statement concerns parameters, and does not
claim that every background or offset fibre is finite.

The short C-free certificate gives K=0 for every nonzero offset on this
chart. When q=2r-3z+6 is nonzero, T solves A, beta=q²B, and K=0 becomes
the cubic P(beta,r,z)=0. These transformations divide only parameter
units. The full14-row linear offset module remains necessary.

## Coverage by actual cross-product charts

`scaled_offset_T_chart_cover.py` uses the actual coefficient rows of the
restricted14x3 matrix. It retains the full cross products of row_2,row_3
and row_2,row_23. Their common contents contain only rational constants
and the original parameter/q units. Thus a nonzero primitive cross
product really is a rank-two chart; no background factor is suppressed.

Take the three beta-resultants of P with the three components of the
first primitive cross product, removing only parameter-unit factors.
Their polynomial gcd in Q[r,z] is Qc. Adding the resultant for the U
component of the second actual cross product makes that gcd1. Full
polynomials, contents, norm identities and the gcd chain are retained in
`runs/scaled_offset_T_chart_cover.json.gz`.

Away from Lambda=0, the cubic cover is finite. If the first cross product
vanishes at an actual background, all three corresponding parameter
norms vanish. Their common curve support is Qc; outside Qc their common
zero set is finite. If both selected cross products vanish, the fourth
norm also vanishes, and their common zero set is finite everywhere on
this chart. This includes the entire rank-one locus and any rank-two
point missed by these particular row pairs. Gcd1 is used here only to
exclude a common plane curve, not to claim an empty or unit ideal.

Thus, outside a finite parameter set and Qc, every nonzero offset is
represented by the first polynomial kernel direction. On Qc the second
direction and its actual rank-two minor are generically units, as proved
by the complete Qc finite-model certificate.

## The Lambda boundary has a finite proper model

Write Lambda=lc_beta(P). Its z degree is4 with constant leading
coefficient -509607936 (=-18*28311552 in the stored normalization), so it
has no vertical component r=constant. Set

    O = Z[r]_(65521,r-6),
    C0 = O[z]/(Lambda_monic).

The ring C0 is finite free of rank4 over O. Modulo Lambda, P is quadratic
in beta. The exact modular replay verifies that its quadratic-leading
coefficient is a unit in the entire closed rank-four algebra, with a
polynomial Bezout witness. Nakayama therefore makes it a unit in C0.
The monic quadratic defines a finite free rank-eight algebra C1 over O.
This carries every generic background on every component of Lambda=0;
no beta-leading or infinity branch is silently dropped.

All original parameter guards and q are units in the full closed
rank-eight algebra. Their inverse witnesses lift them to units in C1.
The original14-row coefficient matrix has two recorded unit pivots in
the closed fibre. The corresponding original two-row minor is thus a
unit in C1. Solving those two necessary equations defines a kernel line
with one offset coordinate normalized to1. Its reduction is exactly the
stored modular direction. Additional characteristic-zero matrix rows
may impose more equations, which only shrink the incidence; no rank-two
equality is inferred from modular vanishing of those extra rows.

Substitute this line into ORIGINAL shifted rows0,4,7, using the rational
maps A=-C_T/(16q), B=beta/q². For nonzero offsets, row0 may be divided by
delta. In the complete closed fibre it is linear with a unit leading
coefficient. Together with original row4 it has gcd1; row7 is also
replayed. All coefficient inverses and Euclidean steps are saved in
`runs/scaled_offset_T_Lambda_fibre_r6_p65521.json.gz`.

Homogenize row0/delta to degree1 and rows4,7 to degree3 in the projective
offset line. The unit degree-one coefficient excludes infinity, and the
unit affine gcd excludes every finite point. This is an empty entire
closed fibre of a proper scheme over the local ring O: C1 is finite and
the offset line is projective. A nonempty closed image in Spec(O) would
contain its closed point. Hence the model has no generic Q(r) point.

Every component of Lambda dominates the r line, so it has no generic
actual incidence. Its remaining parameter image is finite. Possible
exceptions where the finite model's denominators or pivots fail are
also a finite parameter subset; their locations have not yet been
enumerated. This argument is a finite/proper lift of a complete finite
algebra, not an unsupported modular slice inference.

## Complete case table on the stated parameter chart

| Case | Established parameter conclusion | Evidence |
| --- | --- | --- |
| q=0,T=0 | At most3 scaled parameter pairs | Exact cubic1515r³-6408r²+4484r+144=0 and z=(2r+6)/3 |
| q!=0,Lambda=0 | Finite | Rank-eight finite/proper model above |
| q*Lambda!=0, both selected charts fail | Finite | Four actual-cross-component norms have gcd1 |
| First chart works, Qc!=0, J!=0 at the actual root | Finite | Coprime global E4,E7 from `scaled_offset_T_pencil_proof.md` |
| First chart works, Qc!=0, J=0 at the actual root | Finite; not asserted empty | Explicit coprime intersection Rc=R1533=0 from Norm(J),Norm(L) |
| Qc=0, old-U is a unit at the actual root | No generic incidence; remaining image finite | Generic-DVR norm-block valuation argument in `scaled_offset_T_Qcurve_proof.md` |
| Qc=0, old-U vanishes at the actual root | No generic incidence; remaining image finite | Exact beta graph and rank-nineteen finite/proper model |
| First chart fails off Qc, including missed rank-two points | Finite | Gcd of its three component norms has only curve factor Qc |

These cases cover every nonzero-offset T incidence on the stated
parameter chart. A finite union of their finite parameter images is
finite. The physical parameters are recovered by h²=1/z and g=r*h;
because z!=0 this adds at most two sign choices per scaled pair.

## What remains open

The proof does not yet locate all finite exceptional points in this
case table. The explicit E-pair and Rc/R1533 intersection are containers;
the finite/proper boundary arguments establish finiteness without a full
characteristic-zero list. Original parameter-guard lines and h=0 are
handled by separate lane work. The principal unresolved necessity step
for the generic chart is that every nonzero-offset rank drop must lie
on T=0, or that the off-T branch itself has finite parameter projection.
The zero-offset candidate family is separate and has its own regular
forward certificates and finite-plane computation.
