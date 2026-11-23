Last updated 2026-11-22 21:08 by X41 (Codex), independent assistant

# Independent audit of finiteness on the four original guard lines

**Exact certificates with the audited properness proof:** for each
r=-16,-8,2,8, the full ORIGINAL normalized stage11 incidence v_s0=1
has finite parameter projection on (h,g)=(tau,r*tau), tau!=0.
No all-parameter emptiness or enumeration of the exceptional values
is asserted. The separate h=0,g!=0 exclusion is in
`hzero_independent_audit.md`.

## Original sources and necessary linear-cube support

`check_guard_sources.py --line <line>` independently checks the four
source chains. It validates original-source hashes and rational/tau
units of the separately reduced affine models, and then replays every
row's exact weighted offset substitution. The offsets agree with the
regular low-normal maps and have identity linear part; no candidate
formula is imposed by this coordinate change. The source-normalization
is v_s0=1 and all removed row contents are rational/z units.

The checker replays every degree2 and degree3 no-product module row
operation, pivot snapshot and linear consequence. It checks each
normalized linear matrix and independently recomputes every selected
maximal minor used in the plane elimination, including each quotient
and z-unit remainder identity. Thus the selected plane polynomials are
necessary for nonzero offsets on the entire original guard line.
The upstream original-J triangular elimination is provenance/unit audited
but not independently reimplemented; the explicit arithmetic replay
starts at the unconditional original guard-affine artifacts.

`check_guard_curve_factor.py` independently recomputes all12 retained
B-resultants, their four exact common gcds and each actual cube factor.
The earlier r=2 metadata issue is corrected and checked: its support is
42Az-396A+53z^2+752z-1062, with A-leading zero66/7 and nonzero value
526254/49 there. The other supports have A-leading zeros-26/3,-10/3,
22/3, also with checked nonzero values. The universal old-chart T is
not substituted for the distinct r=2 factor.

Over Q(z)[A], the checked gcd identities show that every geometric
generic rank-drop point belongs to the corresponding linear support
L_r(A,z)=0. Passing from L_r^3 to L_r is set-theoretic here and is
explicitly limited to a geometric-point projection argument.

## Zero offsets

`check_guard_zero_offsets.py` independently extracts the actual constant
terms of the original shifted source rows. It checks their rational/z
unit normalizations, the necessary B-resultants, and the constant common
gcd in Q[A,z] for all four lines. This gives no geometric generic-z
zero-offset point because Q(z)[A] is a PID. It does not use the false
general assertion that multivariate gcd one implies a unit ideal.

## Finite model and complete function-field replay

`check_guard_function.py --line <line>` first checks over Q(z) that
the linear support is D(z)A+C(z), and that the actual source B equation
after A=-C/D and the recorded clearing power equals the stored cubic
finite-cover polynomial. It checks its true leading B coefficient.
All rational input coefficient denominators used by the model, matrix
and retained original equations are p-units for p=65521. Both D and
the cubic's leading coefficient have nonzero reduction. Thus they are
units over the DVR O=Z[z]_(p), and the cover is finite free of rank3.

The checker then works independently in Singular over F_p(z), not over
a fixed z specialization. It verifies every recorded coefficient inverse
and all scaled B-Euclidean traces. The resulting monic B modulus agrees
with the full-degree cover. It independently substitutes the actual
source linear matrix, replays every row operation and checks n-1
distinct unit pivots, their previous-column zeros, the final zero rows
and the normalized kernel direction. Here n=4 at r=2 and n=3 on the
other lines. These checks cover the entire finite algebra, without
assuming its cubic modulus irreducible or reduced.

The actual ORIGINAL shifted rows are substituted along that kernel
direction times a scalar. The computed scalar polynomials match the
certificate. Every scalar Euclidean operation and coefficient-unit
normalization is replayed, ending with gcd1. Finally, an original row
retains its full offset degree2 after specialization and has a checked
unit leading scalar coefficient. This verifies the projective point
at infinity as well as the affine scalar chart. All four completed
replays pass; no new Groebner basis is computed.

## Proof audit and conclusion

The scheme argument in `guard_generic_finiteness.md` is sound. Quotient
the finite rank3 cover by all necessary rank-drop equations and all
maximal minors of the full source linear matrix. This is a finite
O-algebra C. Its special fibre is the checked cubic algebra: all selected
relations have the checked monic gcd and the entire specialized matrix
has rank n-1. Unit pivots lift to units on C by Nakayama. The vanishing
maximal minors and the resulting invertible block give a free kernel
line over C, including every possible generic original nonzero offset.

Individually homogenize the selected original scalar equations to their
original offset degrees. The checked affine unit identity and the
degree-preserving infinity unit make their entire geometric special
fibre empty. This closed subscheme of Spec(C) times P^1 is proper over
O. A geometric generic point would force a special point by closedness
of the proper image, a contradiction. Hence the nonzero-offset generic
fibre over an algebraic closure of Q(z) is empty. Together with the
zero-offset check this excludes the whole normalized geometric generic
fibre. A finite-type incidence with nondense constructible image in the
z-line has finite image, and tau -> tau^-2 has finite fibres.

No flatness of the final quotient C is assumed. No arbitrary modular
affine unit ideal is promoted to characteristic zero. The finite base,
all coefficient units and the projective infinity check are essential.
Parameter denominator degeneracies are part of the unenumerated finite
exceptional set; none is silently asserted empty. Free tail coordinates
do not alter this parameter-projection conclusion.

## Evidence and checker diagnostics

The source manifests are `runs/check_guard_sources_<line>.json`;
the function-field manifests are `runs/check_guard_function_<line>.json`.
The common support and zero-offset manifests are
`runs/check_guard_curve_factor.json` and
`runs/check_guard_zero_offsets.json`. They hash source inputs, generated
Singular programs and logs. All retained files are below2MB.

The function-field emitter initially rejected a strict-parser '+-'
combination, then failed closed on Singular coefficient/exponent typing
and excessive expression nesting. The final emitter parses expressions
structurally, uses explicit coefficient numbers and integer exponents,
and flattens sums. Failed diagnostic logs are retained under
`runs/check_guard_function_initial_*`; none was treated as a result.
The final complete runs and planted-fault checks pass. This is an
internal independent exact/proof audit; referee grading is separate.
