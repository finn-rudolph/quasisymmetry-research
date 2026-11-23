Last updated 2026-11-22 22:42 by X41 (Codex), independent assistant

# Independent audit of the strengthened original guard exclusions

Status: COMPLETE independent exact/proof audit on all four original lines.
The full normalized stage11 incidence is empty on g/h=-16,-8,2,8, h!=0.
Every final degree-drop, source construction, finite-tree and large norm
gate below has passed. Formal referee grading remains separate.
The earlier full finiteness statement on every original guard line is already
independently checked in `guard_line_finiteness_audit.md` and suffices for the
global finiteness case cover.

## Exact rational final components, all four lines

`check_guard_on_integer.py`, using only the independently implemented native
Python integer/common-denominator arithmetic in `rational_certificate.py`,
checks the entire degree38 (degree37 at r=2) finite Q-algebra. It assumes
neither irreducibility nor modular lifting. All original coefficient Bezout
identities are checked as unreduced rational polynomial equalities. Every
scaled B-Euclidean step is anchored to the actual necessary cubic and the
universal compatibility; its final monic gcd is B-B0.

The checker independently evaluates every original necessary matrix entry
at A0,B0. It recomputes the selected cofactors, verifies a unit n-1 minor,
checks all kernel pairings, and substitutes into the actual original shifted
equations. On r=-16,-8,8, original row0 is exactly a unit times delta. At r=2,
row0 is exactly zero and original row1 is a unit times delta. The quadratic
coefficient cancels over Q, not merely modulo a prime. Deliberately corrupting
an inverse is rejected.

The four complete reports are `runs/check_guard_on_integer_<line>.json`.
Times/RSS are 10.73s/63MB, 7.74s/60MB, 7.36s/128MB and 7.06s/56MB in
the order -16,-8,2,8. The first Singular rational replay reached a240s
calibration boundary at43MB; this was a RESOURCE INTERRUPTION and supplies
no mathematical conclusion. It was rerun with a10500s budget, then stopped
as redundant after the independent integer check completed. Its calibration
log is retained. No interrupted calculation is used as evidence.

## Original source and full on-support parameter bound

`check_guard_core_source.py` passes for all four lines in0.5–0.8s/26MB using
independent Singular polynomial arithmetic. It traces the previously audited
original necessary rows through A=-C/D, verifies gcd(C,D)=1, every selected
row's common D-clearing power, and the actual raw cofactors. It checks the
universal compatibility directly from two original zero-constant quadratic
rows evaluated on those raw cofactors. The argument remains necessary when
every selected cofactor vanishes; no cofactor-pivot guard is introduced.

Every aligned pseudo-reduction uses a common scalar across the vector or
quadratic pair. The exact identity, its parameter content, every B-leading
factor, pivot norm and scalar compatibility norm are checked. Every removed
nonconstant parameter factor occurs in the explicit parameter-bound list.
The exact squarefree product and its rational factorization match. The
impossible D factor, the designated degree38/37 factor and the complementary
finite model account for the entire bound. The source certificates are
`runs/check_guard_core_source_<line>.json`.

## Finite/proper argument and complete modular-tree replay

The mathematical finite/proper argument in `guard_off_finite.md` and
`guard_on_finite.md` is sound with the stated coefficient and leading-unit
gates. One first proves a finite parameter/A algebra by retaining every
rational leading degeneration. Joint leading coefficients give a monic
B relation via a finite-module Nakayama argument. The subsequent full modular
source ideal, matrix-rank and scalar computations occur on this already
finite base. On-support scalar equations are homogenized individually to
their original degrees, and their full-degree leading ideal excludes infinity.
Thus properness excludes the characteristic-zero nonzero-offset component.
No affine modular unit ideal alone is promoted to characteristic zero.

`check_guard_finite_tree.py` independently checks every rational reduction,
split product, rational coefficient denominator and true pre-specialization
leading coefficient. Some saved parameter polynomials are nonmonic unit
multiples of the monic equations: their leading coefficients are explicitly
checked p-units, so making them monic is valid. The checker verifies all
completed branches, not just the branch containing a convenient sampled root.
Partial Euclidean calculations at a split node are not used; both exhaustive
children restart from the original equations.

At each completed leaf, the checker verifies all coefficient-unit witnesses,
source-anchored Euclidean identities, complete leading-ideal Bezout witnesses,
actual original matrix minors, and (where needed) actual cofactors/kernel,
all original scalar equations and the infinity leading ideal. The six
completed cases for r=-16,-8,8 pass, as do both r=2 cases. Reports
are `runs/check_guard_finite_tree_{on,off}_<line>.json`. The r=2 generated
program requires several bounded code chunks; the obsolete oversized launcher
from its first emitter attempt was removed and is not evidence. All saved
launchers and balanced code chunks are below2MB. The r=2 on-support replay
took295.5s/188MB; its off-support replay took7.93s/74MB. The other six
complete tree checks took1.9–3.3s and at most93MB. The long r=2 calculation
was allowed to finish; its duration is not a mathematical condition.

## Off-support large norms

`check_guard_off_norms.py` verifies the exact necessary source B-resultants,
all factor products, exhaustive first-factor branches, both families of
large A-resultants, and the rational gcd intersection defining each parameter
bound. This includes the degree1008 resultant; no large norm is trusted merely
because its producer returned a polynomial. All four replays pass all eight
large norms and all smaller/source identities. In order -16,-8,2,8, they
took73.86s/167MB,63.26s/166MB,42.84s/132MB,59.94s/159MB. Reports are
`runs/check_guard_off_norms_<line>.json`.

The zero-offset exclusion on all four lines was already independently checked
in `guard_zero_finite_audit.md`. All off/on tree and large norm source gates
have now passed. These results together verify full normalized stage11
emptiness on g/h=-16,-8,2,8 with h!=0. They concern v_s0=1;
separate s0-zero tail kernels are outside this statement.
