Last updated 2026-11-22 20:02 by X41 (Codex), independent assistant

# Independent exceptional-line certificate audit

Evidence: exact certificates replayed with Singular independently of the
FLINT generator, with the logical audit below; unrefereed. All runs finished.
No Groebner basis was computed. No registered driver or helper was edited.

## 1. Results and retained scope

The certificates in `gamma_minus6.md`, `guard_ratio2.md` and `guard_hzero.md`
passed independent polynomial-arithmetic replay. They establish emptiness
of the specified conditional/regular-map stage-11 family on g=-6h, g=2h,
and h=0, respectively, with g!=0. The h=0 check uses the NEW original-forward
remainders from `candidate_forward_reduce.json`, not the legacy core.
These certificates do not prove that every normalized original-J resonance
belongs to the specified family.

| case | independently checked necessary norm target | elapsed | peak Singular RSS |
|---|---|---:|---:|
| g=-6h, h!=0 | Q8(z)^6 | 111.2 s | 35.2 MB |
| g=2h, h!=0 | z*Q14(z)^4 | 90.7 s | 42.0 MB |
| h=0, g!=0, new forward H | z*Q15(z)^6 | 147.4 s | 45.8 MB |

Replayer: `check_exceptional_lines.py`. For each case it checks:

- the stored F/G coefficient decomposition and graph relation;
- exact polynomial membership of the resultant eliminant in (F,G);
- graph resultants, both necessary norm resultants, their division by the
  target polynomial, and the global rational Bezout identity;
- every stored coefficient-unit inverse, including its unreduced Bezout
  identity against the finite-algebra modulus;
- normalization and remainder identities for P,N1,N2, and the combination
  yielding (A-A0)^2;
- the vertical substitutions, their three-polynomial unit identity, an
  explicit divided difference S-1=(A-A0)*R, and the nilpotent unit identity;
- rejection of an intentionally corrupted final identity.

Every operation is addition, multiplication, exact resultant, or reduction
by a known single monic polynomial. Marking that one-polynomial ideal as a
standard basis does not invoke a Groebner computation. All calculations
are over Q; no modular inference or sampled-root argument is used.

## 2. Source and gcd-divisibility supplement

`check_exceptional_sources.py` independently reconstructs the weighted
source polynomials using rational coefficient dictionaries and replays the
resulting identities in Singular. It checks all four source polynomials
on all three lines. On h=0 the two H sources are explicitly the new
`candidate_forward_reduce.json` remainders of weight sixteen.

It also checks the other directions in the stated finite-algebra gcd
identities: both input polynomials of the first pair vanish at A0, and
P,N1,N2 and their A derivatives vanish at A0. Since A-A0 is monic, these
checks prove divisibility by A-A0 and (A-A0)^2 even over a coefficient
algebra with zero divisors. Together with the main Bezout replay, they
verify the claimed principal ideal equalities, without assuming that
Q8,Q14,Q15 are irreducible.

Finally, all 87 stored original-forward row reduction identities are
checked symbolically against `candidate_forward.json`, with source hashes
matched. Exactly two remainders are nonzero; each multiplier is a nonzero
rational scalar times a power of g. Both old/new comparison identities
from `candidate_compare.json` are verified:

    g^2*H_old = A_F*F+A_G*G+(h^2*g^2/960)*H_new.

The legacy h=0 identities H_old=+/-g^2*(16*a2-9*g)*F are also checked.
Thus the apparent disappearance of the old stage-11 constraints on h=0
is independently confirmed. This supplement took 12.84 seconds and passed.

This audit checks the polynomial forward-row reduction certificates; it
does not reimplement the original Jacobian exporter or repeat the construction
of every regular forward-map coordinate from the original J11 data.
Those remain the upstream reconstruction identities cited by the lane.

## 3. Logical audit

For g=-6h, every genuine common zero satisfies P=n1=n2=0 through polynomial
identities that never divide by the graph coefficient b. The checked norm
Bezout identity then forces Q8=0. For g=2h and h=0, the analogous identities
never divide by U; the norm targets force Q14=0 or Q15=0 because z is a unit.
No graph-degenerate component is discarded.

In each finite coefficient algebra, the verified combination gives
q^2 in the four-core ideal, where q=A-A0. The vertical unit identity supplies
an element S of that ideal, and the checked divided-difference identity
is S=1+qR. The identity

    1=S*(1-qR)+q^2*R^2

therefore proves that the whole fibre ideal is unit. This is valid in a
possibly nonreduced coefficient algebra. It is stronger than merely testing
the reduced roots of Q. Combined with the norm obstruction, it excludes
every point on each stated punctured line. The proof has no logical gap.

The ratio-two finite-flat proof is also valid. Its quadratic F has constant
unit leading B coefficient, and the determinant of multiplication by G
on k[A,B]/(F) is a nonzero rational unit times the stated degree-eight
resultant. Smith normal form gives fibre length eight. The same reasoning
gives length nine for h=0. Finiteness and constant fibre/generic rank over
the indicated domain imply local freeness by the stated Nakayama argument.
No conclusion relies on a graph coordinate being invertible at an exceptional
fibre.

## 4. What follows for the constructed family

On h*g!=0, the old and new H constraints are equivalent modulo F,G because
h^2/960 is a unit. The Macaulay finite-container theorem applies to the
old polynomial core on r(r-2)!=0, so it bounds the corresponding constructed
family there. The ratio-two certificate treats the omitted r=2 line, and
the NEW h=0 certificate treats the missing h chart. Thus, together with the
regular-map reconstruction theorem, these results support finiteness of
the constructed family's stage-11 parameter projection on the whole g!=0
plane. They do not imply finiteness of the full normalized incidence until
necessity of the proposed low-normal formulas is established.

One must not instead apply this conclusion to the legacy four-core ideal
on the whole g!=0 plane: that ideal has the spurious h=0 component described
above. Torsion-freeness of the ambient F/G algebra cannot cancel h^2 from
an additional imposed equation.

## 5. Reproduction and artifacts

Run sequentially through the lane wrapper:

    SW_TIMEOUT=660 swarm/sw run X41 swarm/X41/check_exceptional_lines.py --ratio -6 --seconds 600
    SW_TIMEOUT=660 swarm/sw run X41 swarm/X41/check_exceptional_lines.py --ratio 2 --seconds 600
    SW_TIMEOUT=660 swarm/sw run X41 swarm/X41/check_exceptional_lines.py --hzero-original --seconds 600
    SW_TIMEOUT=120 swarm/sw run X41 swarm/X41/check_exceptional_sources.py

The main transcripts and manifests are `runs/check_gamma_minus6.txt/.json`,
`runs/check_gamma_ratio2.txt/.json`, and
`runs/check_gamma_hzero_original.txt/.json`. Each has a `.solver.txt`,
generated `.sing` program and bounded `.arithinputNNN.sing` pieces. The
source supplement uses the `runs/check_exceptional_sources` prefix.
Manifests retain exact source and generated-artifact hashes. The h=0 source
manifest's four shards and concatenated JSON hash were validated before use.
No individual retained artifact exceeds 1.8 MB.

The process monitor rejected errors or resource limits even when Singular
continued to print a completion marker. The actual successful replays stayed
well below the 200 MB RSS guard. Input emission strips unsupported leading
unary plus signs and constructs very long integers using number(10)^k,
avoiding machine-integer overflow. No failure from an earlier input-format
iteration was treated as a mathematical result.
