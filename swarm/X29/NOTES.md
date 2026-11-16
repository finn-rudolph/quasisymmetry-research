# X29 working memory

Status: FINISHED LOCALLY at a documented computational impasse, evening
15 November 2026. All X29 runs have ended. Final report: result.md.
Established: exact-Q stage10 exclusion at (0,1,1,2,1); real analytic
Killing continuations on the complete s=0 second-jet stratum; a rational
smooth local19-dimensional L11 point on (1,1,1,1,-1). Seven generic
fixed slices and one a=0 parameter line are unit at two finite primes.
Open: the full nonzero-strain locus, h=0 slice, and broader parameter
charts. Completed parameter artifacts and solver/certificate limits are
recorded in result.md; concrete follow-up is a new sparse certificate
method or the prepared larger-allocation solver jobs. No external job
was submitted. The chronology below is historical; the final entry
records the closed state.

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

Round1 new results: h0_1=(1,0,1,1,1) builds L11 (72eq,17vars) but
msolve times out180s at BOTH primes; undecided, not nonunit. a0_1=
(0,1,1,2,1), W=-4, builds L11 (41eq,8exported vars) and is UNIT at
BOTH primes in0.12s each. This is the best near-term Q-certificate target.
s0_1 sweep now running. Next priority after it: regenerate a0_1 over Q,
try independently verified Bezout identity; then parametrize its t-line
(fixed a0,h=k1,r2), whose t=-2 fiber is known to exist by Theorem B.

Independent exact Cartesian audit passed all4 explicit germs in2.41s:
degenerate_audit.py/md and runs/degenerate_audit.json. Lemma E/F now
prove a0 first-transfer rank floor((n-2)/2), and permitted s0 L11 slices
contain >=19-dimensional families (not exhaustive dimension). Root and
independent helper reviewed. Active-core solver dimensions omit free tails.

Tools ready and small tests passed: parameter_eliminate.py (block
projection or generic parameter field, optional exact lift certificate),
basis_dimension.py (completed msolve leading-ideal active dimension),
bezout_certificate.py (Q lift verified independently with flint).

Round1 completed, all8 model/solver pairs ended: generic g1 and a0_1
unit at both primes; h0_1 and s0_1 timed out at both primes. s0_1 has
analytic real existence by the separate theorem, but its full active
core dimension was NOT computed. No nonunit completed basis returned.
Summary runs/sweep1.json. Q regeneration of a0_1 is now running, then
the smallest useful stage and exact certificate will be tested.

New affine parameter charts pass exact-Q stage6 checks (196 original
rows): a0,h=k1,r2,t=2s-2, s!=0; and h also free, h*s*W!=0.
Command uses --free s (or h,s) --localize s (or h,s)
--relations omega=2-s. Metadata physical_low_map records this precisely.
Next rounds include these1/2parameter charts and seeded rational sweep
via sweep_q.py (build each Q slice once, reduce coefficients explicitly).

Round2 notable: full line a0,h=k1,r2,t=2s-2,s!=0,W=-4 is UNIT
at BOTH32003/32009 at L11 (7variables after constant W compaction,
33eq, msolve5.46/5.45s). Full Q model built in~138s. This excludes
the entire nonzero-s line over the two algebraic closures only.
Files runs/a0_s_Q_L11.json, ..._compact.json, matching solver answers.
Compactor independently checks every original polynomial pullback;
only W=-4 and inverse=-1/4 removed, parameters unchanged.

Fixed a0_1 exclusion appears already L10 mod32003; L9 is nonunit.
Direct Q lift on the original L10 model timed out180s, no certificate.
Will retry the alternative line model specialized s=3/2 after compaction.
Two-parameter successor being prepared: free s,w with h=2+w,
omega=2-s =>r2,t2s-2,W=4w, s*w!=0. This includes h0 (w=-2).

Independent L11 raw assembly check against M16 passed both primes,
arbitrary invariant jets and a0-normalized jets:586 retained rows match,
580 excluded parity rows zero. raw_assembly_audit.py/json (3.72s).
The nilpotent-axis geometric route did NOT produce an exclusion;
precise compatible one-dimensional data in a0_geometry.md.

Round3 active: two-param a0 plane s,w (h=2+w,r2,k1,t=2s-2,W4w)
building over Q with s*w!=0. SW_TIMEOUT900,5Mtermcap; root session49261,
log runs/a0_sw_Q_build.txt. ReachedL9 (20eq,16active,1.10M Xterms,
141s atthat stage). The broad chart includesh0 atw=-2. Helper exploring
an explicit h=w+2 inverse for the complementary h!=0 chart, preserving
h0 as separate branch, but no conclusion from that tool yet.

Second Q lift attempt on alternate5variable10equation fixedpoint model
also timed out180s (runs/a0_alt_Q_L10_bezout.status.json). No Q exclusion
proved. Modular-lift/CRT-to-exact-Q verification tool now selftested:
modular_bezout.py. It accepts only a literal rational Bezout identity,
not prime agreement; actual attempt queued after current heavy process.

Broad two-param plane reachedL10:40eq18active,158272 equation terms,
3.35M reconstruction terms; L10 took566s. FinalL11 compatibility step
is running against the original900s total cap (no conclusion yet).
Alternative polynomial-unit chart s*w*(w+2)!=0 is implemented and
audited throughL7: all308 raw rows exactly zero,6pivots instead of4,
only W=4w remains. Proof polynomial_units_notes.md. This excludesh0
explicitly, which remains a separate branch; not yet run toL11.

Helper constructing a rational Killing-witness point and local Jacobian
check for the actual s0_1 models whose GB runs timed out. No assertion
of full active-core dimension until that calculation is complete.

Broad2param run ENDED exit134: FLINT "Unable to allocate memory
(43295936)" under4GB while buildingL11. L10 artifact complete, L11 absent.
This is a resource failure, no exclusion/nonexistence conclusion. Added
core-dump disabling to own exporter for subsequent native failures.
Next heavyjob: modular Bezout recovery on alternatefixeda0L10,300s total.

NEW LEMMA: s0_1 rational L11 pointW=-4, all1166 original equations zero.
Full fixedsecondjet local variety is smooth19-dimensional:494columns,
rank475 exactQ via two explicit nonzero modular minors +contained
19-dimensional affine family. Both modular activecores contain an
explicit smooth7-dimensional family atpoint, so their ideals are NONUNIT
despite solver timeouts. Complete proof s0_point_theorem.md; root reviewed.
Point and certificates: runs/s0_1_rational_point.json, s0_1_point_audit.json.

CRT run first6primes succeeded in all modular lifts (3457 multiplier
terms each), but122bits insufficient for rational reconstruction. Extended
run (root session89673) uses up to80 additional largeprimes,300s budget,
log runs/a0_alt_modlift_extended_driver.txt. Only exactQ identity accepted.

Seeded rational sweep ACTIVE (session19207, SW_TIMEOUT2400): six random
nonzero-a/h/k/s slices, exact-Q modelonce then2prime solves, permodel180s,
perprime150s. runs/random_sweep.json/txt. random1=(2,-1/2,2,-3/2,-1)
is UNIT atbothprimes (79s each); random2nowbuilding. All earlierheavyjobs
ended. The86prime CRT run ended after161s,2514bits, still NO Q identity.

Promising alternativecertificate: fixed multiplier support gives2765
monomial rows×3457unknown coefficients,349518nnz; no simple structural
rank deficit. Full row rank modp would prove Q unit via a nonzero minor,
without rational coefficient recovery. Helper preparing exact matrix
rank tool; root will run it serially at a future model boundary (never
concurrently with anotherheavyjob). Artifact support_census.py/json.

random2=(1,-3,1/2,-2,-3) also UNIT atbothprimes (~81/83s). random3
building/solving. One-shot queued_serial_audit.json now schedules support
rank at the NEXT modelmain boundary,60s; own inv_model.py consumes this
before allocating the nextmodel, so only1heavyjob runs. Parent model
walltime includes audit, per-level statistics do not. Fixed-supportrank
script tinytests pass; actualrun not yetstarted. It also saves leftkernel
on rankdeficiency for a possible exact dual consistency certificate.

Serial support audit completed11.30s before random4build: matrixrank2614
of2765rows, minor2614 determinant5180 mod32003, leftnullity151. No Qunit
proof from this alone. Saved128leftvectors (cap), so next tool will
recover all151 normalized leftrelations overQ, verify L*A=0 andL*b=0.
With rationalrankA>=2614 and151independent exactleftrelations this would
prove rational consistency (and a Bezoutidentity) without huge primal
coefficients. Files runs/a0_alt_fixed_support_p32003.*. Queued audit has
ended; only randomsweep running. random3 alsoUNIT atbothprimes (~80s).

Sweep progress: random1-4 UNIT at bothprimes, random5 UNIT at32003
and secondprime underway; random6 remains. Detailed rational tuples
and exactstatus in runs/random_sweep.json. Main fixed-support matrix
route is rankdeficient, so a dual-relation certificate is being prepared;
no rational exclusion has yet been obtained.

All six seeded randomcases now UNIT atboth32003/32009 (12of12); parent
sweep session19207 ended successfully. Exact rational tuples in summary.
First dual-basis prime1000000007 completed3s:151normalizedrelations,
28877nonzeros, all3457columns annihilated modulo prime. Rational
reconstruction incomplete at30bits. A serial batch of atmost20further
savedlargeprimes is nowrunning,60s perprime, stops ONLY after exactQ
verification. Current state runs/a0_alt_dual.json (use jq, longindexlists).

EXACT CHARACTERISTIC-ZERO BREAKTHROUGH: fixed second jet (0,1,1,2,1),
W=-4, has no invariant stage10 completion. Dual certificate succeeded
at14 primes/419bits: all151 rational normalized left relations verified
against all3457 columns; 2765rows, rank2614, minor5180 mod32003.
The independent --verify-only rerun PASSED. Full source-to-certificate
proof is under helper audit before LEMMA sync. Files a0_alt_dual.json,
a0_alt_dual_verify.txt, dual_certificate.py/md. This is a rational rank
certificate for1 in the ideal, not an inference from modular unit ideals.
All certificate/sweep sessions have ended. New sole heavyjob session69414:
generic one-parameter line a=h=k=1,r=t=s,s!=0 over32003, stage11,
600s/4GB/3Mtermcap; log generic_s_p32003_build.txt. The global locus
of second jets remains open, and s0 real analytic germs exist.

Written characteristic-zero proof COMPLETE and root-reviewed:
rational_exclusion.md. Independent concrete-chain audit0.29s verifies
physicalfiber, all30 nonzero unit pivots, all14 compaction pullbacks,
sourcehash, 2765unique monomialrows/3457valid multipliercolumns and
rational leftbasis normalization. New metadata guards in dual verifier
only harden its checks; root will rerun full verification after current
heavyjob ends. This is a computer-assisted exact rational LEMMA.
Generic s-line reachedL9 (5eq10active,611771 reconstructionterms),
L10building under600s cap. h0 split identified exactly: coefficients
of k5v4 atL7 proportional to W+2. W=-2 is a smaller truefiber; helper
preparing explicit inverse(W+2) complementary chart, with exact audit.

Generic s-line now reachedL10:10eq10active,39176residualterms,
1.878M reconstructionterms; L10took316.6s. FinalL11 building.
Prepared final_probes.py for the NEXT sole heavy slot: hardened dual
verification; genericlineGB180s ifL11 exists; h0 truefiberW=-2 compact
and150sGB atbothprimes; h0 complementW+2!=0 Qbuild600s then180sGB;
optimized a0 two-param s*w*(w+2)!=0 F32003build600s then180sGB;
a0_s L10 genericQ(s) lift180s. All serial, individual ownlogs and
summary final_probes.json. None of this batch has started yet.
Independent geometric review of rational_exclusion.md ACCEPTED,
file rational_exclusion_geometry_review.md. X30 newbulletin reviewed:
near-axis work has different hypotheses and does not settle this lane.

Generic a=h=k=1,r=t=s,s!=0 F32003 build ENDED exit124 at600s,
while constructingL11. CompleteL10 saved, noL11 artifact. No solvability
conclusion. Root session69414 closed. Starting final serial probes now,
SW_TIMEOUT3300/MEM4; perchild<=600s, all logs ownruns, never concurrent.

Notable new CLAIM: h0_1=(1,0,1,1,1), additionallyW=-2, L11 is UNIT
atboth32003/32009 in1.9s each. Reversible constantcompaction gives
62equations/12variables (one omittedfree coordinate irrelevant to unit).
This settles the exceptional W=-2 branch overthe two finitefields,
not yet the complementarybranch or characteristiczero. Files
h0_Wm2_p{32003,32009}.json and matching msolveanswers. Currentsole
heavychild h0_Wp2_Q_build; batchsession97710 continuesserially.
Hardened dual --verify-only PASSED all exactQproducts and minor;
log a0_alt_dual_hardened_verify.txt. Generic-s scope finalreview
parametric_scope_review.md confirms onlysW localized, L10only.

h0_Wp2_Q L11 build COMPLETE (~177s):47residuals/13active;
49equations including inverserelations afterconstantcompaction. First
primeGB running180s cap, thensecondprime. This branch explicitly guards
W*(W+2)!=0; together withthe separateW=-2 fiber it coversW!=0 on
fixedsecondjet(1,0,1,1,1), ifbothbranches excluded. No complement
solverconclusion yet. Source exactQ, bothprime reductions explicit.

Negative cheap-certificate probe onh0W=-2: mod32003 all10 final
level3/4-only rows lie in degree<=1 span of2stage7 cubics (rank14),
and a known lowstagepoint survives thatsubsystem. Constantspan ranks
L7..L11=2,3,12,26,55; adding1alwaysraisesrank. No short constant/low34
Bezout shortcut found. Files h0_low_decision_probe.py,h0_low34_probe.py
and matchingruns. This is modulardiagnostic evidence, not a Qexistence
or nonexistence claim. Helpers have no heavyjobs.

Restart 2026-11-15 evening: read protocol/brief and saved memory. The
old final_probes batch was interrupted in the first h0 complement
p32003 solver (empty answer, no completed status); the two-param chart
and Q(s) probe never started. Existing results are not being redone.
Root reserves the sole heavy slot; two helpers review compressed
parameter builds and characteristic-zero certificate options in new
restart_* files. Next: finish h0 complementary modular solve, then
compact/generic Q(s) test and a reduced parametric exporter.

Restart reduction: restart_projected.py precombines symbol-projected
bilinear forms before expansion; exact Q comparison with original
through L7 passed (jets and equation lists identical). A dynamic-context
variant restart_compact.py is ready for audit and smoke test; it retains
all variables used in X/residuals/protected parameters, and checkpoints
full X so a failed L11 need not rebuild L10. h0 complement restart is
still in bounded msolve (session9296). New early-fixed-W exact-Q driver
restart_cert_h0.py and Q(s) inverse-removal driver
restart_cert_generic.py ready, not yet run. No new exclusion claimed.

Restart bounded h0 complement p32003 solve ended rc124 at180s; no basis
or exclusion. Dynamic-context Q audit through L7 PASSED, matching both
jets and equations of the original; L6 checkpoint resume also completed.
Exact fixed-W h0 smoke through full L6 PASSED, W=-2 and all raw rows
identically zero. Generic Q(s) cleaner PASSED after integer serialization
fix: ten equations, five high variables, 7632 terms; all Laurent
pullbacks checked. Current sole heavy run session11109 is Singular
slimgb over Q(s),180s cap, runs/restart_cert_Qs_solve.txt.
Next queue: restart_audit.py (<10s), compacted generic s L11 build with
checkpoints (<=900s), then reduced two-param model if it completes.

NOTABLE restart: compacted generic s-line BUILD COMPLETED through L11
under4GB (session75001 ended0). Physicalmap a=h=k=1,r=t=s,sW!=0.
L10 unchanged39176terms/10residuals,1,877,665Xterms,117.1s (prior316.6s).
L11 39residuals/10active,345838terms,maxdegree18,96.7s. Exact checkpoints
L9/L10 saved. This is exporter success, NOT solvability/exclusion.
Files restart_generic_s_L11.json with chunks; restart_generic_s_build.txt.
Independent audit restart_audit.py passed196unfiltered rawQrows throughL6
and exact original/compacted/resumedL7 matching. Q(s) slimgb probe ended
rc124 at180s, no conclusion. Next root heavyjob: genericline msolve;
then compacted a0(s,w) broadplane, h0 exactQfiber, full-line modularlift.

Generic s-line msolve p32003 with -m1000 ENDED native rc-11 after233.3s,
lastmatrix119455x248632, no completed basis. This is a solver failure,
NOT exclusion/nonunit or proved memoryexhaustion. Status/source/log
restart_generic_s_L11_msolve_p32003_slice0_pairs1000_restart.*.
ORCH bulletin offers external cluster memory; helper preparing clean
job package in cluster/, no network/submission and local cap unchanged.
Natural final compatibility operator exactQaudit PASSED (all20 rows
annihilate top symbol); proof restart_genuine.md. Current sole job
session36733: full a0_s L11 modular Bezout lift at32003,60s/4GB,
restart_cert_a0_line_lift_driver.txt. Next compacted broad a0(s,w) build.

Full-line a0_s modular lift ENDED timeout60s, no verified modular
identity, so no support matrix or rational proof attempted. X30 reports
an msolve huge-integer parserbug; X29 solve_slice.py already explicitly
reduces rational coefficients. Independent saved-input audit PASSED:
23 persisted modular inputs including cluster generic chunks, coefficient
literals<p and no fractions. Actual hashes in restart_cert_parser_audit.json;
old unpersisted memfd inputs are explicitly outside this audit.
Current sole heavyjob session27980: compacted BROAD a0(s,w) plane,
a0,h=2+w,k1,r2,t=2s-2, s*w!=0, W=4w; includes h0 atw=-2,
no h inverse. F32003 fullL11 build1200s/4GB, checkpointsL9/L10;
runs/restart_a0_sw_build.txt. Cluster generic input11.6MB in9smallchunks
prepared; executable tiny smoke still pending, no external job submitted.

SCOPE CORRECTION for ORCH/referee_round3 X29 wording: the saved umbilic
secondjet(1,0,1,1,1) exclusion atbothprimes is ONLY on the W=-2 fiber.
The complementW+2!=0 was interrupted in the oldsession; restarted
p32003 run timedout180s. Thus fullumbilicslice exclusion is NOT established.
The referee's unqualified wording must not be used; result will explicitly
correct it. This does not affect the exactQfixeda0 theorem or s0 witnesses.

Broad a0(s,w) compact build reached fullL10 and SAVED its exact
checkpoint under4GB:40residuals,18active,158271terms,3,353,113Xterms;
297.1s L10 (priorQ566s). Current session27980 now buildingL11 with
40ringvariables. Stage10 checkpoint restart_a0_sw_L10.checkpoint.json
permits final-only natural20-row fallback iffullcokernel still too large.
Helper is preparing bounded post-export constant-rowspace compaction:
original span_reduce cap12000 suppresses row reductions for largefinal
models even though numberofrows remains modest. No result claimed yet.

NOTABLE: broad a0(s,w) fullL11 build COMPLETE under4GB; session27980
ended0. L11 74residuals/20active,722139terms,maxdegree24,276.97s;
allhighercoefficientsfree, s*w!=0, h=0retained. Wholebuild exactF32003,
NOsolvabilityconclusion. restart_a0_sw_L11.json+chunks. Helperpreparing
safeW=4w/iW=iw/4 finalcompaction with explicitideal-consequence identity.
Nextserialqueue: tinyspan+clusterfixturechecks; genericfinalspanreduce;
broadfinalrankcompact+boundedGB; h0exactQfiberbuild+boundedcertificate.

Cluster end-to-end tinyunit smoke PASSED: return0, [1], boundedanswer/log
chunks; rootfixedcancellation, reusedtag, localcores, ownTMPDIR issues
from independentreview. No externaljob. Genericfinal exactrowspace
reduction PASSED:41->37eq,345842->229159terms,noaffinepivot,
verifiedinvertibleT andallpolynomialidentities. Nowsoleheavy session41531
runs thisreducedgenericline msolve p32003,-m500,180s;
restart_generic_s_span_solve.txt. Helper ready restart_rank_compact.py:
W=4w,iW=iw/4 via explicitidealconsequence, preserves s,w; notrunyet.
Aftergeneric ends: rankcompactselftest+actualbroad; h0Qbuild; boundedGB
and lift probes; preparebroadclusterchunks. No new mathematicalexclusion.

Generic reducedGB session41531 ENDED timeout180s (rc124), no basis.
Targeted broad W/iW compaction PASSED exactsourceconsequence and all
pullbacks: removes2graphcoordinates, s,w unchanged. Further exactspan
reduction 76->71eq and722143->461510terms, noaffinepivot. Independent
selftestQ/32003/32009 passes. Solecurrentheavyjob session74614:
restart_a0_sw_span.json msolvep32003,-m250,180s;
log restart_a0_sw_span_solve.txt. Next h0Qfiberbuild/certificate attempt;
cluster input preparation for completed reducedmodels; final evidenceaudit.

Broad reducedGB session74614 ENDED timeout180s, no completebasis, at
~55k x142k sparsematrices (p32003,-m250). Both parameter loci remain
undecided despite completed fullmodels. Current soleheavy session81393:
earlyfixedW=-2 umbilic exactQ L11 build (600s/4GB),
restart_cert_h0_Wm2_Q_build.txt. Afterit: directQ/verifiedmodularcertificate
probe iftractable; emit clusterinputs for both reducedparammodels and
finalevidence audit. Future solve_slice and clusteremitter now explicitly
canonicalize EVERY modular coefficient, evenalreadymodularsources;
futurestatus stores inputhash. Oldsavedinput23caseaudit unchanged.

NOTABLE h0fiber: earlyW=-2 exactQbuilder completedL11 in~13s,
7activevars/47eq/26485terms. Its L10 is7vars/22eq/5985terms and
UNIT at32003 AND32009 in0.3s each, with explicitlyreducedinputshashes.
This strengthens ONLY the W=-2 fixedfiber toL10 (CLAIMfinitefield),
notfullh0slice and notQyet. Currentsoleheavy session42006 directQ
Singular lift onL10,90s; restart_h0_L10_Q_bezout_driver.txt. Ifnoidentity,
trymodularsupport/dual route withstrictsmallmatrixgate thenfinalize.

Allshortcertificate probes ended: h0directQlift90s timeout; modularlift
andliftstd each60s timeout, noidentity/support. Sourcechainaudit PASSED
all36pivotsQandbothprimes,28L10pivots, actualinputbytehashes. Finalparser
audit PASSED28actualsavedinputs, includingbothreducedcluster jobs.
Preparedclusterinputs: genericreduced7,560,056bytes/6chunks; broadreduced
13,718,115bytes/10chunks. No externaljob.
Decision beforeclosing: broadGB wasstillprogressing atthe180s cutoff,
so a longer allowedlocal run is promising enough not tocallimpasseyet.
Restart once with smallerpaircap100 for memory,900s solver/930s wrapper,
F32003sameideal and4GB. NoGBcheckpoint exists; priorboundedrunhasno
finishedbasis, so thisextendsunfinishedwork. Recordsuccessor activeID
in nextupdate. Result.md deliberately NOTwritten untilthis ends.

Extended broadGB active session8711 (900s,-m100,4GB), log
restart_a0_sw_span_extended_solve.txt. This is the ONLYheavyjob.
Helperreviewing a lastsmallh0certificate option: boundedMacaulay support
bytotaldegree, instead ofSingularmultiplierlift. No helperheavycomputation
allowed while8711runs. Ifmanageable under4GB, only aboundedranktest is
proposed; allrationalclaims stillrequirecompleteexactcertificate.

Final review correction: arbitrary prescribed W in the zero-strain
continuation requires a*k!=0, as the written proof and independent audit
already state. theorem.md and restart_summary.md now include that exact
hypothesis. At k=0, W=0 identically. The h0 two-prime claim is explicitly
L10 on the additional W=-2 third-jet fiber; no full h0 exclusion.

Independent Macaulay code review found no mathematical blocker. Added
pre-enumeration combinatorial size gate to avoid oversized monomial
caches. Tiny positive/negative controls, exact h0 source census, then a
bounded rank attempt if its 4GB scheduling gate passes are next, serially.
Current broad solver 8711 remains sole heavy job, nearing 900s cap with
no completed basis and a rising pending-pair count.

Extended broad solver 8711 ENDED normally at driver level; actual solver
status is timeout124 after900.104s, no basis. Last completed matrix was
85880 by192911, with roughly12900 pairs still pending. The two-parameter
locus is undecided. Prepared cluster-input SHA matches saved solver-input
hash 3d6283ac89e6be28f0a3a5eb33685c06e1d49a0905e150bb1d2e8225efba3c12.

Macaulay positive/negative tiny controls now PASS. First control exposed
FLINT exponent serialization; converted exponents to native ints before
saving, reran both branches successfully. Actual h0 source census differs
from planning sketch: D7=2561x1755, D8=5150x4717, D9=9619x11236. D8
passes original memory gate (~893MB estimate); D9 fails it (~2.974GB,
108m entries), D10 exceeds columncap. Next sole heavy job is D8 rank,
180s/4GB. Degree bounds come from Q source even if degree drops modp.

D8 Macaulay rank session17800 ENDED in9.08s: rank1999 vs augmented2000
at32003. Hence no Bezout identity on that Q-degree-derived support over
this prime; this does NOT imply a nonunit ideal, Q failure, or a jet.
Before a larger D9 test, try exact scalar-span reduction of the 22 h0
source equations: it may lower degrees without changing the ideal.
Next sole heavy job: restart_span.py,60s/4GB, tagrestart_h0_Q_span.

Cheap scalar-span h0Q attempt completed, no pivot or cheaper basis:
22 equations/5985 terms unchanged. Its repeat census is identical.
Reduction helper found a stronger exact-ideal cleanup: quartic rows
15,17,18,19 are explicit affine multiples of cubic rows20,21 (zero-based).
Helper implementing literal Q identities and a tiny exactQ search for
all8 quartics. Removing verified degree4/affine-cubic consequences also
preserves the entire total-degree Macaulay columnspace at everyD>=4;
this may fit D9 under the original gate with no limit increase. No heavy
run is currently active; await implementation, verify, census, then rank.

NOTABLE exactQ cleanup PASSED: all8 quartics (original indices12..19)
are verified affine multiples of retained cubic rows20,21. Saved every
literal identity and hash in restart_h0_redundant_reduced.certificate.json;
model shrinks22->14equations, unchangedideal and unchangedD>=4Macaulay
columnspan overQ and bothprimes. D9 now9619rows4900columns, estimate
1.467GB; passes originalgate. D10 estimate4.772GB fails, notattempted.
Next sole heavy job: reducedD9rank180s/4GB (no limit increase).

Reduced D9 rank session52094 ENDED in27.98s: rank4608 versus
augmented4609 at32003. No degree<=9 bounded identity for this Q-degree
support over that prime. By exact quartic cleanup, this is the same D9
span as all22 original generators. Higher-degree and Q questions remain
open; D10 exceeds memory scheduling gate (4.772GB estimate) and is notrun.
Tiny cleanup rerun passed after helper added defensive assertions; source
hash unchanged8e1e6b5459f39bebdbeba6837920fa0fb412866f7907a154df2f33b614729e36.
One last direct multiplier attempt is justified by this NEW14-generator
ideal representation: liftstd over32003,90s/4GB. If no verified support,
no tractable next local certificate route is identified; finalize partial
lane with all open loci/resource failures explicit. NoQpromotion.

NOTABLE reduced liftstd SUCCEEDED (session99673 ended): verified literal
modular Bezout identity at32003 in70.70s,23126 multiplier terms. Saved
restart_h0_reduced_liftstd.json and_p32003.json/chunked multipliers.
This is finite-field evidence ONLY, notQ. Exact14gen reduction was useful.
Next bounded support census before any rank/dual allocation; likely too
large but measure explicitly. SourceSHA8e1e6b5459f39bebdbeba6837920fa0fb412866f7907a154df2f33b614729e36.

Support census session74202 ENDED: gate FAIL before complete support,
already16759rows/4827columns at2,000,072products, conservative peak
estimate5.823GB. No dense rank/dual allocated. This blocks the existing
fixed-support rational-dual route under4GB, not algebraic existence.
There is one remaining low-memory option using the new modular identity:
CRT reconstruction of repeat liftstd multipliers. Try two large primes,
120s each, retaining old32003 lift; accept ONLY literalQidentity. This
new option depends on the verified reduced representation, so it was not
available after the earlier failedlifts. Nonunique/unstable multipliers
may prevent recovery. Bounded total250s, wrapper270s/4GB, serial.

Independent feasibility review strengthens the dense-stop conclusion:
full modularsupport has23126columns, partialQsupport already16759rows.
Thus one native matrix needs at least3,100,549,072bytes; the existing
A+RREF path needs at least6,201,098,144bytes before overhead. It cannot
fit4GB. No verified support trimming is known; D9negative prevents
simplydiscardinghighdegree terms. SparseCRT is the appropriate remaining
existingtool. Helper confirms samegeneratororder/method/tag and prior
prime inclusion are needed; active21252 command satisfies these.

FINAL CLOSED STATE (15 Nov evening). CRT session21252 ENDED153.87s;
both newlargeprimes completed in76.13/76.97s with literal verified
23126-term modularidentities and0supportchanges. Combinedmodulus75bits,
noQidentity. Full-coefficient diagnostic ENDED0.48s: all23126coordinates
scanned at15/45/75bits. ZERO candidates unchanged at either transition;
all14061 candidates from15bits and all14082 from45bits failnextprime.
At75bits9175coefficients do not reconstruct. This is no observed
convergence, not proofthat moreprimes/canonicalnormalization cannotwork.
No tractable next existinglocalmethod is identified; dense recovery has
strict6.20GB two-matrixlowerbound above4GBcap. Further methods/allocations
are explicitlyopen. All longruns and childcompute haveended.

result.md WRITTEN: exactacceptedQfixedslice, complete real s0projection,
rationalL11point, finiteprimeCLAIMs withW=-2umbilic scope correction,
completedparametermodels butundecidedloci, exactreductions, alltimeouts,
modularidentity/negativebounded-support/CRTdata,28inputparseraudit and
preparedclusterjobs. theorem/reproduce/ledger aligned. Finalfilesizeaudit
findsno artifact over2MB. Finalindependentscopereview then swsyncandstop.

Final independent read-only review PASSED with no blockers: exactguards,
CRT diagnostic,6.20GB memorylowerbound, broadtimeoutstatus, finite-field
vsQ scope and localpartialstoppingstate all match evidence. Corrected
stale pending language in clusterREADME and Macaulaynote; reproducibility
commands nowinclude finalreduction/support/CRTdiagnostics. Allrunsclosed.
Final swsync follows; no furtherlocal experiments are queued.
