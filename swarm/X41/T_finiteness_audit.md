Last updated 2026-11-22 22:05 by X41 (Codex), independent assistant

# Independent audit of the full nonzero-offset T branch

The case table in `scaled_offset_T_finiteness.md` is supported by independent
exact replay and a sound finite/proper argument. On the original weighted
parameter chart

    z*r*(r+8)*(r+16)*(r-2)*(r-8) != 0,

the parameter projection of **actual normalized stage-11 incidences with
nonzero low-normal offset and T=0 is finite over Qbar**. This is not a proof
that all nonzero-offset rank drops satisfy T=0. It also does not enumerate the
remaining finite exceptional set or claim that all background/offset fibres
are finite. Formal referee grading remains separate from this audit.

The already checked pencil case and its repaired Rc boundary are recorded in
`T_pencil_audit.md`; that note is part of the dependency chain. The new checks
close its omitted Qc, Lambda and kernel-chart boundaries.

## Exact source and chart coverage

`check_T_boundaries_exact.py` independently replays the rational graph
subresultant, both graph-substitution identities, primitive z-content of Qc,
and irreducibility of its full-degree r=6 specialization. The latter two facts
prove Qc irreducible over Q[r,z]: a nonconstant r-only factor is excluded by
primitivity, and a positive-z-degree factor cannot lose degree on the attained
slice. The degree-19 slice is factored independently by Singular.

The same checker ties all fourteen alternative compact matrix rows back to
the previously audited original necessary rows. It verifies every compact
q-clearing identity and that the removed factors contain only the declared
parameter factors. It checks all fourteen alternative kernel pairings, both
actual two-row cross products, their contents, all four component resultants,
and the exact gcd chain. Both primitive directions agree with the directions
used in the source certificates up to a checked nonzero rational scalar.
The actual cross-product contents contain no background factor.

Thus a nonzero first cross product is a genuine rank-two chart. On a full
actual incidence, its kernel is exactly that line. Failure of the first chart
forces three parameter norms to vanish. Their only common curve factor is Qc;
outside Qc their common set is finite. Failure of both selected charts forces
four norms to vanish, and their gcd is 1. This includes the rank-one locus
and the rank-two points missed by both selected pairs. The conclusion is
finite parameter support, not an empty multivariate ideal.

This exact run took 1.01 seconds and 30 MB; its complete source hashes and
generated arithmetic are in `runs/check_T_boundaries_exact.json`.

## Whole finite-fibre checks

`check_T_boundary_fibres.py` uses an independently constructed monic triangular
modulus in Singular. It checks the single possible S-pair of that modulus and
uses its full standard-monomial basis, without factoring the modular base or
selecting finite-field rational points. Its direct substitutions use the
original shifted source rows 0,4,7, whose characteristic-zero provenance was
already independently checked in `check_T_source.py`.

| Boundary | Full algebra rank | Coefficient-unit checks | Rational coefficient checks | Seconds |
|---|---:|---:|---:|---:|
| Qc | 19 | 18 | 8680 | 1.807 |
| Lambda | 8 | 15 | 7998 | 1.607 |

Both runs stayed below 22 MB. The manifests are
`runs/check_T_boundary_fibre_Qc.json` and
`runs/check_T_boundary_fibre_Lambda.json`.

The replay checks the exact parameter specialization, monic cover, all required
parameter and coefficient units, every actual matrix entry, an original
two-row minor that is a unit, the stored direction, and the direct original
scalar substitutions. Every Euclidean quotient and unit remainder
normalization is checked. Both scalar gcds end at 1. The original row0 has
offset degree at most two and no constant term; after division by the nonzero
offset scalar its degree is at most one. Its actual degree-one coefficient is
a unit on the whole finite fibre, independently checked. This excludes the
projective scalar point at infinity.

In the Lambda case the replay verifies the RREF but uses only the actual
original two-row minor to lift a characteristic-zero kernel line. It does not
infer characteristic-zero vanishing of other matrix rows from modular zero
rows. Those additional equations can only shrink the necessary incidence.

The actual stored Lambda has z-leading coefficient -509607936, equal to
`-18*28311552`; it is a constant 65521-unit. The earlier prose value -18 omitted
this harmless rational normalization. The checker uses the actual source
coefficient. An initial Python parser/name issue was corrected before the
final runs; no failed attempt supplied mathematical evidence.

## Finite/proper lifting

For Qc use O = Z[r] localized at (65521,r-6). Its z-leading coefficient is a
unit in O, so the monic Qc cover is finite free of rank 19. The checked closed
fibre unit witnesses lift to units: multiplication has a finite O-cokernel
with zero closed fibre, and Nakayama kills that cokernel. In particular the
graph coefficient, subresultant common factor, old-U leading coefficient,
Lambda, all parameter guards and the actual alternative minor are units.
The exact graph identities define beta=-D/C in this finite cover. They cover
every generic old-U-zero point of the irreducible Qc curve.

For Lambda, its constant nonzero z-leading coefficient makes the z cover
finite free of rank four. The actual beta-quadratic leading coefficient is a
unit on its full closed fibre and hence on the finite local model. Its monic
quadratic gives a finite free cover of rank eight. This covers every generic
background on every Lambda component. There is no hidden beta-at-infinity
branch, and every Lambda component dominates the r line because Lambda has a
constant nonzero z-leading coefficient.

On either finite base, the original unit minor solves two necessary linear
equations as one scalar offset line. Individually homogenize row0 divided by
the scalar to degree one and original rows4,7 to degree three. The exact affine
gcd and the degree-one infinity unit make the entire projective closed fibre
empty. The resulting scheme is proper over O. A nonempty closed subset of
the spectrum of a local ring contains its closed point, so the proper image
must be empty. In particular there is no incidence over the generic Q(r)
point of these covers. No flatness of an incidence quotient, etaleness, or
irreducibility of the modular fibre is assumed.

## Old-U-unit sheets on Qc

The remaining valuation argument is valid. Localize Q[r,z] at the irreducible
Qc and complete this DVR to lift the idempotents of the cubic residue algebra.
Split into the block where old U is invertible and the block where it is
nilpotent modulo the maximal ideal. The exact norm data give old-U norm
valuation one and alternative-U norm valuation zero. The direction
proportionality identities then give a scalar a with norm valuation one on
the nilpotent block and zero on the other block.

Each raw scalar eliminant is homogeneous of degree six in the direction.
Therefore its norm on the nilpotent block has valuation at least six. If an
actual generic incidence existed on the old-U-unit block, each eliminant
would vanish at a geometric residue point of that block. Its multiplication
matrix would be singular modulo Qc, contributing at least one further norm
valuation. Both full eliminants would then have Qc valuation at least seven.

That is impossible by the already independently proved global coprimality of
E4,E7 in `T_pencil_audit.md`. Both raw resultants have the proved Qc^6 factor,
and Qc is coprime to the other removed factors. A seventh factor in both
would make Qc divide both E4 and E7. This gives a direct global contradiction
without relying on an extra claim that specialized factors stay coprime.
Completion introduces no separability requirement; norm multiplicativity
holds for every finite free commutative algebra.

## Conclusion and scope

The generic old-U-zero graph and old-U-unit blocks exhaust Qc. Excluded
denominator/minor intersections there are finite because their polynomials
are coprime to the irreducible Qc. The Lambda model similarly excludes generic
incidence on every Lambda component. Chevalley's theorem then makes the
remaining parameter images on these curves finite. The exact q=T=0 cubic
gives at most three scaled parameter pairs. Together with actual-cross chart
coverage and the repaired pencil case, these cases cover every nonzero-offset
T incidence on the stated original chart.

Finally `h^2*z=1, g=r*h` has at most two sign choices for each scaled pair, so
the corresponding physical parameter projection is finite. This last step
uses z nonzero. Full necessity of T=0, the zero-offset constructed family,
and the original parameter-guard lines are distinct dependencies and are not
proved by this audit.
