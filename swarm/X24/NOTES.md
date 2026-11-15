# X24 working memory

Status: FINISHED, 2026-11-15. Final handoff: result.md and theorem.md. No computation running.

## Final summary / continuation entry

Proved normalized MHS strain identity; full first transfer and its normalized-strain degeneracy; universal
pressure tail surviving3 generations; structural26tailbound; exact-Q nonempty OPEN fifth-jet finite-type patch
(769minor, independent795-column audit). Formal/smooth actual germs in the patch are determined by5jet and
analytic. Existence is undecided. Theorem F does not cover every point of U.

All-order existence on this patch is exactly a stable-ideal problem in169variable-base state coordinates;
Noetherian stabilization is proved, not computed. Fixed2slices must be imposed only AFTER this closure.

The generic fixed2 finite-stage core is now explicit in29parameters: chart29_export.py saves an exact-Q
degree2 polynomial chart for ALL of Z5 on this slice (2167terms, every residual identicallyzero). Stage10 has
31rational Schurconditions; stage11 adds36equations affine in26tailvariables. Keep the saved retainedminor
nonzero; its patch differs from the original finite-type minor, and their intersection is certified nonempty.
Complete generic/simple stage11 and universal/generic stage10 polynomialDAGs are saved. Every file <2MB.

What remains: exact real/algebraic decision of the29parameter core, computation of the169state stableideal,
classification of all second-/fourth-generation degeneracies, and the determinant-zero complement. The
H(dp,dp) extra-factor lead is heuristic, not a theorem. No found field or compact torus.

All proof checks, both-prime model checks, and independent audits passed. No Groebner decision was attempted:
the saved core is the concrete larger-memory handoff, not an inferred exclusion by counts. Read result.md,
core_design.md and runs/core_recurrence_recipe.json before continuing. Only X24 files authored; all sync via sw.

Scope: MHS class (b), rank-two stratum U, far from symmetry. All writes stay in X24; root alone syncs. No network,
packages, or direct git. Python only via `swarm/sw run X24`; at most one heavy job, max 4 GB.

## Starting facts and evidence
- M19 theorem Lemma 1 proves the exact extension test `[Phi]_(L-4)=0`; stage 11 has 36 such coefficients, with 19
  new conditions after the observed affine absorption. M19's full transfer ranks remain sampled mod-p claims.
- M21 Lemma A has a written proof but is not yet independently refereed. Its second-generation A-part formula
  remains sampled mod-p evidence; do not import its general finite-type statement as established without checking.
- M20's intrinsic-frame notes are a reduction, not an existence/nonexistence decision.

## Current round
1. Independent derivation and exact check of the vacuum identity and MHS strain identity (internal helper `strain`,
   owns strain_derivation.md / strain_check.py).
2. First/second-generation transfer, gauges, exact finite-type hypotheses (helper `transfer`, owns
   transfer_derivation.md / transfer_symbolic.py).
3. Explicit core design and degree/count audit (helper `core`, owns core_design.md / core_export.py).
4. Root: exact arithmetic transfer experiments, evidence audit, theorem consolidation.

## Round 1 findings
- Exact finite-field experiment (`transfer_experiment.py`, `runs/transfer_p32003_s24.txt`): at a random Z3 point
  with C0=2, G0=8146, W0=31975 and nonzero normalized strain mod 32003, the level-n symbol dimensions are n+7,
  seven survive one generation, and ONE survives two generations for n=6,7,8 (three for n=5). This is a sampled
  CLAIM, not a general rank proof. Independent dual-number Jacobian check passed. Run completed in <1 second.
- Consequently the vacuum two-generation injectivity must not be assumed for MHS. Next test: third generation
  with an exact Z4 background; inspect the persistent direction's profile/pressure components.
- Full first transfer derivation underway: normalized H=S_u-((C'-D)/C)sym(u tensor dp) controls non-symmetry,
  not raw S_u. X18 already proved the scaled-Killing correction; new proof extends its formula to arbitrary Z2.
- Exact finite-stage fallback: stage11 is affine in levels7..11 over the 6-jet. A polynomial-circuit export will
  provide all equations without relying on an unproved infinite finite-type assertion.

## Round 2 findings
- **PROVED, universal exact symbolic check:** M21 Lemma A independently verified. Its MHS analogue is
  `[Phi]_(L-4)=2[a L(T)]_(L-4)` on Z_(L-1), C0!=0, where a'/a=(C'-D)/C, T=sym grad(u/a),
  `L(T)=2 grad(p+F/2).div T +2 B.grad(T:sym DB)+2 T:(DB DB^T)`.
  Full proof, off-shell raw-strain identity, and hypotheses: strain_derivation.md. Checks: strain_check.py,
  runs/strain_check.txt (all universal symbolic zeros, not samples).
- Full first transfer symbolic audit passed at n5,6 for all kernel columns and nine symbolic lower-jet parameters,
  rational C0=3/4: transfer_symbolic.py, runs/transfer_symbolic.txt. All-level proof being finalized.
- **CLAIM, exact modular:** n6..8 at a Z6 point mod32009 have surviving dimensions n+7,7,1,1,0,0 through generations
  0..5. The survivor after2/3 is precisely p_n=x^n, c_(n-1)=n C0, with b=delta d=0. It dies at generation4.
  Logs: runs/transfer3_p32003_s24.txt, runs/transfer5_p32009_s24.txt. All runs ended.
- A single stage10 block with zero projected kernel at level6 would close a rational 5-jet system under recentering,
  BUT injectivity at one point alone is not an open condition if the rank of the other columns can jump. Need
  constant-rank stratum or a proved universal tail-kernel bound. Helpers auditing this before any finite-type claim.

## Round 3 findings
- **PROVED all-level first transfer:** transfer_derivation.md T1/T2 gives the complete four-term formula and image
  P_m(x,y)+span(Re zeta^m,Im zeta^m) when normalized H!=0. Rank L-1, junk7; rank L-3,junk9 when H=0. Correct real
  degeneracy factor is `(1+2c^2)^2 s^2+4c^2(1+c^2)t^2`. Independent proof audit underway/completed with no errors.
- **Universal pressure-tail proof:** transfer_derivation.md Lemma R explicitly extends p_n=x^n,c_(n-1)=nc through
  THREE generations, for all n>=5. The third-generation value is `8 c A33 n H12 x^(n-1)` and is absorbed by an
  explicit pressure stream. relabel_symbolic.py proves the formula for symbolic n/all second-jet parameters.
  Independent audit pending. Corollary R10 gives a universal 26-dimensional tail kernel for levels7..10.
- **Exact Q low-jet and nonzero minors:** rational_lowjet.py constructs a genuine rational Z5 point, G=2,W=-808/9;
  runs/rational_generic_Z5.json. At it, level6..10 block910x795 has nonzero769-minors at primes32003/32009
  (det28933/29634); tail columns702 have rank676 in both checks. finite_type_certificate.py saves full minor indices
  and independent dual/affine checks. With the proved tail bound this is an exact-Q certificate of an OPEN
  fifth-jet finite-type patch; the finite-type theorem is being written. It does NOT prove any solution reaches
  that patch, nor cover all U. Generic transfer survivors n6..8: n+7,7,1,1,0.
- **Explicit stage11 equations saved:** core_export.py, core_design.md, runs/core_stage11.json plus25 compressed
  node chunks. Exact polynomial DAG in1218 variables,1386 raw rows, degree<=5. After syzygy removal: 202quadratic
  low rows in238 variables and1010x980 affine high block. U saturation W is given explicitly; fixed strain nonzero.
  All rows matched independently at3 arbitrary full jets each at2primes. No algebraic decision claimed.
- A simpler Q2jet (the exported one) has an extra second-generation survivor: 7->2->1->0 rather than7->1->1->0.
  This is real degeneracy information; do not conflate the two fixed second jets. It is in rational_Z5.json.

## Round 4 findings
- **Theorem F proved, independently audited:** theorem.md Section3. At the explicitly saved nonzero769-minor
  patch, structural tail26 gives ranktail676 and rankfull769, so level6 is rational in the5jet. Recenter using
  `partial_i c_k=(k+1)c_(k+1)p_i` (and D), obtaining a closed rational169-state system. Formal/smooth germs on the
  patch are uniquely determined by their fifth jet; smooth germs there are analytic. This covers an open subset
  of Z5 with G,W,H!=0, not all U, and does not assert any actual solution enters it.
- Independent full-column audit PASSED (`audit_finite.py`, runs/finite_type_audit.txt/json): all795 columns
  separately computed by exact integer-convolution finite differences agree; selectedminor containsall93
  level6columns, independent bottom-right Schurdet28933 mod32003; saved Z5 re-evaluates exactly overQ.
- **All-order algebraic reduction proved:** all_order_core.md defines a localized ideal in169statevariables,
  starting fromZ5,Schurconditions,507commutatorcomponents and closing under3rationalderivations. Noetherianity
  gives finite stabilization. Guarded real zeros of the stableideal are equivalent to formal/analytic germs.
  The stableideal is NOT computed; may be unit. Fixed2slice must be imposed AFTER differentialclosure.
- New explicit models: generic2stage10 (145low+795high,116loweq+800higheq,degree<=4) and universal-base stage10
  (169low+795high,125loweq+800higheq,degree<=12), each checked againstM19 at2primes. Universalrecurrence must
  first undo clearing E1/Q byF before using certifiedrowindices. Exactrecipe + retainedminor give31literal
  Schurconditions; files core_design.md, runs/core_recurrence_recipe.json, runs/core_retained_minor.json.
- Stage11onpatch: 36Phi7 conditions affine in26stage10tailparameters. Retaining this affine system avoids any
  unproved rank17 assumption. Full generation2/4 degeneracy-factor classification remains OPEN.
- Read K1 brief as big-memory handoff model. Its vacuum14-variable Groebner job already exceeded6GB; our larger
  undecided MHS core is prepared for handoff, not misrepresented as solved by counting or modular samples.

Round4 finished: polynomial29-parameter chart and genericstage11 export completed exactly; result.md written.
All mathematical proof/audit/export runs ended. The lane stops with the guarded reduction and saved core.
