# X33 working memory

Status: active; read protocol, search brief, mission, X24 source/data descriptions,
and the requested referee sections. No new existence or exclusion claim yet.

## Scope and decisions

- Work only in this directory; Python through `swarm/sw run X33`; one heavy
  computation at a time, at most 4 GB. No network/packages. Root alone syncs.
- Target is X24's generic rational fixed second jet, chart29 of Z5, stage10.
  A finite-stage zero would not itself be a field or toroidal equilibrium.
- First implementation route: constant-pivot symbol elimination at successive
  levels, exploiting the fixed second jet before considering large rational
  769-minor Schur expansion. Preserve a lifted polynomial model as a safe
  alternative to expanded rational numerators.
- Audit already notes: X24 retained minor refers to original inverse-series
  E1,Q rows, not cleared F E1,F Q. Chart29 itself has only constant pivots,
  denominator lcm 480. Genuine guards are W and selected high-block minor;
  F0=1,C0=2,G0=2,|dp0|^2=1,H:H=34 are fixed nonzero constants.
- A unit ideal after arbitrary random sections is only a dimension probe;
  without genericity justification it is not a global dimension bound.

## Delegation

- `audit`: independent guards/elimination audit, writing audit_reduction.md.
- `structure`: transfer/weight reduction analysis, writing structure.md.
  Neither runs heavy computations; neither syncs or writes outside X33.

## Next

1. Implement polynomial sequential exporter; cross-check against saved circuits.
2. Record sizes/degrees and restricted exact modular probes.
3. Submit a concrete reproducible cluster generator/input with ASK, continue
   useful local structural work while awaiting results.
4. Finish only with result.md recording evidence and remaining limits.

## Round 1 implementation (active)

- `model.py`: division-free coefficient equations, exact constant symbol
  row-reduction, constant-coefficient substitutions and optional linear span
  reduction. Imports M19 ordering only; never writes into another lane.
- Initial stage7 run at32003 passed the chart's low equations identically;
  stage6 leaves1 equation after5 constant substitutions, stage7 leaves3
  equations after8 further constant substitutions. This is a model-size
  observation, not a solvability decision. Log `runs/initial_p32003.txt`.
- Independent code/circuit validation delegated, not yet complete.
- Full unrestricted-elimination export hit4GB at stage9 after a valid
  stage8 checkpoint (9 equations,24 active variables, degree7). No solve;
  process ended134, not evidence for or against solutions.

## Round 2 structural reduction and safer export

- Written proof `structure.md`: constant symbol and first-transfer pivots give
  a45-variable/45-equation degree<=7 lift of the entire fixed-second-jet
  stage10 locus. Two finite pressure-tail gauges c6=c7=0 reduce to43
  variables, with19 jointly affine. This is an algebraic reduction, no
  existence or exclusion decision. It covers the determinant-zero strata
  too, so W-saturated exclusion would be stronger than X24's Delta chart.
- `audit_reduction.md` independently checks constant guards, minor row
  convention, compact obstruction zero-set equivalence, tail gauges, and
  limitations of random dimension probes. W=216-8*k3_6+16*k3_7;
  Hnum:Hnum=544. Primes17,43 require special caution;32003/32009 are safe
  for the displayed constant guards/transfer factor.
- Compact exporter keeps only M19's complete Ccal conditions and eliminates
  only the newest previous-level parameters. Underlying set equivalence
  is inductive on earlier zero loci; no off-shell Phi identity is claimed.
- First compact full run completed stage9 (26 equations,37 active,
  degree6,103985 terms), then hit4GB at stage10. All local runs so far
  ended. A third full run with polynomial-context compression is active,
  300s/4GB, `runs/compressed_p32003.txt`.
- `validate.py` independent parser/circuit/M19 checks prepared, pending run.
  Next: validate, run restricted slices, prepare cluster generator/solves.
