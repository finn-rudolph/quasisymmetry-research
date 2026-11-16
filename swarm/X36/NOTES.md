# X36 notes

Status: active, 2026-11-16. Protocol and mission references read in requested order.

## Scope and working decisions

Only swarm/X36 is writable. Root alone syncs via swarm/sw. Python only via
swarm/sw run X36, at most 4 GB and one heavy process. No network or packages.
M24's accepted pressure propagation needs S_(u/a)=O(rho^2) and nonconstant
P=p+F/2 on the line. X32's t=0 pointwise jets all admit symmetric continuations,
so the base-case test must impose vanishing strain along the line, not at one point.
Finite jets will never be described as fields; modular calculations are CLAIMs.

## Round 1

Read referee sections X27,X29,M22,M24,X32,M19,X24 and the mission's proof/model
references. Plan: adapt a private copy of X32's exact syzygy model with line
strain conditions and quadratic normalized-witness targets; test small stages
and fixed slices before preparing parameter jobs. Subagents pressure_r and
pressure_global independently analyze the W=0 families and conditional global
pressure theorem, respectively; each writes only distinct files in X36 and
runs no heavy computation. Their findings remain unreviewed until incorporated.

Next: inspect X32 implementation; build exact line constraints and audit the
normalization against the original M19 equations; advance stage by stage.

## Round 2 (model implementation / first probe)

Private X32 copies mhs_model.py, syzygy_model.py, symbol.py now write X36.
line_model.py implements polynomial line numerator
2 C F^2 a S_v = C(F sym_2 DN - sym_2(N tensor dF))
               -F(C'-D) sym_2(N tensor dp), v=u/a.
At level L it adds both xy/xz line coefficients through x^(L-2),
retains full top coefficients, and tracks v_y,xx and v_z,xx. Constant
pivots only. Independent subagent audit confirms formulas/truncations;
full audit pending. Initial fixed slice (1,0,1,0,0,0,0), t=0, P'=2:
mod32003 saturated targets nonunit through L6; L7 first solve timeout30s.
This is not yet a characteristic-zero counterexample or a failed B_p theorem.
Run Bbasic_32003.txt is active (600s cap, 4GB); poll until ended.

Analytic findings pending full proof review: pressure G=0 cylinders allow
arbitrary radial field profiles (vacuum helicoid values cannot transfer).
Conditional global pressure result should conclude symmetry, not nonexistence.

## Notable proved results (reviewed)

pressure_r.md: exact cylindrical G=0 pressure family with arbitrary analytic
radial f,g, nonzero dp and C; explicit non-Killing normalized witness f=g=R.
Its real X32 second jets are exactly alpha^2+(delta+1)q=0 away from the cone
apex (within this ansatz only), with arbitrary c!=0,d,c1,r. Hand proof reviewed;
pressure_r_check.py exact symbolic PASS. This is a symmetric/isodynamic control,
not a FOUND. No necessity claim for general G=0 pressure fields.

pressure_global.md: complete conditional pressure theorem: universal real P_p
(stage12) plus B_p implies axisymmetry near a regular closed analytic axis with
definite transverse Hessian of p, C!=0. Without Morse an additional FIELD-level
R_line,p is required; no pressure version of vacuum harmonic continuation has
been established. Correct conclusion is symmetry, not pressure nonexistence.

Independent original-M19 exact-Q audit finds B_p(6) false even on U:
second jet (1,0,1,0,0,0,0), W=24, P'=2, v_yxx=-120,v_zxx=6;
all 231 M19 rows and line strain through x^4 vanish. Full rational jet:
runs/Bbasic_Q_L6_counterexample.json; low_stage_counterexample.py and log.
Only a finite jet, no field. Proof/audit documentation in progress.

Bbasic first run ended: p32003 L3-6 target saturations nonunit; L7/8 each
30s timeout. Stage10 relaxed-final model is complete (28eq/28active,47680terms,
degree7; line through x^7); 90s target solves active under the 900s run cap.

## Round 3

Bbasic stage10 completed; both 90s target solves timed out, no decision.
Rgeneric second jet (1,2,1,1,2,1,3), normalized t=3, off cylinder cone:
exact mod32003 stage10 dG-line model complete (17eq,14active,2061terms);
saturated cone target NONUNIT, fast Groebner completion. Thus no claimed
stage10 cone exclusion; this does not establish a real field or even a Q jet.
Current root local runs ended. model_audit subagent owns a bounded exact-Q
solve for a tiny stage9 obstruction after fixing nonzero third witness data.

New proof under independent review: pressure_uniqueness.md gives analytic
same-profile uniqueness from the transverse two-jet of (B,p) along the line,
provided P is nonconstant. Leading homogeneous difference satisfies
2P_x * d_eta^3(delta p_m)=0 for m>=3. pressure_global is deriving a genuinely
finite cylindrical matching target (rank1 pressure Hessian, Riccati line law,
and transverse B second derivatives), with this uniqueness lemma as closure.
Do not claim the finite target holds until tested/proved.

## Round 4: exact failures and proved continuation

B_p: model_audit.md now contains complete proofs. Rational full stage8
jet passes all540 original M19 rows plus14 strain coefficients; v0''=(-120,6),
W24,P'2. Its complete fixed third-jet branch has no stage9 completion:
five bivariate degree<=4 equations, 24-term exact Q Bezout=1 independently
verified. Thus any universal B_p stage is >=9; B_p9 itself remains open.

R_p: generic off-cylinder second jet (1,2,1,1,2,1,3) has a FULL rational
stage12 dG-line jet, not merely a modular nonunit answer. k3v0=k3v4=0,
k3v1=225/4,k3v5=178/11; remaining coordinates zero after complete reconstruction.
All1794 original M19 rows and20 dG-line coefficients through x^9 vanish,
t=3, cylinder cone10, P'=F'=2. Therefore the proposed cylindrical R*_p
fails at stage12. Fulljet: runs/RQ_L12_counterexample.json;
r_q_counterexample.py --audit. Subagent checking higher-stage persistence
and whether bulk G already vanishes to available order; no analytic field claimed.

pressure_uniqueness.md, pressure_global.md and pressure_r.md independently
reviewed by pressure_proof_audit.md. Complete conditional pressure theorem
now uses explicit finite R*_p cylinder-matching targets plus proved analytic
same-profile uniqueness, not an unproved field-level continuation assumption.
Finite universal B_p/P_p/R*_p remain hypotheses; R*_p12 is now disproved.

Cluster handoff prepared in cluster/README.md, generate.py, solve.py.
Priority basic B_p stage10 then alpha parameter line; full five-parameter
zero-strain chart available at fixed C0=1. No jobs submitted by this lane.

## Round 5

R specialized Q branch persists through FULL stage14: all2835 original rows
and24 dG-line coefficients through x^11 pass, t3,cone10. Bulk G vanishes through
degree12 and F=f(p) throughdegree13 (exact), so the surviving jet is isodynamic
to visible order. This disproves cylindrical R*_p at stages<=14, not the desired
weaker field implication dG-line=>G=0. model_audit.md Sec7 is the full proof;
runs/RQ_L14_counterexample.json the rational certificate. No analytic/formal
extension claimed. Subagent computations all ended.

Root sequential job active: basic B_p stage10 p65521, then generic zero-strain
second jet(1,2,1,1,2,7,3) p32003, each final target solve30s, each Python cap900s.
Logs Bbasic10_65521.txt and Bgeneric10_32003.txt. Must poll26975 to completion.
Subagents are doing analytic direct-G propagation review and preparing a bounded
G003 target probe; no parallel heavy run. Cluster solver/generator smoke tests
still needed before final ASK. Added matching checks in pressure_r_check.py
remain unexecuted after its update; rerun when heavy slot free.

## Round 6: weaker R target succeeds on a full second-jet slice

r_cubic_g_probe.py retains level5 for the exact cubic G target while
keeping all third and higher jets free. On genericsecondjet(1,2,1,1,2,1,3),
stage10 with dG-line throughx6 forces G003=0 at32003 AND65521 (unit0.04s).
Exact target -32*k3v1/15+120; full cubic is target*(y+z)^3. This is a CLAIM
(exact finite characteristic) on a whole second-jet slice, not a field.
A bounded60s exact-Q saturated-ideal certificate attempt is active under
model_audit; root has no local process running. Qstage10input exported.

B basic secondprime65521: both30s solves timed out. B generic t0stage10
p32003 complete:25eq25active97221terms, degree11; saturated inputs exceed
1.9MB, so local solve deliberately skipped and chunked handoff retained.
No B_p fullslice exclusion claimed. ClusterREADME updated with R14 exact
failure and the better direct cubic-G parametric target. Smoke tests pending.

## Round 7 / closure preparation

All local runs ended. Q cubic-G certificate hit60s timeout (no Qclaim),
script r_cubic_g_certificate.py and exact source input ready forcluster.
pressure_r_check.py rerun after added matching tests: all3checksPASS.
cluster/generate alpha stage5 smokePASS; cluster/solve on known cubicGunit
returnsunit with source/output hashes; final_audit.py passes97inputmanifests,
3exactcertificate records, allfiles<2MB. Latest sources/outputs committednext.

Locally unresolved after bounded approaches: universal B_p atstage>=9,
pointwise P_p inheritedfromX32, classification of all pressure dG-line jets,
and direct analytic G-propagation from its finite cubic vanishing. Parameter
jobs and exactQ cubicG lift are concrete cluster handoffs; not submittedbyX36.
No further promising local large solve under4GB; analytical directG review
is finishing and must state the remaining comparison-field gap honestly.

## Final status

FINISHED LOCALLY. result.md and theorem.md give the complete evidence index,
proof links, failed attempts, exact finite counterexamples, modular claim,
and open hypotheses. All root/subagent runs have ended. No FOUND field and
no unconditional symmetry/nonexistence theorem. General B_p>=9 and P_p open;
cylinder R_p false<=14, weaker G cubic succeeds on one slice at2primes but
Q lift and analytic G-propagation open. Cluster handoff requested, notsubmitted.
Next meaningful work: cluster basic B/cubic-Q jobs; broader isodynamic
comparison or direct G propagation lemma, not another unjustified
cylindrical classification. No further local run is planned.

Final-sync bulletin update: ORCH confirmed B_p priority jobs29293939-43
(basic32003 vyxx/vzxx; chainsbasic65521,generic32003,alpha32003), recorded
in swarm/ORCH/cluster/JOBS.md. Outcomes pending. X36 has no local runs;
Q cubic-G lift has no confirmed launch. result.md updated accordingly.
