# Exact Q certificates for two improved X33 slice models

These two ideals remain unproved empty over Q. They are the original X33
fixed-third-jet targets, expressed by equivalent smaller polynomial models.
No new guard has been introduced. All paths below are relative to the
repository checkout; every output is inside X34.

## Recommended jobs

Use one CPU, initially64GB, up to3hours for each job. No generation of
the large full-X33 core is necessary. Python needs existing python-flint.

```
python swarm/X34/x33_certify.py swarm/X34/runs/x33_a0_lll.json --tag x33_a0_lll_lift --method lift --run --seconds 10800
python swarm/X34/x33_certify.py swarm/X34/runs/x33_a42_lll.json --tag x33_a42_lll_lift --method lift --run --seconds 10800
```

The commands obtain a Singular lift, emit each multiplier in bounded750KB
chunks, and independently multiply the complete rational identity with
python-flint. The pure Singular sources are also saved as
`runs/x33_a{0,42}_lll_lift.sing`. They can be run alone, but the solver's
return status is not a certificate: verification is mandatory afterward.

```
python swarm/X34/x33_certify.py swarm/X34/runs/x33_a0_lll.json --tag x33_a0_lll_lift --verify-only
python swarm/X34/x33_certify.py swarm/X34/runs/x33_a42_lll.json --tag x33_a42_lll_lift --verify-only
```

The saved `.input.json` ties equation ordering, scalar multipliers and
hashes to the original rational model. Return all `.input.json`, `.json`,
count files, `.txt.gz` multiplier chunks, and status/log files. No artifact
exceeds2MB. No success is accepted unless `sum h_i*f_i=1` exactly over Q.

## Scope and independently checked reduction

Both targets fix X24's generic rational second jet. They fix
`k3_1,...,k3_9=0` except `k3_6=a`, for a=0 or42. The constants are
`W=216-8a` (216 or-120), `L=a-42` (-42 or0); thus all rank-two guards
are automatic and no L-localization is imposed. In particular the a42
slice is a separate rank-drop stratum, not part of X24's 769-minor patch.

Exact generation from the copied X33 Model skips optional rational span
row reductions to keep coefficient heights smaller. Pivot-specific
polynomial shears and global constant-coefficient elimination give:

|a|Equations|Variables|Degree|Max integer coefficient bits after LLL|
|---:|---:|---:|---:|---:|
|0|18|7|5|184|
|42|21|9|5|173|

The independent `x30/x33_affine_audit.py` verifies every shear and exact
substitution. The LLL transformation is an integer unimodular matrix;
`x29/x33_lll_verify.py` checks detU=-1 and every polynomial identity
against the preceding generator set. Proofs and provenance are in
`x30/x33_generation_audit.md`, `x30/x33_pivot_lemma.md`, and
`x29/x33_lll_proof.md`. These statements preserve all algebraic branches.

A verified Q identity excludes only the stated finite-stage10 slice over
every characteristic-zero field. No finite jet constitutes a field;
these exclusions do not decide the full second-jet family or nested tori.
Timeout, memory failure or missing multipliers give no mathematical result.

## Alternative: normalized rational dual certificate for a0

The pre-LLL a0 model already has a literal modular Bezout identity.
Its support defines a6398x6386 rational matrix A. An exact nonzero
4594-square minor modulo32003 (determinant19591) is saved in
`runs/x33_a0_rank.json`. This proves only rank_Q A>=4594.

If the COMPLETE normalized rational left kernel has1804 rows and
annihilates the constant RHS, the opposite rank bound and hence rational
membership follow. The copied X29 dual tool enforces every condition:

```
python swarm/X34/cert_tools/dual_certificate.py swarm/X34/runs/x33_a0_rank.json --prime 1000000007 --tag x33_a0_dual
```

Continue with distinct primes below2^31, using the same tag and the same
fixed pivot rows/columns. Use16GB initially; this is a deliberately
secondary route because the left kernel may be dense. No prime count or
reconstruction alone proves anything. A success must have
`verified_characteristic_zero=true`, then replay:

```
python swarm/X34/cert_tools/dual_certificate.py swarm/X34/runs/x33_a0_rank.json --tag x33_a0_dual --verify-only
```

That replay exactly checks all rational left products, full normalization,
the constant RHS, and the nonsingular modular minor. This is the complete
dual criterion proved in X29's `dual_certificate.md`, not an assumption
that characteristic-zero rank equals modular rank.

The first prime1000000007 completed locally in78.7seconds. Its1804
normalized left vectors have2,113,596 nonzero entries; every column and
the constant RHS passed the exact modular checks. Rational reconstruction
at30bits failed, so there is no Q certificate yet. The complete modular
basis is saved in bounded compressed chunks under `runs/x33_a0_dual*`.

An optional standalone continuation reuses that completed record and
tries at most30 primes,240seconds per prime and7000seconds overall:

```
python swarm/X34/cluster/x33_dual_continue.py
```

Use16--32GB and one CPU, up to2hours. This is an alternative to the a0
Singular lift, not a requirement to run both. A completed rational proof
must end `EXACT_Q_DUAL_CERTIFICATE_REPLAYED`. Timeout, failed-prime,
modular-basis, CRT and coefficient-reconstruction outcomes are all
inconclusive unless the full exact products and independent replay pass.
