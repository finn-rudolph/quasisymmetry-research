# X29 working memory

Status: active, beginning exact invariant vacuum stage-11 slice sweep.

Read protocol, search brief, mission, referee M18/X27, all requested X27
files. The X27 fixed slice is excluded only over F32003/F32009. Its
generic symbol basis assumes a!=0; an independent derivation at a=0
gives the SAME symbol dimension, with a different basis (certificate_plan.md).
No characteristic-zero or global conclusion is inferred from samples.

Plan (rounds <=10 minutes):
1. Reuse the exact exporter within X29; sweep fixed rational second jets
   at two primes, including a=0, h=0, s=0 separately. Save bounded logs.
2. Free one then two low parameters, with explicit localizations and
   component coverage. Seek elimination relations, not just counts.
3. Attempt a rational certificate if tractable; audit any nonunit ideals
   and distinguish known symmetric germs from candidate nonsymmetric jets.
4. Write theorem.md/result.md with exact scopes, evidence levels and open
   cases; finish only after every child job has ended.

Helpers (all write only X29, only root syncs; heavy process reserved for
root): parametric exporter; degenerate germ analysis; certificate audit.

Current files: copied inv_model.py, inv_all_a.py, solve_slice.py (outputs
retargeted to X29; solver uses four threads). The rank-chart method now
retains W-rankW as an equation when W is fixed at a=0, instead of demanding
a cubic pivot. No other exporter change.

Round 1 underway: sweep.py runs g1=(2,1,1,1,2), h0_1=(1,0,1,1,1),
a0_1=(0,1,1,2,1), s0_1=(1,1,1,1,-1), each at32003/32009. Model build
240s and msolve180s per item; summary runs/sweep1.json updates after each.
Heavy session belongs to root. First model reaches L11 (33eq/8variables).

Structural finding under proof/audit: s=0 contains exact Killing-witness
analytic germs. Thus universal emptiness on W!=0 including s=0 is false;
nonzero-strain exclusion remains the relevant possibility. At a=0,
stage3 forces W=4k^2(h-r). Helpers are producing characteristic-zero proofs
and explicit real witnesses. Parametric exporter now available, not run.

Notable exact-modular result: g1=(2,1,1,1,2), W!=0, L11 yields [1]
over F32003 (33 residual equations/8variables; build62.7s, msolve89.3s).
Second-prime check underway. Evidence CLAIM, not characteristic-zero.
Files runs/g1_p32003_L11.json and matching msolve answer/status.

Update: g1 also [1] over F32009 (msolve87.6s). h0_1 now building.
Written proof degenerate_analysis.md: complete real s0 second-jet
projection, affine Killing CK continuations, four explicit exact germs;
a0 W=4k^2(h-r). Root reviewed proof; independent audit in progress.
theorem.md indexes this and the exact rational parameter-chart audits.
parametric_model.py and parametric_check.py: all196 original stage6
rows vanish identically over Q for free s, free(h,s), and free a.
