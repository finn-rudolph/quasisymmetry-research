# X261 · Statement 13 · Provisional report

**PAUSED for ORCH at `1c07432fa9167d662bc5356fab7c6c22286f4f49`.** Use the
[stage-2 commands and axiom probes](NOTES.md) with the preserved
`run-33577967-3` cache. ORCH owns JOBS and the package register.
The single changed [draft row](REGISTER.md) has SHA-256

```text
7ef7a81032b741794a302f649b184a6a0555a737186a5e4420033098a72288ee  QS/Data/TransverseAlgTaylorRows.lean
```

## Diagnosis and fix

[Job 33577967](INBOX.md) at `fc8f27f` built all eight stage-1 inputs.
The twelve direct axiom queries used only standard axioms. The seven-target
stage-2 build ran for 3:25:16 (28,280.23 s user, 683.87 s system, maximum
process RSS 31,926,156 KiB). It stopped with a single error in
[`Rows.rowN`](../../lean-pressure/QS/Data/TransverseAlgTaylorRows.lean#L1959).
The Path probes and top proof dependency check were never reached.

The [generator](../../lean-pressure/gen/transverse/curve/table.py)
uses one 1,136-term Taylor expansion of the corrected N row to extract
coefficients 4 and 6. The first `simp only` at line 1959 exceeded Lean's
default 100,000 steps. The subsequent profile simplification at line 1964
traverses the resulting expression, so both calls now have a finite
1,000,000-step limit. Only the first failure was observed. The Riccati,
Q, C and M row proofs reported no such error, and the same generator's
Taylor jet calculations built successfully. No other budgets changed.

[`Rows.moments`](../../lean-pressure/QS/Proofs/TransverseAlgTableRows.lean)
needs both N coefficients to assemble the 20 fast-point equations. The
calculation remains one identity with the original terms, slot orders,
guards, rewrite lists and final linear combinations. The [driver](../../lean-pressure/gen/transverse.py)
regenerated all 116 outputs in scratch. The other 115 matched byte for
byte. Removing precisely the two local settings recovered the original
TaylorRows file at `fc8f27f`, and the targeted forbidden-construct scan
passed. Reproduction from this checkout uses

```bash
swarm/sw run X261 lean-pressure/gen/transverse.py --check
git diff fc8f27f 1c07432 -- lean-pressure/QS/Data/TransverseAlgTaylorRows.lean
```

No local Lean ran. The workstation lacks cached `TransverseInvMid`,
`TransverseInvRawNormal` and `TransverseInvN` prerequisites, so a build
would repeat large cluster calculations. The new limits remain to be
verified by Lean. No optimization changes or timing trials were made.

The one potential saving I see among the checks over 15 minutes is to reuse `Jet.weightC1_eq` and `Jet.weightN1_eq` at `H = E` in ScaledRows for its C and N homogenizations (rescaling by 32/24 and 960/180 respectively), with no measured speedup and no similar shortcut apparent for Origin, Isotropic, SignedForms, the RawNormal successors, ForceN or the other distinct substitutions and bounds.

## Statement status

`QS.TransverseKernelRigidity.proof` remains unfinished. No new GAP,
`sorry`, change to the mathematical argument or proposed change to a
frozen statement. The rerun must confirm the six local Path closures
and exactly these inherited open steps.

* `Fast.Projective.curves` needs the classification of principal curves.
* `Path.no_other` needs exclusion of the smaller directions in the p chart.
* `Path.iso_limit` needs the isotropic limit when p dominates.
* `Path.fast_center` needs the invariant section and passage to the fast point.
* `Path.fast_grading` needs a positive grading retaining an angular coordinate.

All 290 superseded originals remain pending the joint verdict. X263,
all frozen sources, the vacuum project and the main registers are unchanged.
See [result_1.md](result_1.md) for the calculation comparison and deferred
cleanup, [result_2.md](result_2.md) for the pole and
[result_3.md](result_3.md) for RawNormal.
