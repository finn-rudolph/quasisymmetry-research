Last updated 2026-11-23 01:02 by X41 (Codex), moving-family assistant

# Exact rank-three model for the nonzero-offset T branch

This is a LEMMA on the chart stated below. It gives an explicit finite matrix
circuit involving all 44 original shifted rows. It does not yet solve that
matrix circuit or exclude the complementary charts. The constructed family
already has exactly 1612 parameter pairs; the present model concerns possible
additional full-stage11 solutions.

## Source and chart

Use `runs/scaled_offsets_full.json.gz`, whose 44 polynomials are equivalent to
the original normalized stage11 incidence on

    D = z*r*(r+8)*(r+16)*(r-2)*(r-8) != 0.

The invertible weighted coordinates and low-normal shift are recorded in
`scaled_offsets_full.py`. All source multipliers are rational units or powers
of the displayed parameter factors, with no background division.

On the previously certified T branch put

    q = 2*r-3*z+6,
    A = -CT/(16*q),  beta = q^2*B,
    P(beta,r,z) = 0.

The exact CT and cubic P are in `runs/scaled_offset_T_compact.json.gz`.
Let Lambda be the beta-leading coefficient of P. Work over

    R = Q[r,z, 1/(D*q*Lambda*Res_beta(P,Q))],
    C = R[beta]/(P/Lambda).

This is a finite free rank-three algebra. In the basis (1,beta,beta^2), let
M(f) denote the multiplication matrix. The saved exact core contains
MB=M(beta), ML=M(L), MQ=M(Q), and MPi=M(pi_i), i=0,1,2. Its matrices are
assembled by exact remainder arithmetic; their only coefficient denominators
before scalar forcing come from Lambda and rational constants.

The source row0 on the old kernel direction offsets=delta*pi is a unit times
delta*(L+delta*Q). Its exact derivation and unit factors are retained in
`runs/scaled_offset_T_compact_row0.json.gz`. The core and forced-map checkpoints
are bounded gzip JSON parts with content hashes:
`runs/T_rank3_core.manifest.json` and `runs/T_rank3_forced.manifest.json`.
The completed forced-map run verified the inverse and scalar identities and
computed all three reduced offsets in 1559.49 seconds, with peak RSS
1,451,400 KB. The earlier partial snapshots remain retained for provenance.
This exact primary computation has not yet received a separate independent
replay; the original source and kernel identities were audited previously.

## Exact kernel and scalar simplifications

The coefficient-polynomial identities checked by `T_rank3_circuit.py` are

    3*pi_U = 8*r*q*V133,
    10261168128*Q = q*pi_U*J399.

Here J399 and V133 are the targets of the previously saved exact norms in
`scaled_offset_T_norm_J.json.gz` and `scaled_offset_T_norm_V.json.gz`.
Thus Q being a unit in C makes pi_U a unit as well. No additional Norm(pi_U)
guard is needed. The main calculation has verified Q*invQ=1 and
Q*delta+L=0 modulo P, where delta=-L/Q.

No Norm(L) is inverted. By `constructed_background_uniqueness.md`, a full
stage11 solution with zero offsets would be a constructed background, and
every constructed background avoids T=0. Hence ALL44 original rows exclude
delta=0 on this T branch. A zero of L on an irrelevant cubic sheet must remain
available to the common-root test rather than discard the entire parameter
point.

Write d=det(MQ). The standard resultant normalization is

    d = Res_beta(P,Q)/Lambda^5,

because Q has beta-degree five. Define the commuting matrices

    Xi = -adj(MQ)*ML*MPi,  i=0,1,2.

They represent d times the offsets. A is the scalar matrix -CT/(16q), and B
is MB/q^2. This is an exact arithmetic circuit and avoids expanding large
rational parameter fractions.

## All original rows and the common-background criterion

For original row f_i let du be its total offset degree, da its A degree and db
its B degree. Multiply its substituted matrix by

    d^du * (16q)^da * q^(2db),

obtaining a matrix Ci over Q[r,z,Lambda^-1]. This factor is a unit on R. For a
source monomial c*U^u*V^v*W^w*A^a*B^b*r^e*z^f, its exact contribution is

    c*X0^u*X1^v*X2^w*MB^b*(-CT)^a
      *d^(du-u-v-w)*(16q)^(da-a)*q^(2db-2b)*r^e*z^f.

Every exponent is nonnegative, checked directly for every source monomial.
`runs/T_rank3_circuit.manifest.json` stores all 44 circuits, their source hashes,
row labels, degree clearers and the precise matrix-variable order.

Define

    W(t) = det(C0+t*C1+...+t^43*C43).

Its degree is at most 129. At a geometric parameter point of this chart, the
following statements are equivalent:

1. A single root of P satisfies all 44 original rows with the forced offsets.
2. W is identically zero as a polynomial in t.
3. W(0)=W(1)=...=W(129)=0.

To prove the first equivalence, split the finite Artin cubic algebra into its
local factors. On the factor at a root alpha, the determinant of multiplication
by sum(t^i Ci) is the scalar polynomial sum(t^i ci(alpha)) raised to the length
of that local factor: its nonconstant local part is nilpotent. The full norm is
the product of these factors. A product of polynomials over the algebraically
closed field is identically zero exactly when one factor is identically zero.
Its coefficients are zero exactly when every original row is zero at the same
alpha, since the row clearers are units. This also proves the criterion on
nonreduced cubic fibres. The last equivalence is interpolation over Q with 130
distinct integer evaluation points.

Thus all 44 rows can be tested by an exact rank-three norm circuit. There is no
replacement of a common root by unrelated roots of separate norms. This lemma
does not assert that the 130 determinants have been expanded, nor that only
the two constant-bearing rows 4 and 7 suffice.

## Complements and numerical evidence

The following complements remain explicit: original D=0 parameter guards;
q=0; Lambda=0; and Res(P,Q)=0. The last includes parameters where Q vanishes on
another cubic sheet even though a candidate full solution has Q nonzero on its
own sheet. It cannot be dropped merely because an individual solution lies on
the forced-scalar chart. Prior full-T finiteness covers these complements;
their actual points still require determination.

The exact modular discovery driver `T_rank3_modular.py` evaluates all original
rows over every cubic extension factor for rational parameter pairs. Its
complete p=37 and p=41 censuses found no points on their stated rootwise
Q*L*pi_U chart. Those are finite-field CLAIMs only; they do not exclude
characteristic-zero points or omitted parameter charts.
