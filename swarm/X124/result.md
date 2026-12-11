# X124 · Regular leaves

The Lean axiom audit marks the frozen `RegularSlope` and `RegularSubwall` statements proved. All three large numerical checks passed in the Lean kernel on the cluster, and the project modules contain those proofs. The bounded-centre statement retains six admissions. The moving-wall statement retains two. Four of the twelve assigned admissions have been discharged, including their row-to-chart transfers. No mathematical GAP was found and no frozen statement change is proposed.

| Frozen statement | Lean status | Remaining local obligations |
| --- | --- | --- |
| `RegularSlope` | Proved | None |
| `RegularBoundedCentre` | Proved except for six named lemmas | The six bounded-chart obligations below |
| `RegularSubwall` | Proved | None |
| `RegularWallMoving` | Proved except for two named lemmas | `moving_amplitude_eliminants`, `wall_normal_rows` |

## Shared raw-row dictionary

For every field extension of ℂ and every field-valued point of the chart, `Frenet.raw_row` identifies the four raw rows divided by their source denominators with the chart rows times the factors below. It uses only a nonzero frame scale K. The odd-row normalization I is unrestricted. `Frenet.raw_field` proves that the raw C₃ and W₁₁ numerators vanish identically at those points. `Frenet.letters_eq` identifies the actual iterated Frenet jets with the raw alphabet. K2 can use these statements without choosing a valuation or setting K = 1. [FrenetRows.lean](../../lean/QS/Lib/FrenetRows.lean)

| Raw row | Source denominator | Multiple of the corresponding chart row |
| --- | ---: | --- |
| H₀₃ | 24 | K³/6 |
| W₁₂ | 8 | KI |
| W₂₁ | 8 | I/K |
| H₀₄ | 192 | K⁴ |

## Supercritical slope

Use the unit frame and expand in the two Laurent coordinates t and z, keeping ℓ, P = Dz/z and their successive derivatives as ordinary polynomial letters. Lean checks the twisted recurrence up to order six, then identifies every one of the 34 raw letters at a regular point with z ≠ 0. The integer expansion certificates for C₃ and W₁₁ are kernel-checked. Their evaluated 53-term and 138-term polynomials therefore vanish at actual chart points. [Coordinate proof](../../lean/QS/Proofs/FrenetCoordinates.lean) · [Field equations](../../lean/QS/Proofs/FrenetFieldExpansion.lean)

On the chart ν(tz²) < 0 put A = tz and r = 1/(tz²). A is integral and r has strictly positive valuation. The proof reindexes each monomial, checks the exact t and z exponents, and exhibits the entire remainder. Its coefficients are polynomials in integral letters. This handles both ν(A) > 0 and ν(A) = 0 and avoids differentiating a truncated series. It also proves the exact face coefficients and their normalization relative to X78's expressions. [Laurent reindexing](../../lean/QS/Lib/FrenetLayers.lean) · [W₁₁ layer](../../lean/QS/Proofs/FrenetTraceLayer.lean) · [W₃₀ layer](../../lean/QS/Proofs/FrenetMixedLayer.lean) · [Reduction to the residue field](../../lean/QS/Proofs/SupercriticalFaces.lean)

- `slope_trace_face` is proved. After factoring t¹⁶z³ from the expanded W₁₁ numerator, twice the constant coefficient in r is the source trace. The kernel checks every term of the remainder.
- `slope_mixed_face` is proved. After factoring t¹⁷z⁵ from the expanded mixed numerator, its constant coefficient is twice the source mixed expression. The full layer decomposition, integral tail, evaluation at r = 0 and cancellation of 2 in the residue field are kernel-checked. The cluster-checked equality identifies that expanded numerator with the raw combination W₁₂ + tW₂₁, using raw numerators before division by their common denominator 8.

## Subwall and wall remainders

Set B = tz² and s = 1/z. In the subwall and wall chart B is integral, and ν(s) > 0. For a monomial outside the face, the checker requires a factor Bs for even rows and s for the two odd rows. The calculation extracts the sharp remainder of C₃ and the s remainder of W₁₁ without numerical admissions. W₃₀ requires the same division as the supercritical mixed face, and W₃₁ requires its difference counterpart. [Polar layer proof](../../lean/QS/Proofs/FrenetPolarLayer.lean)

Write F₃ and F₄ for the faces of the expanded raw H₀₃ and H₀₄ after t¹⁶ is removed. The kernel checks the following exact polynomial identities. All named faces on the right use the integral normalization in `RegularPolarFaces`. These corrections make the full polar transfer independent of the first-order profile used in M154's transverse calculation.

```text
H₃₀ = 2F₃ + 3B C₃ + 6B W₁₁
H₄₀ = 4F₄ + 6B H₃₀ + (48B − 15B²) C₃ + 24B W₃₀ + (24B² − 240B) W₁₁
```

Each odd row has a multiplying B, so its s remainder contributes at order Bs. Lean constructs the witnesses in the valuation ring, without assuming B is a unit. This proves `even_polar_remainder` for C₃, W₃₁, H₃₀ and H₄₀ throughout ν(B) ≥ 0. The subwall proof uses the four chart rows in the point hypotheses. [Harmonic identities and remainder witnesses](../../lean/QS/Proofs/FrenetHarmonicLayer.lean) · [Transfer to the original polar jet](../../lean/QS/Proofs/RegularPolarFaces.lean)

The seven other harmonic faces follow from integral differential identities in the six checked faces. For example, in the integral normalization H₃₂ = −C₃ − 2W₁₁ and H₄₄ = C₃ + 4W₁₁. Four identities also use first derivatives of C₃, W₁₁ or W₃₀. Since Ds = −Ps, the derivation acts on the entire quotient by (s). In that quotient DB = B(2P−ℓ) and Dx = h−x², so the identities apply even when B has positive valuation. This proves `other_polar_remainder` for all thirteen rows under the integrality hypotheses alone, and removes the unit-amplitude and eight-row hypotheses from that transfer. The separate wall-normal admission retains its eight-row input. [Seven identities](../../lean/QS/Lib/PolarRowConsequences.lean) · [Application to the valuation-ring quotient](../../lean/QS/Proofs/RegularPolarFaces.lean)

## Other open named lemmas

| Lemma | Remaining mathematical or computational step |
| --- | --- |
| `moving_amplitude_eliminants` | Transfer X83's eliminations on the two open factors to ℚ(b), including the denominator guards for varying b. |
| `wall_normal_rows` | Derive the nine first-order rows at amplitude four and their forcing column, with errors strictly above the cutoff. |
| `bounded_leading_profile` | Recover the profile from the varying-S case in the leading cubic and radial equations, including h = 0. |
| `bounded_mixed_cubic` | Transfer the factored mixed cubic to the valuation-ring quotient by t. |
| `bounded_trace` | Identify the trace equation modulo t on the resulting profile. |
| `bounded_transverse` | Divide the radial and mixed combinations by t and identify the first transverse coefficients. |
| `flat_radial_order` | Check the error ideal after each of the three flat radial and trace substitutions. |
| `flat_mixed_order` | Establish the coefficient −32β³ of t³ modulo t⁴ under the two order-two hypotheses. |

The six bounded-centre obligations retain their original statements. [Polar faces](../../lean/QS/Proofs/RegularPolarFaces.lean) · [Moving wall](../../lean/QS/Proofs/RegularWallMoving.lean) · [Bounded centre](../../lean/QS/Proofs/RegularBoundedCentre.lean)

## Verification and handoff

The repository check passed on proof revision `a954127`, including frozen-file hashes, the full project build and the axiom audit of 13,904 declarations. It reports the exact eight remaining local obligations listed above. [Audit excerpt](audit.txt)

The three large substitutions exceeded the 3 GB workstation share. Standalone cluster replays of the same `by decide +kernel` proofs gave the results below. Job 32578636 then built all three actual project modules at `817c279` in 4 minutes 10 seconds, peaking at 10.0 GB. The resulting Lake artifacts were installed in this worktree. [Cluster messages and records](INBOX.md)

| Raw numerator | Expanded terms | Cofactor terms | Kernel replay | Peak RSS |
| --- | ---: | ---: | ---: | ---: |
| [W₃₀](W30Division.lean) | 809 | 13,680 | 2 min 00 s | 5.1 GB |
| [W₃₁](W31Division.lean) | 729 | 13,447 | 1 min 12 s | 5.0 GB |
| [H₀₄](H04Division.lean) | 3,971 | 27,679 | 2 min 09 s | 10.1 GB |

The H₀₃ substitution, 693 expanded terms and 3,365 cofactor terms, passed on the workstation. The generator also multiplies out all six division identities in exact arithmetic and checks the packed carry bounds. These checks are internal. [Generator and exact replay](../../lean/gen/frenet_expansion.py)

The raw dictionary is commit `2af81d9`. The field expansions and residue proofs are commit `ceaabbd`. The data register gives the generator commands and output hashes. Each generated file is below 2 MB. Across the new data the coefficient lint found zero coefficients of magnitude at least 2⁶⁴. The largest low-64-bit class of packed codes contains 4,818 distinct codes in a quartic H₀₄ cofactor file. [Data register](../../lean/STATEMENTS.md) · [Lint output](lint64.txt)

The stopping condition was context usage. The shared dictionary was pursued first as briefed. The transfer uses exact Laurent polynomials; a direct kind-10 series replay of W₁₁ exhausted the local share. An idea left unpursued is to retain the first coefficient in s in the same six raw expansions at B = 4 and differentiate the corrected equations for the wall-normal matrix. The bounded charts and the moving-amplitude elimination require separate calculations.
