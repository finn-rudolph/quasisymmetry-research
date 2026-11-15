# Exact projection calculations with Singular

`parameter_eliminate.py` accepts the JSON models exported by
`parametric_model.py`. It writes only in X29. No run of this script alone
establishes existence of a real field; it calculates finite polynomial
systems over the stated exact field.

## Polynomial elimination

For a one-parameter model, for example:

```sh
SW_TIMEOUT=650 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/parameter_eliminate.py swarm/X29/runs/line_s_p32003_L11.json --mode eliminate --seconds 600 > swarm/X29/runs/line_s_projection.txt 2>&1
```

The default parameter list comes from `invariant_chart.low_parameter_names`.
An explicit `--parameters h,s` may be used. All remaining variables,
including auxiliary inverse variables, form the high block. The Singular
ring uses a high-first block order `(dp(nhigh),dp(nlow))`. The low-only
members of its exact Groebner basis generate

    I intersect K[low parameters].

The elimination theorem justifies taking these low-only members directly.
Output prefixes are `ELIM_POLY:`, `PROJECTED_CLOSURE_DIM:` and `UNIT:`.
All explicitly exported inverse relations are retained. In particular,
saturating by W and low h/s guards is not forgotten when projecting.

An elimination ideal defines the **Zariski closure** of the parameter
projection over the algebraic closure of K. Its zero set is not
necessarily the exact set of parameters admitting a lift. Even a zero
elimination ideal means dense projection, not that every parameter value
lifts. Nonzero equations give necessary parameter conditions. A unit ideal
excludes every point of that localized model over the algebraic closure
of the calculation field. Finite-field results do not imply Q/R results.

## Rational-function coefficient field

Use `--mode generic` to replace K by K(s) or K(h,s), keeping only high
variables as polynomial variables. This can reduce computation substantially.
It inverts **every** nonzero parameter polynomial, not only the originally
listed h/s guards. Therefore a generic unit ideal excludes the generic
fiber only; exceptional parameter fibers may still exist. A non-unit
ideal is not evidence of a real point or of a field.

With `--certificate`, after a unit result the script requests
`lift(I,ideal(1))`, checks the exact identity

    sum_i I_i * multiplier_i = 1,

and saves nonzero multipliers (`CERT_COEFF:`). It also records the
parameter denominators of all multiplier coefficients (`EXCEPTION_FACTOR:`).
Their product is a nonzero parameter polynomial D. Clearing denominators
shows D belongs to the polynomial ideal, and the identity specializes at
any parameter value where every listed denominator is nonzero. Thus
these factors give an explicit exceptional **superset** to study separately.
They do not classify fibers on D=0. The original localization conditions
continue to apply.

Without a completed lift certificate, a generic unit result gives no
explicit exceptional polynomial. Intermediate Groebner denominators alone
are not being presented as a complete exceptional-locus description.
The lift can cost more than the basis computation and remains under the
same total subprocess timeout. A timeout after `UNIT:1` but before
`CERTIFICATE_END` records that limited progress and does not claim a
completed certificate. The metadata distinguishes those outcomes.

## Fields, resources and reproducibility

The calculation preserves the model's characteristic by default.
`--prime p` explicitly allows reduction of a rational-input model modulo p;
an already modular model cannot be moved to another characteristic.
Metadata records both characteristics and the Q-reduction flag. There is
no heuristic real/complex inference.

`--engine std` is the default; `slimgb` is an alternative. `--emit-only`
writes the source/metadata without starting Singular. `--show-basis` also
prints the full basis, but low-only output is normally enough. Solver
stdout has a 1.9MB file limit; source artifacts are kept below 1.7MB.
Larger source is read through an inherited memory-file descriptor and is
reconstructible from the saved model, script, options and source hash.
The parent wrapper supplies core and memory limits; `--seconds` supplies
the solver timeout. Exceeding any limit is an incomplete computation,
never an algebraic conclusion.

## Additional W+2 chart for the h=0 slice

For the second jet `(a,h,k,r,t)=(1,0,1,1,1)`, the two recorded level-seven
polynomials have k5v4 coefficients proportional to W+2. Over F32003 the
coefficients shown in the exported equations are

    21314 W + 10625 = 21314 (W+2),
    64 W + 128 = 64 (W+2).

This exact observation suggests the exhaustive algebraic cover:

* W+2 != 0: introduce j with (W+2)j=1, solve one equation for k5v4,
  and substitute the resulting polynomial expression involving j;
* W=-2: substitute that value and retain every remaining equation.

The relation W*ivW=1 remains in both branches; it is automatic at W=-2
only in characteristic different from two. Adding a reciprocal and
substituting an affine pivot is reversible on the declared open branch.
No assertion that the same coefficient formula holds over Q or at other
primes is made from these modular coefficients alone; it should be
regenerated in the desired arithmetic.

A generic-field computation over K(W) performs the first sort of division
without tracking W=-2 automatically. It must not be called an exhaustive
classification. For a compressed jet reconstruction, branch before the
large stage-eight/nine expansions, retain the pivot reconstruction, and
export the reciprocal relation. Root is implementing or scheduling the
actual chart test; this note records the exact branch logic only.

The `--parameters` option also accepts an existing model coordinate such
as `rankW`. This is useful on the h=0 fixed-second-jet model:
`--parameters rankW --mode generic --certificate` computes over K(W).
The metadata records that rankW is an `other_model_coordinate`, rather
than a second-jet parameter. Its generic-fiber conclusion remains only
a conclusion away from a potentially exceptional algebraic subset of W;
a completed lift denominator list provides an explicit exceptional
superset. In particular W=-2 must not be silently discarded.

## Lightweight smoke validation

Both modes were checked over Q on the explicitly synthetic system
`I=(s*xx-1,xx-yy,yy^2-1)`, which is not a vacuum jet. Polynomial elimination
returned exactly `s^2-1`, projected closure dimension zero, and a non-unit
model ideal. Generic Q(s) elimination returned a unit ideal; its recovered
three-multiplier identity checked exactly and its sole denominator factor
was `s^2-1`. Both status records say `completed: true`. These checks took
less than one second and all processes ended. Files are
`runs/parameter_eliminate_smoke_model*` and
`runs/parameter_eliminate_smoke_{eliminate,generic}.txt`.
