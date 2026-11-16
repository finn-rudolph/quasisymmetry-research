# Independent read-only audit of the X34 X33-slice reducers

This audit establishes the soundness of the changes relative to X33's
accepted exact constant-pivot model. It does not independently rederive
the M19 compatibility theorem or the X24 initial Z5 chart.

`swarm/X34/x33_model.py` is byte-for-byte identical to
`swarm/X33/model.py` at the time of this audit. Its output directory is
computed from `__file__`, so the copy correctly writes inside X34.
The scripts audited are `x33_generate.py` and `x33_affine_reduce.py`.

## Generation

For a=0 or 42, the fixed map sets k3_6=a and every other k3_j=0,
including k3_7=b=0. These are exactly the prescribed X33 third-jet
slices. The rank-two polynomial W=216-8a+16b is therefore the nonzero
constant 216 or -120. No nonconstant guard was dropped.

The generator initializes the existing rational compact model, verifies
its residuals through stage5, then performs stages6,...,10, with the
last step marked final. The last symbol kernel never enters the
compatibility equations and may remain free. The constant-pivot
eliminations solve equations c*x+g=0 with c in Q\{0} and g independent
of x. These substitutions preserve the whole solution set by an
explicit graph isomorphism and add no parameter restriction.

Skipping a span RREF is sound: RREF acts only on the rational coefficient
vectors of the finitely many polynomials. It replaces a list by a basis
of exactly the same Q-vector space; this preserves the generated ideal
and common zero set. Removing this optional operation can change which
subsequent constant pivots are exposed and the size of intermediate
expressions, but does not shrink the zero set. With `--no-span`, RREF is
skipped at all levels; without it, only the final one is skipped.

The terminal `X=[]` operation in `Model.step` occurs only after all final
compatibility rows have been formed. No future level is reconstructed.
Elimination then acts on the complete final equations, W and chart map.
The discarded X expressions are unused reconstruction data, not
constraints. Compact rows are complete on the earlier zero locus by the
accepted M19 theorem, as proved in X33's `audit_reduction.md`, section4.

Finally, multiplying each nonzero polynomial by a nonzero rational to
make its coefficients primitive integral and sorting the equations
preserves its ideal. Variables absent from every equation may be
forgotten; any reduced solution extends by arbitrary values of those
free coordinates. W is constant on both slices, so it cannot depend on
one of the forgotten coordinates.

## Constant-direction affine reduction

Let f_i be the current polynomials and construct a rational vector v
annihilating every nonconstant coefficient in every directional
derivative v·grad f_i. Choose a nonzero component k and normalize v_k=1.
The script's substitutions are

    old x_k = new x_k,
    old x_j = new x_j + v_j new x_k  (j != k).

This linear map is invertible (determinant one; subtract the same
multiples for its inverse). Every transformed f_i has derivative in
x_k equal to the constant v·grad f_i. If one constant c is nonzero,
its equation is exactly c*(x_k-rhs)=0 with rhs independent of x_k.
Substitution x_k=rhs into all other equations gives a graph isomorphism
with the reduced zero set over any characteristic-zero field.
If every constant is zero, every transformed polynomial is independent
of x_k and it is a free coordinate. Both cases can safely omit x_k.
Induction proves that all recorded steps preserve emptiness without any
new guards or denominator restrictions.

### Pivot-specific variant

It is sufficient to impose the constant-direction condition on one
selected pivot polynomial f_p, not on all f_i. Choose v with v_k=1 and
v·grad f_p=c in Q\{0}. The same invertible shear sends f_p to an
equation with derivative c in x_k, so it again has the global form
c*(x_k-rhs)=0 with rhs independent of x_k. Every other transformed
polynomial may depend on x_k in arbitrarily high degree: substituting
x_k=rhs remains a valid polynomial graph elimination. No requirement
on the other directional derivatives, and no parameter localization,
is needed. The verifier accepts `direction_scope='pivot'` on either
the step or the model and checks exactly this weaker sufficient
condition. A step with no pivot must still make every equation
independent of the omitted coordinate; it cannot discard a direction
merely because it is absent from one selected polynomial.

The implementation's `constant_coefficient()` API choice affects only
whether it executes; the coefficient must be extracted as the unique
coefficient of the already asserted nonzero constant derivative. There
is no mathematical issue if an unsupported accessor is replaced by that
extraction.

The separate script `x30/x33_affine_audit.py` imports no producer code.
It reads the saved steps, verifies the complete constant directional
derivatives, the invertible shears, each exact pivot identity, every
substitution, and final equations up to rational associates. It also
checks that only absent variables are omitted and the slice/guard
metadata is unchanged. Run it once the reduced output exists to obtain
an independent literal replay; existence of this script alone is not a
claim that an as-yet-unproduced artifact passed.
