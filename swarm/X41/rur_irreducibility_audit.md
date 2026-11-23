Last updated 2026-11-22 23:13 by X41 (Codex), independent assistant

# Irreducibility of the explicit degree806 polynomial

`check_rur_irreducibility.py` independently checks the polynomial in `runs/rur_candidate_P.json.gz` against `runs/rur_P_irreducibility.json.gz`. It verifies primitive integer content and degree806, preserved degree and squarefreeness at primes101,103,107,109, every retained modular factor product, and irreducibility of every factor by a fresh Singular factorization. Native Python integer bitsets independently compute all subset sums of the factor degrees and their intersection.

The intersection is exactly {0,806}. Every nontrivial rational factor would, by Gauss's lemma and preserved leading degree at each prime, have a degree in all these subset-sum sets. Therefore the explicit degree806 polynomial is irreducible over Q. The argument does not depend on coefficient reconstruction or source membership being correct.

The exact replay passed in0.30 seconds using24MB; a coefficient fault is rejected. Evidence: `runs/check_rur_irreducibility.json` and its named Singular input/output. This result alone does not establish that its roots are resonance points, does not identify the coordinate functions, and does not prove a total count or completeness of any resonance locus.
