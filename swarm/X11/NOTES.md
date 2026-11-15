# X11 notes

Status: CLOSED (2026-11-15, 05:14 ET), numerically stuck; result.md is final.
No stage11 zero, inactive-guard positive minimum, or universal boundary-only
result was established. B/E/near-seed paths approach chosen guards. C,
M2, D/Phi and optimized X5 encounter numerical derivative/conditioning limits.
All numerical statements are CLAIMs; complete calculus/algebra LEMMAs are
in unit_gauge.md, canonical_fiber.md and phi_method.md, under stated hypotheses.

X5 free-E lineage:80 accepted steps,6.2389e-5->4.48583e-9, ending near
the rank guard E=.00307177. Its fixed-E=.004 followup adds17 accepted
steps to7.92613836e-10, then10 trials fail decrease. Row scaling and weak
Hessian controls fail; normal-E probes are either infeasible or reverse
the AD derivative sign. Thus the optimized endpoint is an interior precision
limit, not established further boundary descent or a positive minimum.
Final MP+face audit: combined constraint2.87291e-48, face3.81e-54,
FLOAT projected stage11 norm7.92615076e-10 (1.56ppm shift). No root certificate.

ALL jobs ended, including row-FD20590, normal45341 and final-MP82305.
All postprocessors also ended. Tables/plots refreshed and visually checked.
final_audit.py passes:22 scripts parse,84 JSON/40 JSONL parse,11 retained
endpoints satisfy recorded numerical guards/feasibility, counts/dimensions/
links consistent, each artifact<2MB. No pending computation or task remains.
Future mathematical work needs controlled higher-precision quotient
derivatives or an exact compatibility obstruction; the decisive question
remains open. Chronological notes below preserve earlier active-run states.

Read in order README, SEARCH_INSTRUCTIONS, MISSION; read the named referee sections
and X5 result/reduced Hessian, X7 audit, X10 result. No AGENTS.md was found in the
repository or ancestor chain. All outputs remain in X11; Python uses sw run X11.

## Scope and decisions
- Work on free stage-11 s-gauge chart (b0=|B0|^2=1, e_s0=1), stage-10 feasibility.
  Eight low base directions, affine high fiber optimized after each retraction.
- Reuse X5 exact AD Hessian and physically normalized objective (|u0|=1), with
  physical Cartesian Killing diagnostics from X7. Imports are read-only.
- F=b and G=beta in this chart (not |B|); rank-two diagnostic is
  E=|grad b cross grad beta|/|u0|^3. Track |beta0|/|u0| as well as angle-based
  rank diagnostics. b0=1 fixes the magnetic field scale.
- Fixed positive numerical guards are a search restriction, not a consequence
  of X10's open-dense theorem. Reaching a guard only proves a finite guarded
  trajectory ended; it cannot prove all descending trajectories degenerate.
- No new existence/no-go claim. Existing X4/X5 exact zeros are outside rank two.

## Next round
1. Audit M15/X5 endpoints with normalized value, constraint conditioning, growth,
   rank-two and physical Killing diagnostics; choose representative starts.
2. Guarded trust-region Newton retaining negative curvature, with reproducible
   checkpoints and JSONL; try tangent-displaced new starts varying C/u and es/u4.
3. Validate derivatives and repeat interesting endpoints under rescaling/rho.
4. Record evidence honestly and write result.md only after runs have ended.

## Round 1 implementation / partial baseline
- Added search.py: guarded normalized trust-region Newton, exact AD Hessian,
  stage-10 retraction + fiber optimization; decimal checkpoint and JSONL per
  iterate/trial. method.md defines scales and all guard thresholds.
- Baseline audit is running serially on eight saved endpoints. b1 and X5 values
  reproduce prior normalized residuals (4.2235e-5 and 6.2389e-5).
- B normalized residual=6.9763e-8, E=.01945, K4=.002419, negative Hessian
  eigenvalues (minimum -1.56e-13). Thus its small gradient 3.58e-14 alone is not
  evidence of a positive minimum. Evidence: float64 CLAIM, baseline.json.
- Copied M15 branch generation into new_branch.py with imports redirected to
  read-only M15 and outputs automatically local X11/runs. Fresh profile choices
  planned: (C0,u0)=(.5,1.4),(-.3,1.2), seeds 11,12.

Round 1 complete: all eight endpoints audited; baseline runtime 177s. No zero.
M2 endpoint (converted rho=.5 -> .3) has normalized residual 2.028e-7 and
positive Hessian at the point (smallest 1.16e-15), but nonzero gradient and a
very flat direction: it needs actual continuation, not a minimum declaration.
The first continuation batch uses B, X5 b1, M2, and C (20 Newton steps each).

## Round 2 in progress
- First batch active (B, X5 b1, M2, C; 20 steps each). B after five accepted
  steps: normalized residual 6.98e-8 -> 4.60e-8; E .01945 -> .01710,
  K4 .002419 -> .002425. All geometric guards inactive. Some oversized trials
  fail stage-10 feasibility; smaller steps recover ~1e-14 residuals.
- Added unit_gauge.md, complete proof: the es0=1/free-u slice is equivalent to
  u0=1/free-es>0 under physical similarity, and the normalized affine-fiber
  objective equals the ordinary objective in the latter chart. unit_chart.py
  implements this alternative; not yet numerically checked. This may improve
  row conditioning and supplies a separate coordinate robustness audit.
- validate.py prepared for physical-similarity and low/high Hessian-eigenvector
  finite-difference checks. No second heavy Python job while the batch runs.

Round 2 interruption (numerical infrastructure, not mathematical boundary):
The first batch hit the 3 GB cap during B step 9 and exited; later branches
were not started. Saved B step 8 is valid: value 4.00459e-8, c=8.76e-15,
E=.016219, K4=.002489, es/u4=.045919. Original trace first.txt records OOM.
Cause addressed: X7's metrics also ran an unused chart-coordinate diagnostic
that created fresh JIT charts each call; X5 diagnostics created another fresh
rho=1 chart each call. Added magnetic.py (same physical calculation, no unused
chart test), cached diagnostic mk, and per-step garbage collection. No memory
cap increase. Unit-chart equivalence check now active at the saved B point.

Unit-chart check PASSED at saved B: value 4.004592901790e-8 vs
4.004592901783e-8 originally (relative 1.7e-12); physical metrics agree at
roundoff; fiber gap improves 4.65 -> 6.34 decades, while compatibility
conditioning is worse (coordinate-dependent). Unit continuation reaches
2.86575e-8 at E=.003125, K4=.002026, es=.034329 after 3 steps; rank-cross
guard nearly active and other physical guards inactive. Requested stop at
next saved iteration to avoid asymptotic trust shrink against the guard.
Next: test descent at fixed E=.004 with its exact extra low constraint,
plus other original endpoints and genuinely fresh stage-by-stage branches.

Fresh D: random seed 5011, C0=.5,u0=1.4 reached stage9, residual1.33e-14;
stage10 unstructured full-J homotopy made no checkpoint in ~7 minutes and
was intentionally interrupted (exit130). This is not an obstruction.
New generator now reports intermediate homotopy steps and has 300s/stage
limit plus decimal checkpoints. MALLOC_ARENA_MAX=2 + cache clearing solved
its earlier 3GB virtual-memory failure through stage9. Stage9 remains saved.

Serial queue now active: unit-B Hessian FD; B along fixed E=.004 (exact extra
low constraint); unit-gauge X5 b1, M2, C, pinned endpoint; fresh negative-C
seed E and guarded Newton on any successful fresh stage10 points. Every Python
uses sw run X11 and each job is capped at 3600s. Logs/last checkpoints in runs/.

## Round 3 numerical checks / current run
- Unit-B Hessian FD finished: leading negative curvature reproduced to
  0.14-0.19% scalar relative; full H-vector differences 0.29%-0.68%.
  Largest positive curvature agrees to 0.1%-0.21%; full-vector errors
  0.14%-0.31%. Smaller h loses accuracy from ill-conditioned tangent bases.
  Negative curvature sign is robust; weak eigenvalues are not certified.
  File runs/unit_B_fd.txt. This is CLAIM, not interval validation.
- Along E=.004, B residual has fallen 2.8812e-8 -> 2.0246e-8 in five steps;
  K4 .002038 -> .001530, es .03451 -> .02521; growth proxies decline.
  Hence residual decrease does not require further rank-one approach on this
  segment. Magnetic symmetry/strain and numerical conditioning are next guards.
- Added optional original es-gauge with invariant E constraint to unit_chart.py;
  it will distinguish unit-chart conditioning from physical degeneration if needed.
- structured_seed.py prepared: stage9 -> 10 homotopy with the separated low/high
  inverse, target forcing only at level10, checkpoints after every accepted step.
  Not run yet; use after current serial queue, first at freshD stage9.
- Active serial shell tool session: 26102. Queue log runs/queue.txt. Do not launch
  another heavy Python process before it ends. All programs save decimal vectors.

B fixed-E continuation now approaches the magnetic guard: at step10,
E=.004 fixed, value1.24239e-8, K4=.0010119 (guard .001), es=.01657,
low/high growth5.89/2.23 (decreasing), stage10 residual3.3e-15. A stop file
requests stopping after the current step. This is finite guard contact,
not proof of a symmetric limit. Original-gauge/finer-guard robustness and
60-digit residual auditing are prepared for after the serial queue.

Round 4 update: face_B finished intentionally at K4=.00100278, E=.004,
normalized residual1.22840e-8, es=.0164127, c2.05e-15. Hessian remains
indefinite; g/(f^2/2)~36, so its tiny absolute gradient is NOT stationarity.
unit_x5 is active: after10 steps normalized residual6.2389e-5 ->2.0822e-5,
E3.5538 ->2.6609, K4 .04854 ->.03975, low/high growth6.84/5.98 ->6.75/5.23.
All guards inactive. This is actual normalized improvement, unlike X5's old raw
continuation. No zero/minimum/boundary-only conclusion for this segment.
Added high_precision.py (independent mpmath residual and optional stage10
iterative refinement), summarize.py (trajectory tables/plot), not yet run.
Queue 26102 still active; M2, C, pin, fresh E remain after unit_x5.

Correction/update at 22:09: unit_x5 completed20 steps (2109s, longer than
initial timing suggested): f6.2389e-5 ->1.37470e-5, E2.9264,K4 .03544,
es1.008, c5.49e-12. All guards inactive. Final low growth8.011 vs6.840,
high growth5.571 vs5.976: NOT monotonically decreasing/bounded-limit evidence.
Hessian min -3.38e-10, gradient1.21e-9 (relative to half squared value ~12.8).
This is unresolved interior descent, neither stationary nor a demonstrated
boundary. Earlier round4 update quoted only step10 and is superseded here.
Queue now on unit_M2. A polling/sync gap occurred during this long run;
artifacts were checkpointed throughout, but the 10-minute sync protocol was
not met on that interval. Resume frequent polling and syncs.

M2 first run completed20 steps (505s): normalized value2.028e-7 ->1.30386e-7,
E .08731 ->.04451, G .30021 ->.24025, K4 .08696 ->.08368; no active guard.
Low growth1.725 ->1.635, high growth2.483 ->2.972. Final relative gradient11.0;
weak Hessian eigenvalue -1.39e-15 vs max3.87e-10 is not sign-certified.
Thus still nonstationary; no positive minimum follows from intermittently
positive numerical Hessians. C branch now running. Follow-up queue prepared
(but not running): MP B audit, finer B guard, M2/b1 with optional old-Jacobian
normal predictor correction, structured fresh-D extension, summary plot.

C first run finished15 steps: f9.354e-4 ->1.10830e-4, E=.35483,K4=.03579,
all guards inactive, Hessian min -2.14e-9, relative gradient3.66. Follow-up
queued; no minimum. The near-seed pin run drops8.74e-11 ->2.42e-12 after7
steps while E=.00535 and K4=.00538 remain nonzero. c~2.2e-13 is too close
for interpreting this as an exact zero. Stop requested at next saved point;
added configurable tol/accept-tol and queued independent60-digit residual
with stage10 refinement BEFORE a tight1e-14 continuation. No FOUND.

First serial queue ENDED22:30 (session26102 exit0). New E seed (C=-.3,u=1.2)
reached stage9 c1.04e-13; stage10 target homotopy hit300s budget at tau=.8636,
actual residual2.13e-5. Direct unit-stage10 correction then diverged (c244.7,
M10 gap .096 decades): REJECTED at iteration0, not a stage11 search result.
Do not count its Hessian/metrics as a feasible point. Both fresh seeds need
the structured homotopy retry from their valid stage9 checkpoints.

Launching queue_followup.sh serially:60-digit pin stage10 refinement then
strict pin Newton (tol1e-14, acceptance3e-13);60-digit B audit; B with K floor
.0003/strain .001/condition1e-12 at fixed E=.004; structured fresh D/E attempts;
longer M2,b1,C continuations with optional cheap normal predictor correction;
trajectory summary. Each Python via sw run, cap3600s/3GB, MALLOC_ARENA_MAX=2.

60-digit pin audit (CLAIM) completed: stage10 residual1.31e-13 ->1.36e-46
in four iterative-refinement updates; low-jet shift1.79e-11. Independent
mpmath full residual evaluated throughout; the FLOAT high-fiber projection of
its stage11 rows remains2.4026851053e-12 (not zero). Raw full stage11 residual
changes2.40268e-12 ->9.06218e-11 because the stage10 correction changes the
optimal high representative; reoptimizing the fiber in tight_pin recovers
2.40268614e-12 with c7.15e-16. No interval certificate or40-digit zero claim.
Files mp_pin.txt, pin_refined_mp.json, pin_refined_mp_coefficients.txt.
Follow-up serial shell session97507 now on tight_pin; all outputs checkpointed.

Follow-up queue97507 intentionally interrupted (exit130) after MP pin, tight
pin and MP B audits completed, before meaningful finer-B steps, to prioritize
the closest point. Remaining jobs copied to queue_remaining.sh (not started).
Tight pin15 steps:2.40269e-12 ->2.08071e-12, c1.03e-15,E=.004998,K4=.005273;
relative gradient~5.8e5 and Hessian spans ~1e-19..1e-9: no minimum claim.
B MP audit also converged: c4.41e-49, projected stage11 value1.2284012183e-8.

Short priority test: optional --polish-strong 3 performs two small GN updates
in the three strongest low residual directions after retraction, within the
same low trust ball (80% Newton radius reserves room); actual objective,
constraint and guard checks remain mandatory. It addresses stiff valley
curvature; this is an optimization variant, not a theorem. New telemetry logs
polish counts and trust membership. Run pin_polish (five iterations first).

Polishing test update: the initial three-direction step did not enlarge the
radius, but later steps DID (to .001), lowering2.0807e-12 ->1.80226e-12 in4
accepted steps. It stopped via the already-read stop file; initial commentary
about no acceleration applied only to its first step. E=.004714,K4=.005157,
c1.1e-15. Relative gradient263; no minimum/zero. Fourth-direction test now
running (pin_polish4,15-step limit), motivated by separated fourth curvature
~1.75e-15 vs remaining ~1e-20..1e-22 after the three stiff modes are relaxed.
Remaining bulk queue is still stopped; queue_remaining.sh preserves it.

Four-direction polish test (old acceptance version) lowered1.8023e-12 ->
1.3703e-12 in5 steps; E .004714 ->.004216. Logged rejected larger trials
actually LOWERED the objective but had negative prediction after recomputing
it on the nonlinear polished bend. Corrected the acceptance bookkeeping to
retain the original Newton prediction; actual within-ball displacement,
feasibility, guard checks, and positive reduction are still required.
New pin_curve run tests this correction (12 steps max), starting at the saved
endpoint. It is a polishing heuristic around an exact-Hessian trust step;
no new Hessian theorem or convergence proof is asserted.

Corrected pin_curve accepts larger steps (model ratios~1) and reaches
6.6169e-13 at E=.003112 (guard .003), K4=.004282, c8.2e-16, es=.48792,
low/high growth1.78/2.36. Larger trials violate rank-cross guard. Stop requested
at next checkpoint;60-digit audit required because the float value is now
below1e-12. This is NOT a FOUND: finite chart jets only, and no40-digit zero.
The specific tested trajectory now approaches the rank-one guard while
witness strain stays~.5 and magnetic ratio stays above its guard.

pin_curve stopped cleanly at iteration5: f6.1878495294e-13, E .0030300069,
K4 .0042230734, c7.46e-16. Independent60-digit refinement reduced stage10
constraints to7.5973e-47; the FLOAT fiber projection remained6.1878567863e-13.
This is numerical evidence of a nonzero residual, not a rigorous projection
certificate and not a40-digit stage11 solution. Files mp_pin_curve.txt,
pin_curve_refined_mp.json/.txt. No stage12 extension is warranted.
Starting queue_remaining.sh: finer magnetic guard at fixedE forB, structured
stage9-to10 homotopy for freshD/E, then bounded continuations of M2/x5/C.
Only one heavy process runs at a time; poll and sync throughout.

Finer B guard sensitivity: fixedE=.004, Kfloor=.0003, conditioningfloor1e-12,
strainfloor .001. At iteration12 f3.30006831e-9, c3.71e-15,
K4 .0003018 (guard ratio1.006), es .0049303, s46relative1.674e-12,
low/high growth5.43/2.15. Stop requested for next checkpoint. This is a second
finite magnetic-guard encounter at smallerK, without rank-cross descent or
growth blowup; no limiting-symmetry theorem. Structured freshD/E extension
attempts follow in the already running queue.
Updated method.md for unit gauge, altered guards, polishing and HP limitations.
search.load_vec now accepts tracked decimal files for reproducibility.

B finer ended at iteration13: f3.28675267e-9, K4 .0003006403,
E .0040000000, c4.92e-13, normalized non-flux strain .00384,
es .00491087, growth5.424/2.155, s46relative1.657e-12. Larger trials hitK guard.
Both structured fresh branch jobs immediately failed while serializing a
numpy bool; this was a logging bug, not a mathematical failure. Cast to bool
in structured_seed.py. Retry both AFTER current queue (now M2 continuation)
finishes; do not run a second heavy process meanwhile.

Summary plotting preview completed. Matplotlib initially created its own
temporary cache under/tmp because the default config directory is readonly.
Set MPLCONFIGDIR to X11/.mpl_cache in summarize.py to confine later caches
to our directory. The plot omits infeasible unit_E and joins continuation
segments by lineage. The original logs and summary.json preserve each segment.

22:59 queue session12245 unexpectedly exited143 (SIGTERM); no stated cause.
No surviving Python was visible. M2_more saved iteration4 (f1.163775e-7,
c3.11e-12,E .04302,K4 .08179), so preserve it as interrupted, not completed.
Remaining x5/C jobs never started. Switch to bounded individual rounds:
freshD/E structured retries first, then M2/x5/C. Added --seconds checkpoint
limit to Newton runner so it can stop cleanly within a round. Use~420s.

Additional exact observation proved in unit_gauge.md: with R=diag(1,1,-1),
B'=RB, u'=-Ru, p'=p, s'=-s, C'=-C,D'=-D is an involution of the normalized
MHS chart. It flips e_s0, keeps |u0|, stage residual norms and physical rank/
Killing tests. Therefore positive e_s0 with bothC signs covers both nonzero
e_s sectors up to reflection. It does NOT cover e_s0=0 or justify a uniform
positive lower guard. Proof uses explicit curl/cross and coefficient signs;
an algebraic numerical sanity check can be added after the active job.

FreshD structured homotopy round1 ended at tau .98190104 (good target residual
5.41e-13; actual stage10 residual .2118 because tau<1). Rank-cross .2696,
G .8124 and compatibility gap9.48 decades remain healthy. Resuming the saved
path for another300s in structured_D_resume.txt (tool session88091).
This remains a partial target jet, not a stage10 seed.

FreshD round2 ended tau .9999705474. Its actual stage10 residual .000344667
is NOT feasible. The final tau=1 trial had c2.4978e-9, smallest compatibility
singular5.58e-15 and gap2.797 decades (fails3-decade criterion). This strongly
suggests constraint degeneration on this target path; no stage11 conclusion
is drawn from infeasible points. Inspecting geometry, then freshE remains.
inspect_jet first attempt exposed a missing fiber_residual diagnostic key;
fixed the diagnostic only and rerunning, without changing the saved jet.

FreshD partial geometry explains the degeneration: es=.0001297,
nonflux strain=.0001073,K4=1.460e-5, while E=.3200,G=.7882. This partial
stage9-feasible jet is already outside the magnetic/strain guards; actual
stage10 error is .0003447. It is not a stage11 candidate. See
runs/freshD_partial_audit.json. Reflection sanity check passed exactly:
coefficient/residual signs bitwise, es sign flips and E/K4 unchanged.

New justified seeding variant: hold normalized es at its original positive
value during target homotopy (D:1/1.4^4, E:1/1.2^4) to prevent the observed
es->0 escape. Extra low equation, low rank198 and base7; C still free.
--hold-es in structured_seed.py implements this using the chart's own es row.
Try freshE with this variant first, then freshD; this replaces another
unrestricted E attempt likely to repeat the now-observed collapse.

FreshE held-es round1: tau .9789596558, target constraint6.22e-13, healthy
compatibility gap9.739 decades, es=.4822530864 exactly, E=.8634,G=.8576.
Actual stage10 error1.58525 because tau<1: still not a seed. Resume for300s.
First audit B-finer with60-digit refinement (~20s). The E continuation is
promising and is not being abandoned at its time checkpoint.
For D held-es retry, prepared --preproject-top: solve only affine level10
columns before forming the target; lower stage9 equations remain unchanged.
This removes a large unnecessary high-degree target component and logs rank/gap.

B-finer precision audit complete:60 digits,8 refinement updates, final
stage10 norm1.22172e-42; FLOAT projected stage11 stays3.2867491395e-9
(original3.2867526695e-9, relative~1.1e-6). Full high representative residual
5.435e-7 is not reoptimized after MP correction. This supports genuine finite
descent from the earlier1.2284e-8 endpoint; still no interval certificate.
Files runs/mp_face_B_finer.txt,face_B_finer_refined_mp.json/.txt.

SUCCESSFUL NEW SEED (numerical, stage10 only): freshE_fixed homotopy reached
tau1, c6.93842e-13, compatibility gap8.913 decades, E1.34172,G .923982,
es .4822530864,C/u=-.192631. Complete decimal jet:
runs/freshE_fixed_unitN10_coefficients.txt. Total homotopy~662s across rounds.
Now stage11 guarded Newton, tag unit_E_new, releasing the extra held-es row,
8 low directions;420s checkpoint budget, up to1000 steps. First inspect all
physical guards; source feasibility is established independently of those.
Still pending D held-es/top-projected seed attempt, M2/x5/C continuation rounds.

New E search is productive: by step8 f4.40839e-7, c1.35e-13,
E1.573,G .90822,K4 .01043,C/u=-.11882,es .23497,growth4.88/5.41.
K4 initially declined then turned upward; all physical guards remain inactive.
Thus this finite descent cannot be described simply as magnetic-guard drift.
Current job unit_E_new (session78477),420s budget, then continue if promising.

unit_E_new ended cleanly at420s checkpoint,15 steps:1.0378465e-5 ->
4.7106630e-8, c1.75e-12, E1.4491,G .91573,K4 .007705,
C/u=-.090615,es .166489,growth5.199/5.488. Gradient/value18.9,
Hessian min-1.7568e-13/max9.2634e-13: clearly nonstationary/indefinite.
Continue immediately as unit_E_new2 for420s; active negative curvature and
good finite interior descent make stopping here unjustified.

Further exact bound added to unit_gauge.md: u(p)=0 implies
e_s=-2 S_u(grad p,grad p); subtracting flux-rescaling strain does not change
this contraction. At b0=1, normalized nonflux strain >=
|es/u^4|/[2(1-(C/u)^2)]. Complete elementary proof included. This explains
why the successful held-es seeding avoids witness-strain collapse. It does
not give a quantitative K4 bound.

unit_E_new2 finished13 more steps: f5.97973556e-10,c7.60e-14,
E1.38167,G .87105,K4 .00103518,es .0169143,C/u=-.0609223,
growth6.097/5.376,s46relative1.357e-11. Magnetic guard ratio1.035,
conditioning1.357,fiber-gap1.131. Numerical relative gradient42.1;
Hessian indefinite but weak signs need precision caution. About17356-fold
decrease from the new seed; now near magnetic/conditioning guards, not rankone.
Short unit_E_new3 run (max3 steps/180s) to log rejected guard-crossing trials,
then60-digit audit. Do not claim a guard stopped the prior wall-time-limited run.

New E finite trajectory complete at the original magnetic guard:
unit_E_new3 f5.581739317e-10,K4 .0010001944,E1.3786,G .8706,
es .016297,C/u=-.060462,low/high growth6.08/5.38,c5.24e-14,
s46relative1.24547e-11. The short3-step run logged10 K-guard and1 conditioning
guard rejections (trace_audit.py, guard_rejections.json). It ended on its
3-step limit just above the guard; no positive minimum claim. Total31 steps
from the NEW seed, residual reduction~18593. Guard comparisons are finite.
Independent60-digit refinement gives stage10 error5.10567e-46 and FLOAT
projected stage11 value5.58173864e-10; low correction8.16e-9. Thus this value
is numerically stable/nonzero. File runs/newE_refined_mp.json.
Next D held-es/top-projected homotopy; then outstanding old-branch continuations.

freshD_fixed held-es/top-projected round1 complete: initial level10 residual
11.7024 ->.00781754 by top rank173 elimination (gap1.55e12), unchangedstage9
7.37e-15. Homotopy reaches tau .9330729167 at423s with targetc2.93e-13,
actualstage10 .000523205, E .34805,G .62913,es .2603082049,C/u .250482,
compatibilitygap9.926 decades. Still partial, but no analogous collapse.
Resuming300s with BOTH --hold-es and --preproject-top, same freshD_fixed tag.
M19's new exact-mod-p Phi criterion was read; counts19/27 agree. Its chart
implementation/proof is still developing, so no change to current objective.

freshD_fixed round2 ends tau .9978167216: targetc4.48e-13,
actualstage10 error1.7068e-5, E .34329,G .49066,es .2603082,
C/u .134621, compatibilitygap9.473 decades. Tau1 large trial failedNewton;
accepted smaller steps remain healthy. Resume another300s, preserving flags.

M19/theorem.md L1 is now posted as a proof and was read (also cart.py).
It gives Cartesian projector-free Phi conditions; the chart/Cartesian level
mapping and objective metric require care, so it is not a drop-in replacement
for our fixed-rho chart norm. No claim here relies on equating those norms.
Current freshD_fixed resume2 is tool session67015. Latest tau .99969384;
tau1 candidate c5.50e-8 was rejected, with rank gap9.02 still clear. Await
completion, then start unit_D_new if a valid *_unitN10 file is written.

SUCCESSFUL SECOND NEW SEED (2026-11-15, numerical stage10): freshD_fixed
reached tau1 after899s cumulative. c4.23573e-13, E .318619,G .470771,
es .2603082049,C/u .100544, compatibilitygap9.005 decades.
File runs/freshD_fixed_unitN10_coefficients.txt. Start unit_D_new guarded
stage11 search, release extra held-es constraint,8 low directions,420s round.
All initial physical/growth/conditioning guards must be checked, not inferred
from homotopy's partial diagnostics. Old M2/x5/C continuations still pending.

unit_D_new initial full audit passed: f2.06909e-6,K4 .002229,E .3186,
G .4708,es .2603. At step14 f1.09948e-7,K4 .001001,E .2204,G .4556,
es .15707,C/u .04804,growth5.05/5.57,c1.15e-13,s46relative1.49e-9.
Magnetic-ratio guard is near; other physical/conditioning guards remain clear.
Stop requested at next checkpoint. This is a finite ratio-guard encounter,
not a proof that a limiting field is symmetric (absolute singular values are
also retained). Follow with MP constraint audit and optional M19 read-only
Cartesian audit at FIXED physical scale, then old M2/x5/C continuations.

D initial-guard endpoint finished15 steps: f1.09594019e-7,c1.96e-13,
K4 .001000526,E .22043,G .45563,es .15702,C/u .047994. Seven trials
flagged the magnetic-ratio guard. sigma_max/min=196.897/.197001 versus
217.131/.483916 initially: finite ratio reduction, not tiny absolute defect.
60-digit audit gives c3.0131e-46 and FLOAT projected value1.0959401863e-7.
Hence run D sensitivity at ratiofloor .0003, with NEW absolute physical
Killing sigma_min>=.05 as well; original conditioning/other guards retained.
Physical operator uses ell=1/|u| and b0=1, so both singular values and ratio
are similarity invariant. This is an explicitly post-outcome guard sensitivity.

Independent M19 Cartesian audit at fixed k=4 converted D with row error8.24e-15,
but automatic relative1e-10 cutoff retained rank675 instead of expected676
(27-dimensional fiber, consistency error1.07e-8). Its printed minimum is not
accepted as a trustworthy fiber audit. Fix/audit ranks via an X11 wrapper;
never edit M19 files. File runs/cart_D_phi.txt. Cartesian norm differs from
the chart norm; Phi_7 coefficients scale k^-11, so normalize accordingly.

D sensitivity step9: f3.43030e-8 (vs1.09594e-7 at original ratio guard),
E .22715,G .46029,K4 .0008991,C/u .032016,es .15846,growth5.24/6.07,
c2.22e-13. K4 and es now INCREASE slightly while residual falls; all relaxed
physical guards are inactive. Thus the original D ratio-guard contact is
not evidence of unavoidable approach to symmetry. Keep this qualification.
Prepared --C-min override (defaultunchanged .02): if C guard later blocks,
it is extra, not required by U. Added pressure-curvature diagnostic
|B0 x grad(F+2p)|/(F0|u0|), motivated by M19 transfer lemma, to future runs.
No C-guard relaxation has yet been used. Current unit_D_new2 session44533.

Prepared cartesian_audit.py: runs M19 cfiber read-only, then checks the generic
676/17 ranks with singular gaps, forced rank and column/row equilibration,
and direct equation/Phi recomputation. This will resolve the observed rank
cutoff issue without changing M19 files or claiming norm equivalence.

unit_D_new2 ends17 steps/428s: f1.36125457e-8,c8.30e-13,
E .18929,G .44851,K4 .00086473,C/u .0205551,es .15665,
growth5.49/6.87,s46relative4.837e-10. Closest guard is the EXTRA C floor,
not U. Numerical gradient/value18.09, not stationary. Continue as unit_D_new3
with --C-min 0, keeping kfloor .0003, absolute sigma_min .05, all other guards.
C0=0 at one point does not mean C(p) identicallyzero or zero parallel current;
track C',D0 and pressure_curvature as well as rank gaps. This is an explicit
guard sensitivity, not a change to the equations or normalized objective.

2026-11-15 00:37 ET: unit_D_new3 completed (no active job). Releasing the
extra C floor gave 18 accepted steps (last zero-based iteration17) to
f=8.4795039613e-9, c=6.39e-13,
E=.171431, G=.443632, K4=.000819688, absolute sigma_min=.150003,
C/u=.0162799, C'/u=-.0871788, D/u=-.0406239, es/u4=.150159,
pressure_curvature=.412176, growth=5.710/7.343. It stopped at the trust
radius floor with fiber gap=4.05165 decades (guard=4), while s46/s1=4.10e-10
remains above its 1e-11 guard. Gradient/value=19.46, not stationary.
The final Hessian is numerically indefinite; tiny eigenvalues are not certified.
This is a numerical conditioning stall, not a physical-boundary theorem.
Next audit M19 Cartesian ranks and attempt its 36-row Phi compatibility
objective as a conditioned alternative. Old x5/M2/C continuations remain
unresolved interior paths; this pivot is chosen because they only make slow
descent and a structurally smaller fiber may address the observed bottleneck.

00:42 ET: Cartesian rank audit complete, runs/cart_D_rank.{txt,json}.
Equilibration recovers ranks676/17 with large gaps, direct stage10 error
3.94e-14 and unit-u unweighted Phi residual .424530983. Column-only agrees
to1e-8 relative; unscaled forced-rank result differs2.3e-4. This repairs the
automatic cutoff issue numerically, not by an exact certificate.
Implemented phi_chart.py and explanatory phi_method.md. Direct JAX chart
Phi_7 tensor versus independent Cartesian conversion: relativevectorerror
1.17e-9; affine second difference2.84e-15 relative; top11 dependencezero.
The 36-row objective is normalized by |u0|^11 and uses the rotationally
invariant symmetric-tensor norm. It is a DIFFERENT norm from chart residuals.
Initial Phi fiber projection has rank17 gap5.629 decades and norm.0443538
on the original D-guard low jet. Hessianindefinite; retracted FD audit is
running as session43925 (phi_D_check), SW_TIMEOUT900. No other active job.

00:44 ET: Phi check finished. Negative/positive AD curvatures -.0685582/.3201203;
FD h=.001 gives -.0675767/.3200913, HVP errors2.09%/.295%. At h=.00025
errors worsen8.34%/3.44%, consistent with noisy ill-conditioned projections;
only robust curvature signs, not high precision, are supported. Starting
Phi-norm descent from unit_D_new3, chunk16, 600s checkpoint budget, 1200s
hard limit. This tests whether a new metric can leave the old fiber-gap stall.

00:48 ET: trace_audit.py now uses the actual final checkpoint for final
Killing singular values (last JSONL row can precede the final accepted step).
D_new3 has18 accepted steps, not17; the final 'iterations' field is the
zero-based loop index on that stop path. It records32 fiber-gap rejections.
Generated endpoint_table.md; old interior paths are explicitly labeled.
Prepared optional column equilibration (scaled_structure.py) for M10 and
the objective high-fiber matrix, leaving residual row norms unchanged.
Not used yet. Need compare values and finite-difference derivatives first.

00:49 ET: Phi descent from D_new3 has5 accepted steps, .0178767 -> .0138544,
E=.17024, G=.44115, K4=.0008184, es=.15370, stage10error5.48e-13.
Fiber gap is again almost4 decades. Stop requested at safe checkpoint via
phi_descent_D.stop; do not leave until session33314 ends. Then audit column
equilibration on the SAME original D low jet as phi_D_check, including FD.
This separates a linear-algebra artifact from a genuine geometric boundary.

00:50 ET: unscaled Phi descent completed7 accepted steps, f=.0133438973,
c7.40e-13,E=.170084,G=.440844,K4=.000819373,absoluteKmin=.153622,
es=.154298,growth5.665/7.360,fibergap4.0635,relativegradient41.33.
It ended by requested checkpoint stop, NOT a proved numerical impossibility.
Hessian has robust negative directions; no stationary minimum. Active job
is now phi_D_scaled_check (column scaling, original D low jet, FD, hard900s).

00:55 ET: scaling check preserves Phi norm to3.1e-6 relative and extreme
Hessian eigenvalues closely. M10 gap6.00->7.83 decades, but fiber gap
5.63->5.49: scaling does not cure the latter. FD negative HVP errors improve
from2.09%/8.34% to.545%/1.535% at h=.001/.00025. Check still finishing.
Prepared --equilibrate for unit_chart.py too, with explicit metadata and
unchanged objective/physical guards. Next finish bounded M2/C/x5 continuations
using this supported scaling variant; old runs are interior, not boundaries.

00:56 ET: scaled Phi audit ended; all four FD checks complete. Negative HVP
errors .545%/1.535%, positive .296%/2.416% at h=.001/.00025. Current sole job
is unit_M2_equil, session86282, 420s budget/900s hard limit. Its initial
chart residual1.163774988e-7 agrees with saved unscaled1.163775046e-7
to5.0e-8 relative. First accepted step gives1.123731474e-7; physical guards
remain inactive, but its objective fiber gap is already near4 decades.

01:00 ET: M2_equil at14 accepted steps gives f3.1752146e-8,
c2.02e-12,E=.02812,G=.19995,K4=.05802,C/u=.59095,es=.85808,
growth2.06/6.04,s46/s1=1.398e-10. K4 first fell to~.0455, then
increased while f fell; another finite counterexample to monotone symmetry
drift, not a counterexample to eventual boundary approach. Numerical fiber
gaps fluctuate near4; physical guards remain inactive. Continue boundedrun.

01:03 ET: M2_equil completed20 accepted steps, f1.543213351e-8,
c1.79e-12,E=.0204046,G=.192987,K4=.061456,absoluteKmin=.161509,
es=.703265,C/u=.611173,growth1.970/6.207,s46/s1=6.986e-11,
M10/fiber gaps4.470/4.090. Gradient/value16.97, not stationary.
Continuation unit_M2_equil2 starts from this checkpoint, same scaling/guards,
420s budget, tr=.05. Test whether rank/conditioning becomes limiting.

01:09 ET: M2_equil2 at19 steps gives1.1464092e-8,E=.017193,G=.18750,
K4=.05938,C/u=.62596,es=.62638,s46/s1=4.707e-11. Slow descent near
fiber-gap guard4 persists; weak negative curvature (~-7e-16 versus maximum
6.6e-12) is not yet validated. After this round, check endpoint with tighter
stage10 retractions and FD before calling it either a floor or a saddle.
Then C/x5 continuations. Current sole active job52661; no other jobs.

01:11 ET: M2_equil2 completed22 accepted steps, f1.100626259e-8,
c1.98e-12,E=.0170395,G=.186220,K4=.0603232,es=.612606,C/u=.630073,
growth1.776/6.000,s46/s1=4.308e-11. Final M10/fiber gaps4.357/5.227;
the latter fluctuates strongly between checkpoints, so it is not itself a
geometric invariant. Relativegradient6.33, smallestH~-3.61e-16 vsmax6.82e-12.
M2_endpoint_fd now active, session84521, tighter initialtol1e-14 and FD.
unit_chart check now respects a tighter --tol while retaining old default1e-12.

01:14 ET: M2_endpoint_fd ended. Weak-direction HVP errors30.8x/53.6x;
scalar curvatures -7.59e-16/-4.12e-16 vsAD-3.65e-16. Strong-direction
errors2.22%/2.12%. The weak Hessian is not controlled; cannot classify a
minimum. Tight targetdoesnotachieve tighter constraint after fiber reopt:
c stays~1.6e-12. Test one final internal row+column scaling variant,
M2_rowcol_fd, to see whether the remaining inverse conditioning is fixable.
Rows of the actual residual/objective are unchanged; multipliers use R U
instead of U, consistent with P=D V S^-1 U^T R. No other active job.

01:16 ET: M2 row/column audit complete. Norm1.100626426e-8 agrees with the
saved endpoint to1.5e-7 relative. Weak scalar curvatures remain negative
(-3.77e-16/-2.86e-16 vsAD-3.58e-16), but full HVP errors .495/1.289
remain large; strong direction is much better. Row scaling raises M10 gap
to5.51 but lowers the numerical fiber gap to3.64, below the chosen guard4.
No positive stationary minimum; derivative precision remains inadequate
for the weak directions. M2 continuation is left unresolved, not classified
as an unavoidable physical boundary. Next current job unit_C_equil, 600s
budget/1200s hard limit, same original physical guards, column scaling only.

01:22 ET: C_equil at12 accepted steps: f5.5508173e-5,E=.12720,G=.60969,
K4=.02601,C/u=-.55916,es=.62441,growth6.47/4.80,s46/s1=9.244e-9,
c2.54e-11. Indefinite Hessian and nonzero gradient; no positive minimum.
Remaining current job79270 has600s budget. Then unit_x5_equil from its
saved decimal checkpoint, same guards/scaling, and a short scaled-Phi-endpoint
guard audit. Final report must retain unresolved interior paths and explicit
precision/coverage limits rather than forcing the requested trichotomy.

01:28 ET: C_equil completed29 steps, f2.78045028e-5,c3.77e-11,
E=.163889,G=.540475,K4=.016531,absoluteKmin=6.8095,es=.644478,
C/u=-.561266,growth6.410/4.337,s46/s1=5.440e-9. Relativegradient7.94;
one weak negative Hessian direction remains. Physical guards inactive and
descent continues, so restart as unit_C_equil2, 600s budget. Set correction
target2e-11 (previous3e-12 was below observed post-fiber float error); accepted
stage10 limit remains1e-10 and all physical guards remain unchanged. This
is a solver-efficiency choice, not a looser acceptance test. Added signed
beta beta_p/u^2 diagnostic for future logs; guards still check accepted points,
not every intermediate point of a continuous interpolation.

01:31 ET: C_equil2 remains in a curved valley (four steps to2.5853e-5,
physical guards inactive); the looser corrector target did not obviously
speed the trust trials. Request a safe checkpoint stop and try the existing
--polish-strong4 variant, already tested on the near-seed path. This keeps
the exact-Hessian step and all acceptance/physical guards, adding at most
two small stiff-Jacobian corrections. This is an algorithm switch, not a
mathematical boundary or minimum claim. Current job77478 must end first.

01:32 ET: C_equil2 safely ended8 accepted steps at f2.488305963e-5,
c3.10e-11,E=.193297,signedE=-.193297,G=.546353,K4=.0159122,
es=.608922. Hessian is now numerically positive (min1.19e-12,max6.59e-6),
BUT relativegradient1.30, so not stationary. Start unit_C_polish with the
existing four-stiff-mode correction, same physical/acceptance guards,
600s budget. Added unconstrained Newton-step norm to positive-Hessian logs
to distinguish a weak, distant Newton step from a stationary endpoint.

01:35 ET: first C polishing step accepted, f2.46551655e-5, but its initial
unconstrained Newton norm is17.4256 vs trust cap.3. Thus positive Hessian
does not indicate a nearby stationary point. Request checkpoint stop, then
test larger trust cap1 (initial .3) with the same accepted constraints/guards
and stiff-mode correction. Set corrector target5e-11, below unchanged accepted
limit1e-10, since post-fiber float errors are3-5e-11. These choices address
artificial step/iteration limits rather than declaring a minimum.

01:37 ET correction to the preceding plan: trial audit shows radius.2 was
already rejected for ACTUAL objective increase (ratio-6.69), with feasibility
and within-tr checks passing. Thus the cap is not the immediate blocker.
Keep cap.3. Test up to6 stiff-mode corrections instead of2, same per-correction
cap.05tr and final actual-displacement<=tr test. The default remains2.
This targets curvature of the objective valley; do not claim cap-limited
convergence or a minimum from the large Newton norm.

01:37 ET: C_polish ended3 steps, f2.421228774e-5,c3.15e-11,
E=.199105,K4=.0159545,es=.603379. Positive numericalHmin1.0e-12,
but relativegradient.2266 and Newton norm15.869, hence not stationary.
Started C_polish2, six stiff corrections, initialtr.2/cap.3, correctiontarget
5e-11, same acceptance1e-10 and physical guards, 600s budget/1200s hardlimit.

01:40 ET: six stiff corrections succeed where two failed: radius.2 then.3
accepted with model ratios~.999, f2.42123e-5 ->2.25342e-5 after3 steps,
E=.21216,K4=.01610,es=.59278,c3.82e-11. PositiveH persists, gradientnonzero.
Now larger-cap sensitivity is justified by actual model agreement: request
checkpoint stop, then cap1/initial.6, keeping six stiff corrections and all
physical/acceptance guards. This is not a claim that the old cap caused a
minimum; it is an explicit trust-metric sensitivity after correcting curvature.

01:41 ET: C_polish2 ended5 accepted steps at f2.135328905e-5,
c3.09e-11,E=.223792,K4=.0161363,es=.585233,growth6.624/4.215.
PositiveH, relativegradient.22246, Newton norm15.844: still distant from
stationarity. Start C_polish3, six stiff corrections, initialtr.6/cap1,
600s budget. Same acceptance/physical guards. Current session in tool state;
no other job active. X5 continuation and scaled-Phi endpoint audit remain.

01:46 ET: C_polish3 at5 steps gives1.891009e-5,E=.25398,K4=.01604,
es=.56889,growth6.90/5.44,c2.31e-11. Radius.6 fails stage10 retraction
(one trial c=.249); radius.3 agrees with objective model. Newton/relative
gradient measures are not approaching stationarity appreciably. Complete
this round, then X5 using the best validated correction variant. Interior
descent here remains unresolved; do not invent a physical-boundary claim.
Current sole session56751; last sync follows this entry.

01:52 ET: C_polish3 ended13 accepted steps, f1.415628965e-5,
c1.84e-11,E=.267261,G=.577110,K4=.0168326,es=.542883,
growth7.010/5.995,s46/s1=6.114e-9. Positive numericalH min1.04e-12,
relativegradient.14046, Newton norm13.5525 (down from~16). Radius1 now
accepts with model agreement. This remains a promising finite stationary-point
test, so continue C_polish4, cap3/initial1, six stiff corrections, 1200s
budget/1800s hard limit. Same acceptance and physical guards. Then X5 and
scaled-Phi endpoint audit. All previous heavy jobs ended. A short C sign
audit reads coefficients only before the next heavy run starts.

01:53 ET: C_rank_signs.txt confirms signed E changes from+.354832 at
unit_C checkpoint to-.039404 by C_equil step20 and-.267261 at C_polish3.
Every accepted jet passed |E|>=.003, but this discrete sequence is NOT a
certified continuous path within U; it changes rank-sign components.
This is an important interpretation limitation, not a stage11 zero or a
failure of endpoint feasibility. Guard checks are pointwise at trial/accepted
jets. Do not use the C curve as proof of continuous interior descent or of
unavoidable boundary behavior. Other lineage signs are being audited.
Current heavy jobC_polish4 session37253; same equations/acceptance guards.

01:58 ET: C_polish4 accepts larger steps up to3 and reaches7.03144e-6
after6 steps (E=.21812,G=.61218,K4=.01978,es=.49161,c1.44e-11).
The positive-Hessian region has ended: minH~-6.53e-13 at previouspoint,
so it did NOT converge to a stationary positive minimum. Continued descent
and nonzero relativegradient reinforce that conclusion. Let this round finish,
then assess its endpoint and run X5. No proof of boundary-only descent.

Other sign-audit checkpoints (rank_sign_audit.txt) preserve their observed
initial/final signs: D and B negative; E,M2,X5,near-seed positive. This does
not certify every intermediate path; it only records sampled coefficient signs.

02:07 ET: C_polish4 slowed near f6.36e-6, c~8e-11 vs accepted limit1e-10,
with trust radius~.003 and physical guards inactive. High coefficients grow.
New numerical hypothesis: incremental fiber optimization retains inactive
high components that can drift without affecting the quotient objective.
Prepared canonical_fiber.py: at a corrected low jet, reset high data to the
structured particular solution from zero, then optimize active fiber. No
penalty or extra equation is added. Must audit value/constraint/derivatives
before search use. Request C checkpoint stop; current session37253 must end.
Then --check --canonical-fiber at its endpoint. This is a representation
test, not evidence of a minimum or physical-boundary theorem.

02:09 ET: C_polish4 safely ended15 steps, f6.349510195e-6,c9.13e-11,
E=.188784,G=.632633,K4=.0195335,es=.482229,growth6.909/7.667.
Relativegradient.891, Hessianindefinite (max.0041), not stationary.
Started C_canonical_fd: same low jet plus fresh high representative, with
value/feasibility/Hessian checks. Adaptive FD shrinks only steps that are
too large relative to f/sqrt(|eigenvalue|), keeping a4:1 comparison; old
controls remain default. Proof of exact affine reference invariance is in
canonical_fiber.md. X5 and scaled-Phi endpoint audit still remain.

02:11 ET: first canonical audit exited on an import default (eh.RANKS was
not exported); no numerical conclusion. Fixed the read-only import from
m15lib, retained failed log C_canonical_fd.txt, and rerun as C_canonical_fd2.
Also log low correction separately, so the high reset's value comparison
is explicitly at the same CORRECTED low jet, not falsely at the untouched
source. No other jobs active once failed session71345 was closed.

02:21 ET: C_canonical_fd2 finished. Weighted reset FAILED: high norm
9931->27962, c1.77e-10 exceeds acceptance, weak-HVP errors 5.4e4/2.4e5;
strong adaptive errors 6.8%/8.7%. Reject for search. Implemented a distinct
orthogonal joint-nullspace cleanup minimizing actual Euclidean high norm;
proof in canonical_fiber.md. Test this at C, then bounded X5 continuation
and scaled-Phi endpoint audit, then consolidate final unresolved result.
No active job until the next launch. The prior compacted patch did not
apply; files were inspected and the cleanup was created in this round.

02:23 ET: minimum-high cleanup audit completed. High norm9930->779, but
stage10 error6.37e-9 (invalid); full residual changed4.55e-8. Weak full-HVP
errors6108/9744, strong errors.000210/.00854. No accepted search uses this.
One repair test now repeats high correction/fiber optimization three times
at fixed low jet after cleanup; raw/repaired metrics are logged separately.
The projection proof does not assert floating point adequacy. This is the
last C representation variant before X5/Phi and final consolidation unless
it produces a clear, controlled improvement.

02:24 ET: repaired cleanup returns c7.31e-11, high norm779.37 and quotient
agreement1.12e-7 relative, but weak HVP still fails (relative1.9e4 at h=.002).
This compresses coefficients without resolving the precision bottleneck;
do not use it to declare a positive minimum. Remaining FD directions are
still running in job87446. Next job is X5 continuation (column-scaled,
predictor, four stiff modes/six rounds, unchanged acceptance/physical guards).

02:27 ET: C repair audit ended. Weak HVP errors19051/25444; strong errors
.001447/.01125; one smaller-step feasibility1.014e-10 slightly exceeds
acceptance. Reject this as a derivative cure. No C jobs remain.
Start unit_x5_equil with900s budget/100 steps, tr.1 cap1, tol2e-11,
column scaling/predictor/four stiff modes/six rounds. New --hold-signs
retains initial beta and beta*beta_p signs at endpoints; all magnitude
floors unchanged. This does not retroactively repair C's component jump.

02:34 ET: unit_x5_equil ended safely7 accepted steps,1.37470e-5->7.22479e-6,
c1.53e-12,E3.38186,G1.78752,K4.0352515,es.671741,growth9.91/6.99.
Hessian indefinite, relativegradient3.51, all physical guards inactive.
Large trials fail stage10 retraction (e.g. radius.2 c4.8e-6 while radius.1
gives4.0e-12). New unit_x5_equil2 tests12 instead of6 fresh corrections,
same other guards, initialtr.4 cap1,600s. This is an algorithmic sensitivity
test, not evidence of a physical boundary. Session18400 closed before launch.

02:37 ET: X5 twelve-correction test after2 steps reaches5.60570e-6,c1.77e-12,
E3.1053,G1.8035,K4.03535,es.60651. Initialradius.4 diverges(c6.34);
radius.2 becomes feasible(c1.06e-12) but raises f to9.68e-6; radius.1
works. Next radius.2 works. Thus extra correction can fix feasibility but
does not make arbitrary large steps productive. No physical guard active.

02:41 ET: X5 reaches3.93702e-6 after5 steps in the twelve-correction round,
c1.91e-12,E3.5302,K4.0352,es.64345; accepted radii up to.8. Continue to
the600s checkpoint, then perform an endpoint Hessian FD control (same
column scaling, twelve correction iterations, adaptive strong-direction
steps). Whether the weak curvature is actually resolved matters before
declaring a further exact-Hessian continuation promising. Phi scaled
endpoint test remains pending; no other heavy jobs run concurrently.

02:43 ET: twelve-correction X5 round reaches3.51337e-6 at7 steps/521s,
c2.33e-12,E3.5231,G1.9455,K4.03925,es.60717,growth9.47/8.00.
K4 increases over the last several descending steps; no monotone symmetry
approach there. Next sync records the endpoint and its FD control. Current
job2961 is the only active heavy process and will checkpoint after600s.

02:45 ET: unit_x5_equil2 ended at wall checkpoint,9 accepted steps,
f2.989969242e-6,c3.4279e-12,E3.48537,K4.0487167,es.495400,
relativegradient.286266,Hessian min-4.0314e-15/max8.3208e-8. Fiber gap
rebounds6.315 decades after a lower value at the prior checkpoint; it is
not a monotone physical invariant. All physical guards inactive. Started
x5_endpoint_fd job77307, same column scaling,12 correction iterations,
target1e-14/adaptive FD. Source iteration count9 is verified later from
accepted JSONL records. No further descent until weak derivatives are audited.

02:48 ET: X5 audit ended. Weak HVP fails: errors40.1/414 at h=.002/.0005;
scalar curvature+1.91e-14/-3.85e-13 versus AD-4.06e-15. Strong HVP errors
1.69e-5/1.27e-4. Weak directional gradient-5.492e-13 agrees to about.014%,
and accepted objective decreases are well resolved. Thus no minimum
certificate is possible, but actual guarded descent remains promising.
Run the brief scaled Phi endpoint test next, then resume X5 with existing
acceptance checks. Do not stop merely because the bounded round ended.

02:50 ET: phi_scaled_endpoint ENDED3 accepted steps,.0133439->.0113490,
c6.97e-13,E.169470,K4.000825404,es.156914,fiber gap4.498 decades,
relativegradient52.27. Scaling helps this endpoint; the initial guard does
NOT fail. Extend as phi_scaled_more (600s,tr.008 cap.1,12 correction
iterations), then return to X5. This updates the earlier pessimistic
conditioning hypothesis; neither path is exhausted yet.

02:53 ET: phi_scaled_more is active (job78436). A norm overflow warning
occurs during the first trial sequence, but the completed corrected trial
passes all guards, c6.90e-13,f.00911351 at radius.008. It is not an invalid
accepted point; retain the warning as numerical infrastructure evidence.
Only measured accepted feasibility/decrease counts, not intermediate
warnings or requested corrector tolerances. X5 resume remains pending.

02:56 ET: scaled Phi continuation after6 steps reaches.00148861,
c9.19e-13,E.16469,G.43106,K4.000767,es.15546,C/u.01139,
growth5.84/8.19,fiber gap~4.24. It substantially improves the earlier
checkpoint. Physical K4 starts decreasing again; conditioning remains the
nearest guard. Neither a zero nor positive minimum is established.

03:03 ET: Phi after9 accepted steps is.00110615,c1.75e-12,E.16558,
K4.0006865,es.14178,C/u.0091604,fiber gap~4.04. Its next trial sequence
is still active beyond the600s outer-checkpoint target (checked only between
steps); SW_TIMEOUT1200 remains the hard cap. Do not end with this job active.
Prepared --orthonormal-null: thin QR of the scaled M10 nullspace, same exact
image/objective/ranks. Proof in phi_method.md. After current job ends, compare
Phi value/derivatives at the endpoint before adopting the basis change.

03:03 ET correction: current Phi job has now ENDED10 accepted steps at
.001104857175,c1.37e-12,E.165579,K4.000686161,abs sigma_min.130658,
es.141708,C/u.00915942,growth6.253/9.893,relgrad15.98,Hessian indefinite.
Fiber gap4.0603, fiber stationarity3.13e-7. Only phi_orthogonal_check is
active next. X5 resume remains pending; no result.md/final claim yet.

03:05 ET: Phi QR control FAILS conditioning: gap4.060->1.837(<4),
M10 null error5.9e-15->3.65e-12. Residual agrees8.0e-7 relative but Hessian
changes materially; first weak HVP error304. Reject orthonormalization
for continuation. Remaining FD directions still active in job87930.
Next is X5 monitored continuation, tr1 cap3/1200s with the established
column-scaled basis,12 correction iterations, same acceptance/sign guards.

03:07 ET: phi_orthogonal_check ENDED. Weak HVP errors304/28.2; strong
errors.0661/.2204; rejected. Last valid Phi step needed7 trials and radius
.000125 (from larger .008 trials), so retain phi_scaled_more as a numerical
conditioning-limited checkpoint, not a positive floor or exact obstruction.
Start unit_x5_equil3 from prior2.98997e-6 endpoint with tr1 cap3,1200s,
12 corrections/four stiff modes/six rounds/hold-signs. This is the only
heavy job after launch. Pending after it: assess actual descent/guards,
possibly finish Phi guard trace, then consolidate; no premature final.

03:08 ET: lightweight trace audit (JSON only, no second heavy numerical
job) confirms Phi13 added steps and7 fiber-gap rejections. X5 resumed step1
reaches2.8098223e-6,c7.21e-12,E3.2912,K4.04913,es.49915; actual/model
reduction ratio1.004. The weak Hessian remains unvalidated; acceptance is
based on measured feasibility, objective decrease and guards.

03:11 ET: regenerated snapshot lineage tables/plots (short postprocessing,
not another heavy solver); visually inspected both. Fixed overly long Phi
gap-axis label in generator for final regeneration. Summary now labels
missing terminal status as a checkpoint rather than implying interruption.
X5 third resumed step: f2.24789e-6,c3.17e-12,E2.3275,K4.03383,es.33758.
This segment now decreases rank, magnetic and e_s diagnostics together;
the earlier increasing-K4 segment remains in the record. No limit inferred.

03:15 ET: X5 continuation step6 reaches1.536836e-6,c1.19e-12,
E3.4988,G1.8814,K4.03289,C/u.44256,es.37383,growth8.10/6.87,
s46/s1=1.375e-9. Rank E rebounds as f falls; no monotone universal
boundary trend. Continue the active1200s round. All other solver jobs
ended. Pending final artifacts must be regenerated after this active path
resolves or reaches a practical numerical limit; current tables are snapshots.

03:17 ET: X5 step8 reaches1.010762e-6,c1.82e-12,E3.8462,K4.02676,
C/u.39387,es.43362,growth7.75/5.69. Positive AD Hessian at the preceding
checkpoint does not imply a minimum: a radius1.5 step gives substantial
accepted descent with model ratio1.084. Same lesson as C, no stationarity
or weak-eigenvalue precision certificate. Current job96250 remains active.

03:21 ET: X5 step12 reaches3.005615e-7,c1.93e-12,E2.5796,K4.01196,
C/u.36122,es.36052,growth9.22/4.96,s46/s1=2.000e-9. K4 now falls
steadily while E stays well above its guard. Continue to test whether a
specific guard is actually encountered. After the current X5 round, also
evaluate the original chart norm at the final Phi low jet: this checks
norm tradeoffs and whether the Phi path supplies a usable new chart start.
That is a queued serial check, not permission to run a second heavy process.

03:24 ET: X5 step14 reaches1.385266e-7,c1.33e-12,E1.8026,G1.5075,
K4.008771,C/u.34632,es.30837,growth10.8/4.97,s46/s1=2.115e-9.
At step13 the physical Killing extremes are303.13/3.0119, versus126.87/
6.1809 at the restart source. Both numerator decay and denominator growth
drive the ratio; do not equate its decrease with nonlinear distance to
symmetry. Original guards remain inactive. Current job96250 active; after
its checkpoint run the queued original-chart norm check of the Phi endpoint.

03:28 ET: unit_x5_equil3 ENDED18 steps,2.98997e-6->6.35767254e-8,
c8.79e-13,E.949868,K4.00832765,es.241589,growthlow6.77918,
relativegradient1.77206,Newtonnorm.584151,Hmin2.1365e-15/max8.8758e-10.
Positive curvature remains a numerical diagnostic, not a minimum; the
Newton step is still substantial. Start phi_to_chart_check job94704 now,
then X5 convergence/guard followup. If X5 becomes stationary, test weak
energy curvature (new FD output), gauge rescaling and high precision before
claiming a numerical positive minimum. No result.md yet.

03:30 ET: phi_to_chart_check ENDED. At the final Phi low jet, old chart
norm3.98550393e-9 (versus old D8.47950e-9),c1.48e-12,E.165579,
K4.000686161,fiber gap4.02183,m10 gap6.31. Hessian indefinite;
gradient2.97e-16 gives relativegradient~37.4. Thus Phi improves the old
norm too, but the old chart conditioning bottleneck remains. Queue one
bounded original-chart restart from this new point to test actual gap
rejections, after X5. Current sole heavy job60287 is unit_x5_equil4:
tr.75 cap1.5,900s, same12-correction/six-polish/sign guards. First priority
is whether X5 approaches stationarity or a specific guard.

03:34 ET: X5 round4 after2 steps gives5.82410e-8,c4.27e-12,E.68791,
G1.1128,K4.008812,es.23591,growth5.71/5.71. Large Newton trials again
fail retraction; radius.1875 works. E falls while K4 slightly rises, so
the latest trend points toward the rank boundary rather than a monotone
magnetic-ratio decline. Still no stationary point; keep both diagnostics.

03:37 ET: latest accepted X5 round4 point is step3,f5.69481964e-8,
c1.95e-12,E.56130,G1.0499,K4.009231,es.24044. Preceding AD Hessian
is indefinite again (min-1.755e-15,max1.073e-9), so the positive-Hessian
segment did not establish a minimum. Current trial sequence remains active
in job60287; no new accepted point yet. After it ends, queued D/Phi chart
restart tests the near4.022 fiber gap. All other jobs are closed.

03:45 ET: unit_x5_equil4 ENDED14 steps,6.35767e-8->3.23986108e-8,
c2.66e-12,E.279531,K4.0125987,es.274549,relativegradient3.37562,
Newtonnorm.838633. No minimum: gradient remains nonzero and weak Hessian
has changed sign repeatedly. Start unit_D_phi_restart job41423 now:
original chart objective at improved Phi endpoint,300s,tr.001 cap.01,
column scaling,12 corrections,four stiff modes/six rounds,hold signs,
C floor0,K4 floor.0003,absolute sigma_min floor.05. After it finishes,
resume X5 with tighter target3e-14 (acceptance unchanged1e-10) to reduce
retraction error as the residual falls. Existing X5 descent is not exhausted.

03:51 ET: D/Phi chart restart accepted one small step,3.98550e-9->
3.97746e-9,c1.29e-12, at radius.000125 after4 trials. Fiber gap jumps
4.02->about4.32 with tiny low motion. Per-column fiber scaling depends
on arbitrary nullspace-basis rotations; added --fiber-block-scale to use
one Frobenius/RMS scale on the entire N10 block, preserving exact singular
values under N10->N10 O. Proof in phi_method.md. This retains the weighted
null basis, avoiding the failed QR amplification. After job41423 closes,
run a fixed-source block-scale value/gap/FD control before adopting it.
Then resume X5 with tighter corrector target; no heavy jobs in parallel.

03:53 ET: unit_D_phi_restart ENDED2 accepted steps at3.97694395e-9,
c1.06e-12,E.165552,K4.000686043,gap4.05746,relativegradient37.42.
This is a tiny improvement, not a minimum. Started D_blockscale_check
job50621 from the fixed phi_to_chart_check source, with block scaling,
12 corrections,target1e-14,FD base step.01 plus adaptive scaling and
energy-curvature output. No adoption before value/gap/derivative control.
All other jobs closed; next is tighter-correction X5 continuation.

03:54 ET: block scaling does NOT improve the D/Phi bottleneck: gap4.02158
versus4.02183, c1.42e-12, objective3.98548590e-9 (4.5e-6 relative change).
First weak HVP error.991; scalar energy curvature-8.58e-16 vsAD-7.66e-16
at h=.00720. Remaining controls active. Algebraic basis invariance is useful
but does not establish adequate precision here. No new descent uses it yet.

03:56 ET: D_blockscale_check ENDED. Weak HVP errors.991/1.284; strong
.135/.616. Energy-curvature signs agree with AD, but magnitudes differ
8--18%; full weak derivative not controlled. Gap unchanged4.0216: reject
this as a remedy, retain the algebraic basis-invariance proof. D/Phi route
is limited by numerical conditioning; its two tiny chart restart steps
do not establish a minimum or exact obstruction.
Start X5 round5 from round4 source, tr.1875 cap1.5,12 corrections/four
stiff modes/six rounds/hold-signs, target3e-14 instead of2e-11. Acceptance
stays1e-10. Planned3000s checkpoint/hard3600s gives room to reach an actual
guard or practical numerical stall. Record every accepted decrease; do not
claim a floor from an absolute tiny gradient or an isolated PD Hessian.

03:59 ET: unit_x5_equil5 initial tighter-correction audit reproduces
f3.239861806e-8 versus3.239861085e-8 (relative2.23e-7), c1.23e-12,
E.279531,K4.012599. The requested3e-14 is a corrector target, not achieved
post-fiber error. First trial still active; sole heavy job34789. Next sync
due by04:06 ET at latest. Final artifacts/result.md remain pending.

04:04 ET: tighter-correction X5 round5 has accepted2 steps,3.23986e-8->
1.63236341e-8,c2.27e-12,E.17257,G.67789,K4.01333,es.26015,
growth3.48/6.87,s46/s1=7.315e-9. The apparent initial delay was a long
trial sequence, not a stall. Keep current settings; no stop requested.
Only job34789 active. A consolidation draft is in report_draft.md, explicitly
not final; update it and move to result.md only after the active lane ends.

04:07 ET: X5 tight-target step3 reaches1.30043309e-8,c1.04e-12,
E.13476,G.65086,K4.01370,es.24948,growth3.17/7.11. Three trials required
for the last step; post-fiber c stays near1e-12 despite3e-14 target.
Requested safe checkpoint via unit_x5_equil5.stop. After current trial
finishes, continue as equil6 with target3e-12 (stricter than earlier2e-11)
and tr=.09375,cap=.1875 to avoid repeatedly rejected oversized trials.
Keep12 correction iterations/four stiff modes/six rounds, same measured
acceptance1e-10 and physical/sign guards. Tight target remains a value
control, not an achieved1e-14 constraint certificate. Do not end while
job34789 is still active; next launch only after it closes.

04:09 ET: tight-target equil5 ENDED4 steps at1.007073965e-8,c1.52e-12,
E.0928755,K4.0145537,es.232320,relativegradient7.3885. Source residual
falls roughly with E on this latest segment, but no limiting claim yet.
Started equil6, sole job67155: target3e-12,tr.09375 cap.1875,3000s/hard3600s,
same12 correction iterations/four stiff modes/six polish rounds/hold-signs.
All previous jobs closed. Next sync due within10min, continue polling.

04:17 ET: equil6 step4 reaches4.98341033e-9,c2.64e-12,E.016283,
G.55027,K4.02151,C/u.30074,es.17128,growth2.53/8.20,
s46/s1=3.727e-9. Rank-cross floor.003 is now the relevant physical
guard to monitor; no claim of an encounter until explicit rejected trials.
Only job67155 active; all other routes/audits closed. Once a guard/stall
is established, request safe checkpoint, close the job, perform warranted
MP endpoint audit, regenerate artifacts and finalize report_draft.md.

04:22 ET: equil6 step6 f4.56170e-9,c1.90e-12,E.00518282,K4.0207792.
The trace now contains explicit rank-cross/sign/angle guard rejections;
larger decreasing trials are rejected, smaller trials still improve.
Before finalizing, one concrete promising control remains: repeat the
fixed-E face strategy already used on B, now at X5 E=.004, to test whether
tangential descent escapes this first rank guard. This is not evidence for
universal boundary-only descent. Finish free-E approach, checkpoint it,
then run this face test serially; all Python remains under sw run X11.
Do not launch the next heavy job before67155 ends. Phi basis-control and
reproduction documents now include completed block-scaling/final-run options.

04:24 ET: free X5 step7 f4.49085522e-9,c1.02e-12,E.00316199,
G.53121,K4.020667,C/u.29373,es.17061. Rank-cross margin1.054 is
now near the floor; explicit rejected rank trials already recorded.
Requested safe checkpoint with unit_x5_equil6.stop. Next serial job will
project to E=.004 and test tangential descent (same other physical guards),
not infer boundary-only descent from the free-E endpoint.

04:27 ET: job67155 CLOSED. Free-E equil6 accepted8 steps (80 across
X5 lineage), finalf4.485834535e-9,E.003071768. Explicit rejection flags:
rank_cross10,signed_rank11,rank_angle3; flags overlap. Last accepted step
has radius.0007324 after five lower-E proposals were rejected. PD Hessian
does not imply a minimum: relativegradient3.764,Newtonnorm30.288.
Started sole heavy job56884, face_x5, exactE=.004 with all other guards
unchanged. Updated summary generator to keep this as a separate lineage.

04:31 ET: face_x5 step2 f4.48176230e-9,c1.48e-12,E=.004,
K4.02172. This is slightly below the free-E guard checkpoint4.48583453e-9
despite the larger fixed E: tangential descent is real and the first guard
encounter cannot classify the whole route. First face point4.54104916e-9;
step1 had poor ratio.0347, step2 ratio1.006 after3 trials at radius.00375.
Only job56884 active; continue while measured improvement is promising.

04:36 ET: face_x5 step7 f2.68301233e-9,c1.98e-12,E=.004,
G.47455,K4.02148,es.19432,growth1.90/9.36,s46/s1=3.123e-9.
The last radius.12 step has ratio1.2625 and6 stiff polish corrections.
This is substantial tangential descent, not merely marginal improvement.
Overflow warnings in a predictor calculation did not propagate to the
accepted finite/residual/guard checks. Continue the same active job56884.
Phi summary/plot regenerated, labels visually checked; short postprocessor
job12833 CLOSED and was not a second heavy numerical solver.

04:44 ET: face_x5 step12 f1.11100777e-9,c1.55e-12,E=.004,
G.47969,K4.03340,C/u.22142,es.12082,growth3.24/9.81,
s46/s1=1.678e-9. Fourfold reduction from face initial value, recent
ratio.854 at radius.03; no new guard yet. Only job56884 active, outer
budget1200s will checkpoint shortly; if still useful descent, continue
serially from its final saved coefficients. Do not finalize because of a
wall-clock checkpoint. Precision audit and final artifacts remain pending.

04:47 ET: face_x5 job56884 CLOSED normally at wall checkpoint14 steps,
f7.972803313e-10,c2.07e-12,E=.004,K4.0267497. Final AD Hessian
positive (1.47e-17..6.94e-13), relativegradient3.766,Newtonnorm.01168;
not stationary, and any eventual face minimum would not be a full-space
minimum. Next serial job:60-digit high_precision.py, face_x5_refined,
with new --E-face .004 option so refinement preserves the same extra
equation. It records combined/chart-only/face constraint errors and keeps
the original FLOAT stage11 projection limitation. After audit, continue
face descent if values are stable; do not finalize at this time checkpoint.

04:49 ET: MP audit job9282 CLOSED in30s after9 refinements. Combined
stage10+Eface error1.97855e-49 (face error1.69e-53); FLOAT projected
stage11 norm7.9728720255e-10,8.62e-6 relative above the float endpoint.
Low shift9.2866e-8,totalshift1.9243e-6. Full unprojected stage11 residual
rises to4.25064e-4 because refinement changes the high representative;
this is NOT a stage11 root certificate. Value descent is stable enough to
continue. Before continuation, run exact-E constrained FD audit with
adaptive steps, since the endpoint now has PD AD Hessian and Newtonnorm
.01168. This is only a face Hessian, not the full eight-dimensional one.

04:53 ET: FD job19042 CLOSED. Weak HVP relativeerrors1.579/8.415 at
h=.002/.0005; gradient-difference scalar curvatures agree6.5%/1.2%,
but energy curvature at smaller h is2.61x AD. Weak directional gradient
agrees1.07%/.104%, supporting nonstationarity. Strong adaptive HVP
errors.253%/.359%; smaller strong perturbation has c1.357e-10, outside
search acceptance. No PD-Hessian certificate. Start face_x5_2 from the
original face checkpoint, tr.015 cap.06, same constraints/guards and
polishing,1200s soft/1800s hard. Actual feasible descent remains promising.

04:57 ET: face_x5_2 reaches about7.92614e-10 after3 steps. The second
step required6 trials and radius.0009375; third Newtonnorm.0004408, actual
decrease2.50e-15 (~3.2ppm), below the preceding MP value shift8.6ppm.
Requested safe checkpoint via face_x5_2.stop, not a no-descent conclusion.
After job75328 closes, test row+column scaling at this fixed-E endpoint
using --check --fd --fd-adaptive (same physical guards/equations); row
scaling was unhelpful on M2 but X5 has more fiber-gap margin. This is a
specific remaining precision remedy before deciding the tangent route
has stalled. No second heavy job until75328 closes.

05:03 ET: job75328 CLOSED with no_accepted_step after3 accepted steps.
Finalf7.9261383604e-10,c2.65e-12,E=.004,K4.0288161,relativegradient
.14253,ADPD min1.7435e-17,Newtonnorm4.6865e-5. Last10 trials all
fail decrease; first6 repeat the same unconstrained Newton step with
ratio-80.6 (actual increase2.25e-15). Final2 smaller trials additionally
fail feasibility at3.54e-10/4.23e-10. This is a numerical plateau with
inactive physical guards, not a positive-minimum certificate. Launch
row+column FD control next; normal-E audit prepared in face_normal.py.
Future search runs log each trial and check stop files between trials;
the ended75328 used the previous outer-only check, so its actual reason
is no_accepted_step despite the pending stop file.

05:06 ET: row+column FD job20590 CLOSED. f7.92619396e-10
(7.0ppm above retained endpoint),c5.54e-12,M10gap9.179,fibergap6.463.
Weak HVP2.395/7.078, weak perturbationc1.75e-10/1.90e-10 exceeds
acceptance; strongHVP.330%/1.537%, smallerstrongc1.46e-10. Not a
precision cure or PD certificate, no accepted continuation uses this variant.
Next serial job face_normal.py at original column-scaled face endpoint:
full8D gradient, tangent/normalE decomposition, and retracted +/-deltaE
value controls. If the remaining reliable descent is toward decreasingE,
follow it only to the already chosen rank guard before finalizing; no
universal boundary-only claim is permitted.

05:09 ET: normal-E audit finished its4 probes. Full8D sourcef7.92613575e-10,
c2.72e-12,relativegradient.953, tangent fraction.1537; full Hessian has
min-1.308e-20 (very weak), not positive. AD dV/dE4.3727e-19.
Large +/-1e-5 probes have c2.48e-10/1.006e-10 (both fail acceptance)
and central derivative6.3713e-19. Smaller +/-2.5e-6 probes are feasible
(1.61e-12/1.33e-12), but central derivative-3.7188e-19 has opposite
sign; both objective values exceed the source. Thus reliable remaining
descent toward decreasing E is NOT established. Do not launch a further
search merely from this uncontrolled weak derivative or claim boundary-only
descent at the optimized face endpoint. This closes the last concrete
precision remedy/normal control: the full problem remains unresolved at an
interior numerical plateau. Final MP fixed-E value audit, artifact refresh,
report consolidation and sync remain; no new mathematical search variant
within these float reduced-Hessian methods is presently promising.

05:14 ET FINAL: MP job82305 CLOSED after8 refinements: combined2.87291e-48,
face3.81e-54,FLOAT projection7.926150757e-10,lowshift1.37e-7,
fullshift2.38e-6; full unreoptimized stage11 norm6.31e-4. All computations
closed. Refreshed main/Phi summaries, rejection counts and endpoint table;
plots visually checked (main legend moved outside to expose all points).
Converted report_draft.md into result.md with explicit unresolved outcome,
evidence levels, hypotheses, negative controls and remaining open problem.
Final artifact consistency audit PASSED; log runs/final_artifact_audit.txt.
Ready for final sw sync and stop. Do not restart searches from old active
notes without new user instructions or new mathematical/numerical evidence.
