# X30 working memory

Status: active, 2026-11-15. Protocol and brief read in the requested order.
TASK1 COMPLETE: exact-Q eta=-1 unit ideal proved and independently audited.
Central all-eta question remains open. Only X30 files may be written; Python runs use
`swarm/sw run X30`; only the parent syncs. One heavy computation at a time,
maximum 4 GB. No network or package installation.

## Current round

Latest (20:54 UTC): `certificate.md` complete. Independent
`audit_resultant_certificate.py` PASS in5.9s, exit0 and saved JSON.
This proves the generic eta=-1 ideal is(1) overQ, not merely modulo primes.
Together with X28's exceptional proofs and X30 pure-torsion result, eta=+/-1
all nonzero SS mode2 curvature/torsion pairs are excluded on the stated beta
branch; theorem.md now leads with the complete exact statement.
Scope agent currently holds a <=60s slot for torsion-reduced andZ0 exports.
Parent then generates/solves smaller one-h generic system, with Z0 kept.

1. Obtain an exact rational certificate for X28's eta=-1 generic system.
   Subagent `certificate` owns `cert_*` and `certificate.md`, and currently
   has released the heavy slot. Parent currently runs generic all-eta
   msolve at32003 (solve_generic_p32003*,120 s). Certificate routes below
   remain open; no exact-Q generic exclusion yet.
   Homogeneous serial Singular modStd timed out at 240 s (no basis); this is
   a negative computational outcome, not evidence about characteristic zero.
   Direct conic exact-Q slimgb also timed out90s. Homogeneous modular msolve
   is fast (~0.6s/prime), producing852 basis polynomials including t^15.
   16-prime/479-bit reconstruction left63868 failures and is NOT a certificate.
   New streaming128-prime attempt uses independently tested FLINT reconstruction.
   It ended at3827bits with81/500 sample failures. Checkpoint serialization
   failed on FLINT exponent types after redundant chunks were pruned; fixed
   for future runs, but that CRT state was not saved. No inference is drawn.
   Exact-Q first pressure resultants now saved (585..910 terms); direct
   second resultant timed out90s. Next: modular second resultants with sharp
   exact Sylvester degree bounds, or module slimgb multiplier certificate.
   An initial library worker-socket attempt failed before algebra; subsequent
   jobs are local/serial and set TMPDIR inside X30/runs. Modular multiplier
   lifting and a lower-degree conic substitution are the next certificate routes.
2. Both symbolic-eta e1 and direct normalized e2 generation completed
   through order4. Outputs eta_mode2_e1_driver.txt and
   audit_normalized_mode2_e2_driver.txt (the latter about8 minutes).
   The raw 17-equation all-eta system is scope_eta_mode2_e2.json/.ms/.sing.
3. Subagent `scope_audit` independently reviews hypotheses, exceptional
   divisors, eta scaling, and resonance scope; no heavy computation yet.
   It has written `scope_audit.md` and a monomial normalizer. Eta sign is gauge;
   its magnitude is physical. Proposed exact rescaling uses y=eta^4,x=nu^2,
   retaining all first-order divisors in a raw 17-equation polynomial system.
4. Subagent `cert_audit` checked the full scaled-coordinate generator,
   coefficient-for-coefficient; it also prepared a Laurent version to
   remove expensive coefficient gcds (order2 smoke is30x faster).

## Evidence and inherited results

- NEW LEMMA: the omitted pure-torsion first variation at eta=-1 is excluded
  at epsilon squared for every real nu!=0 on the same beta branch.
  `scope_torsion_theorem.md` gives the proof; `scope_torsion_audit.py`
  independently checks all 11 first equations, 18 quadratic entries, two
  augmented determinants, and a degree-preserving mod101 coprimality witness.
  This result does not depend on the still-missing generic ideal certificate.
- Symbolic eta e1 expansion completed. `eta_validate.py` exactly matches
  every coefficient at eta=-1 to X28 (log eta_mode2_e1_validate.txt).
  The normalized direct generator through degree4 matches every original
  symbolic-eta e1 coefficient and every X28 eta=-1 e2 coefficient exactly
  (audit_normalized_compare_n4.txt: 17 and34 identities).
- Exact all-eta pivot factors (x=nu^2,y=eta^4,w=eta^2*z/nu): E2 loses
  rank on w=2y-1; E3 on w=2y-2; E4 loses rank only at (y,w)=(3,2),
  on x*y!=0. All maximal minors saved in normalized_pivots.json.
  The convenient first E4 pivot also vanishes at w=y-1; another pivot
  covers that divisor except the stated rank-drop point. No stratum discarded.
- NEW LEMMA: the all-eta high-profile rank-drop point (y,w)=(3,2) is
  excluded at epsilon squared. Its two pressure conditions give a degree12
  polynomial in x with two positive-real roots; neither can satisfy the
  first3 quadratic rows. Proof scope_rankdrop_theorem.md and exact
  scope_rankdrop* artifacts; independent audit is being completed.
- Original and conic finite-field
  multiplier-lift probes each timed out35s. The conic substitution is exactly
  audited and reduces max total degree19 to9; next certificate probe is
  direct exact-Q conic slimgb, then homogeneous msolve if needed.
- Generic first-order elimination now completed: normalized_eliminate.py
  (default max-order3) solves stages2/3 in9s, then normalized_fast_finish.py
  solves stage4 in8s using guarded_algebra.py exact FLINT arithmetic.
  A straightforward stage4 SymPy substitution timed out240s first.
  Full rational branch saved in normalized_mode2_branch_stage4.json.gz/.pkl.gz;
  denominator guards x,y,2y-1-w,2y-2-w,y-1-w explicitly retained.
  normalized_generic_export.py is prepared to form its six quadratic rows.
- Both lower exceptional systems exported and independently audited:
  scope_exception1_system (w=2y-1,6vars8eq), scope_exception2_system
  (w=2y-2,7vars9eq). Onlyxyguard, and second case retains D=0 exactly.
  Each .ms is27KB. Scope agent preparing the extra generic-pivot line
  w=y-1 with guard xy(y-1)(y-3); y1 belongs to exception2 and y3 is excluded.
- Third pivot chart has now exported and passed independent audit:
  scope_pivotchart_system.ms,6vars8eq,28KB. All-eta pure-torsion raw chart
  also exported/audited (scope_torsion_all_eta_system). Scope discovered
  every first-order torsion-only datum is uniquely rational(x,y), no
  additional denominator strata; a5-variable quadratic export is prepared.
- Generic quadratic export completed9.8s with exact guarded arithmetic:
  normalized_mode2_generic.ms/json,8eq7vars163KB. All6 quadratic rows
  retained directly (no second-geometry pivot assumed). Independent audit
  prepared. Generic solver currently working atdegree15, no decision yet.

- X28's full eta=-1 generic ideal is now CERTIFIED overQ by resultants.
  The earlier modular/Q-msolve outputs are superseded as evidence for this
  statement. Failed large-GB reconstruction files are not used in the proof.
- X28 supplies written exclusions of z=0 and z=nu for real nu!=0 on its
  particular beta branch; these require preserving all scope qualifications.
- The reduction concerns formal P5 near-axis coefficients, unit circular
  base, stellarator symmetry, pure first curvature mode n=2, nonzero eta/nu.
  Other first modes and resonant homogeneous beta data are outside it.
- In msolve input every polynomial must be expanded: parentheses can be
  silently misparsed. In particular use sat*x*w^2-sat*x*w-1.

## Next

After the certificate slot releases: run normalized_generic_export.py;
bounded modular/Q solve probes on generic and exceptional systems;
independent exact audit of reconstructed homogeneous certificate if ready.
Laurent generator can regenerate all-eta equations much faster and also
generate n3/n4. Real parameters require x>0,y>0. No ongoing job may be left
when eventually writing result.md.
