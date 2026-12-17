# X275 · PAUSED for the unsplit degree-sixteen check

No GAP found. No change to a frozen statement. The [common proof](../../lean-pressure/QS/Proofs/AlgStarMixed.lean)
has X271's requested signature. The sources contain no new admissions.
The final kernel build and the root's axiom report are pending.

| Implication in `Constraints.products` | Internal verification |
|---|---|
| `pure`, V = 0 implies X⁸Y⁷ = 0 | Lean checked the full implication with the standard axioms in the local test alongside AlgStarSection. |
| `mixed`, V,X,Y all nonzero implies X¹⁴Y² = 0 | The exact integer identity passed in the generator. Lean elaborated the full data and checked the application with the two Boolean checks as hypotheses. The kernel still needs to check `Mixed.withPole_check`. |

## The two identities

The [generator](../../lean-pressure/gen/alg_star_mixed.py) uses the same
`force(generate(11))` as X271 and the [matrix routine](../X153/P_matrix.py)
of [X158 §3](../X158/algebraicity.md#3-the-last-surface).
The available equations are the pressure rows 0 through 11 and the
**differentiated** N rows 12 through 23. The index is half the exponent
in X271. Order five loses its diagonal N term. Order six of the pressure
law is resonant and R₆ determines W₀. There is no assumption N₅ = 0.
The variables in increasing base-256 digit order are X,Y,B,V,A,d,h.

Let Pᵢ be a transformed row and T the desired monomial. The two
rational solves use modular pivots only for selecting columns and rows.
Form Q by exact polynomial division of ∑ UᵢPᵢ − T by P₄, whose A²
coefficient is 240. Check the remainder and assign U₄ = −Q. This
restores the quotient that was omitted from the matrix. Undo the
weight-three substitution by returning dX²Y in the V = 0 case, or
the weight-two substitution by returning dXY in the other case.
In the latter include the multiplier
−∑ Uᵢ (∂ₕFᵢ / ∂ₕW₀), using exact polynomial quotients and
∂ₕW₀ = −8X²Y²V/3. Only this case uses the pole guard.

For each i, divide its returned multiplier by the **unspecialized**
positive denominator from AlgStarInputs, including 2304 for W₀. Clear
the resulting denominators by one positive integer D. The two final
D have 5158 and 20463 bits. The [checker](../../lean-pressure/QS/Lib/AlgStarMixedCheck.lean)
verifies ∑ Mᵢ residualRowᵢ + M₂₄ wRow − D T = 0 using `Cert.checkSum`
on the original integer rows. At V = 0 it discards terms containing V
and the W₀ contribution. The generator's matrix, basis selection,
quotient and substitutions require no trust. The scalar cancellation
needs only characteristic zero, supplied by the complex algebra map.
In fact the second product follows from the rows and W₀ = 0 alone.
The three nonvanishing conditions serve only to obtain that last equation.

## Why these data

A search for lower-weight relations by cancelling X or Y produced
no short replacement. The common verification is just multiplication
and addition of the supplied rows. The [single generated file](../../lean-pressure/QS/Data/AlgStarMixed.lean)
contains only the 835 and 3668 multiplier terms, two scales and two
direct checks. There are no matrices, transformed inputs or tables of
intermediate products. The check sizes are 71,697 and 554,185 term
products. The latter also has roughly four times the integer width.
See the [draft register row](REGISTER.md) for reproduction and hash.

## Verification and handoff

Revision `3cda2520339b83f8f307127579caa5e7704b00cf` contains the Lean
sources and generator. Cached Lake builds passed for AlgStarSection and
AlgStarMixedCheck. The [local check excerpts](checks.txt) include
the final degree-15 test with its full implication, the conditional
application of both identities and the [integer readback](readback.py).
The latter recomputed all coefficients from the literal Lean tables
without calling the generator. All 882 and 3811 coefficients vanished.
This is internal evidence, with the full Lean build still outstanding.

The [request to ORCH](NOTES.md) specifies the cached build and axiom
targets. The final first-case test used 4,168,380 KiB, near the 5 GiB
local allocation. The much larger unsplit second check goes directly
to the cluster per the brief. I did not launch it on this workstation.
This lane has no inherited proof obligations in the algebraic deduction.
The upstream recurrence and the N comparison belong to X271 and X276.
After a clean kernel result, replace X271's `Constraints.products_pending`
with `Constraints.products` in the shared application.

The sandbox prevented `swarm/sw sync X275` from writing the shared Git
index. I committed the named lane files directly with the approved Git
commands and ran the sync helper after committing.
