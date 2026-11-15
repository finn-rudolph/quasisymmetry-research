# X29 working memory

Status: active, beginning exact invariant vacuum stage-11 slice sweep.

Read protocol, search brief, mission, referee M18/X27, all requested X27
files. The X27 fixed slice is excluded only over F32003/F32009. Its
generic exporter assumes a!=0; a=0 requires its own symbol dimension.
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
retargeted to X29; solver uses four threads). No computations run yet.
