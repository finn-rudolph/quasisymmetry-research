# Exact constant-affine compaction of final models

`compact_model.py` reads a rational or finite-field exported polynomial
model, including all chunked equation files. It substitutes only equations
of the form c*x+f(other variables)=0 with nonzero **scalar** c. Every
original variable, pivot equation, c, its reciprocal, stepwise RHS and
final reconstruction is recorded. There are no protected variables and
no implicit localized units. In particular, the equations W+4=0 and
W*iv_W-1=0 safely remove W and iv_W as -4 and -1/4 over Q (or their
residues at primes other than two).

The algorithm checks every pivot identity exactly and, after compaction,
substitutes the final reconstruction into **every original equation**.
Each result must be literally its corresponding surviving residual or
zero. All checks use python-flint polynomial arithmetic over the stated
coefficient field.

## Why it is reversible

For one pivot c*x+f=0, every solution has uniquely x=-f/c. Substitution
in all other equations gives the image of the solution set under
forgetting x; conversely each solution of the substituted equations lifts
uniquely by this formula. This is a polynomial isomorphism over the base
field because c is a nonzero field scalar. Induct over the recorded
pivots. No component is discarded and no variable-dependent denominator
is introduced.

Any variables absent from all final equations and from the rank scalar
are listed as `dropped_unconstrained_variables`. They remain genuinely
free and may be chosen arbitrarily when applying the final reconstruction.
The original exported solution variety is the product of the compact
core with this affine factor. Its dimension, when nonempty, is compact
dimension plus the number of these free variables. This does not recover
any higher-jet tails omitted by an earlier exporter.

If there are no retained variables, the output introduces an explicitly
fixed-zero dummy variable so that a point core has solver dimension zero,
not one. A retained variable used only by the rank scalar is identified
separately. All prior low-parameter names must be interpreted through the
reconstruction, since some may have been solved away here.

## Tests and use

Eighteen exact tests pass: six patterns over Q, F32003 and F32009,
covering constant rank/inverse guards, nonlinear RHS with subsequent
affine substitution, inconsistent affine equations, a surviving
quadratic core, and true fibers s=3/2 and rankW=-2. Every original and
added fiber polynomial is checked after reconstruction.
See `runs/compact_model_test.txt` and `.json`. No production model or
solver was executed by the helper while preparing this tool.

Run only through the lane wrapper, when the lane's heavy-job slot permits:

```
SW_TIMEOUT=60 SW_MEM_GB=2 swarm/sw run X29 swarm/X29/compact_model.py \
  swarm/X29/runs/a0_1_Q_L10.json --tag a0_1_Q_L10_compact \
  > swarm/X29/runs/a0_1_Q_L10_compact.txt 2>&1
```

Output and provenance remain under X29/runs, with equation and metadata
chunking to respect the two-megabyte artifact limit. A compact model can
be passed to `solve_slice.py` or `bezout_certificate.py`. A checked
constant-one certificate for the compact model, together with this
reversibility proof and recorded exact pullback checks, excludes the
original exported system in the same characteristic.

## Explicit specialization: a true algebraic fiber

`--specialize 's=3/2'` adds the equation s-3/2=0 **before** reversible
compaction. Likewise `--specialize 'rankW=-2'` adds a fixed-rank-value
constraint. Comma-separated assignments and repeated options are
supported, for example `--specialize 's=3/2,rankW=-2'`. The right sides
must be exact integers or fractions. The named variables must be present
in the source model's polynomial ring; an absent variable is rejected
instead of silently reinterpreted through an earlier reconstruction.

This operation restricts the source variety and is **not** equivalent
to its unspecialized ideal. Only the subsequent affine substitutions
are reversible. Metadata records the requested physical rational values,
their residues in the coefficient field, the added polynomial equations,
their indices, separate hashes of the source and augmented equation
lists, and the `specialization_history`. Pivot records distinguish
original equations from added specialization equations. Every reported
result must state this fiber restriction explicitly.

Example, using an alternate one-parameter model:

```
SW_TIMEOUT=60 SW_MEM_GB=2 swarm/sw run X29 swarm/X29/compact_model.py \
  swarm/X29/runs/a0_s_Q_L10.json --specialize 's=3/2' \
  --tag a0_s_Q_L10_s3over2_compact \
  > swarm/X29/runs/a0_s_Q_L10_s3over2_compact.txt 2>&1
```

No production specialization was run by the helper when adding this
option. Its s and rankW tests verify the augmented-to-compact identities
exactly over Q and both primes.
