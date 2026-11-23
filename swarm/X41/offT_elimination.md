Last updated 2026-11-22 22:26 by X41 (Codex), moving-family assistant

# Current exact off-T elimination chain

This is an ongoing work record, not the final lane result. The full T
finiteness theorem has passed independent replay in `T_finiteness_audit.md`.
The A18 off-T lemma is written in `scaled_offset_A18_finiteness.md` and
still awaits its independent replay. The remaining goal is finite
parameter projection outside both background supports.

The source is the14-row exact cubic linear-offset module, whose full
source/polynomial trace was independently checked earlier. Eliminating
B² and B gives two B-free necessary rows. Their contents are
T*(7r+z-24)/224 and (r-3)*T*(7r+z-24)/224. The original parameter guard
is z*r*(r+8)*(r+16)*(r-2)*(r-8). Root owns the two additional parameter
lines H=7r+z-24 and r=3. Both must remain in the case table.

The first B prolongation supplies four distinct primitive B-free rows.
All four3x3 determinants have gcd r*(r+8)²*A18². Exact determinants and
contents are in `scaled_offset_bmodule_support.json.gz`. Thus over
Q(r,z), an off-T rank drop must lie on A18. Restricting the full matrix
to A18 gives no B-common factor over Q(r,z), proving generic
rankdrop=>T. This is a generic implication only: specialized parameter
curves may survive the cofactor resultants.

The entire A18 off-T branch has since been proved to have finite
parameter projection by actual different-anchor minors, gamma=D²B
compactification, global D^(2mn)*Lambda² determinant factors, and four
exact quotient pencils. The retained finite D=N=0 intersection is not
asserted empty. Its exact source and certificate files are listed in
the A18 proof note.

On the remaining complement, T,A18,H,r-3 may therefore be used as
explicit localization units in addition to the original parameter
guard. `scaled_offset_bmodule_local.py` records every such division.
It never divides an arbitrary pivot polynomial. Its B² closure adds a
new determinant consequence; the first exact r6 resultant common
factor list then drops from degrees37,74,154 and(z+18)^29 to degree74
and(z+18)^29. An unused old determinant omitting the first row does not
remove that last degree74 factor.

Prolonging only the two precomputed B-free rows to B³ adds no new
constraint, because their highest degree has no other row to interact
with. The corrected `--source-prolong` run includes every original
linear row multiplied by the allowable B powers. Its complete exact
trace is in `scaled_offset_bmodule_local3full.manifest.json` and four
bounded binary parts (5.6MB assembled). It gives20 B-free rows. Its new
small determinants still retain the degree74 factor on the first slice.

The complete finite algebra F65521[z]/W74 at r=6 diagnoses the cause.
All A-cofactors have one linear A graph. After that substitution, two
actual original3x3 matrix minors already have gcd1 in B. Thus the
degree74 set is an incomplete polynomial-elimination artifact on that
closed fibre, not an actual matrix rank drop. `offT74_probe.json.gz`
retains the whole algebra, coefficient units and Euclidean traces.
This fact alone is labelled modular/fixed-r and has no characteristic-
zero force without an additional argument.

The same finite algebra shows that degree2 source prolongation already
has all three constant offset pivots (24rows,9columns). The greedy
symbolic elimination had chosen a pivot vanishing on this locus.
`offT74_module_degree.json.gz` supplies an alternative pivot profile.
That profile is used only to choose polynomial operations, never as a
characteristic-zero unit assumption. Its exact symbolic replay, with
only the stated localization units removed, is
`scaled_offset_bmodule_profile74.json.gz`. The determinant of rows
row_10,row_18,row_18_source_B1 is a new necessary polynomial; it is a
unit on the entire W74 fibre. The exact determinant, removed contents
and modular unit witness are in `offT74_profile_minor.json.gz`.

Its exact r6 Sylvester pencil removes W74. The gcd of all seven
completed r6 pencils is now only(z+18)^16. This is a point on H=0 in
that slice, but no global H divisor is inferred: the z1 pencils do not
have that H specialization as a common factor. A new r5 pencil check
is active to separate a slice-specific leading-coefficient coincidence
from a persistent parameter curve. Root is separately certifying the
global resultant degree corrections and finite/proper fallback covers.

All exact univariate pencil jobs use `SW_TIMEOUT=10800`, an internal
10600-second allowance, per-pencil checkpoints, and an RSS-only200MB
light scheduling scope. Completed jobs so far took13–65seconds and
at most78MB. No mathematical conclusion was drawn from a resource stop.
Older short diagnostics and the frozen cluster norm route remain
independent records; no registered driver or helper has been changed.
