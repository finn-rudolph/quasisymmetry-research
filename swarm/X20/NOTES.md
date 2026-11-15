# X20 memory

Status: COMPLETE. Final result is `swarm/X20/result.md`; all delegated work
and all computations ended. Exact pressure exceptions and their full mode
spaces established; transverse quadratic obstruction proved; higher-contact
nonlinear rigidity remains open. All writes are restricted to X20; only the
root syncs. No network/package installation; Python used `swarm/sw run X20`.

## Brief and completed reading

Read the swarm protocol, search instructions, mission, all listed X18 and
X17 proof/code files, X15 linear_modes, M19 result/theorem, and the X15/X17/X18
referee entries. Accepted input: X18's exact family N_L has dimension 5L+13
on dp C G !=0, dF wedge dG !=0. Matching rank implies nonlinear local rigidity.
All-order vacuum exceptions do not imply MHS exceptions or nonlinear branches.

## Current round and decisions

1. Root: build exact pressure continuation of rotational vacuum exception:
   psi=-sqrt(R^2+z^2)-lambda R^4/8, I=1, P'=lambda.
   It solves GS because Delta* rho=0 and Delta* R^4=8R^2.
   Thus B_R=-z/(R rho), B_phi=1/R, B_z=1/rho+lambda R^2/2,
   p=lambda(psi-psi0), C=lambda, D=0. Rational Taylor base (3/5,0,4/5).
   Plan exact modular rank certificates at nonzero lambda; these give local
   results only, never a classification from sampled ranks.
2. Delegated strain_reduction: normalized MHS witness and nonzero spectral
   modes, finite type / invariant-mode lifting. Own file strain_reduction.md.
3. Delegated axisymmetric_exception: spherical-flux obstruction and pressure
   continuation; own file pressure_exception.md.
4. Delegated translation_pressure: exact invariant translation sector with
   pressure; own file translation_pressure.md.

## Preliminary findings (not yet posted as lemmas)

- Normalized k=u/a(p), a'/a=(C'-D)/C, has div k=0 and S_k B=0 even
  for nonvacuum solutions. At a symmetric seed k=K, its variation v therefore
  belongs to V(B)={div v=0,S_v B=0}. Exact nonzero-eigenmode lift under audit.
- Keeping spherical flux surfaces psi=f(rho) in axisymmetric GS forces
  P'=0, because f''+II'+R^2 P'=0 on an open angular interval. This excludes
  fixed geometry only; the root's pressure continuation deforms the surfaces.

## Round 1 results

- Exact pressure continuation psi=-rho-lambda R^4/8: all eight tested
  lambda=+/-1,+/-2,+/-1/2,+/-4 satisfy X18 R9 (rank673), at both32003/32009.
  By the proved N9 upper bound these are exact Q ranks/local rigidity
  neighborhoods, not exclusion at every parameter. Files pressure_scan.py,
  runs/pressure_scan.{json,txt}. Initial missing output directory / Ring.L
  attribute errors corrected; rerun successful. Process finished.
- Translation pressure exception PROVED in translation_pressure.md:
  Gaussian inverse w=H+iT as X17, s=1-T,I=1+mu s,
  B=(Re w',-Im w',I),p=(1-I^2)/2,C=mu(2p-1),D=mu.
  mu!=0,-1/5 gives H. Explicit non-Killing invariant normalized strain mode
  lifts by a scalar Poisson equation, analytic CK. Every R_L fails.
- Axisymmetric pressure exception found and exact full equations checked:
  t=sqrt(4z^2-2R^2),psi=t/2,B_R=2z/(Rt),B_phi=1/R,B_z=1/t,
  p=-3/(2t^2)+3/2,C=6(1-2p/3)^(3/2),D=0.
  At (R,z)=(2,-3/2), G=3/4,dF cross dG=(0,-40,0), dp!=0,C=6.
  v=R partial_R-2z partial_z+q partial_phi, q_R=-4z/(Rt),q_z=4/t
  has divv=0,S_vB=0. General analytic lift proof being written/audited.
- exceptional_seeds.py: both pressure seeds have exact modular ranks
  672/900/1173 at L9/10/11, both primes32003/32009; nullities5L+14.
  With the explicit analytic extra mode + N_L these are exact Q ranks.
  Files runs/exceptional_ranks.{json,txt}, processes finished.

Next round: prove/audit full lift and axisymmetric family; compute nonlinear
quadratic/mixed obstructions, then investigate corank-one division geometry.
No nonlinear branch or nonlinear rigidity at exceptions claimed yet.

## Round 2 results and active work

- General analytic/formal lifting theorem proved in strain_reduction.md:
  full linearized MHS modulo symmetric tangent equals V(B)/Killing,
  V(B)={divv=0,S_vB=0}. Nonzero modes explicit; invariant/generalized modes
  lifted by one elliptic quotient GS solve. Nonvacuum finite type is NOT
  inferred from the vacuum proof. Conditional scalar reconstruction saved.
- Axisymmetric exception and rational guards independently audited. Complete
  proof pressure_exception.md; anisotropic-dilation mode ansatz classified,
  six-parameter transported family. Every R_L fails by an analytic mode.
- quadratic.py uses independent second-order AD of polynomially cleared
  equations F E1,E2,E3,F Q. L10, both seeds/two primes: ranks
  J900, mixed916, mixed+pure917. L11: rotation1173/1196/1197,
  translation1173/1195/1196. Evidence is exact modular until Q upper bounds
  or a matching geometric family are established. Base normalized strain
  rank1 and tangent symmetric-tail dimensions63/68 verified.
- translation_family_tail.md constructs D_L dimension2L+22 of singular
  zeros with extra mode: arbitrary-I Gaussian base (L+8), persistent7
  penultimate tails, L+7 top tails. L10 D42 is five short of required47;
  L11 D44 is two short of required46. No division conclusion yet.
- L12 quadratic run now active, output runs/quadratic_L12.txt; root polling.
  Exact rational nonlinear assembly delegated to strain_reduction, waiting
  for exclusive heavy slot. Short symbolic invariant-mode classification
  for rotation completed; proof being appended by axisymmetric subagent.

## Round 3 update

- L12 modular job finished: rotation1495/1526/1527, translation1495/1520/1521
  (J/mixed/mixed+pure, both primes). Corresponding divided dimensions42/48.
- Exact Q L10 BOTH seeds: J900, mixed916, mixed+pure917, by independent
  fmpq row reductions. Thus EVERY nonzero transverse first tangent is
  obstructed at second order even allowing all symmetric tangents.
  q_obstruction.md, q_arithmetic.py/q_mixed.py, runs/q_mixed*.
  Complete rerun of rotation with all Hessian-column audits active under
  subagent strain_reduction, exclusive heavy slot; root launches no Python.
- Rotation-invariant V(B) classified exactly over Q(h): only axial
  translation/rotation and displayed mode. 20x20 prolonged scalar system,
  nonzero factored19-minor on whole real patch, pressure_exception.md Sec8,
  invariant_pressure_modes.py and symbolic outputs. All its jobs ended.
- Axis family is submersive onto6 level1 data (explicit inverse); same7
  persistent tails should give D_L dimensionL+20. Root plans L14 modular
  divided-rank test after exclusive Q job ends; matching rank50 there
  would close nonlinear rotation by geometric upper bound and X17 S5.
- Translation D_L dimension2L+22 remains two short atL11/12. Possible
  extra highest-pressure-profile parameters under audit, not yet proved.
- theorem.md records proved structural/existence/rank/quadratic results;
  no full nonlinear exception rigidity claimed yet.

## Round 4: higher-contact investigation

- Both final Q audits finished: runs/q_mixed_rotation_L10.json and
  translation counterpart verify every rational Jacobian/strain/Hessian
  column against independent two-prime AD. No Q job remains active.
- full_spectrum.md proves unrestricted V(B)=Killing6+the displayedmode
  at BOTH seeds, using moving-center rank9 and strain+strain-derivative
  comparison. Every formal mode converges and is first-jet determined;
  full Lie_K spectra given. This avoids assuming generalMHS finite type.
- Rotation D_L=L+20 proved in rotational_tail_family.md, using explicit
  first-level inverse and seven persistent tails. Independent proof_audit.md
  validates this and the modular-to-Q lower-bound method.
- High-stage modular divided ranks: rotation L14 J2302,mixed2347,pure2348
  (r46,requiredD38 vsprovedD34); L16 3353/3406/3407 (r54,requiredD40
  vsprovedD36). Both primes agree; jobs finished. Four-dimensional gap
  persists, so more raw stage growth is not a resolution.
- Broader affine high-tail test high_tail_test.py at rotationL14:
  depth3 highfiber34,constraint5,persistent29 (+base6=D35);
  depth4 highfiber38,constraint8,persistent30 (+base6=D36).
  These are exact MODULAR tests, not Q upper bounds or a family theorem.
  Depth6 final bounded test active, output runs/high_tail_rotation_L14_d6.txt.
- high_tail_family.md records the exact affine construction conditional
  on constant high-transfer rank. Critical caveat: Euclidean covariance
  at a fixedTaylorcenter does NOT remove varying z/R; constant rank along
  that one-parameter geometric ratio still needs proof. No hidden closure.
- Translation_finite_profile.md supplies a proposed extra highpressure
  parameter giving2L+23 (one short); independent audit in progress.

Current stopping assessment: exceptions and full linear spectra answered;
nonlinear second-order obstruction exact. Higher-contact rigidity requires
new exact rank identities/family geometry; bounded high-tail tests are the
last concrete attempt, after which report remaining gap plainly.

## FINAL

- All bounded high-tail tests ended. L14depth6: highfiber46,constraint16,
  persistent30, same asdepth4; adding6 actualbaseparams gives36<needed38.
  No additional hypothesis of the conditional high-tail theorem verified.
- Independent finite-pressure proofs improve persistent families to L+21
  (rotation) and2L+23 (translation), stillshort3/1 at stable observedranks.
  proof_audit.md contains both proofs/audits and every relevant caveat.
- final_audit.py replayed ALL28 saved rankminors with matrixhashes/guards;
  every check passed. Both exactQ all-column audits present; allsource
  compiles, JSONparses, artifacts<2MB. Finalauditprocessended successfully.
- theorem.md, result.md and nonlinear_status.md are complete and distinguish
  analytic/Q proofs, exactmodular claims, restricted exclusions and openwork.
- No FOUND, no fullnonlinear rigidity at either pressure exception, and no
  compacttorus constructed. No live processes or unfinisheddelegation.
- Stopping honestly at the higher-contact gap: allorderexceptions/fullmode
  spectra/quadratic question answered; existingfamilies/affinetails/ansätze
  do not supply the needed exact neighborhood identity. No promising
  remaining bounded calculation is being left running or omitted.
