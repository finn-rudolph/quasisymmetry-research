# Exact-Q lift certificate jobs for X35

This package is a reproducible **pending computation**, not a certificate for
the near-axis target. Small positive, negative, and modular smoke tests pass.
The production target has not been run by this helper.

## Inputs and cases

`cert_sources.json` binds three byte-for-byte copies to their exact inputs:

- `cert_generic_h.ms`: all seven original generators, including the original
  saturation `g=x*y*D1*D2*D3*Z`. A verified Q identity for this input proves the
  generic-h ideal is the unit ideal without any new chart assumptions.
- `cert_generic_reduced.ms`: X30's pressure-reduced chart, saturation by `g*E`,
  where `E=y-1-3*w`. A verified Q identity excludes this chart only. X30's
  separately audited E=0 proofs complete the original generic-h chart.
- `cert_toric_generic.ms`: X35's exact toric transform of the original generic-h
  chart. This lowers the largest total degree from 24 to 18 and introduces no
  additional guard. Transfer to the original chart additionally uses X35's
  independently checked coordinate-change proof; a unit certificate alone is
  evidence about the exact transformed input.

The copies have characteristic 0 and expanded integer coefficients. The source
parser does not use `eval`, SymPy, or the solver's parser. It accepts only
expanded rational monomials and canonicalizes them. The optional modular path
reduces each arbitrary-precision numerator and denominator before writing to
Singular; it never sends oversized unreduced coefficients to a finite-field
parser.

Each input has two `.sing` exports, suffix `_original` and `_degree`. The latter
orders generators by total degree and then term count. Every manifest records
the permutation, and certificate collection maps multipliers back to the
original generator order before verification. Changing generator order is an
exact ideal-preserving operation, not a restriction on a branch.

## Cluster execution

Run from the repository root of a clean checkout after the orchestrator has
allocated resources. Requires Python with python-flint and Singular; the
optional `fraction` verifier uses only Python's standard library. The job is
serial Singular and can use a large-memory node. A useful first attempt is:

```
python swarm/X35/cluster/cert_bezout.py \
  swarm/X35/cluster/cert_generic_reduced.ms \
  --prefix swarm/X35/cluster/cert_generic_reduced_degree \
  --method liftstd --order degree --seconds 10800 \
  > swarm/X35/runs/cert_generic_reduced_degree_driver.txt 2>&1
```

Then try the original full input with a fresh prefix, or `--method lift`, if the
first route times out. Run one attempt at a time under the allocated memory
budget. A direct invocation of an exported `.sing` file is equivalent, provided
its stdout is saved in the matching prefix `.txt`; use `--collect-only` with
that prefix afterward. `--export-only` never launches a solver.

Local executions, including verifiers, must instead use `swarm/sw run X35`
with `SW_TIMEOUT<=10800` and `SW_MEM_GB<=4`; do not start a heavy local solve
without coordinating the lane's one-heavy-job slot. The README's plain `python`
invocation is specifically for orchestrator-authorized cluster jobs.

## Guard-power variant (five solver variables)

The toric input also has four exported jobs with suffixes `_guard1`, `_guard2`,
`_guard4`, `_guard8`. These omit the saturation variable from the solver and ask
whether `g^k` belongs to the six nonsaturation generators. Only after an exact
identity `sum a_i*f_i=g^k` has been found does the script reintroduce `sat` and
produce the original unit-ideal certificate using

```
1 = sum (sat^k*a_i)*f_i - (sat*g-1)*sum_{j=0}^{k-1}(sat*g)^j.
```

No high power of the guard is expanded in the Python exporter: Singular creates
`target=guard^k` after reading its factored expression. An example job is:

```
python swarm/X35/cluster/cert_bezout.py \
  swarm/X35/cluster/cert_toric_generic.ms \
  --prefix swarm/X35/cluster/cert_toric_generic_guard2 \
  --method liftstd --order degree --guard-power 2 --seconds 10800 \
  > swarm/X35/runs/cert_toric_generic_guard2_driver.txt 2>&1
```

Try k=1,2,4,8 sequentially or choose the first promising degree from a modular
probe. A failed membership for one k does not exclude membership for larger k.
The verifier always checks the final identity against **all seven original
saturated generators**, so no trust in this formula or the intermediate
Singular identity is needed. The toy `(x^2,sat*x-1)` at k=2 passed both exact
verifiers (`runs/cert_selftest_guard*`). This variant may be much smaller than
directly solving the six-variable saturated ideal; no timing or success on the
target is claimed.

## What constitutes success

Singular's `liftstd(I,T)` computes generators `G` with `I*T=G`. Only a one-element
basis `[1]` is exported. Singular checks `I*T=1` internally, but this check alone
is not trusted: the external verifier reads the **original input**, checks its
SHA-256, independently parses all rational multipliers, restores the generator
permutation, and multiplies the original polynomials in python-flint. It must
obtain exactly 1 in Q[x]. Successful verification writes
`.certificate.json.verified_flint.json` with `Q_unit_ideal_certified=true`.

Independent replay without Singular:

```
python swarm/X35/cluster/cert_bezout.py \
  --verify swarm/X35/cluster/cert_generic_reduced_degree.certificate.json
```

An additional implementation-independent sparse multiplication is available:

```
python swarm/X35/cluster/cert_bezout.py \
  --verify swarm/X35/cluster/cert_generic_reduced_degree.certificate.json \
  --backend fraction
```

This latter check uses dictionary convolution with standard-library exact
`fractions.Fraction`; it may require much more time than FLINT. Certificate
manifests bind all compressed chunks by hash. Raw and compressed multiplier
chunks remain individually below 2 MB. No huge unsplit multiplier file is
created. The solver cannot create a single file above 1.9 MB.
Every Singular chunk/count write explicitly uses `:w` overwrite mode; repeated
executions at the same prefix were tested and pass both rational verifiers.
Old files beyond the new declared chunk count are ignored. Solver and verifier
durations are recorded separately. Both export and replay validate a nonzero
characteristic by exact integer trial division (supported primes below 2^32).

## Outcomes and limits

- `EXACT_Q_UNIT_IDEAL_PASS` with a saved replayable manifest and verified report:
  exact Q certificate for precisely the chosen input.
- `NOT_UNIT_BASIS`: the chosen exact ideal is nonunit if the completed Singular
  calculation is independently verified; this tool only reports lack of a unit
  certificate and does not claim a solution.
- Timeout, killed process, incomplete multiplier output, hash mismatch, failed
  rational multiplication: **no conclusion** about consistency.
- `--prime p` generates and checks a finite-field identity. Even a successful
  `EXACT_MODULAR_IDENTITY_PASS` keeps `Q_unit_ideal_certified=false`. The modular
  multipliers can seed a later fixed-support/dual reconstruction, but this tool
  does not assume their supports or representatives stabilize across primes.

Unit ideals at two primes do not imply a unit ideal over Q. For example,
`(32003*65521*x-1)` is proper over Q but becomes the unit ideal at both of those
primes. An ordinary modular computation supplies no characteristic-zero rank
upper bound. A dual certificate would additionally need a complete exact
rational left kernel and a nonzero rational-rank minor, as in X29.

A computation over Q(y) could establish emptiness at generic y, but its
denominators introduce exceptional y fibers that must be retained. No
parametric-field result is promoted here to an all-y statement. If the full
lift is impractical, a future route is to use the exact pressure-module
reduction to create small determinantal consequences, then certify all
resultant degree drops and all exceptional leading-coefficient fibers.

## Smoke tests

Commands already passed locally through `swarm/sw run X35`:

```
... cert_bezout.py --self-test --order degree
... cert_bezout.py --negative-self-test
... cert_bezout.py --self-test --order degree --prime 32003
```

The positive ideal is `(x^2+y, y, x^2+1)` and its sorted permutation is `[1,0,2]`;
the precise tie order is recorded by the exporter and verified after
collection. The positive identity was checked with FLINT and Fraction.
The negative ideal `(x^2+y,y)` contains the origin and correctly does not create
a certificate. Modular success remains explicitly non-Q. Artifacts are
`swarm/X35/runs/cert_selftest_*`; these are tests of the pipeline, not evidence
for the generic all-eta theorem.
