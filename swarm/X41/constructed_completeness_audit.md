Last updated 2026-11-22 23:37 by X41 (Codex), independent assistant

# Independent audit of the constructed count mechanism

The finite-O and length-accounting argument in `constructed_norm_completeness.md` is sound, and ALL its arithmetic gates have now passed independent replay. The constructed family has exactly806 reduced parameter sign-orbits, hence1,612 distinct parameter pairs over Qbar. Scope is the constructed family, not all normalized stage11 incidence.

## Exact source, Newton faces, and boundary support

The source equations are independently checked in `constructed_norm_audit.md`. `check_constructed_boundary.py` reconstructs the exact support of each primitive equation and the union polygon directly from its integer coefficients. It checks all seven unshifted exposed-face polynomials against the retained certificate, all individual face endpoint coefficients modulo65521, and an actual p-unit source coefficient at every union-polygon vertex. Fresh Singular gcd computations verify both exact and modular face gcds. Every edge normal with at least one positive coordinate has modular gcd1.

Full, unnormalized axis restrictions are computed separately. Their exact gcds are `(z+1)^2` at r=0, `(r^2-4r+2)^3` at z=0, and1 at r=-6 and r=2. No torus-monomial factor is dropped in these restriction tests. In particular(0,0) is excluded, and the whole generic boundary support is exactly the three stated points. Evidence: `runs/check_constructed_boundary.json`, PASS; the explicit altered-initial-coefficient test in `runs/check_constructed_boundary_fault.txt` is rejected.

The Newton argument covers all valuation directions, not only listed rational rays. An exposed union vertex gives an actual source polynomial with a unique least-valuation term and p-unit coefficient, which cannot vanish. On an exposed union edge, each source's actual initial form is the checked polynomial times a torus monomial. The endpoint-unit checks ensure that coefficient valuations do not alter its minimum. The five relevant edge gcds exclude a common residue-torus zero. Thus every geometric generic coordinate r,z is p-integral. Shifted Newton polygons are unnecessary for this unlocalized model.

## Native exact boundary-length witnesses

`check_constructed_boundary_jets.py` uses native Python integer arithmetic, independently of FLINT row reduction. It recomputes every truncated source image and every ideal-generator multiple. For the quadratic branch it uses the closed binomial identity r=2+s, s^2=2+u, rather than the producer's recurrence. Every retained kernel vector is converted to a common integer denominator. Independence follows from the identity submatrix on its distinct free coordinates.

At(0,-1), all156 generator-multiple rows pair to zero with10 independent functionals. On the whole quadratic pair z=0, r^2-4r+2=0, all420 rows pair to zero with12 independent functionals. This checks6,600 exact integer pairings and gives the lower bound22 for generic boundary length. No claim of rank equality or jet-length stabilization is needed. Evidence: `runs/check_constructed_boundary_jets.json`, PASS in0.76seconds/56MB. A deliberately changed kernel coordinate is rejected in `runs/check_constructed_boundary_jets_fault.txt`.

## Finite-O and count logic

Generic finiteness follows from the previously proved finite constructed support on the open chart and the just-checked finite boundary restrictions. The finite Q-algebra may have nilpotents: the characteristic polynomials of coordinate multiplication include their Artin multiplicities. Since all their roots are p-integral under every p-adic embedding, their rational coefficients lie in Z_(p). Cayley-Hamilton makes the image of the norm algebra in its generic algebra finite over Z_(p).

The kernel of localization is a finitely generated ideal in the Noetherian source algebra, hence is killed by one common p-power. If the whole closed algebra is finite-dimensional, its quotients modulo p^N are finite over Z_(p); the localization kernel is therefore also finite. This proves finiteness of the complete algebra, including vertical torsion, once the whole modular source gate is supplied. No guard inverse is assumed integral.

The generic norm algebra then has length at most828. The independently constructed806 distinct interior sign-orbits contribute at least806, and the disjoint boundary quotients contribute at least22. Equality forces exactly806 reduced interior parameter points, and the two choices h^2=1/z give exactly1,612 constructed parameter pairs. This count says nothing about the separately finite nonzero-offset branches of full Gamma11.

## Completed whole modular source gate

The structural assistant's exact transformation certificate completed in445seconds/1.91GB and retained41 compressed source-combination columns. `replay_constructed_norm_basis.py` then independently checked the literal modular source coefficients against the ten exact primitive integer norm equations. In a fresh Singular process it checked source-to-basis reduction and ALL820 Buchberger pairs. Native Python independently computed the828-element monomial staircase from the actual leading monomials.

Each of the41 returned basis polynomials was then separately replayed in a fresh process as an explicit combination of the ORIGINAL ten sources. Every source identity and its coefficient-fault rejection passed. Thus both ideal inclusions are verified, and the entire source algebra over F_65521 has dimension828. This is not merely a known806-point quotient. The fresh replay uses no Groebner-basis computation.

Evidence: `runs/replay_constructed_norm_basis_p65521.json`, `passed=true`, all41 reverse columns, native dimension828; forward/S-pair check27.78seconds, reverse columns12.37seconds total, maximum27.5MB. Its manifest lists every bounded source, transformation, input, and log artifact. Harmless redefinitions of the arithmetic-emitter scratch numbers appear in column logs; all algebraic checks and the shared fatal-log scanner pass. This closes the last gate of the count proof above.
