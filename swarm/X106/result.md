# X106 · Stored certificate replays

**Working report.** The scope is the individual frozen-checker claims in D1. The data on branch X106 are internally checked to the extent specified below. A generator run, a source hash match and a successful Lean proof build are distinct results. The register gives each data module's output SHA-256 and generator command. The module header gives its source SHA-256 values.

## N = 0

`QS.NZeroC3D{135,123}N{161,203,560}Accept` in `lean/QS/Statements/` names six concrete certificates. M160's `n0/state_minors9.json` gives the selection. `lean/gen/stored_c3.py` reconstructs all nine source rows and the five corrections from the universal row hashes and `lifts9.json`. It compares each selected dense matrix, including its modular determinant, to the hash recorded by M173. `QS.Cert.Macaulay.rows` in `lean/QS/Defs/CertMacaulay.lean` uses ordered monomials of exact weight as columns and shifted primitive generators as rows. Each stored rectangular row list is separately equated to this construction. The public proposition also checks homogeneity, both dimensions, the selection length, the frozen minor head and all segments, including the last. Degree is at most 11 and weights are positive, so no monomial digit overflows. An absent column index is out of range; the row equalities and homogeneity refer to the actual weights and generators. The slot expansion of a checkpoint is checked by exact list equality in form 8a.

Both directions at orders 161 and 203 passed including the explicit row tie. The order-560 tie for 135 passed locally in 408 seconds. Its full acceptance proof exceeded the 4 GiB share. Both order-560 acceptances passed in cluster job 32549735 at f9956642. The 135 and 123 builds took 7m36s and 7m00s, respectively, and each used 6.9 GB in its largest Lean process.

`QS.NZeroC2LiftsAccept` proves all five `lifts9.json` boundary syzygies as polynomial identities at indeterminate g. `QS.NZeroC7AxisAccept` checks the nine first-h remainders using exactly the normalized tangent printed in `n0/verify9.txt`. `QS.NZeroC8Res123Accept` checks the second closed-fibre X89 resultant, with all 25 grid points. These passed locally. M177 already supplies the first C8 resultant, the two-position gcd and the C6 determinant.

## Curves and static charts

The M152 and M155 filenames are encoded in the Lean module names, for example `M155Alt1R2SqrtFiniteW0p1`. The suffix identifies the precise claim.

- `Closings` is the conjunction of the terminal frozen branch checks. `stored_closings.py` moves used inverse symbols to the allocated slots, preserves the polynomial of each nonzero, and clears cofactor denominators. In a first-exponent certificate this tests the stored polynomial identity in the exponent. The root exclusion itself is kind 12.
- `Clearing…Accept` tests substitution from the true-jet alphabet to the twisted one. `stored_twist.py` compares the actual M155 clearings to `review/twisted_rows.json`. C3 and Cv have scale −1 relative to Du and Dv there.
- `Series…Accept` tests a finite window from its chart inputs and derivation. The exact-coordinate cutoff is the one used by the M155 addendum when reading these original charts. Each coefficient through the stated upper order is supplied, including zeros. The kernel checks precision before comparing coefficients. Inverses of nonmonomial chart series are supplied as windows for the frozen reciprocal test. The M152 regular pilot already has all three series, all its field checks, and its closing in X99's `CertPlace_witness_regular`.
- `TreeAccept` uses the numerators of the series certificates themselves as the root equations. `stored_trees.py` translates unit stripping and rational pivots to integer pivots and checked unit divisions. A kept subset corresponds to the source equations needed on that branch. Cofactor inverse letters refer to the actual branch slots. The six entirely algebraic M155 finite trees are emitted, including both sides of each factor or nonzero split. The complete W0=+1 tree passed locally in 7.8 seconds. The R2 terminal closing passed in cluster job 32549735 in 1m48s with a largest Lean process of 7.3 GB.
- `Elim…Accept` uses all points of the frozen degree grid, or the exact univariate factorization and modular gcd checker. Positive rational primitive scalings of resultant operands are printed in the corresponding data. The signed Sylvester resultant retains its content. The modulus bound covers the entire grid. Specialization is asserted only for the points explicitly named.
- `Weights` tests the complete top components of the eight M152 static charts in the respective substituted polynomial alphabets. Chunks of 96 terms jointly cover each input, including terms below the top weight. The expected forms use the source's explicit `expect` values where present.

The complete pre-normalization target and the normalized identity need different readings in M148 Proposition 3. The source states the final identity after a = 1. The weighted input is the polynomial after the chart substitution. This does not assert an unconditional equation on the original chart prior to imposing its branch hypotheses.

## M164

`QS.M164ConicRowsAccept`, `M164RowDivisionAccept`, `M164LineDivisionAccept`, `M164LineGCDAccept`, and `M164EliminantGCDAccept` passed. Their source is `swarm/M164/cert/G_cert.py` with `brief/census8.txt`, `cert/phi.txt` and `cert/G_cert.txt`. The data include all eight conic restrictions, all three divisions in z, the two coefficient factors of Q31, the two w divisions, and the two gcd computations at r = 5. `M164NormsAccept` passed in cluster job 32550352 at commit 8ebdf705, in 65 seconds with a largest Lean process of 4.7 GB. The original workstation replay exceeded 4 GiB. `M164RAAccept` and `M164RBAccept` are the full two-variable grid propositions. Their generic resultant and specialized operand bytes reproduce the printed M164 digests. Containment of the generic zero set additionally uses the specialization argument with preservation of the leading degree. M164 stores an elimination transcript, not a unit-ideal cofactor certificate.

## Coverage boundaries

The frozen branch tree has no constructor that appends a resultant or univariate gcd as a new equation. The M152 type-II and M155 finite R1 calculations mix those operations with their branch transformations. Separate acceptance of the stored terminal cofactors and individual elimination checks is not a proof of the composed exclusion. A Lean connection of their state transitions is needed.

D1 excludes kind 9 (Groebner/standard-basis four-jets), kind 12 (symbolic exponents and polyhedral cells), kinds 13–16 (irreducibility, Hilbert/Betti data, PDE and order-table arguments), kind 10 at transcendence-degree-one residue fields and M152 clause G. C4's source stores resulting ranks and recomputes them; it supplies no selected minors and kernel vectors for those upper and lower rank bounds. No new certificate search was performed.

See `NOTES.md` for the family/consumer inventory and `cluster/README.md` for exact resource-limited targets. The graph has not been changed.
