# Independent audit of the all-eta generic exported system

Status: verifier prepared, substantial verification run pending. No PASS
or unit-ideal result is asserted by this file before a successful
`runs/audit_generic_n4.json` is saved.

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

If all checks pass, the three invertible linear-block solves are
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
