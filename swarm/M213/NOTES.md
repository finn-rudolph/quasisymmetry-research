STATUS 08:58 | now: committing the full chain and requesting cluster replays of 4 stage checks | since last: c43_input is proved from c43_identified up to 4 named sorry lemmas (a4_check, b4_check, pu_check, pv_check: exact eqvO statements); Pu/Pv reduced to entries modulo u^2, u^3 (PressureQuarticTrunc, ChainU), mirror agrees with the full route; data re-emitted, register rows; a4 and pu replays killed at 4 GB locally | next: swarm/sw ask M213 stages, check.sh, result.md

## Plan (for a fresh agent)
- Target: QS.PressureInput.c43_input (lean-pressure/QS/Lib/PressureInputIdentification.lean), keep statement.
- Route: five_C43 (QS/Lib/PressureQuarticU.lean): 5 C43 = [u v^3] Pv(F) - 4 [v^4] Pu(F), F = beforeFree d 4 (shape d 3).
- Variables vars4 (QS/Lib/PressureQuarticVars.lean): 39 B40, 40 b31, 41 b33, 42 P7, 43 T7.
- Shape d 3 and Pu, Pv of it at degree 3: M205's x3T, puxL, pvxL via pilotIns_ok4 (same tables).
- F stages: tt from pux/pvx (shiftU/shiftV, no heavy check), a (longO 4), b (jacO 3), then W(F), Pu/Pv entries.
- Python sizes (swarm/M213/explore/sizes4.py): TT 5.8k, A 15.7k, B 12.3k, F 36.5k terms, W(F) 105k, Pu 67.6k, Pv 49.4k;
  needed entries Pu[0,4] 5188, Pv[1,3] 5317 terms, jet 3576. C43 ok at 360, fails at 359.

## Log 08:42
- rates4 must be in increasing variable order (compsOk): inserted (11,P7) after P5 and (18,T7) after T5. Mirror now models compsOk.
- Stage a4 (eqvO aStage a4L) under lake build: "(kernel) deep recursion detected" after 35 s. Cause: non-tail folds on
  long polynomials (orAll = foldr Nat.lor, redP = insertion foldr, gcdT foldr) -> recursion depth = poly length;
  degree-4 entries 3-10k terms vs <= ~2k at degree 3. Testing with `lake env lean -s 1000000` (1 GB thread stack).
- Cost model (gen --cost): a4 ~147k monomial products, b4 ~158k (30x M205's a3/b3 at 12-16 s); Pu/Pv entries with
  u-truncation (PressureQuarticTrunc: RepU = represented modulo u^(a+1)) much smaller.

## Log 08:58
- "(kernel) deep recursion detected" is Lean's maxRecDepth (default 512), not the thread stack: `lean -s 1000000`
  and `ulimit -s 2000000` changed nothing (same failure at 37-44 s); a probe of a 320k-deep non-tail fold passes
  at the default stack; `set_option maxRecDepth 1000000 in` gets past it.
- Then a4 under the 4 GB cap: killed for memory after 57 s (lake env lean). StagePu (entries modulo u^2):
  killed at 3.9 GB max RSS after 52 s (user 33 s). Both need the cluster (ORCH 08:48 in INBOX: send larger
  degree-4 tests to the cluster).
- Reduction of what is computed (certificate plan 5): Pu needed modulo u, Pv modulo u^2 (five_C43 reads [v^4] Pu,
  [u v^3] Pv). PressureQuarticTrunc: RepU (represented modulo u^(a+1)), ufO filter sound (repU_uf), WOf/PuOfU/PvOfU
  with products filtered at u-degree a before reduction. ChainU: puStage, pvStage, c43_of_checksU. Mirror
  (--check, 54 s): truncated entries equal to the full ones (True True), 72 True / 71 False, controls as before.
- Structure: PressureQuarticTables (a4L, b4L, pu04L, pv13L), Final (c43_final, decide, ~30 s), Checks (four named
  sorry lemmas + c43_identified), PressureInputIdentification.c43_input := c43_identified (statement unchanged).
  Replays outside QS: lean-pressure/cert/M213/Stage{A,B,Pu,Pv}.lean, `example : type_of% @<lemma> := by decide
  +kernel` with maxRecDepth raised. Cluster request `stages` in swarm/M213/cluster/README.md.
- lint64 on the five data files: no coefficient >= 2^64 (max 2-adic valuation 17); codes >= 2^64 in ~800 low-64
  classes per file (largest 65-110), like M205's Row3Data (727 classes, largest 73).
