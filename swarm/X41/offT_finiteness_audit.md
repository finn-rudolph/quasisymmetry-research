Last updated 2026-11-22 22:56 by X41 (Codex), independent assistant

# Independent audit of finiteness on the remaining nonzero-offset chart

Status: COMPLETE independent exact/proof audit. All original row/minor/unit
identities, the corrected global degree bound, and all eight entire resultant
pencils passed. The remaining nonzero-offset chart has finite parameter
projection under its stated guards. Formal referee grading remains separate.

The chart is the original weighted parameter guard together with
T*A18*(7r+z-24)*(r-3)!=0 and a nonzero low-normal offset vector. This is
a finite-projection statement, not a claim that the finite set is empty.

## Original necessary row and determinant sources

`check_bfree_sources.py` independently replays the base, first prolongation,
localized B², and complementary-profile modules. It reconstructs every
initial row as an actual original-row B multiple or a B multiple of a
previously checked consequence. It verifies every polynomial row-operation
identity, pivot snapshot and final B-free row. Every removed content is
factored by exact division using only the explicitly allowed chart units.
No arbitrary pivot is inverted. The four reports are
`runs/check_bfree_sources_{base,prolong,local,profile}.json`; each passed in
0.3–1.1s below50MB, with hashes back to the original fourteen-row module.

`check_offT_minors.py` independently checks the primitive-row contents,
every actual selected3x3 determinant, the first common determinant factor,
and the local/complementary-profile determinant divisions. All divisors are
allowed chart units. The profile's old cofactor is checked against the
literal first source cofactor. Thus every polynomial entering every resultant
pair vanishes at an actual full nonzero-offset solution. No selected pair
is assumed to have rank two, so rank-one charts are included.

## Corrected global degree bound

The same checker reconstructs all729 entries of the weighted leading matrix
of the first27x27 Sylvester determinant from the exact cofactor coefficients.
Every assignment inequality and the total bound380 is checked. The actual
row-degree maxima sum to81. Independent Singular determinants vanish at all
82 distinct rational integers0,...,81. Hence the leading determinant is
identically zero, and the first global resultant has z-degree at most379.
This is a degree-bounded polynomial-identity proof, not sampled geometry.
The minor/degree replay passed in8.52s/83MB; its report is
`runs/check_offT_minors.json`.

## Entire exact resultant pencils

`check_offT_pencils.py` reconstructs the four Sylvester matrices from the
independently checked global cofactors. It checks every global support-bound
inequality and every integer row denominator. For each pencil, exact integer
determinants at more than its proved degree bound are compared with the
stored polynomial. Both sides have that degree bound, so these checks prove
the equality of the ENTIRE polynomial. The exact gcd is then independently
recomputed. Leading-degree drops at an evaluation cause no issue because
the fixed-size source Sylvester matrix is evaluated, not a resultant formed
after deleting zero leading coefficients.

At r=5, the four exact degrees are379,436,497,490 and their common gcd is
a nonzero constant. The replay passed in67.80s/33MB. Its source/matrix/report
chain is `runs/check_offT_pencils_r5.json`. At z=1, the degrees are
601,697,780,814 and the independently computed monic common gcd is
r^6*(r-2)^2. That replay passed in207.65s/41MB; its report is
`runs/check_offT_pencils_z1.json`. Both checks rejected an injected alteration.

## Global finite-projection argument

The mathematical argument in `offT_finiteness.md` is sound. The first r=5
pencil attains its proved global z-degree379. If a common factor of the
four global resultants had positive z-degree, its degree and that of the
complementary factor of the first resultant would both survive at r=5.
It would therefore give a nonconstant common divisor of the four checked
pencils, a contradiction. A factor specializing identically to zero would
also contradict the nonzero first pencil.

Any remaining common factor is a polynomial in r alone. The checked z=1
gcd restricts these factors to r=0 orr=2,
both excluded by the original guard. The common plane zero set outside
these two lines then has dimension zero and is finite. This reasoning does
not infer global divisors from observed slice factors and does not identify
different background roots across different resultants. The resultants are
only necessary parameter conditions, which suffice for this finite container.

Together with the checked T, A18, content-curve, original guard-line, h=0,
and zero-offset constructed-family cases, this supplies the final case of
the full normalized parameter-projection finiteness argument. Referee grading
is separate from this internal independent exact/proof audit.
