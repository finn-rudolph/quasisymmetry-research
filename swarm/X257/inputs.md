# Disk inputs at one clock center

For the common calculations in [X241's review](../X241/REVIEW_1.md), revision
`1c6b2d9`. See [NOTES](NOTES.md) for the status of the kernel comparisons.

## Identities and scopes

| Row | Integer scale | Input on an open set | Taylor substitution | Table |
| --- | ---: | --- | --- | --- |
| C₄₂ | 120 | `Quartic.expanded d` | `u.diskVars` | `Quartic.row42` |
| C₄₃ | 360 | `Quartic.expanded d` | `u.diskVars` | `Quartic.row` from X218 |
| Q₄ | 60 | `Quartic.wide d` | `u.diskVars8` | `Quartic.rowQ4` |
| C₅₂ | 4320 | `Quintic.jets d` | `u.diskVars10` | `Quintic.row52` |
| C₅₄ | 8640 | `Quintic.jets d` | `u.diskVars10` | `Quintic.row54` |

Open `QS.PressurePlace`. The real identifications `Quartic.c42_identity`,
`Quartic.c43_identity`, `Quartic.q4_identity` and `Quintic.five_identity`
require only `RegularOn J`, `RatesOn J`, and membership in J. For 21 use
`c42_identity` directly. For 25 the arclength equations hold on J for
the corrected representative. The row equations hold as Taylor series at
the center. Transport the polynomial there, then restore the original
torsion using `corrected_same`. The specialization uses the active pilot
zeros, sets no wave to zero and imposes no extra order hypothesis.

The two new pre-solve applications use `column_trial` and `cf_column`.
For the pre-solve shape, take coefficients in the curl

\[
(m+1)C_{mi}=(m-i)[u^{m-i}v^i]P_v-(i+1)[u^{m-1-i}v^{i+1}]P_u.
\]

The new columns have i ≥ 2. C₄₂ needs W modulo u³ and the pre-solve
shape modulo u⁴. X218's fourth corrections already store the extra keys.
The full corrections also determine Q₄, which keeps the free solve.
Use the solved fourth shape to compute the fifth corrections once.
Both fifth columns need only W modulo u⁴, hence the shape modulo u⁵.

## Slot conventions

Here D is the arclength derivative, p = P + x, Y = T + n/k². Each pair
is ordered cosine then sine, except for the two split cubic pairs.

| Slots | Real jets |
| --- | --- |
| 0–4 | k, k⁻¹, n, n⁻¹, x |
| 5–11, 12–18 | derivatives 0 through 6 of p, then of Y |
| 19–22 | (1,1) and (2,2) |
| 23, 24 | cosines (3,1), (3,3) |
| 25–30 | B₂₀, B₁₁, B₀₂, B₃₀, B₂₁, B₁₂ |
| 31–34 | B₀₃, j₂, j₄, j₂/n², all zero for the clock curve |
| 35–39 | I₂, I₄, pp, pp2, B₄₀ |
| 40, 41 | sines (3,1), (3,3) |
| 42, 43 | seventh derivatives of p, Y |
| 44–47 | B₃₁, B₂₂, B₁₃, B₀₄ |
| 48–53 | eighth, ninth and tenth derivatives of p, Y, interleaved |
| 54–60 | B₅₀, B₄₁, B₃₂, B₂₃, B₁₄, B₀₅, I₆ |
| 61–65 | (4,2) and (4,4), pp4 |

The two orders beyond the eighth enter only at degree five.
The last five slots never require a rate. The guards in the table
operations still check every differentiated slot and carry.

## Use before taking leading terms

For `u : QS.ClockCurve.Curve`, [ClockDiskInputIncrements](../../lean-pressure/QS/Lib/ClockDiskInputIncrements.lean)
defines `baseC m i`, `baseQ m` as Taylor series after removing precisely
the pairs of degree m − 1. Its theorems work independently of the large
tables. They use statement 19 by neighborhood congruence with smooth
representatives. The signs in these formulas are those of the **remaining**
row after moving the increment to the other side of the equation.

* For A and B use `u.base_four_columns`. With b and e the two cubic
  sines, 5 baseC₄₂ = 9e − b. With a and c the cosines, 5 baseC₄₃ =
  a − 3c. Keep the first pair through all differential subtractions at
  bounded −3/4 even if its first residue vanishes.
* For C1 use `u.base_five_columns.2`, which retains the (3,1) pair.
  With b and e now the two quartic sines, 3 baseC₅₄ = b − 2e.
* For C2 and C3 apply `u.base_five_cancel` before projection.
  The combination baseC₅₂ + 6 baseC₅₄ = 2b holds for arbitrary e.
  Use `u.base_four_q` when omitting the cubic pairs in Q₄.
* For C4 use `u.base_five_unit`, giving baseC₅₂ − 3 baseC₅₄ = 6e − b.
* For D1–D3 keep the separate scales of each row. Recover both cubic
  contributions by `u.base_four_columns`. The subtraction involving
  Q₃ − 2n C₃₂ is a further identity on these inputs.

[ClockDiskInputBase](../../lean-pressure/QS/Lib/ClockDiskInputBase.lean)
and [ClockDiskInputBaseFive](../../lean-pressure/QS/Lib/ClockDiskInputBaseFive.lean)
give the scaled table evaluations at `omit3 u.diskVars`,
`omit3 u.diskVars8` and `omit4 u.diskVars10`. Use
`u.base_c42 Quartic.c42_identity`, `u.base_c43`,
`u.base_q4 Quartic.q4_identity` and `u.base_five Quintic.five_identity`.
Applying `u.base_five_combinations` to the last result gives the two
combinations directly on the integer rows with coefficients (1,3)
and (2,−3), respectively.

## Scaling the raw rows

Let a,b,c,e,f count occurrences of the first, second, (3,1), (3,3)
and all fourth modes in a monomial. Include both phases. Let y count
occurrences of Y and its derivatives, and d be the exponent of k less
the exponent of k⁻¹. The [common weight guard](../../lean-pressure/QS/Lib/ClockDiskInputWeight.lean)
is

\[
d \equiv 0 \pmod{2},\qquad d + y + 2a + 4b + 6(c+e) + 8f \le 2(m-1).
\]

It uses the original slots, before the pilot or any mode vanishing.
Set H = 1/k. The normalized inputs multiply k by H and k⁻¹ by 1/H,
so both new values are one. Multiply the other slots by the powers of
H below. All omitted powers are zero.

| Chart | Y jets | first | second | (3,1) | (3,3) | fourth |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| bounded | 0 | 2 | 2 | 2 | 4 | 8 |
| divergent | 1 | 2 | 3 | 4 | 4 | 8 |

In the bounded chart h = H². Multiply the degree m row by hᵐ. Every
term now has a factor h, even for free axial jets. After extracting it,
the remaining power of h is at least b + 2c + e. Thus the original scaled
terms with a second or (3,3) amplitude have at least h² and those with
a (3,1) amplitude have at least h³. At the three-quarter and unit speeds
a strictly positive order of the normalized (3,1) pair suffices to
ignore those terms through order three. The first pair received no such
extra power.

In the divergent chart multiply by H^(2m−2). The remaining H power is
at least b + 2(c+e). For D1–D3, use the cubic increment first, allowing
the projected row to use the omitted version. Each row keeps its own
scaling power. These guards do not assert any precision of the
normalized inputs, which must be supplied by the end-place analysis.

Use the namespace `QS.PressurePlace.DiskWeight`. For example,
`scale_bounded (by decide) check42 (inv_ne_zero u.nk) (omit3 u.diskVars)`
gives the exact equality with the h factor on the right. Rewrite the
left side with `u.base_c42 Quartic.c42_identity`. Use the same rule with
`check43`, `checkQ4`, `check52`, `check54` and the input in the appropriate
slot convention. For divergent spin use `scale_divergent` without the
first inequality argument. `bounded_order` and `divergent_order` give
the termwise bounds. For A and B the adjusted top weights still require
the lower-row subtractions. The raw weights above are prior to that step.

[ClockDiskInputCharts](../../lean-pressure/QS/Proofs/ClockDiskInputCharts.lean)
packages the two omitted quartic columns as `u.c42_charts` and
`u.c43_charts`. Use the first projection of either theorem for bounded
spin and the second for divergent spin. With a,b,c,e the cosine and sine
of (3,1) followed by the cosine and sine of (3,3), the common right sides
are 24 H⁶ (9e − b) and 72 H⁶ (a − 3c), respectively. The factors coincide
because h⁴/h = H⁶, while the two sets of normalized variables differ.
