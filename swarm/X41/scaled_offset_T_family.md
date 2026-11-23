Last updated 2026-11-22 21:51 by X41 (Codex), moving-family assistant

# The cubic rank-drop family of the low-normal equations

Evidence: exact polynomial identities; the generic cubic module has passed
independent Singular replay in `scaled_offset_short_audit.md` and
`runs/check_scaled_offset_module_cubic.json`. The T-family restriction and
norms below still await their own independent replay. This is a reduction
of possible failures of the candidate low-normal formulas, not a list of
actual stage11 resonances.

Use the original weighted chart and offsets in `scaled_offset_necessity.md`.
Appending the actual zero-constant cubic source rows, without multiplying
lower-degree rows, gives14 necessary linear equations in U,V,W. No
background factor is divided in `scaled_offset_module.py --degree 3
--no-products --tag scaled_offset_module_cubic`. The exact source trace is
`runs/scaled_offset_module_cubic.json.gz`. The common divisor of selected
maximal minors is the parameter unit r²(r+8)²; this alone is not a unit
ideal or finite-projection proof.

## A new linear background factor

Polynomial elimination of B²U,B²V,B²W,BU,BV,BW gives B-independent rows
with a common factor

    T = (32r-48z+96)A
        -497r³-30r²z+2076r²+27rz²+112rz-1656r-60z²-16z+224.

This is NOT the older factor C. Both T and every other removed content
are retained in the B-module trace. The accompanying parameter factor is
7r+z-24, which is19 and13 at(r,z)=(6,1),(5,2). A preliminary informal
same-term-count identification with C was incorrect and was corrected
before any theorem used it.

At both tested parameter pairs, all364 maximal minors were supplied to
the strict msolve writer, with260 nonzero and104 zero minors. Over each of
65521 and65519, the reduced rank-drop ideal has quotient length3, with a
linear equation for A and a cubic for B. These are fixed-pair CLAIMs,
not a generic classification. The T roots at these pairs are exactly
4265/24 and18393/160. See `scaled_offset_rank_probe.py`, the two probe
JSONs, and their retained inputs/answers.

Set q=2r-3z+6 and write T=16q*A+C(r,z). On q!=0, substitute
A=-C/(16q). If K denotes the C-free stage11 determinant factor, then

    -8388608*P(B,r,z)=(16q)^7*K(-C/(16q),B,r,z)

defines a654-term cubic in B. `scaled_offset_T.py` retains this exact identity
without discarding any parameter factors.

All14 restricted matrix rows annihilate an explicit polynomial kernel
direction modulo P. The row_2,row_3 cross product supplies the first
direction. The identities, every H=16q clearing power, and all removed
parameter units are in `runs/scaled_offset_T_matrix.json.gz`. Thus T=0,
P=0 constructs a rank-drop family wherever that direction is nonzero.
The reverse assertion that every rank-drop point has T=0 is still open.

The q=0 case is already confined to finitely many parameter pairs:

    T|z=(2r+6)/3 = -(1515r³-6408r²+4484r+144)/3.

This identity is checked in the same file. Hence q=T=0 has at most three
scaled parameter pairs; it is not an assertion that any is resonant.

## Compact cubic chart and original scalar equations

Put beta=q²B. Every B^j coefficient of P is divisible by q^(2j), exactly.
This gives a500-term polynomial P(beta,r,z). Its beta-leading coefficient
Lambda(r,z) has19 terms. Inverting Lambda gives a finite free rank-three
algebra in beta. The locus Lambda=0 remains separate.

The first kernel direction becomes polynomials pi with160,210,236 terms;
the first two have a parameter factor q. In this chart write

    (U,V,W)=delta*pi(beta,r,z).

`scaled_offset_T_compact.py` records the exact change of variables.
`scaled_offset_T_compact_rows.py` substitutes into original shifted rows
0,4,7, including their constant-bearing parts and every delta power.
Only original parameter units and q are removed. Row0 has no constant
term, so for a nonzero offset it gives

    L(beta,r,z)+delta*Q(beta,r,z)=0.

Here L has498 terms. Q factors as a rational scalar times
r*q²*V133*J399. The first direction component is q*V133 up to its
recorded rational normalization. Thus V133=0 is the U-coordinate chart
boundary. J399=0 and L=0 must be kept together wherever scalar solving
would divide by J399.

Rows4 and7 are cubic in delta, with genuine constant terms. Their exact
coefficients are in `runs/scaled_offset_T_compact_row4.json.gz` and
`runs/scaled_offset_T_compact_row7.json.gz`. Their pseudo-reductions to
beta degree at most two retain identities

    M*coefficient = quotient*P + remainder,

where M is a power of Lambda after exact common cancellations.
See `scaled_offset_T_reduce.py` and the reduced-row JSONs. These are the
equations still required to test an actual nonzero-offset incidence;
linear rank-drop conditions alone do not suffice.

## Chart norms and an alternative kernel direction

The exact unstripped norms Res_beta(P,L), Res_beta(P,J399), and
Res_beta(P,V133) were computed sequentially in less than0.4 seconds each
and35 MB. Their retained factorizations are, up to rational scalars,

    Norm(L) = line3 * Q320 * R1533,
    Norm(J) = Q320 * R1299,
    Norm(V) = line3 * Q320 * R275.

The subscripts indicate term counts, not degrees. Q320 has r,z degrees
25,19. Full polynomials, multiplicities, resultants and pairwise gcds are
in `runs/scaled_offset_T_norm_factors.json.gz` and the three source norm
files. These chart norms do not establish finite actual resonance
projection, and a common norm factor does not establish a common beta
root.

An alternative cross product, of row_2 and row_23, gives another exact
kernel direction with160,210,236 terms. Every matrix pairing is again a
multiple of P. Its U-coordinate norm is coprime to Q320, exactly; see
`runs/scaled_offset_T_alternative.json.gz`. Therefore away from finitely
many parameter intersections on Q320, this second direction is nonzero
and its U coordinate is a unit on the entire cubic fibre. It supplies a
second chart for continuing through the old shared norm curve. Neither
the rank-one matrix locus nor simultaneous chart intersections are
silently dropped.

The next actual parameter constraints come from eliminating delta into
rows4 and7. A direct norm computation or a two-variable Macaulay
certificate can do this on the stated charts. The q=0, Lambda=0, scalar
leading-coefficient, U=0 and rank-one loci must remain in the case table.
No all-parameter finiteness claim is made here.
