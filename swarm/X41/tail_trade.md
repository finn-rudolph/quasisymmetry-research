Last updated 2026-11-22 20:03 by X41 (Codex), moving-family assistant

# Background freedom and normal tails at h=0

Evidence: exact original-matrix polynomial identities, and an all-orbit
two-prime rank certificate with a written characteristic-zero lift below.
Not yet referee-graded. No Groebner computation is used.

## Exact identities, including the correction to the initial guess

The newest background coordinate is NOT forced at h=0. Let n=L-3,
with L=10 or11, and use the original stage-L normal matrix J_L. Direct
coefficient inspection proves, identically in g and all backgrounds:

    D_an(J_s0) = -2*J_nr_n,
    J_ni_n = n*J_s_(n-1),

and a_n occurs only linearly in the s0 column. Consequently, for v_s0=1,

    a_n -> a_n+delta,     v_nr_n -> v_nr_n+2*delta

transports normalized kernels exactly; every other normal coordinate
stays unchanged. Independently,

    tau_n = -n*e_s_(n-1) + e_ni_n

is a homogeneous kernel vector at h=0. Thus the free a_n background
coordinate and the free homogeneous normal tail are different freedoms.
One must not infer that the a_n line disappears merely because the
generic h!=0 transport has a pole at h=0.

`tail10_trade.py --stage 10` checks these identities in all 55 original
rows. Its columns (D_a7 J_s0,J_s6,J_nr7) have rank two, not three:
J_nr7=-(D_a7 J_s0)/2. The first two columns have the unit minor

    det(rows D[1,0,5],D[3,0,3]) = -1857945600*g^5.

For stage11 the corresponding original87-row identities give
D_a8 J_s0=-2 J_nr8 and J_ni8=8 J_s7. The same two-column minor using
rows D[0,0,7],D[2,0,5] is 416179814400*g^6.
The original rows and determinants are recorded in
`runs/tail10_trade.json` and `runs/tail11_trade.json`.

The normalized incidence transport is a polynomial isomorphism at h=0,
with inverse obtained by replacing delta by -delta. It is a statement
about the linearized incidence; no analogous full nonlinear h=0 product
is claimed here.

## Kernel dimension at all nine points over h=0,g=1

Use the cubic/quartic candidate family and the g-only reconstruction from
`regular_reconstruction.md`. Specializing h=0,g=1 gives a monic degree-nine
polynomial P(X) over Q. Exact gcds show it is squarefree and its graph
denominator U is invertible modulo P. Thus all nine geometric roots are
represented by X and Y=-V/U, with exact background/normal maps.

`tail10_rank.py` evaluates the ORIGINAL J10 on EVERY residue-field factor
at two good primes:

| Prime | Degrees of all factors of P | Rank J10 | Kernel dimension |
|---|---|---:|---:|
| 65521 | 5,2,2 | 17 on every factor | 2 |
| 65519 | 9 | 17 | 2 |

All 55 original rows annihilate the normalized candidate vector. They
also annihilate tau_7=-7 e_s6+e_ni7. The two vectors are independent
because only the first has nonzero s0. A nonzero17-minor is retained for
every factor, with row/column indices and its exact residue-field value.
All evaluated rational denominators are checked to be prime units, and
P and U remain coprime. Appending the a7 derivative adds no rank.
The a7-shift-by-one transport is checked directly in every field.

These are characteristic-zero ranks, not an inference from a random
sample. For a good prime p, the monic P defines a finite free algebra
A over Z_(p), and U is a unit in A by its unit resultant modulo p.
The ideal of17-minors is the unit ideal in every residue-field factor,
so A/I satisfies (A/I)/p(A/I)=0. Nakayama gives A/I=0. Hence rank J10
is at least17 at every characteristic-zero root. The two exact independent
kernel vectors give rank at most17. Thus rank is exactly17 over Qbar at
every one of the nine points. The exact column transport then gives
the same rank for every finite value of a7.

The result is nine CONSTRUCTED background a7-lines, each carrying an
affine line of normalized kernel vectors:

    v(a7,t) = v_section + 2*(a7-a7_section)*e_nr7 + t*tau_7.

The homogeneous kernel has dimension two; imposing v_s0=1 leaves affine
dimension one. This is not a completeness statement for all stage-10
resonances at h=0. The files are `runs/tail10_rank.json` and its text log;
the run took 0.65 seconds and42 MB.

## What the generic pole actually means

For h!=0 the full top-coordinate product in `theorem.md` instead gives

    v_s6 = v_section_s6 - 7*(a7-a7_section)/(2h),
    v_ni7 = v_section_ni7 + (a7-a7_section)/(2h),

while v_nr7 is unchanged. The g-only section is regular at h=0. Therefore
bounded limits within this constructed generic chart require
a7-a7_section=O(h). Writing a7=a7_section+2h*t produces the homogeneous
normal tail t*tau_7 at the limit. Holding a7-a7_section nonzero makes
these normalized normal coordinates diverge.

This describes the closure of that generic parametrization. The exact
h=0 transport through nr7 supplies additional finite normalized points
with arbitrary a7, which the generic coordinate formula does not capture.
It suggests additional incidence geometry supported on h=0, but no full
component decomposition or nonlinear nonsymmetric branch follows from
this calculation.

The same distinction applies to the stage11 regular parameterization
a8=Psi+h*b8: it describes a regular section and normal tail, while the
h=0 identity through nr8 permits moving to that a8 section from any
normalized solution. This transport keeps all lower normal coordinates
fixed. Matching the lower background maps and low-normal formulas remains
necessary when using it to prove coverage of a constructed family.

## Low-normal link used in the h=0 necessity work

`hzero_low_link.py` independently replays the original h=0 unit pivots.
If

    S=v_s1=(8a2+g^3-6g)/g,     N=v_ni2=g^2/2+1-S,

then those pivots give exactly

    v_nr2=g/2,     v_nr3=2a2+g^3/4-4g/3.

This calculation uses no F/G equation, no specialization of a4,...,a8,
and no guard beyond g!=0. The source chain is ni3, then s2, then nr3,
together with the first nr2 pivot; its rational expressions are retained
in `runs/hzero_low_link.json`. It verifies the low-normal part of the
structural assistant's proposed h=0 coverage argument. The remaining
background-map comparison and the derivation of S,N are separate tasks.
