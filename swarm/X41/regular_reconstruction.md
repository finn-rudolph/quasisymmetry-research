Last updated 2026-11-22 18:14 by X41 (Codex), moving-family assistant

# A candidate reconstruction with only g denominators

Evidence: exact polynomial identities, replayed by the supplied scripts;
not yet referee-graded. These results concern a constructed subfamily.
Necessity of its low-normal formulas on every guard stratum is not asserted.

## The regular construction

Let F(h,g,X,Y), G(h,g,X,Y) be the cubic/quartic in
`runs/quadratic_elimination.json`, with X=a2,Y=a3. The background maps
a4,...,a7 from `runs/candidate_presentation.json` have denominators

    -384*g, -3840*g, -46080*g^2, -645120*g^2,

respectively. In particular the chosen a7 is the stage-11 background map;
when constructing stage-10 resonances this selects a section of its free
a7 coordinate rather than parametrizing arbitrary a7 at h=0.

There are explicit rational maps for all 22 normal coordinates, normalized
by v_s0=1, and for a4,...,a8, over

    Q[h,g,X,Y,b8,1/g].

Their complete numerators and denominators are in
`runs/candidate_regular.json` (127 KB). They impose the three candidate
low-normal formulas and use the tail coordinate

    a8 = Psi(g,X,Y) + h*b8.

Psi is given by its exact numerator and g-power denominator in that JSON.
All maps have only powers of g in their denominators. The final normal
maps have denominator at most g^7. Their dependence on b8 is exactly

    partial_b8 v_s7 = -4,     partial_b8 v_ni8 = 1/2,

with every other normal derivative zero. For h!=0 the a8/b8 change is
invertible. At h=0 it fixes the compatible background value a8=Psi and
parametrizes the normal tail (-8 e_s7+e_ni8). This is not an assertion
that arbitrary a8 extends to h=0 with bounded normalized kernel.

## Exact cancellation certificates

`candidate_maps.py` first reconstructs the high normal variables directly
from the stored triangular pivots, substituting the candidate backgrounds.
All four ratio guards disappear by ordinary polynomial gcd cancellation,
without using F=G=0. Only h and g remain in the denominators. Before
quotient corrections the h-orders are 1 for nr7, 2 for s6/ni7, 3 for nr8,
and 4 for s7/ni8; the lower normal maps already have g-only denominators.

`candidate_hcancel.py` then records exact identities

    N_original = h^k*N_corrected + A*F + B*G.

Small coefficient linear systems, at most four columns, find the needed
F/G multiples. They remove every h denominator except a single pole in
s7 and ni8. The latter pole is genuine if a8 remains a free fixed
coordinate: its h=0 residue is nonzero in the generic F0/G0 algebra.
`candidate_h0_poles.py` and `runs/candidate_hcancel_poles.json` give exact
nonzero graph remainders verifying this claim.

In s7 the remaining h=0 numerator has a8 coefficient exactly -4*g^7.
Choosing Psi to cancel this numerator at a8=Psi, and setting
a8=Psi+h*b8, removes its h denominator. A final nine-column coefficient
identity in (F0,G0) removes the corresponding representative-dependent
pole in ni8. `candidate_regularize.py` checks these substitutions and
identities exactly. This last construction is an equality modulo F,G;
it is not an unsupported specialization of a divided chart.

## Direct identities for the ORIGINAL matrix

`candidate_forward.py` reads the ORIGINAL 87-row J11 JSON, substitutes
the regular background and normal maps, and calculates every row exactly.
Every resulting forward row is a polynomial in (h,g,X,Y); every g
denominator cancels, and every b8 coefficient vanishes identically.
Only 30 rows are nonzero polynomials before imposing F,G.

`candidate_forward_reduce.py` uses the fixed leading coefficients

    coeff_(X^2 Y)(F)=-24576,     coeff_(X^4)(G)=614400*g^2

to compute explicit polynomial identities, one for EVERY original row:

    g^2*(J*v)_row = A_row*F + B_row*G + S_row*H_row.

Here A_row is at most linear in X,Y, B_row is independent of X,Y,
and S_row is a nonzero rational constant times a power of g when H_row
is nonzero. Exactly two H_row are nonzero: the rows originally labelled
D[0,0,7] and D[6,0,1]. Call their primitive representatives H1_new,H2_new.
They each have 272 terms. All identities and both polynomials are in
`runs/candidate_forward_reduce.json` (51 KB).

Consequences on the ENTIRE chart g!=0:

1. Every F=G=0 point constructs an actual normalized stage-10 resonance,
   with the chosen a7 section, because all rows through stage 10 have
   H_row=0. This includes h=0 and the four old ratio guards. No finite
   field sampling or saturation argument is needed for this sufficiency.
2. Every F=G=H1_new=H2_new=0 point constructs an actual normalized
   stage-11 resonance under the regular maps. This statement also needs
   only g!=0, with no h, ratio, 6h+g or graph-coordinate exclusion.

The finite-flat degree-nine theorem for F/G on g*(6h+g)*(2h-g)!=0 now
constructs a degree-nine family of actual stage-10 resonances on that
whole chart, including h=0 and ratios -8,-16,8. It does not assert
exhaustion of the original resonance scheme. The line g=2h remains in
the regular formulas, but its resultant drops to degree eight and the
earlier rank-nine finite-flat theorem does not apply there.

The direct forward substitution took 2.68 seconds and 53 MB. Its exact
row reduction took 0.22 seconds. No Groebner basis was computed.

## Why the old stage-11 h=0 component is spurious

The original conditional H1_old,H2_old from the divided chart must not
be specialized at h=0 without correction. `candidate_compare.py` gives
the following exact identities for BOTH selected residuals:

    g^2*H_old = A*F + B*G + (h^2*g^2/960)*H_new.

Their full A,B multipliers are stored in `runs/candidate_compare.json`.
Consequently, after imposing F=G=0 and inverting g, the old equation is
h^2*H_new/960=0. The old equations therefore vanish on all of F0=G0=0
at h=0, even though the genuine original-forward constraints need not
vanish there. This is a hidden factor in the quotient algebra, rather
than a visible polynomial content factor.

The new H1/H2 have nonzero h=0 restrictions with 36 terms each. An
independent exact graph check gives

    gcd(P0, remainder(H1_new), remainder(H2_new)) = g,

in Q[g,X], using the exact a3 graph formulas and pseudo-reduction
certificates. Hence there is no generic h=0 curve in this constructed
family on the graph chart. This does not classify isolated g values or
the graph-degenerate fibres; those are being checked separately by the
structural assistant. The prior finite-field census tested geometric
solvability, not just rational background points.

## Scope and retained files

All maps and certificates above are under `runs/`: `candidate_maps.json`,
`candidate_hcancel.json`, `candidate_regular.json`, `candidate_forward.json`,
`candidate_forward_reduce.json`, and `candidate_compare.json`; matching
`.txt` logs are retained. The reproducible scripts have matching names,
except `candidate_regularize.py` produces `candidate_regular.json`.

The construction extends a sufficient family through guards; it does
not prove global necessity of the three low-normal formulas. The
coordinate pole in a8/h describes possible escape of normalized normal
directions under parameter limits, not existence of a nonlinear
nonsymmetric branch. The full Gamma11 classification remains the parent
lane's active task.
