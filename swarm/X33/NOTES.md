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
