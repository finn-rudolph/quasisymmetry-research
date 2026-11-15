# Why the current modular lifts did not reconstruct

The saved run contains 86 individually verified modular Bezout identities,
with CRT modulus 2514 bits. Every prime has exactly the same multiplier
support: 3457 coefficients in ten multipliers, of maximum total degrees
3,6,7,7,8,8,9,9,10,10.

The lightweight diagnostic sampled 113 coefficients, including all 23
coefficients of the first multiplier and low, middle and high monomials
from every other multiplier. It tested fifteen CRT windows, including
windows omitting the first four or ten primes. Each candidate was checked
against five held-out primes near 10^9. **No sampled reconstructed
coefficient passed those held-out checks.** Cancelling common factors in
Euclidean reconstruction, as a diagnostic for a few bad primes, also
produced no passing candidate. None of 103 within-multiplier coefficient
ratios reconstructed successfully against the held-out primes either.

These observations do not prove that a stable rational lift is absent.
It could have coefficient heights beyond the current bound. They show
no observed progress toward such a lift and no evidence that deleting
only the first few primes resolves the problem.

There is substantial nonuniqueness available: with the exact saved
supports, coefficient matching produces a rational linear system of
2765 equations and 3457 unknown multiplier coefficients, with 349518
nonzero entries. Its kernel dimension is at least 692. Actual modular
lift representatives can therefore vary considerably. The census alone
does not distinguish such variation from extremely large rational heights.
Continuing the same unrestricted lift-and-CRT sequence is consequently
not the most informative next step.

A bounded rank calculation on this much smaller fixed-support matrix is
a better diagnostic. If it has full row rank modulo a good prime, a
nonzero square minor proves full row rank over Q and hence a rational
unit identity exists, without reconstructing enormous coefficients.
If it is deficient, its pivots give a fixed normalization for subsequent
linear solving; a complete rationally verified left kernel provides a
second possible consistency certificate. These are new calculations,
not conclusions of this diagnostic.

The full degree-16 Macaulay matrix would have 20349 rows and 17292
columns. The saved support is considerably smaller. For weights three
on k4 variables and two on k3 variables, the input leading degrees are
22,18,18,18,16,14,14,14,12,10 and the largest product-row weight is 33.
Both ordinary and weighted input leading forms vanish identically on
the coordinate hyperplane k3v3=0. This explains an obvious common locus
at infinity for those leading forms, but it does not imply zeros of
the original inhomogeneous ideal or rule out full row rank on the
restricted row set. Simple high/low degree neighbor counts exhibit no
Hall deficit for that matrix.

Artifacts: `crt_diagnostic.py`, `support_census.py`, and
`runs/a0_alt_crt_diagnostic.{txt,json}`,
`runs/a0_alt_support_census.{txt,json}`. The two successful diagnostics
took 3.00 and 0.77 seconds, respectively, under 1 GB. No matrix RREF or
algebra solver was run by these scripts.
