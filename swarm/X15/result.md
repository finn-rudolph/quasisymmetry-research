# X15 result: local rigidity on an explicit open set; exceptional symmetry remains open

Lane finished. All computations and delegated subtasks have ended.
This is mission outcome **(c)**, with a proved local rigidity theorem
and an exact finite-tail branch. There is no FOUND, no nonsymmetric
vacuum germ, and no universal rigidity theorem on Sym cap U.

The system is harmonic chi, div u=0, [u,grad chi]=0, u.grad chi=1.
U means G(0)!=0 and dF(0) wedge dG(0)!=0, with F=|grad chi|^2 and
G=grad chi.grad F. Sym_L here means u Killing in EVERY retained degree.
This distinction matters for interpreting the result.

## Established results and evidence

**LEMMA, hand proof:** Sym_L has dimension2L+6, or 2L+1 modulo the
five-dimensional gauge. At L9 the full quotient dimension is19;
the rotation and translation strata have dimensions18 and16. Explicit
translation, rotation and screw parametrizations, including screw-axis
points, appear in `symmetric_geometry.md`. Every such finite symmetric
jet extends to a local analytic symmetric germ.

**LEMMA, hand proof plus exact-Q ranks:** If a symmetric U seed obeys

    rank J_L = n_L-(3L+14),

every nearby stage-L solution has symmetric projection through level
L-2. Consequently every actual smooth or formal solution germ with jet
in that neighborhood is Euclidean-symmetric. The proof constructs an
EXACT family of dimension3L+14, then applies the implicit-function
theorem; it does not infer nonlinear rigidity from tangent dimensions
alone. See `theorem.md`, independently audited in `tail_geometry.md`
and `symmetric_geometry.md`.

The rank criterion holds at three specified rational seeds (simple
rotation, generic rotation, and affine translation), at L9,10,11.
The exact ranks are553,736,954, with nullities41,44,47. Eighteen nonzero
minor certificates use two primes and an independent factorial assembly.
The constructed characteristic-zero family gives the upper rank bound;
each nonzero modular minor gives the rational lower bound. Thus these
are exact ranks over Q, not a sampling-based upper-bound claim.
Files: `certify_ranks.py`, `runs/rank_certificates.json` and `.txt`.
The open theorem also covers nonzero-pitch screws near the rotation seed.

**LEMMA, exact derivative rank:** At these seeds the 28 stage10
conditions Phi6=[Delta(u.grad F)]_6 have derivative rank12 on T Z9.
The normal quotient by T Sym9 has dimension17 and kernel dimension5.
These five kernel directions are precisely highest-degree tails.
There is no remaining nonlinear branch equation in them locally:
the exact family already parametrizes the solution set. At stage11
the corresponding derivative rank is13. This resolves M16's numerical
"12-13" ambiguity to12 at the certified seeds.

**LEMMA, exact rational branch and obstruction:** There are literally
nonsymmetric stage10 jets arbitrarily close to symmetry on U, including
jets with no magnetic Euclidean Killing symmetry. An explicit affine
amplitude curve has G=-2,W=-24 and S_u(0)=0 for every amplitude t.
All stage10 equations hold identically. For t!=0 its high magnetic
coefficients break the unique possible translation symmetry. But

    [y^6 z] Phi7 = -20160 t,

so no nonzero-amplitude point extends to stage11, for ANY new coefficients.
The script verifies every rational equation coefficient in amplitude,
independently reconstructs Cartesian polynomials, and checks magnetic
asymmetry. Files: `tail_example.md`, `tail_example.py`,
`runs/tail_example.json` and `.txt`.

This branch answers a literal finite-jet interpretation of mission (b),
but it is a truncation effect, with zero base strain. It does NOT decide
the intended nonzero-base-strain stage10 search. Accordingly mission (a),
if interpreted as excluding every full-jet nonsymmetric stage9 point
extending to10, is false. The corrected low-jet/germ rigidity statement
above is the useful conclusion. Finite jets are not fields.

**LEMMA, hand proofs:** `linear_modes.md` gives the exact linearization

    Delta f=0, div v=0, (sym grad v)B=0, Kf=-B.v.

The contraction B.v is harmonic. Every nonzero Lie_K mode is equivalent
to a mode of V(B)={div v=0,(sym grad v)B=0}; explicit translation,
rotation and screw PDEs allow arbitrary complex frequencies. The true
zero mode on U has v=0. Generalized modes cannot be dropped. A further
exact affine-field reduction gives two scalar third-order equations;
their complete local solution classification is not proved.

**Exact modular finite scan, limited scope:** Among64 quadratic
axisymmetric rational seeds, 60 lie on U and all have maximal rank553
mod32003; four have G=0. No exceptional point was found in this sample.
This is not an exclusion of the exceptional set. Files:
`scan_symmetric.py`, `runs/quadratic_scan.json` and `.txt`.

## What remains open and why work stops here

The uncovered symmetric data are precisely those where the rank test
fails, for example

    Exc9={s in Sym9 cap U : every 553-by-553 minor of J9(s) is zero}.

This is a proper relatively algebraic set; emptiness on U is NOT proved.
Rank loss need not imply a branch. It could reflect additional finite
tails, an exceptional rigid stratum, or a genuinely flexible stratum.
A universal near-symmetry decision requires analysis of that set and,
if necessary, a nonlinear reduction there. The sampled ranks, the
dimension count, and ordinary Fourier modes cannot supply that step.

The bounded analytic affine-family attempt reaches an explicit
third-order scalar system but not a universal closure. Exhausting an
unparameterized exceptional determinantal locus by larger random scans
would not decide it. No further promising bounded calculation is known
within this lane. The independent far-from-symmetry stage10 question
also remains open; this work supplies local neighborhoods, not a cover.

## Reproduction

From the repository root:

    swarm/sw run X15 swarm/X15/certify_ranks.py
    swarm/sw run X15 swarm/X15/tail_example.py
    swarm/sw run X15 swarm/X15/scan_symmetric.py
    swarm/sw run X15 swarm/X15/audit.py

The final artifact audit passed; all outputs are below2MB. `NOTES.md`
records the reasoning, scope cautions, negative scan and stopping point.
No source, report, other lane, or bulletin file was edited directly.
