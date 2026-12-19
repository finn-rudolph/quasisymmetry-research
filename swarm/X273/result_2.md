# X273 · Mixed profile matrices for pressure 25

**PAUSED at ORCH's 19:33 request.** No mathematical GAP identified.
There are two inherited admissions and no new ones. ORCH owns the
[direct retry](cluster/README.md#retry) at `ab47aa8`, job **33341965**.
Its kernel verdict is pending. X274 owns the two modular projections.

| Target in `QS.ClockCurve.Curve.Mixed.Jet` | Checked reduction in `QS.ClockProfile.Kind` | Required to close the original admission |
|---|---|---|
| `exclude_fast` | `fast_exclusion` | `fast_checked : fast.Checked` and `fast_projection : fast.Projection` |
| `exclude_linear` | `linear_exclusion` | `linear_checked : linear.Checked` and `linear_projection : linear.Projection` |

## Diagnosis and correction

In job 33331043 on `1ab9c7a`, the application built. Direct failed
after 858 s wall, 751 s user and 36 s system, with 38,999,852 KiB
maximum process RSS. On each profile Lean reported a stuck list
comparison in the identity obtained by substituting E = τ + R/2 in
Q₃. In Lean 4.36, `doKernel` in `Lean/Elab/Tactic/Decide.lean` can
report the elaborator's fallback diagnostic after a kernel exception.
This message alone does not establish that the identity is false or
locate the original kernel exception.

[Diagnosis](Diagnosis.lean) isolates two questions. Reproduce from
the repository root with

```sh
SW_MEM_GB=5 SW_TIMEOUT=500 swarm/sw lean-pressure X273 lake lean ../swarm/X273/Diagnosis.lean
```

* Both profiles gave **true** for the shear, the two inverse checks
  and the quotient of M₃ by Rc. Q₃ has 11 terms and M₃ has 26.
  [Output](diagnosis.txt) gives the coefficients in the basis (1,G).
  This interpreter cross-check uses the actual packed inputs and
  tabulates each requested intermediate through order two or three.
  Products at order j use only coefficients through j, and later bumps
  leave those orders fixed. Earlier interpreter probes that left these
  series as functions timed out, including the full order-six probe.
  No interpreter computation is used as proof.
* Decoding Q, C, M gives 45, 241, 763 terms. A synthetic nested read
  with lengths 763, 241, 241, 45, all but the last term of each read
  zero, reproduces `(kernel) deep recursion detected`. The identical
  test passes with `maxRecDepth 1000000`. The guarded failure is
  deliberate. One isolated read of length 763 had passed even at
  the default. This is evidence for a recursion problem in the full
  calculation, whose verdict still requires the cluster.

The only pressure change from the first cluster revision is the
scoped recursion allowance in [Direct](../../lean-pressure/QS/Proofs/ClockProfileDirect.lean).
The original propositions and both `decide +kernel` proofs remain
intact. No data changes for X274, no frozen changes proposed, no
change to the proof of soundness. The retry reuses the successful
application cache. The four targeted [axiom queries](direct.in)
follow its build.

## Proof and remaining application

The [earlier report](result_1.md) details the reduction and reproduction
commands. The 14 [core queries](core.txt) on the application built
at `cb35808` use only the three permitted axioms. The reduction covers
both embeddings, every amplitude, and both exceptional values. Moving
the factor to the vector avoids dividing by a possibly zero value.
Elementary column replacements and weighted degree bounds replace
expanded determinant tables. The [registered hints](REGISTER.md)
supply the cancellations needed to sharpen the degree bounds. Their
hash is unchanged. No intermediate jet or matrix table is retained.

When both jobs and the X274 application pass, import
`QS.Proofs.ClockProfileDirect` and `QS.Lib.ClockSylvesterApplication`
in [ClockMixedPoleProjection](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean).
Use `fast_exclusion fast_checked fast_projection hg h` and
`linear_exclusion linear_checked linear_projection hg h` in the
two original proofs, with `QS.ClockProfile.Kind` open. Check that
module and the axiom closures of the two targets and four callers.
The original admissions remain until those inputs are available.
