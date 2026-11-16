# Pure-torsion modes 3 and 4: all-eta formal obstruction

**LEMMA (exact characteristic-zero certificates).** In X28's finite formal
near-axis P5 system, take B0=g=1, a unit circular base, sigma0=0,
stellarator symmetry, eta*nu!=0, and the phi-independent particular beta
branch through radial degree3. For either n=3 or n=4, suppose the first
axis variation has zero curvature component and a nonzero torsion
component proportional to cos(n phi). No such first variation extends
through second order in the axis amplitude, for any real eta, nu or
pressure profiles. Arbitrary second-order axis geometry and profile
changes are allowed.

The beta branch is forced if m*nu is not an integer for m=1,2,3. At a
resonance the statement restricts to that branch. By the highest-mode
lemma of `scope_audit.md`, the same exclusion holds if the first axis
variation has arbitrary lower modes and a highest nonzero mode n whose
curvature component vanishes and torsion component does not. Infinite
first Fourier support is not covered. These are formal obstructions;
no exact spatial field or universal nonexistence theorem is asserted.

## Source and extraction

Use the exact Laurent recurrence explained in `scope_modes.md`, with
physical derivative of Fourier key m given by i*n*m. For n=3,4 the full
base, first-harmonic and doubled-harmonic equations are stored in
`runs/scope_eta_mode{n}_e2.json`; the coefficient variables and sole
localization are x=nu^2, y=eta^4, xy!=0. The source model's first
curvature amplitude is one and its normalized first torsion is w.
Homogeneity in the first perturbation lets us recover the missing
pure-torsion chart exactly: retain the coefficient of w in the linear
rows, w^2 in the quadratic forcing, and both second-order geometry
columns K2,T. Constant base rows are unchanged. Rescaling the nonzero
perturbation amplitude normalizes torsion to nu/eta^2. There is no
restriction on its original nonzero real amplitude.

This is an exact homogeneous coefficient extraction, not a limiting
argument at large w. Its 17 extracted rows are
`runs/resume_modes_n{n}_torsion_all_eta_system.json`. Their only
saturation is sat*x*y-1. The audit checks all17 coefficient identities
against the original mode-specific raw model.

## All scalar branches are retained

In the extracted source order, the order2 block in (c20,c2c) has
exact determinant -48xy. At order3 the coefficient block in
(c31,c33,J,K) has rank3 everywhere on xy!=0: its rows(0,2,3),
columns(0,1,2) minor is -331776x^2*y^5, and the fourth row imposes
the pressure compatibility. That compatibility is -3/2 times

    -12 p y^2 + x^2 (85y^2-82y-3)
    + x[(16n^2-12)y^2+(-18n^2+24)y+2n^2] - 2n^2*y = 0,

for each of the two stated n. Its p coefficient is nonzero. The
remaining scalar freedom has kernel

    (-(y-1)/(4y), (y-3)/(24y), (y+1)/(2y), 1).

Adjoin this kernel amplitude to the four order4 variables
(c40,c42,c44,Q). The resulting five-by-five coefficient determinant is

    n=3: 10273695989760*x^2*y^13,
    n=4:   642105999360*x^2*y^13.

Thus every scalar datum is uniquely reconstructed on xy!=0, with no
additional excluded divisor. These are exact determinant identities,
not sample ranks. Their matrices and pressure formulas are in
`runs/resume_modes_n{n}_torsion_all_eta_structure.json`, and the complete
rational substitutions (numerators and nonnegative x,y denominator
powers) are in `runs/resume_modes_n{n}_torsion_reduced_stage4.json.gz`.
The independent polynomial audit substitutes them into all11 original
base/first equations and obtains zero identically. The determinant
chain proves necessity as well as sufficiency of the substitution.

The remaining six equations are affine in the two arbitrary
second-order geometry amplitudes K2,T:

    A_i(x,y) K2 + B_i(x,y) T + C_i(x,y) = 0, i=0,...,5.

They are stored in `runs/resume_modes_n{n}_torsion_reduced_system.json.gz`.
Their reduction from the original six quadratic rows is independently
verified after clearing only x and y powers and nonzero constants.

## Exact elimination certificate

Consistency requires every three-by-three minor of the augmented
matrix with rows (A_i,B_i,C_i) to vanish. This necessity holds even if
the first two columns lose rank. Take four minors, with row triples

    f0: (0,1,2), f1: (0,1,3), f2: (0,1,4), f4: (0,2,3).

Remove only nonzero rational content and powers of x,y from each.
For both n=3,4, the bidegrees (x,y) are respectively
(7,9), (8,11), (9,11), (9,10). The complete integer polynomials, removed
factors, and all matrix entries are stored in
`runs/resume_modes_n{n}_torsion_minors.json`. Every determinant has
been reassembled independently as its six signed products.

Form the three exact rational resultants in x of pairs (f0,f1),
(f0,f2), and (f0,f4). They are saved, with all integer coefficients,
in `runs/resume_modes_n{n}_torsion_resultant_x_0_{1,2,4}.json`.
Each satisfies

    R_0j(y) = c_0j * y^18 (y-1)^4 * H_0j(y),

with c_0j a nonzero rational number and H_0j primitive integral. The
three H degrees, for either n, are 94,91,93. Their reductions modulo
1009 preserve all three degrees and have an explicit three-polynomial
Bezout identity equal to1. Integer coefficient arrays, modular arrays,
and all three Bezout multipliers are in
`runs/resume_modes_n{n}_torsion_global_certificate.json`.

Degree preservation makes this a characteristic-zero certificate:
if the primitive integer H polynomials had a common nonconstant
rational factor, Gauss's lemma supplies a primitive integral factor;
its degree would be preserved modulo1009 because it divides each
polynomial whose leading coefficient remains nonzero. Its reduction
would contradict the recorded Bezout identity. Hence the H polynomials
have no common complex root. A common x,y zero of the four minors
therefore forces y=0 or y=1. The guard excludes y=0.

At y=1, the specialized f0 and f1, after nonzero rational-content
normalization, have degrees5 and6 in x and no removed x power. Their
reductions modulo1009 again preserve degrees and have a recorded
Bezout identity equal to1. Thus y=1 is also impossible. There is no
complex point of these necessary equations with xy!=0. In particular
there is no real point with x>0,y>0. This proves the lemma. QED.

## Independent audit and reproduction

`resume_modes_torsion.py` reuses the existing exact producer and audit
implementations with explicit mode-specific pathname substitutions;
it does not modify the original scripts. The producer computes
resultants with SymPy over Q[y]. The independent audit uses FLINT and
also reconstructs every Sylvester matrix and its exact Bareiss
polynomial determinant. It checks the source extraction, all11+6
profile identities, four selected augmented determinants, three
resultant polynomials, all degree bounds, and both modular Bezout
identities. The complete audits passed in0.51s and0.52s respectively;
outputs are `runs/resume_modes_n{3,4}_audit.txt` and
`runs/resume_modes_n{3,4}_audit_torsion_global.json`.

Minimal recheck, from the repository root:

    PYTHONDONTWRITEBYTECODE=1 swarm/sw run X30 swarm/X30/resume_modes_torsion.py 3 audit
    PYTHONDONTWRITEBYTECODE=1 swarm/sw run X30 swarm/X30/resume_modes_torsion.py 4 audit

The source-generation stages are export, structure, reduced, minors,
resultant --pair 0,1 (then 0,2 and0,4), and certificate. All outputs stay
inside X30, all coefficients are exact, and no nonlinear solver or
numeric residual is used in the proof. The original candidate prime101
failed degree preservation and was rejected;1009 passes every check.

## Why this does not settle mixed curvature/torsion modes3,4

The scalar coefficient blocks equal mode2's up to rational row scales,
but the forcing does not. Direct exact subtraction in the two order2
rows gives zero in the base row and, for n=3 or4,

    (n^2-4) [-2wxy +2wx +3xy^2 -3xy -y]

in the first-harmonic row. This identity is stored in
`runs/resume_modes_compare.json` and reproduced by
`resume_modes_compare.py`. Merely replacing nu by2nu/n or relabeling
Fourier keys is not a justified transfer of the mode2 certificate;
the unit circular base fixes a geometric scale as well. The mode3/4
nonzero-curvature all-eta systems remain open.

The separate `resume_modes_determinants.py` independently reassembles
both source scalar matrices, their global lower pivots, the pressure
compatibility, the kernel and the combined order4 determinant. It
imports no producer or guarded-arithmetic module. Both modes passed
in1.79s; `runs/resume_modes_determinants.json` and `.txt` record the
checks. Reproduce with

    PYTHONDONTWRITEBYTECODE=1 swarm/sw run X30 swarm/X30/resume_modes_determinants.py
