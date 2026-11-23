Last updated 2026-11-22 21:33 by X41 (Codex), independent assistant

# Independent all-parameter zero-offset exclusion

All four certificates pass an independent Singular arithmetic replay. Together
with the finite-model argument below, they exclude every original normalized
stage-11 solution having all line-specific offsets zero on
`g/h = -16,-8,2,8`, with `h != 0`. Nonzero-offset solutions remain a separate
question. The normalization is `v_s0=1`; this statement does not concern every
kernel direction of the full Jacobian.

The checker is `check_guard_zero_finite.py`. The individual manifests are
`runs/check_guard_zero_finite_<line>.json`, with exact source hashes and generated
Singular inputs; their combined log is `runs/check_guard_zero_finite.txt`.
The checker does not call a standard-basis computation.

| Ratio | Parameter cover degree | A-cover degree | B-cover degree | Unit witnesses | Rational coefficient checks | Seconds |
|---|---:|---:|---:|---:|---:|---:|
| -16 | 116 | 9 | 2 | 14 | 893 | 0.403 |
| -8 | 116 | 9 | 2 | 14 | 926 | 0.403 |
| 2 | 111 | 8 | 2 | 13 | 898 | 0.302 |
| 8 | 116 | 9 | 2 | 14 | 983 | 0.402 |

Peak child RSS was below 25 MB. Two Euclidean chains are checked on each line:
the A-coordinate chain and the B-coordinate chain. The first eight original
constant source rows then give the final unit combination. Every coefficient
unit witness is checked as an unreduced Bezout polynomial identity, and every
final parameter-intersection identity is also checked without reduction.

## Source and arithmetic coverage

The earlier independent original-row check
`runs/check_guard_zero_offsets.json` ties every retained zero-offset equation
to the corresponding constant part of an original weighted guard-line row,
allowing only a nonzero rational scalar and a power of `z`. It also verifies
the necessary B-resultants. The new replay checks the exact hashes of that
already-audited source chain before proceeding.

Over Q it recomputes the A-resultant of the actual necessary plane equations
and their recorded integer combination. It checks the stored raw resultant,
the monic normalization, removal of powers of `z`, and the monic squarefree
parameter polynomial W. It checks that W and every retained rational source
polynomial have denominators prime to 65521. Therefore the asserted finite
parameter cover has a valid model over O = Z_(65521).

Over F_65521 it checks the reduction of W, all coefficient-unit Bezout
identities, each source plane polynomial, every step and unit normalization
of the A and B Euclidean chains, both resulting linear coordinate equations,
and the exact B-degree before and after reduction. The final source residues
are recomputed from the actual original constant rows. The stored repeated
extended-gcd identities end at 1 and therefore exhibit a unit in the original
source ideal on the finite cover. No residue that is a nonunit is inverted.

## Finite-model argument

Every possible characteristic-zero zero-offset solution has `z=h^-2 != 0`
and satisfies W(z)=0, by the exact source resultants just checked. The ring
`S=O[z]/(W)` is finite free because W is monic. The reduction of `z` is a unit
on all of S modulo p, as its explicit Bezout witness shows.

The leading A-coefficient of the first necessary plane equation is a unit
modulo p on all of S. Multiplication by that coefficient has finite O-cokernel;
its cokernel modulo p is zero, so Nakayama makes the cokernel zero. The
coefficient is therefore a unit in S. Dividing by it makes the plane equation
monic in A. Consequently the quotient C_A by all necessary plane equations is
finite over O. Its entire special fibre, without an irreducibility assumption
on W, is `F_p[z]/(W)` with `A=A0`, by the checked unit Euclidean chain.

The leading B-coefficient of the chosen original source equation similarly
has a unit image in this special fibre. Since C_A is finite over O, the same
cokernel argument lifts that coefficient to a unit in C_A. Its original
B-degree is preserved. Thus adjoining B subject to this original equation
produces a finite O-algebra. Quotienting further by the remaining original
source equations remains finite. The checked B-coordinate chain and final
Bezout identities make this last quotient zero modulo p. Nakayama then makes
it zero over O, and hence over Q.

This argument uses neither flatness of the intermediate quotients nor
irreducibility or squarefreeness of W modulo p. It does require the checked
monic finite-cover and full-degree unit hypotheses; a modular unit ideal by
itself would not prove the characteristic-zero statement. I find no gap in
`guard_zero_finite.md` under these verified hypotheses. Formal referee grading
remains separate from this independent replay.
