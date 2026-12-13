# Changes to PROTOCOL.md after its commit

- 13:05 EST. Clerical: the header of PROTOCOL.md says "Written 13:20–13:35". Those times were my estimate; the
  workstation clock shows the protocol was committed at 13:03:59 EST (commit 2888338). The commit time is
  authoritative. No content change.
- 13:14 EST, before any T2/T3 outcome and before any survey (T0/T1) output. Clarifications forced by the data or
  left open by the protocol:
  1. **LSP53 has only three Boozer surfaces** (s = 0.05, 0.47, 0.95), so its "held-out" surfaces coincide with
     its training surfaces. It enters T0 and T1 on its three distinct surfaces and T2(a) (training regret) only.
     It is excluded from every held-out criterion (T2 b–d, T3).
  2. **Held-out set per configuration** = the S_H surfaces that differ from all S_T surfaces (nearest-surface
     rule can make them coincide).
  3. **Non-simple wells in T2/T3.** A direct value over a set of surfaces and a band is undefined if any of those
     surfaces is non-simple for that band (`direct.py` topology check). A pool's decision for a criterion is
     made only if all its candidates are defined for that criterion; otherwise the pool is excluded from that
     criterion and the count is reported. A T3 comparison likewise needs all compared steps defined.
  4. **Refined re-evaluation in T2** (protocol: "at least one pool per F configuration"): pool 0 of each
     configuration, for the candidates picked by R, Q1 or E and the three best by the base-grid direct value of
     each criterion. Regrets of pool 0 are recomputed from these.
  5. **Score per candidate**: the frozen kernel's quadratic form is evaluated for every candidate. When the
     frozen guard rejects a candidate's coefficients, the value is still the frozen formula (guard-bypassed) and
     the count of such candidates is reported, because the protocol excludes items only by the direct topology
     check.
  6. **E in T2** is the nonlinear E of each candidate field; in T3 the step uses E with denominators frozen at the
     base field (as pre-registered) and is evaluated nonlinearly.
- 13:21 EST, after the T0/T1 survey, **before any T2/T3 computation**. The survey shows the design band
  non-simple on every NCSX, LSP53 and QAasym surface, and on HSX at s = 0.10 and 0.94 (score also inapplicable at
  0.94). Consequences, all by the existing rules: NCSX is excluded from T2/T3 (score inapplicable at training
  surfaces); LSP53 and QAasym have no defined direct value at any training surface, so T2/T3 are not run for them.
  **Secondary analysis S (amendment, labelled):** besides the pre-registered rule of change 3 (a set is undefined
  if any surface in it is non-simple), report T2/T3 also with surface-level exclusion as in PROTOCOL.md §3: per
  pool (T2) or per configuration (T3), drop the surfaces where any compared field is non-simple in that band,
  and evaluate the criteria on the remaining surfaces of the set. Decided before any T2/T3 outcome. The
  pre-registered rule stays primary.
  **F2 (LS54)** is added to the survey now (time allows) and enters T2/T3 by the same eligibility rules.
- 13:28 EST (workstation clock), **before reading any T2/T3 output** (runs in progress). Post hoc numerical finding: the
  pre-registered base direct grid (16 q nodes, 48 tau nodes) under-resolves high-frequency ripple
  (|m+k/w| up to ~90). On QAasym s=0.5 in the linear limit it was 22% high; with (64 q, 256 tau) it agrees with
  the frozen score to 3e-4 (`res_QAasym.txt`). Convergence on the actual fields (`conv.txt`): QHb5 base error
  2e-4; HSX base error 0.4% (s=0.5) and 1.0% (s=0.8) in the design band, converged to ~0.1% at 64–96 q nodes.
  Decision: keep the pre-registered grids and tie rule as primary (the tie rule already uses the base-to-refined
  change, ~1% for HSX). Add, as a labelled resolution check, a re-evaluation of every HSX T3 step and of the
  T2 pool-0 decision candidates on grid (64, 64, 256, 1024). The QAasym/LSP53/NCSX exclusions are by topology
  (non-simple at every grid tested), not by this numerical error; their base-grid D_lin/D_b values in the
  survey are meaningless and not reported as fidelity.
