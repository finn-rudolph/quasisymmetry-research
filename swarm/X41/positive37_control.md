Last updated 2026-11-22 17:07 by X41 (Codex), moving-family assistant

# A simple conditional stage-11 point at 37

## Exact arithmetic control

The strictly written stage-10 and ALL13 stage-11 inputs at (h,g)=(1,19)
over F_37 give dimensions 9 and 1, respectively. The latter basis is
(a2+24,a3+4,zinv+24), hence (a2,a3)=(13,33).
These solver outputs are CLAIMs until independently checked; direct arithmetic
checks below are independent of the solver. The two solver calls used less
than 34 MB and together took 0.04 seconds.

The exact script `positive37_control.py` reconstructs

    (h,g,a2,a3,a4,a5,a6,a7,a8)=(1,19,13,33,29,19,14,7,0)

and a normalized original-J kernel vector with s0=1. Its complete vector is
in `runs/positive37_control.json`. All 87 rows of the ORIGINAL stage-11
matrix vanish. Independent scalar modular Gaussian elimination gives rank
21 of 22, and rank 21 after removing the s0 column. The stage-10 part has
rank 18 on its 19 active columns and rank 18 without s0. The coefficient
audit checked all 66,456 original-J coefficients: none has denominator
divisible by 37.

Let F and G be the cubic and quartic from `runs/quadratic_elimination.json`,
and let H1,H2 be the original conditional residuals labelled D[0,0,7] and
D[6,0,1] in `runs/candidate_presentation.json`. The Jacobian of
(F,G,H1,H2), in variable order (a2,a3,h,g), is

    [10 28 19 31]
    [ 3 12 32 32]
    [17  9 10 27]
    [29 19 13 25]

and has determinant 14 modulo 37. All thirteen distinct conditional
residuals vanish at the point, and their 13-by-4 Jacobian has rank four.
The original guard D evaluates to 20. Additional values are 6h+g=25,
2h-g=20, U=26, V=30, E41=6 and Res_a2(P,U)=25. Thus all chart denominators
used for this point are units modulo 37, apart from rational constants
discussed below.

The independently generated necessity certificates give C=30,E=19 and
K=23 at this seed, with no coefficient denominators divisible by 37 in
E or K. Therefore the lifted point lies in both the C*E and C*K charts
where the structure assistant's exact certificates force all three
low-normal formulas. On these charts the full normalized incidence agrees
locally with the conditional model. This strengthens the isolation claim
to this local branch of the full incidence, after fixing free a8; it says
nothing about other branches over the same parameter pair.

The stage-10 nonic specializes, up to nonzero scalar, to

    (a2+24)*(a2^8+24*a2^7+13*a2^6+20*a2^5+4*a2^4
             +3*a2^3+3*a2^2+12*a2+13).

Both factors occur once and the degree-eight factor is irreducible over
F_37 by FLINT factorization. Thus eight stage-10 points are defined over
F_(37^8), while the rational stage-10 point survives stage 11. This
extension-field statement also uses the unit graph resultant at this
parameter point, so the nonic parametrizes all nine points.

## Lifting argument and its precise dependencies

The four polynomials F,G,H1,H2 have integral coefficients at 37, and their
Jacobian determinant is a unit. Multivariate Hensel's lemma therefore gives
a unique solution in Z_37^4 reducing to (13,33,1,19). Every listed parameter
and graph guard remains a unit at that lift.

To conclude that this lift satisfies the full original normalized
incidence, the following exact rational identities are needed:

1. The conditional low-normal formulas and the a4,a5,a6,a7 pivots transform
   the reduced original system to the conditional residuals, as recorded
   by `candidate_presentation.py` and its JSON.
2. The identities a*G-e*F=U*a3+V and Res_a3(F,G)=2654208*g^2*P give
   a3=-V/U and P=0 on this chart.
3. The certificates in `runs/graph_stage11.json` show that every remaining
   stage-11 row other than H1,H2 vanishes when P=0 and U is invertible:
   their stored pseudo-remainders are exactly zero. Their scalar
   denominators are nonzero on the recorded parameter chart.
4. The high-normal pivots reconstruct the original normalized kernel.

These are rational identities, interpreted in the FIELD Q_37. One reduced
stage-10 row T[3,3,0] has coefficients with denominators divisible by 37.
Consequently the reduced integral model cannot simply be specialized
modulo 37 and asserted equivalent to the original one. This does not
invalidate the characteristic-zero lifting argument: rational nonzero
constants, including 37, are invertible in Q_37, and identities of exact
zeros remain valid there. The direct original-J mod-37 check above provides
an additional control rather than assuming integral equivalence.

Subject to exact verification of the cited rational identities, the lift
is an isolated point of the four-equation conditional incidence. Its
coordinates are algebraic over Q: the invertible four-by-four Jacobian
makes the local zero set zero-dimensional. Hence it supplies a point over
Qbar in the normalized stage-11 failure set on the old guarded chart.
This establishes nonemptiness, not the full parameter set, its global
finiteness, a real point, or necessity of the low-normal formulas on every
background. The free a8 coordinate has been fixed to zero in the control.

Evidence files: `runs/candidate37_solve.json`,
`runs/positive37_control.json`, `runs/positive37_control.txt`, and the
reproducible script `positive37_control.py`. The all-parameter problem
continues in the parent lane.
