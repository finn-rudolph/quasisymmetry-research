STATUS 09:00 | now: degree-4 sources (PressureQuarticSources) | since last: generator test fix committed (831b58b); PressureQuarticU (five_C43, referee shortcut, no hypotheses) and PressureQuarticVars (vars4: 44 vars, rates4/consts4, env4, M205 pilot on vars4) build | next: sources deg 4, pilot InsOk 4, generator+data for stages tt/a/b/F/W, kernel measurements

## Plan (for a fresh agent)
- Target: QS.PressureInput.c43_input (lean-pressure/QS/Lib/PressureInputIdentification.lean), keep statement.
- Route: five_C43 (QS/Lib/PressureQuarticU.lean): 5 C43 = [u v^3] Pv(F) - 4 [v^4] Pu(F), F = beforeFree d 4 (shape d 3).
- Variables vars4 (QS/Lib/PressureQuarticVars.lean): 39 B40, 40 b31, 41 b33, 42 P7, 43 T7.
- Shape d 3 and Pu, Pv of it at degree 3: M205's x3T, puxL, pvxL via pilotIns_ok4 (same tables).
- F stages: tt from pux/pvx (shiftU/shiftV, no heavy check), a (longO 4), b (jacO 3), then W(F), Pu/Pv entries.
- Python sizes (swarm/M213/explore/sizes4.py): TT 5.8k, A 15.7k, B 12.3k, F 36.5k terms, W(F) 105k, Pu 67.6k, Pv 49.4k;
  needed entries Pu[0,4] 5188, Pv[1,3] 5317 terms, jet 3576. C43 ok at 360, fails at 359.
