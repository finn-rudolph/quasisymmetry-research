# M22 generic B(9): reduced characteristic-zero job

The original 46-equation, nine-variable Singular lift is already running
as orchestrator cluster job 29267109. This is a different, substantially
smaller route; do not launch another copy of that raw lift.

X34's exact reductions are independently verified by
`swarm/X34/m22/verify_reduction.py --source`. Under the assumption that
some quadratic coefficient of u is nonzero, two global polynomial
parametrizations and normalization by that nonzero coefficient reduce
the ideal to fourteen equations in six variables. A split at
`H=4*k3v0-13` gives:

- H=0: exact Q exclusion COMPLETED, 46-term literal Bezout identity,
  `swarm/X34/m22/theorem.md`.
- H!=0: two explicit polynomial pivot eliminations give ten necessary
  equations in four variables. The highest coordinates appear to degree
  at most four, while the high total degree (up to 16) is mostly powers
  of `k3v0`.

`m22_parameter.sing` treats `k3v0` as a transcendental coefficient,
solving over Q(k3v0) with only three polynomial variables. It computes
an ideal membership lift of 1 and writes each multiplier coefficient as
separate numerator/denominator/monomial records under
`swarm/X34/cluster/m22_parameter_*.terms.txt` (the relative path passes
through `swarm/X34/m22/../cluster`, which is the same directory).

Run from the repository root. A long single-thread job is sufficient.
Completion prints `PARAMETER_LIFT_DONE`. A timeout is no decision.
A lift must then be checked by

```
python swarm/X34/m22/parameter_lift.py ../cluster/m22_parameter 1 --verify-only
python swarm/X34/m22/verify_parameter.py ../cluster/m22_parameter
```

Local runs must replace the leading `python` by `swarm/sw run X34`.
The verifier clears all rational-function denominators and checks
`sum_i h_i*f_i=D(k3v0)` by exact rational polynomial multiplication.
This proves the B(9) conclusion only away from the finitely many roots
of the nonzero polynomial D and H. It does **not** prove the exceptional
roots harmless. The coefficient-field calculation is useful only with
its denominator polynomial retained, factored, and all relevant roots
subsequently treated. A nonunit result over Q(k3v0) would also need to be
separated from artificial H=0 behavior of the polynomial model; in the
coefficient field H is already invertible.

The full second jet remains fixed at `(1,1,1,1,-1)`, with the complete
M22 line conditions. This is finite-jet vanishing, not field existence
or nonexistence. Every artifact is under two megabytes; if a multiplier
file grows larger, split or compress on the cluster before returning it.

## Local trial results and second exported alternative

The parameter-field lift timed out after 60.01 seconds under X34's
4 GB cap; no Q(k3v0) membership result was returned. The direct
four-variable Q lift timed out after 110.01 seconds. Neither result is
an exclusion or a dimension determination.

`m22_fourvar.sing` is a standalone direct Q lift of the ten-equation,
four-variable necessary ideal. It writes the ten polynomial multipliers
to `swarm/X34/m22/h_nonzero_h*.txt`, then prints `LIFT_DONE`. Its output
can be checked (and compressed) with

```
python swarm/X34/m22/lift.py swarm/X34/m22/h_nonzero.json 1 --verify-only
```

If this unsaturated necessary ideal is unit, its exact identity together
with the completed H=0 certificate proves B(9) over the whole fixed
second-jet fiber. If it is nonunit, it may contain artificial H=0 or
T=0 solutions: this does not show the actual nonzero-alpha/H branch has
solutions. Add `sH*(4*k3v0-13)-1` and, if needed, `sT*k3v1-1`, preserving
both guards in any claim. The separate Q(k3v0) calculation already treats
H as invertible but still must retain its denominator locus.

These two improved jobs are alternatives to one another and to the
existing raw M22 lift; they should not all be launched automatically.
