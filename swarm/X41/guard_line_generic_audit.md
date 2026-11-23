Last updated 2026-11-22 21:09 by X41 (Codex), independent assistant

# Theory audit of the proposed generic guard-line properness test

The route in `guard_line_structure.md` is logically valid with the
finite-cover and infinity requirements below. All four source and
function-field replays have since passed; their completed proof audit
and precise finiteness conclusion are in `guard_line_finiteness_audit.md`.
This note retains the general requirements used in that review.

If the necessary B-resultants have common gcd Q_r(A,z), then over
Q(z)[A] they generate the principal ideal(Q_r), up to a rational-function
unit. Therefore every component of the rank-drop locus dominating the
z-line lies over Q_r=0. Exceptional denominator, leading-coefficient and
z-content values have finite z projection; they may be separated in a
generic-finiteness proof but must be retained in an explicit container.
This uses the PID Q(z)[A], not an assertion that gcd-one polynomials
generate the unit ideal in Q[A,z].

For modular properness use the DVR R=Z[z]_(p). Its residue field is
F_p(z) and its fraction field is Q(z). Every polynomial in z whose
coefficients are not all divisible by p is a unit of R. Construct a
finite monic A cover, then a finite monic B cover, with all rational
coefficients p-integral and their required leading coefficients units
on the entire preceding finite algebra. The quotient by all necessary
relations remains finite even if it is not flat or reduced.

A kernel pivot must be a unit on this whole quotient, or its nonunit
branches must be separately covered. Once a single remaining offset
scalar is valid everywhere on the finite base, individually homogenize
the retained original offset equations. Check both the affine scalar
chart and the point at infinity over an algebraic closure of F_p(z).
The finite base times projective space is proper over Spec(R), so an
empty geometric special fibre forces an empty generic fibre. Arbitrary
affine modular emptiness is insufficient, as is absence only of
F_p(z)-rational points.

The conclusion needed for finite parameter projection is emptiness over
an algebraic closure of Q(z), not merely absence of Q(z)-rational points.
The properness argument gives this scheme-theoretic emptiness. Clearing
denominators from1 in the localized ideal then produces a nonzero
polynomial of z in the original ideal, so only finitely many z can remain.
This explains why the route can establish finiteness before displaying
that parameter polynomial explicitly.

Offset-zero solutions require their own source coverage or direct
constant-row exclusion; rank-drop minors alone do not address them.
If Q_r is identified as a cube of a linear polynomial, reduced support
can be used for a stated geometric-point projection argument after
checking that exact factorization. Quotient-ideal or module identities
must retain the nilpotent thickening or justify its removal separately.
