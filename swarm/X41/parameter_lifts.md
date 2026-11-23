Last updated 2026-11-22 21:01 by X41 (Codex)

# A modular presentation and at least 1,612 characteristic-zero resonances

Evidence: exact finite-field calculations, coefficient-integrality checks, and
the characteristic-zero argument below. Independent Singular replay at BOTH
primes passed; see `modular_lifts_audit.md`. This is a lower bound for the full normalized first-order failure set,
not an assertion that its total cardinality is 1,612, and not a reality claim.

## The returned parameter algebra

`modular_plane_audit.md` independently checks that the returned 56 parameter
polynomials at each of 65521 and 65519 form a Groebner basis of their generated
ideal, with quotient length 1,612. The three remaining returned polynomials give
graphs for a2, a3 and the guard inverse. Every original input polynomial vanishes
in this returned algebra. The reverse ideal inclusion has not been certified.

The sign action is (h,g,a2,a3) -> (-h,-g,-a2,-a3). Of the 1,612 standard
parameter monomials, exactly 806 have even parity. Multiplication by t=g^2
preserves their span. `modular_parameter_rur.py` constructs this multiplication
matrix by ordinary polynomial division, with no new Groebner calculation. Its
Krylov basis 1,t,...,t^805 is nonsingular. One linear solve gives a monic
polynomial P of degree806 and a polynomial W with hg=W(t). Put H=W/t modulo P;
P has nonzero constant term, so this division is valid.

All coefficients of P,W,H are stored in the two small files
`runs/modular_parameter_rur_p65521.json` and
`runs/modular_parameter_rur_p65519.json`. The exact presentation is

    A_returned = Fp[t,g]/(P(t), g^2-t),    h=H(t)*g.

This presentation is checked without trusting the Krylov solve: substitute
h=H(t)g and g^2=t into each of the 56 parameter polynomials. Every remainder
vanishes. This gives a homomorphism from the returned parameter algebra to the
displayed algebra; it is surjective because its image contains g and t=g^2.
Both algebras have dimension1,612, so the map is an isomorphism. A planted
constant-one equation is rejected.

P is squarefree and P(0)!=0 at both primes. Consequently the displayed algebra
is reduced: adjoining g with g^2=t is etale, since2g is invertible. Thus there
are exactly1,612 distinct geometric parameter points in the returned algebra,
forming806 sign pairs. The irreducible factor degrees of P are:

| p | factor degrees |
|---|---|
| 65521 | 1,38,109,188,188,282 |
| 65519 | 1,3,4,9,60,295,434 |

These finite-field decompositions do not assert irreducibility or a particular
Galois group over Q.

## Nonsingularity of the original-forward core

Take the four rational polynomials F,G,H1new,H2new in
`runs/candidate_forward_reduce.json`. They are the actual original-J forward
core from `regular_reconstruction.md`, with only g inverted. The strict
characteristic-zero input is `cluster/inputs/regular11_p0.ms`; the modular inputs
are its coefficientwise reductions. `modular_parameter_lifts.py` checks that
every rational coefficient denominator is a p-unit and that these reductions
agree exactly, rather than only comparing polynomial supports.

The graph polynomials for a2,a3 and the parameter RUR express all four
coordinates (a2,a3,h,g) as g times polynomials in t. Substitution into the four
core equations gives zero. The same substitution into their4x4 Jacobian gives

    det(d(F,G,H1new,H2new)/d(a2,a3,h,g)) = g*J(t).

For each prime, a complete Bezout identity J(t)*B(t)+P(t)*C(t)=1 is stored in
`runs/modular_parameter_lifts_p<prime>.json`, together with all16 Jacobian entries,
the four coordinate maps, source hashes and the coefficient-integrality audit.
Since g is a unit, the Jacobian is invertible at all1,612 geometric points.
This checks every point simultaneously; it is not a random-point test.

## Characteristic-zero lower bound

Fix either prime and one geometric point of the returned algebra. It is defined
over a finite extension k/Fp. Lift k to the residue field of a finite unramified
extension K/Qp. The source coefficients lie in Z_(p), and the Jacobian
determinant at this point is a unit. Multivariate Hensel's lemma therefore gives
a unique lift of the four coordinates in the valuation ring of K satisfying
the four rational core equations and reducing to this point.

The lifted coordinates are algebraic over Q. Indeed their Jacobian determinant
is nonzero. The four equations therefore make the module of relative Kahler
differentials of their coordinate field over Q zero. In characteristic zero,
the transcendence degree is zero. Equivalently the point is isolated on the
four-equation Q-scheme and has a number-field residue field.

Different returned parameter points have different reductions in (h,g). Their
lifts consequently have distinct parameter pairs. Choose an algebraic closure
of Q inside an algebraic closure of Qp to regard all these algebraic lifts in
one Qbar. There are at least1,612 distinct parameter pairs over Qbar satisfying
the four core equations. The g coordinate remains nonzero. The globally
regular maps in `regular_reconstruction.md` construct an original normalized
J11 kernel at each pair. Hence

    # Gamma11(Qbar) >= 1612.

The constructed subfamily is independently known to have finite parameter
projection. No missing reverse ideal inclusion is needed for this lower bound:
the checked direction says every returned point satisfies the source equations.
The total degree of the characteristic-zero constructed locus could still be
larger, and additional components of the full normalized incidence have not
been ruled out. This argument does not prove that any lifted point is real or
satisfies the elliptic inequality.

## The full incidence near each lift

`modular_parameter_chart.py` evaluates the original scaled parameter guard and
the exact K from `scaled_offset_necessity.md` in each degree806 algebra. Both
are units at both primes, with full polynomial Bezout witnesses in
`runs/modular_parameter_chart_p<prime>.json`. Thus all1,612 lifts stay on the
original guard and on K!=0. These extra chart evaluations passed independent
Singular replay at both primes (`modular_chart_audit.md`); the lower-bound
theorem above does not depend on them.

The three exact linear-offset identities in that necessity theorem force the
low-normal formulas on this open set, including the former C=0 chart. All
remaining normal and background pivots are parameter units on the original
guard. Consequently, in a neighborhood of each lifted background, the FULL
normalized incidence agrees with the constructed four-core incidence, after
restoring the free top background coordinate a8. The four-core Jacobian is
invertible, so its parameter/background point is reduced and isolated; with
a8 restored the local incidence is a smooth affine-line germ.

This is a local statement in the full incidence. It does not rule out another
background over the same parameter pair, and therefore does not by itself say
that the parameter pair is isolated in the projection of every possible full
component. Nor is it a nonlinear-jet exclusion: a separate higher-order
obstruction is required, as at the previously checked37-adic point.

## Reproduction and cost

Run `modular_parameter_rur.py --prime p` and
`modular_parameter_lifts.py --prime p` through `swarm/sw run X41`, with p equal to
65521 and65519. The RUR computation takes about6--7seconds and91MB; the core and
Jacobian audit takes about3seconds and38MB. Logs are the corresponding `.txt`
files under `runs/`. All arithmetic is finite-field polynomial arithmetic or
finite-dimensional linear algebra; no new Groebner basis is computed.
