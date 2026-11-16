# X35 working memory

Status: FINISHED at local computational impasse; result.md written. Exact
degree-reducing equivalence proved and audited; toric system UNIT mod32003
in131.55s under4GB. No generic Q certificate, no all-eta theorem promoted.
All local and helper computations closed. Cluster handoff requested, not
launched by this lane; no external X35 result received at completion.

## Task and evidence boundary

Certify X30's six-variable `runs/generic_h.ms` unit ideal over Q, then
combine the exact chart cover into the all-eta mode-2 formal obstruction.
The cluster's unit ideals at 32003/65521 are CLAIMs, not Q proofs.
Only write X35; Python through `swarm/sw run X35`; six cores 6-11,
at most 4 GB and one heavy process. No network or package installs.

## Initial review

- Read README, SEARCH_INSTRUCTIONS, MISSION, requested referee sections,
  X30 result/theorem/certificate/cert_method, generic review/handoff, Z0
  and E0 proofs. Exact exclusions of D1,D2,D3,Z,E and eta=+-1 already exist.
- Original guard is g=x*y*D1*D2*D3*Z, not gE. Pressure reduction adds
  E=y-1-3w; its complement is independently excluded. Physical x,y>0.
- Existing 15-by-6 pressure module yields large necessary trivariate
  minors (8179+ terms); a naive repeated resultant may grow severely.
- Existing eta=1 proof succeeded with degree-preserving modular
  resultants plus exact rational kernels. Merely repeating modular
  Groebner solves cannot fill the characteristic-zero gap.

## Parallel read-only/math tasks

- `structure`: seek a smaller necessary exact system; owns
  structure_review.md and structure-prefixed scripts.
- `certificate_design`: prepare standalone exact-Q Singular Bezout
  generator and independent verifier, cert_-prefixed files.
- `scope`: audit all chart/hypothesis conditions; owns scope_audit.md.
Only parent syncs, and heavy computations are coordinated.

## Next round

Inspect original low-degree pressure/geometry structure, select a bounded
local probe that can produce a useful certificate, and prepare a fully
reviewable cluster package if the exact-Q core exceeds local resources.
Do not state the all-eta claim as proved without an exact certificate.

## Round 1 results

- LEMMA: original saturated generic_h ideal is scheme-isomorphic over Q to
  `toric_generic_Q.ms` via X=1/x,H=h/x,P=p*y^2/x^2,t=s*x^3. Degrees drop
  (17,16,16,21,23,24) to (12,11,11,15,17,18); no extra divisor. Complete
  proof `toric_equivalence.md`, independently checked `toric_audit.py`
  (`toric_audit.json`, verified=true). This is a reduction, not emptiness.
- Exact source/module audit passed21.444s: `source_audit/README.md`,
  `source_audit/runs/source_module_audit.json`. Checks full raw-to-generic
  provenance, five pressure reductions, fifteen module rows, solver input
  equality and guards g vs gE. No missing row or extra pivot discovered.
- Direct elimination of h increases rows to1734--5585 terms; no simple
  common h-column factor. Existing quotient module is preferable.
- Original 15x6 module std at32003 timed out60s, no decision. Toric pullback
  also did not return a basis at60s; writing its status then failed on an
  FLINT-integer JSON value (fixed by int conversion). Its solver is closed,
  log contains only MODULE_STD_BEGIN. This failure is not algebraic evidence.
- `cluster/cert_bezout.py` implements bounded exact-Q lifts and independent
  FLINT/Fraction verification; small unit/nonunit/modular smoke tests pass.
  Target jobs currently exported, not executed. Agent adding toric input
  and guard-power membership variant.

The toric msolve probe CLOSED normally: unit mod32003,131.55s, maximum
matrix82409x84968, pair cap100. Exact modular CLAIM only. Files
`runs/toric_msolve_p32003.{status.json,answer.txt,txt}` and coefficient audit.
Original cluster solve needed34min/24GB, so this changes the compute route.

Next heavy run: exact-Q degree-sorted toric lift,180s subprocess/4GB,
`runs/toric_Q_lift*`. Independent cluster-script review found append-mode
Singular writes corrupt repeated prefixes; helper is fixing them and
regenerating exports. A fresh local prefix is safe in the meantime.
Rank2 module over Q[P,W,X,Y] (five affine-H rows plus F*e1,F*e2) being
prepared as another smaller proof-producing route. No new guard needed.

## Round 2 results

- Toric Q lift CLOSED at180s timeout, no certificate. Rank2 module std
  mod32003 CLOSED at90s timeout before basis, no membership claim.
- `theorem.md` now states the exact algebraic reduction, sufficient
  certificate criteria, and the fully scoped CONDITIONAL all-eta theorem.
  No assumption that modular units imply rational unit was introduced.
- `cluster/README.md` is a concrete prioritized handoff; ASK synced for
  64GB/3h exact toric lift and five-variable guard-power fallback.
- Independent code review `source_audit/certificate_review.md` checked
  permutations, guard-power identity and toric scheme equivalence. The
  append-mode bug, replay primality check and timing provenance were fixed;
  repeated-prefix positive/modular/guard smoke tests passed.
- Regenerating the toric pressure module does not reduce its row supports;
  rank2 formulation avoids that quotient inflation but its bounded std
  probe did not finish. D3 divisor coordinates and further Laurent scalings
  did not lower degrees. Simple W->V+Y-1 reduces terms but not degrees.

Last local probe CLOSED: `runs/toric_guard2_Q_direct*`, exact-Q lift of G^2
in six nonsaturation rows (five variables),120s/4GB timeout, no certificate.
No mixed-mode/asymmetric search was started while the primary certificate
remains unresolved.

## Final handoff

- `result.md` is the authoritative outcome/evidence inventory.
- `theorem.md` explicitly distinguishes the proved coordinate equivalence
  and certificate criteria from the CONDITIONAL all-eta physical statement.
- `cluster/README.md` prioritizes the toric exact-Q lift, guard-power method,
  then optional rank2 method. ASK was synced; orchestrator must launch.
- `structure_review.md` records all useful and negative structural probes.
- The independent rank2 synthetic control passed twice at the same prefix
  and saved identical coefficient hashes. Its Q=true flag is ONLY for the
  synthetic source, never for generic_h. All target Q flags remain false.
- `runs/final_inventory.json` passed: input/job hashes match, source copies
  agree, Python scripts compile, all artifacts below2MB. Exact source and
  toric audits plus independent certificate-code review already passed.

Resume only with a new substantive exact elimination idea or external
certificate result; do not repeat the listed bounded timeouts or treat
another modular unit as a characteristic-zero proof.
