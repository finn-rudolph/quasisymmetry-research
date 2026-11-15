# Independent audit of the all-eta generic exported system

Status: **PASS, exact arithmetic**, 22.846 seconds. The successful
`runs/audit_generic_n4.json` records all 17 source normalizations, all
11 first-order rows and all six quadratic rows verified. The log is
`runs/audit_generic_n4.txt`. This verifies an exported algebraic
equivalence; it does not assert that the system is the unit ideal.

The object to audit is `runs/normalized_mode2_generic.json` and its
expanded msolve input. It contains seven necessary equations in
`(K2,T,p,w,x,y)` and one saturation equation, with guard

    x*y*(2y-w-1)*(2y-w-2)*(y-w-1) != 0.

The first two nontrivial divisors are the order-2 and order-3 profile
pivots. The last is a chosen order-4 pivot, not the whole high-profile
rank-drop locus: an alternate pivot works on most of that divisor,
and the sole rank-drop point is `y=3,w=2`. The exported generic system
itself does not cover any of the three omitted divisor patches.

`audit_generic.py` imports neither `guarded_algebra.py` nor the exporter.
It implements these independent checks:

1. Lift each normalized raw equation back by `x=nu²`, `K2=k2`, and its
   recorded scalar/phase/nu factors. Its numerator must equal the original
   direct normalized recurrence coefficient exactly. The source
   denominators are checked against the original expressions.
2. Recompute the three chosen linear-block determinants from the unsolved
   source. Compare them exactly with the branch metadata and prove that
   their nonconstant factors are among the declared guards.
3. Substitute all ten saved lower-profile rational functions into all
   eleven original base/first-harmonic equations. Every pivot row must
   vanish, and the remaining row must equal the saved rational first-order
   compatibility exactly.
4. Substitute into each of the six doubled-harmonic equations, retaining
   both second-order geometry variables. Compare the resulting rational
   expression with the exported primitive polynomial and the separately
   recorded denominator, allowing only a nonzero rational scalar.
5. Match the saturation equation and the complete, fully expanded msolve
   input to the audited JSON. Parentheses are rejected in msolve polynomial
   strings to avoid the known parser ambiguity.

For rational substitution the independent evaluator uses ordinary
multivariate polynomial numerators and denominators. It computes their
common denominator by polynomial gcd/lcm operations, rather than using
the producer's vectors of prescribed guard-factor powers. Clearing the
common denominator then proves identities by exact rational polynomial
arithmetic. This is not a comparison at sampled parameter values.

All checks passed. The three invertible linear-block solves are
reversible on the declared guard. Thus the original eleven first-order
equations are equivalent there to the ten rational substitutions and
the one first-order compatibility. The six further rational identities,
with nonzero recorded denominators, prove equivalence of all retained
quadratic equations to the six exported polynomials. No second-order
geometry-column pivot or rank assumption is introduced.

This is an algebraic equivalence of the stated formal Fourier sectors.
Real parameters require `x>0,y>0`, and the inherited stellarator,
pure-first-mode and beta-branch hypotheses still apply. Even a real
common zero would not by itself prove axis closure, completion of other
Fourier sectors, convergence, or an exact spatial equilibrium.

## One geometry variable on the added Z chart

`audit_generic_h.py` separately audits `runs/generic_h.json.gz` and its
expanded msolve input directly from the now-audited two-geometry system.
It uses FLINT's literal ordinary-polynomial parser, without the producer
or its prescribed-factor rational algebra. `runs/audit_generic_h.json`
and `.txt` record a complete exact PASS in under one second.

Writing each quadratic row as `a_i*K2+b_i*T+c_i`, the exact global pivot is

    L = a_0+w*b_0 = 96*(2*y-1-w)*Z,
    Z = x*(y-1)*(3*y-2*w)-y.

On Z != 0, set `h=T-w*K2`. The first quadratic row uniquely gives

    K2 = -(b_0*h+c_0)/L,  T = h+w*K2.

Each of the other five rows is therefore equivalent to

    (L*b_i-(a_i+w*b_i)*b_0)*h + L*c_i-(a_i+w*b_i)*c_0 = 0.

The audit reconstructs these five expressions directly. Every removed
factor is multiplied back and checked exactly; its exponent and the
remaining nonzero scalar are recorded in the audit JSON. It also verifies
the first-compatibility polynomial, the new saturation and the full
expanded msolve strings. This proves equivalence on the original guard
and Z != 0. The separate Z = 0 system is not audited by this file.

The pressure compatibility has degree 3 in p, with leading coefficient

    48*y^6*(y-1-3*w)*(y-1-w)^2.

The factor `y-1-3*w` is not an existing guard. Thus this export correctly
does **not** pseudo-reduce higher p-powers; the audit verifies that the
recorded pressure pseudo-powers are all zero. No pressure-leading
coefficient zero stratum is discarded. The checker also supports and
verifies tracked pseudo-remainder identities if a future chart explicitly
makes that leading coefficient a unit.
