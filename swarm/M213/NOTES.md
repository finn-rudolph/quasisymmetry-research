STATUS 10:08 | now: done (result.md written) | since last: c43_input proved (cluster 33064148 PASS; proofs in the tree 7e428fb; check.sh PASS on the workstation with the cluster's build of the four heavy modules); physical_reduced_identified sorry-free | next: none (lane finished)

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

## Log 09:00
- check.sh PASS at ef7444c (cached build, 1.5 min).
- Import baseline: cert/M213/Baseline.lean (import QS.Lib.PressureQuarticChecks, no check): 3.2 GB max RSS, 13 s;
  QS/Lib/PressureQuarticFinal.lean (c43_final by decide): 2.3 GB, 7.9 s (6.4 s user). So the 4 GB cap leaves under
  1 GB for a stage evaluation: the local kills of a4 (57 s) and pu (52 s) say little about the size of the runs.
- QS/Tests/PressureQuarticControls.lean: c43_final with scale 71, and with both entries empty, evaluate to false
  (#guard_msgs on the kernel error), as M205's PressureInputControls.
- Re-emitted the data after doc edits (generator docstring, Chain docstring): only the three header lines differ
  from ef7444c in each file (the tables are identical), so the cluster replays at ef7444c apply.

## Log 09:08
- ORCH 08:56 (INBOX): job 33061312 runs the four replays on ef7444c; if they pass, a full check with the proofs in
  place of the stubs. Planned as request full_check (swarm/M213/cluster/README.md): `git apply
  swarm/M213/cluster/proofs.patch` (each stub -> `set_option maxRecDepth 1000000 in` + `by decide +kernel`; the
  form `set_option ... in /-- doc -/ theorem` checked on a probe), then check.sh and cert/M213/Axioms.lean.
- Axiom audit now (stubs): c43_of_checksU, five_C43 [propext, Classical.choice, Quot.sound]; c43_final [propext];
  c43_identified, c43_input, inputIdentification also sorryAx. So the four stubs are the only sorries.
- check.sh PASS at a0c52ce (09:05).
- M205/REVIEW corrections all followed: quartic part of combined (-(pp2 + pp mu2) q^2/4; proved against the
  frozen defs in rep_combined4), I6/pp4/mean4 omitted where they cannot enter, cubic pairs indexed by degree and
  frequency (a31/b31 = 23/40, a33/b33 = 24/41), last pivot shortcut (five_C43), P6/T6 rates (P7, T7 = 42, 43),
  quartic strengths and pp2 constant; the generator test fix (831b58b).

## Log 09:46
- Cluster (ORCH 09:12, 09:21; logs in swarm/M213/scratch, not committed): job 33061312 at ef7444c: StageA exit 0
  (2:55 wall, 127 s user, 20.9 GB max RSS), StagePu exit 0 (1:28, 9.5 GB), StagePv exit 0 (2:25, 16.6 GB), StageB
  "(kernel) deterministic timeout" (4:00, 26.9 GB). Job 33062416: StageB with -DmaxHeartbeats=4000000 exit 0
  (3:52, 165 s user, 29.2 GB). So a4, b4 and the whole truncated entries all hold in the kernel.
- d115f5d (PressureQuarticSplit): each entry = sum over components c in {N, L, T} of [coeff] (W_c * dF_c) minus the
  density term; each piece `coeffO i j (mulO 4 ...)` is lazy (only that entry's products). Proved locally
  (lake build, 4 GB): puN 43 s, puL 49 s, puT 19 s, puD 38 s, pvN 32 s, pvL 36 s (with the literal W component),
  pvT 27 s, pvD 21 s, puSum/pvSum/c43_final 34 s together. Not local: the W components of Pv modulo u^2
  (pvWN, pvWL: killed at 4 GB after ~50 s), new stubs. Whole-entry stubs pu_check/pv_check removed.
- Data split for the 2 MB limit: S -> Su, Sv; Wv -> WvN, WvL (9 data files, sha256 in STATEMENTS.md).
- full_check revised (cluster/README.md, second ask full_check): proofs.patch replaces the 4 stubs by `decide +kernel`,
  maxRecDepth 1000000, and for b4 only `set_option maxHeartbeats 4000000 in` with a comment citing job 33062416.
  pvWN/pvWL keep the default limit: each is part of the whole pv_check that passed at the default (16.6 GB).
  `git apply --check` passes. cert/M213/StageB.lean carries the same limit.

## Log 10:00
- ORCH 09:41/09:51: full project job 33064148 at 3a5e111 + proofs.patch (8 cores, 128 GiB): check.sh PASS, 6082
  declarations, 43 using sorry (none of M213's; 47 with the four stubs), 7:31 wall, 611 s user, 27.5 GB max RSS;
  Axioms.lean: c43_input, inputIdentification [propext, Classical.choice, Quot.sound]. Logs in
  swarm/M213/scratch/full_check (not committed); ORCH commits its log as
  rounds/R24/cluster_out/M213_full_check/full_check_33064148.txt.
- 7e428fb: `git apply swarm/M213/cluster/proofs.patch` before any build, committed; the four sources are
  byte-identical to the checked ones (sha256 A 2678155816d1..., B cf6d91d7bccc..., PvWN 8c3c7562feda..., PvWL
  73ade96c2eca...). ORCH installed the cluster's build of the four modules (with traces) in this worktree's .lake:
  `lake build --no-build` of the four modules exits 0; check.sh PASS (1:34 wall, 3.2 GB max RSS: only the light
  downstream modules rebuilt); cert/M213/Axioms.lean locally gives the same axioms as on the cluster (10.6 s).
- 3f7662e: docstrings of Checks, PressureInputIdentification, cert/M213 and the register rows A1/B1/B2 updated;
  the four stage modules keep their old docstrings ("open ... named sorry"), as ORCH asked (byte-identical sources).
  check.sh PASS after the edits (the stage modules stayed cached).
