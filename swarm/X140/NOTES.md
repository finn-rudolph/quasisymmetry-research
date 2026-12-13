STATUS 19:07 | now: complete, result.md ready | since last: CLAIM short proof for definite labels, longer proof for arbitrary regular collars and strict extrema, exact residual reconciled | next: independent review of continuation, moment and periodic first
# X140 working notes

Start 15:09 EST, deadline 19:09 EST on 12 Dec. Work only in this lane. No runs outstanding.

- Read rules, problem and aim, brief and its checks, S5's relevant sections, Lean N, M156 §0,
  X10, graph entries, R19 assessment. S5 remains unrefereed, so every new step needs a proof here.
- Plan to prove interval, then varying-pair accumulation by clearing analytic identities.
  An analytic function zero on infinitely many shrinking surrounding circles restricts to
  zero along every radial segment, which should also treat accumulation at the core.
  Need to recover *divergence* and the phase Jacobian without differentiating one-leaf data
  in the radial direction. Then derive the integer moment, periodic alternative, degenerate cases.
- No previous NOTES or INBOX. Before reading the lane rule I checked branch and status with
  read-only git commands. All subsequent repository operations will use swarm/sw.

## 15:19
- CLAIM, written: continuation.md §§1–3 and periodic.md. Fixed disk numerator N0 and
  denominator W0 suffice for all times by analytic uniqueness. Hopf on every regular
  nonbad leaf kills the radial component after return recurrence. The M=0 line-field
  argument works for both return types because no bounded complete orbit is straight.
  The return combined with the recovered witness fixes a nonzero covector, hence is
  locally identity (finite order), so the angular ratio is integral even for a degenerate
  supplied label.
- Improvement over S5: accumulation at the axis too, by testing on rays. The periodic
  case needs analytic divergence restoration, proved using W0 d(N0 sigma)=E0 d sigma
  on selected circles, sigma any smooth label. At the axis this works for every label
  with some nonzero jet, including the definite case. On an interior sequence and a
  shell no Hessian is needed. periodic.md uses Lie derivatives to give all three
  waveform Jacobian identities and the closed phase form at once.
- Hand derivation of S5's binormal identity simplified by triangular Omega+A, using
  p=x'-2y^2, q=y'+2xy. Write in moment.md next. The intended integer theorem assumes
  a primitive factoring through a definite smooth first integral. A mere C1 u suffices
  since division by the simple zero of (B cross grad F)(s) on a Morse diameter makes
  Lambda' smooth. No C7 input needed if s is assumed invariant.
- Read X62's reduced equations and [409e2084]. Plan to derive the companion moment
  explicitly, then keep the shear and quadratic G in the rank-one case.

## 15:27
- CLAIM: A, B for definite labels including accumulation at the axis, and the
  standalone integer theorem are now written in continuation.md, periodic.md,
  moment.md. The main proof uses (N) as its only specialized input. Resonant
  fillings have a self-contained proof without C7. No failure found in S5 so far.
- CLAIM: degenerate.md extends step 4 directly to any pair with a strict primitive
  extremum, including [b43e3abd]. In section coordinates preserved by the u-flow,
  return fixes x=(F-1)/2 and area, hence is a shear translation in y. A strict
  extremum traps its iterates and forces identity. One time derivative solves for
  V^x, and another profile with f_y nonzero somewhere plus divergence gives
  analyticity of u. X62 [409e2084] applies at zero Hessian by exact two-moment
  matching. The W!=0 case is excluded by [f27f23fa] and [568b700f] plus the
  maximum principle for the rotation. The remaining case has alpha != 0, rank one.
- check_moments.py and check_moments.txt: exact algebra checks passed for both
  directions, also allowing quadratic G and shear in preparation for rank one.
  Ran SW_THREADS=1 swarm/sw run X140 swarm/X140/check_moments.py. No run pending.
- Next: exploit beta in G2=beta X Y after shifting m. Derive higher constraints
  including the curvature evolution of the section directions associated to X,Y.
  For beta=0 the two moment derivatives match X62 after subtracting shear alpha
  in m', but m' has this extra term so its theorem cannot simply be quoted.
  Write result.md with all scopes and limitations after investigation.

## 15:55

- CLAIM in constant_energy.md: rank one with G of order at least three cannot
  occur, even with the shear in m'. Modified the X62 nonconstant cubic argument
  with both chart velocities tracked separately. The constant cubic branch
  reduces to an oscillating rod. Its bi-Laplacian trace forces h^2=14E/3 via the
  transcendence of m. Closure and an elementary variance bound then disagree.
  rod_trace.py and rod_trace.txt check the trace and overlaps in exact arithmetic.
- CLAIM in mixed.md: in the only remaining case, G2=4bXY with b nonzero, the
  extremum gives alpha*g<=-3b^2. Equations (30),(31) give a rational ODE on six
  variables and a constraint after differentiating the companion moment.
  rankone_system.py and rankone_system.txt check both matches and n transport.
- CLAIM in algebraic.md: m and u=1/k^2 must be algebraically independent. A
  velocity polynomial argument reduces dependence to an algebraic trajectory.
  E on its compact curve would need a pole. The sign constraint rules out the
  last infinite-time case. At finite time (33) is forced and Laurent coefficients
  1 through 8 already have no common solution. Exact Q unit basis on both
  guarded branches via qslib.singular.run, pole.py and pole_check.py and their
  outputs. No cluster necessary. All checks internal, no independent review.
- Runs via SW_THREADS=1 swarm/sw run X140 swarm/X140/<script>.py, pole arguments in
  algebraic.md. Exploratory chart.py (direct SymPy substitution) hit the 900s
  cap, unfinished, unused, chart.txt. No process remains. Avoid that form of
  substitution, use the structural coordinates or Laurent polynomials instead.
- Next: use m,u independent, choose a valuation over u=0 with m generic. For
  dimension 2, if x dominates max(1,u*y), finite time and the same residue
  condition 2 b m^2=alpha is impossible. If y larger, use E,m as coordinates
  and compare degrees using S' minus 3 y E', H and the n constraint. Need
  separate dimension >2 descent or a common argument with additional generic
  variables. A fourth-order binormal constraint is also available from
  differentiating the adapted-frame identities off-axis. Finish result.md and
  recheck main proofs after this optional investigation. No S5 failure found.

## 16:13

- CLAIM in surface.md: a state of transcendence degree two is impossible.
  At w infinity with m generic, the torsion-dominant regime needs a two-weight
  bound on differentiated error terms, provided by the companion relation
  x'=4x^2+K. The last balance forces alpha*g=-3b^2/4, contradicting (29).
  Hence w,m,E are independent. CLAIM in dimension.md: at most three independent
  variables. The coordinate h=(iS+E'/2)/r and f=ia-E'h put the highest
  terms of the companion constraint into a simple form. At E' infinity an
  independent angular variable contradicts the r^2 coefficient. complex_chart.py
  and chart_edge.py are exact checks, with corresponding .txt outputs. An early
  sign/denominator typo in dZ stopped the first test using the energy equation.
  The first direct substitution of a rational h in chart_edge.py timed out at
  45s. Integrating the h equation first makes this calculation short.
- Remaining case w,m,E independent and the rest algebraic over them. A route
  appears to exclude it completely, still provisional. At E infinity with
  v=w/E and m generic, bounded x gives an inconsistent system at y^2/w=0
  (bounded.py). 1<<x<<sqrt E is excluded by the mismatch between the two
  leading moments as functions of v. x of order sqrt E leads to an oscillating
  rod. Its cubic discriminant is in scale_cubic.txt. Two primitive conditions
  force a double root, then the remaining h correction requires a log.
  x much larger than sqrt E leads to X62's three shapes in F=v*i*y/(2 sqrt E)
  as functions of r=1-v/4. The square-root shape looks impossible by an Euler
  equation followed by a pole at r=1. For the affine shapes shift m by
  -i/w and compute the leading F and order-zero trial corrections in A and
  J=2+H*T. affine.py, affine_check.py, affine_full.py, affine_solve.py and
  their .txt outputs are exact expansions in this chart. In both shapes an
  incompatibility at epsilon/F or epsilon^2 remains, with epsilon=1/sqrt E.
  No runs pending. Next write the high-energy proof and audit in full.
- If all checks hold, a strict-extremum pair is impossible without a definite
  label, hence the main shell and regular accumulation claims would hold for
  arbitrary smooth labels. Look separately at flat labels in periodic core
  accumulation before extending any core statement. No S5 failure identified.

## 16:26

- CLAIM pending independent review. The remaining dimension-three case is now
  excluded in energy.md and angle.md. Thus a strict primitive extremum is
  impossible for any pair, including the open [b43e3abd]. Via continuation.md
  and periodic.md, A and B therefore hold without a definite label. At the
  core, transverse periodic accumulation is excluded for any defining label
  with a nonzero jet. A flat defining label at the core remains to investigate.
  No corresponding restriction on dense irrational returns.
- Full chain for the optional result: degenerate.md (strict primitive gives a
  periodic analytic witness, X62 reduces to rank one), constant_energy.md,
  mixed.md, algebraic.md, surface.md, dimension.md, energy.md, angle.md.
  The last four are successive dimension arguments for the same ODE. At
  dimension three, a large-energy place with v=w/E and m generic splits into
  bounded x, x between 1 and sqrt(E), x comparable to sqrt(E), and the large
  complex angular shapes. All have written contradictions. The fourth case
  uses a shift m-i/w and a trial solution that removes two whole orders
  in the large angular coordinate before comparing residuals.
- Internal rechecks in exact arithmetic: frenet_audit.py and rod_frenet.py
  recover the shear equations, n transport and bi-Laplacian from a scalar
  Frenet expansion instead of matrix identities. The first draft omitted
  prolongation of y' and the shifted companion test needed the a' residual,
  now the unshifted normal residual is checked. high_audit.py and
  square_audit.py start from the real arclength system in a rational
  parametrization, bypassing the large-angle changes of time. All pass,
  replay commands and outputs in the respective proof files. No run pending.
- Next: investigate whether fully flat labels on the periodic core can be
  handled. Recheck the proofs, particularly the algebraic pole test, and
  organize the unrefereed results for review. Write result.md toward the end.
  No S5 failure found. No cluster requests to date.

## 16:37

- CLAIM in flat.md. For a fully flat defining label and periodic return, shrinking
  transverse selection requires (54), an analytic rotating waveform in a complex
  section coordinate z. Conversely such a vacuum field would allow construction
  of a flat label selecting infinitely many concentric levels, by tuning its
  gradient there. No example known. Rank one of dz at the centre forces q<=2
  and simple zeros of curvature. Rank two forces q<=3 and a nonradial density
  term through degree three, by Theorem (H) of M145 and [38754102], both
  exact ACCEPTED. This is separate from A and B.
- Next audit the pole test by direct elimination over Q and review the
  analytic and differential arguments. No runs or cluster requests pending.
  No S5 failure identified.

## 16:41

- CLAIM in algebraic.md §4, with a second exact calculation from the ODE.
  No need for a Gröbner basis or the change of parameter at a finite pole.
  The arclength recurrence modulo t^10 gives seven positive coefficients.
  Direct rational resultants force V=5/96 then h=0 on the open branch.
  V=0 is triangular and fails at coefficient six. See pole_time.py,
  pole_tri.py and their .txt outputs. Both ran to completion with
  SW_THREADS=1 swarm/sw run X140 swarm/X140/<script>.py. No jobs pending.
- Next audit all arguments. Additional open case in flat.md outside the
  mandatory scope. No S5 failure identified.

## 16:55

- CLAIM in flat.md §3. All axes having an improper isometry, in particular
  planar axes, are excluded even in the flat-label periodic core problem.
  In rank one the sinusoidal frequency and curvature zeros fix the full
  Hessian of the potential on the curve. Compare to the potential pulled
  back by a reversing isometry. The first nonzero harmonic transverse
  difference makes W minus its reflected version change sign, impossible.
  In rank two the level-two torsion identity already suffices. Added the
  example in moment.md §7 to distinguish a non-strict primitive along a
  closed circle from the strictly extremal case.
- Audited the arguments, including all pole comparisons, the triangle of
  differential weights, the large-energy and large-angle degree cases.
  Corrected a missing sqrt(r) in the third equation of (48). It was included
  in the calculation and the subsequent Euler equation. No S5 failure.
- Exact internal check in surface_audit.py and surface_audit.txt of the
  all-weight estimates (35)–(37) and endpoint coefficients. Initial full
  cancellation of a rational expression for the endpoint hit 90 seconds.
  Using just the binomial coefficients through degree one gave the entire
  check in under a second. Added assertions for (39),(40) and (43), including
  bounds on all omitted powers, in complex_chart.py, chart_edge.py, bounded.py.
  The latter test first caught an overall sign in a supplementary resultant
  after changing the input polynomial normalization. Corrected and reran.
  Scripts ran via SW_THREADS=1 swarm/sw run X140 swarm/X140/<script>.py,
  transcripts next to sources. No runs or requests pending.
- Next: check transformation formulas, identify any further useful
  simplifications of the optional proof, and prepare the final review map.

## 17:05

- CLAIM in weak.md. Existence of a smooth label selecting infinitely many
  transverse QS leaves tending to the axis is equivalent to a field-only
  test: periodic potential return, F constant on axis, T=det(dF,dG,dH)=0,
  W nowhere zero off axis. Also equivalent to a C1 weak symmetry, strict
  primitive and nonzero pairing off axis. For weak symmetries the two
  first integrals c=B.U and Psi force finite order by area recurrence
  whenever independent. Otherwise the normalized quotient extends
  analytically and would have a strict extremum. With periodic return
  assumed, no use of (N) or the optional rank-one proof in the equivalences.
  A field passing this test would permit any finite selection of small
  radii to be made QS for one pair with a real analytic definite label,
  by matching first jets on those tori. No existence claimed.
- CLAIM in extremum.md. The normalized-pair theorem also gives a full
  classification with a non-strict local primitive extremum (57),
  azimuthal B and possible axial shear of u. The field-only branch
  G=g(F), g(1)=g'(1)=0 is excluded except azimuthal by the same moments
  and (27), even without a trapped filling. The case W nontrivial near
  the axis has analytic periodic u by the infinite-order translation
  argument in §3, without trapping. Strictness is only needed to exclude
  (57) after this change.
- No S5 failure. No processes or cluster requests pending.

## 17:14

- CLAIM in solid.md. The shell or a regular accumulating sequence
  suffices on just a regular foliated collar of an arbitrary compact
  invariant solid torus in a nonvanishing vacuum region. The interior
  needs no foliation or magnetic axis. The normalized witness quotient
  has only smooth pole curves by (5) and section coordinates using F.
  A selected transverse torus cannot cross them. An innermost compact
  pole forces short periods, hence infinite-order vanishing by uniform
  bounds on all time derivatives, impossible. The continued witness
  determines the magnetic return by (60). The primitive has an interior
  extremum giving the contradiction by extremum.md §3. With a definite
  filling, §4 instead finishes just by (N) and moment.md, giving a second
  short proof of both required theorems and the periodic case.
- Exact internal checks of the changes of variables (22)–(25), (41)–(42),
  (46), (48) in transforms.py ran via SW_THREADS=1 swarm/sw run X140
  swarm/X140/transforms.py >swarm/X140/transforms.txt. All passed.
- No S5 failure or pending runs. Next check stability consequences and
  prepare a single replay command with comparisons of the transcripts.

## 17:21

- CLAIM in circle.md. Along a round axis every normalized vacuum pair
  is rotational, allowing only (57) for non-Killing shear of u. The case
  W=0 along the circle includes hyperbolic return and requires just a
  leading harmonic comparison, (61). Any closed axis with G of transverse
  order at least three is circular, even without an extremum, using the
  constant-energy case and X62. For nonazimuthal B in a normalized pair,
  a sufficiently small tube contains no other full magnetic trajectory.
  The planar Hamiltonian projection has no extrema by extremum.md, and
  a critical arc would have to have a harmonic leading term equal to
  a power of a real linear form.
- Exact internal replay via bash swarm/X140/replay.sh >swarm/X140/replay.txt.
  All 23 outputs reproduced. checks.md maps each to the proof. Added
  explicit checks of the basis in pole_check.py and cubic in scale_cubic.py.
  No new numerical or cluster runs or pending processes.
- No S5 failure. Next scrutinize the optional proofs for hidden exclusions,
  and examine whether the periodic-core criterion admits simpler tests.

## 17:32

- CLAIM in individual.md. Even one transverse QS torus with ambient
  triple product T=0 forces periodic return of order at most three on
  the whole vacuum solid, plus a local analytic weak symmetry at a
  centre. For q>1 this centre is the prescribed axis. If there is a
  smooth filling, the same field would admit any finite number of QS
  tori with one helicity by changing the label inside a thin collar.
  No existence assertion. Infinitely many disjoint selected tori in a
  compact vacuum solid force T=0 even with no coherent choice of labels
  or extension of the foliation. This still needs the field across the
  compact solid.
- Key observation in continuation.md §2, solid.md §2. Every transverse
  orbit sees the maximum, so W is nonzero at some time on that orbit.
  Hence an analytic quotient always extends near a selected circle.
  Then (62) identifies a time map of its flow with a power of P on a
  collar. Averaging the area over this time gives an invariant area for
  both, hence a new regular annulus and actual divergence zero unless
  P has finite order. In the periodic case, modes at isolated zeros all
  have the same fundamental frequency by complex divisors. Stokes (63)
  and the index of a finite disk action force a centre at the fixed point
  for q>1. A rank-one centre here may have folds, so the sign argument
  of flat.md §3 does not automatically extend to that case.
- Reviewed constant_energy.md through angle.md again including the
  residue arguments, lower derivative weights, multiple roots and
  tied powers. No S5 failure or outstanding run. Next: finite regularity
  restrictions on any residual purely flat filling and final review map.

## 17:54

- CLAIM in regularity.md. Core accumulation also forces azimuthal B if
  the area label extends C^5 or the relative leaf order on analytic arcs
  stabilizes near the origin. No nonsymmetric residual with a definable
  same-leaf relation. In symmetry.md the oriented axis determines the
  rank-one mode field uniquely, even with folds. No improper symmetry of
  a nonzero-degree axis. A cyclic shift of order n requires
  qn/gcd(j,n) at most three (at most two in rank one).
- CLAIM in weak_all.md. Near a closed magnetic orbit, a weak C^1
  symmetry with a strict flux extremum, even allowing arbitrary zeros
  of the pairing, is equivalent to finite P, T=0 and isolation of the
  orbit's waveform modulo time translation. Two analytic forms, (54)
  with possible folds or (69) with P=id. The extra cases cannot give
  even one sufficiently small surrounding Boozer torus.
- CLAIM in product.md. On any compact vacuum solid with invariant
  boundary and B extending across it, T=0 forces periodic return of
  order 1–3. No axis, filling or QS assumed. If P had infinite order,
  the invariant divergence quotient would have to be constant since a
  recurrent regular level yields an annulus of circles where it vanishes.
  Recurrence at a transverse boundary interval rules out transversality,
  so the innermost pole is a circle if there is any. Its maximal time
  gives a global transverse coordinate by Hopf, forcing zero integrated
  flux in the limit. Then solid.md applies. This uses the long optional
  theorem. With a definite filling weak_all.md §1 is much shorter and
  uses only the required steps.
- No inbox, new runs, pending runs or S5 failure. Next test the effects
  for one resonant or M=0 selection under the ambient field hypothesis.

## 18:13

- CLAIM in resonance.md. Even an isolated resonant torus of a nonazimuthal
  vacuum field has some nonzero normal derivative of G of order 1 or 2,
  and of T of order 1 to 4 (at most 3 for zero shear). No supplied
  foliation. A finite logarithm of the area return near the regular
  closed lines gives periodic Taylor coefficients. Formula (71) detects
  a time dependence. With shear, (72) and vanishing of T through order 4
  give precisely forbidden h_F=0 formal level-five data. Without shear,
  G would have order at least three. At a critical limiting orbit the
  first possible G term has a triple real linear factor, so the binormal
  moment and then (17) exclude it. This is independent of the long
  optional theorem. It does not preclude X141's isolated selections.
- CLAIM in single.md. With T=0 a single M=0 selection forces P=id,
  has the analytic collar (74), is isolated under all changes of label,
  and surrounds a weak centre by minimizing peak strength. Resonant
  selections are impossible in a nonazimuthal field with T=0.
- CLAIM in selection.md. All individual candidates are analytic, only
  two resonant ones can intersect, and there are finitely many even
  allowing changes of label unless T=0 with a transverse candidate.
  For finite P every finite nested choice can be realized with a
  *single analytic definite label*. Formula (76) extends analytic
  traces to an entire real disk. Combine it with smooth annulus
  gluing, approximation of coordinates and first-jet interpolation.
- Extra check by SW_THREADS=1 SW_TIMEOUT=150 swarm/sw run X140
  swarm/X140/rod_frenet.py. On the final constant-energy branch the
  full degree-two planar trace of G4/4 is purely in the first normal
  direction. Thus taking one fewer trace does not directly improve
  the resonant normal derivative test. Transcript updated. No inbox,
  pending jobs or S5 failure. Next audit the optional reduction, replay
  and write result.md with a dependency map.

## 18:41

- CLAIM in sign.md. Removed the sign condition (29), including g=0.
  Thus rank-one flux Hessian for a normalized nonazimuthal pair
  requires a nonzero cubic on the null line, a cusp. An extra infinite
  time recurrence and one more order at the two-dimensional ends
  are needed. In algebraic.md clarified why E constant is impossible
  in that mixed case. Replayed all 25 original and sign checks.
- CLAIM in zero_shear.md. Covered the mixed quadratic even with
  alpha=0 (except the rotational axis itself). The simple infinite
  time pole actually admits a formal solution through all tested
  orders. It has constant r identically by the first three equations,
  but the two turning radii required for real closure cannot exist.
  On a nonrotational normalized axis with dG=0 the binormal quadratic
  of G must therefore be nonzero.
- CLAIM in axis_moments.md and uniqueness.md. The binormal and
  companion moments with general quadratic and the transport of n.
  With dG=0 the oriented noncircular axis determines the field with
  normalized speed. The only possible linear dependence between
  1,m,m^2+nu^2 would be m constant or a circle locus in m,nu.
  At zero shear compare the two signs of velocity. With shear use
  the pole of (86) to force algebraicity, then the logarithmic
  derivative at exp(2z) infinite and the binormal moment to exclude.
  A first difference of potentials would then give a fixed nonzero
  polynomial harmonic for every transverse metric, impossible.
  Together these imply the axis has no orientation-reversing isometry
  in the dG=0 case. No claim for all of [b43e3abd].
- Additional exact internal checks by SW_THREADS=1 SW_TIMEOUT=150
  swarm/sw run X140 swarm/X140/{zero_shear,high_time,axis_moments}.py
  (one at a time). The general two cubic traces match the scalar
  Frenet calculation independently of each other. Tightened the
  assertion in infinite_pole.py to check three residuals separately.
  No inbox, outstanding jobs or S5 failure.

## 19:00

- Read ORCH's 18:57 message. Wrote result.md with the short proof first,
  its exact assumptions for interval, regular and core limits and the
  integer theorem, then the extensions and risks. To clarify the 18:41
  shorthand, the actual [b43e3abd] asks about a strict extremum. The
  long proof claims the class in that record is empty. The more general
  problem with no extremum assumption is open.
- CLAIM in rates.md. For a noncircular oriented axis, dG=h dF on
  the axis with h constant. For h nonzero a weighted integral rules out
  constant weighted torsion, so in particular all planar pairs have
  round rotational axes. The first trace gives a polynomial test (91)
  with at most 30 rates. A nonzero root fixing three quadratic
  coefficients fixes the pair. A metric dependence leaves at most one
  exceptional root. At that root the divided-difference binormal
  moment with transport (92) gives at most two germs. Together with
  uniqueness.md this gives the bound 32. Exact internal checks rates.py.
- CLAIM in resonance4.md. Improved the single resonant-torus criterion
  to vanishing of T through degree three, even with shear. On the
  limiting critical line the moments still apply through the cubic.
  In the last oscillating branch use the Killing derivative (95) and
  the first four coefficients (96), bypassing a time-dependent
  fourth coefficient. This uses the longer exclusion, separate from
  the shorter proof (orders four or five) in resonance.md.
- Replayed all 29 checks with bash swarm/X140/replay.sh and updated
  checks.md and replay.txt. All matched. No outstanding process or
  cluster request. Final reference and scope audit before 19:09.

## Final audit before 19:09

- Read ORCH's 18:57 message again. The front of result.md separates
  the interval, regular and axis statements. Start with continuation.md,
  moment.md and periodic.md. These three parts need only accepted (N).
  The optional proof and its later consequences have separate dependencies.
- CLAIM in constant_energy.md §4. Shortened the final oscillating
  branch for a strict primitive or W nontrivial on a tube. The
  Killing derivative of G would give a fixed homogeneous harmonic
  polynomial of degree at least three for two nonproportional normal
  metrics unless G depends only on F. Retained (27) as a separate
  test, useful for the field-only proof. In extremum.md §1 added a
  second field-only argument with C7. In the Killing chart the
  integrated divergence around the closed orbit forces g=0.
- CLAIM in resonance4.md. The critical line can always be chosen at
  a maximum of the strength. The section arc is analytic and the
  first nonzero tangential variation is even. Thus except for nonzero
  shear AND a nondegenerate extremum, the cubic of G is divisible by
  X^2. The binormal and companion moments directly suffice to reach
  the circle or (26), bypassing X62 and the algebraic trajectory step.
- Reconciled the brief's intermediate scalar and frame formulas in
  moment.md §2. The free binormal-square equation accounts for exactly
  -16 (y E')'. The required on-shell identity stands. The first scratch
  diagnostic exited in the original scalar script before reporting.
  The retained moment_residual.py handles that exit, checks the
  coefficient and exact residual and reproduced the same transcript
  twice. Command in checks.md. All 29 suite checks also reproduced.
- Checked links, unique tags (1) through (96), original input grades
  and absence of oversize evidence. No S5 failure. No pending local
  runs and no cluster requests. Proposed independent reviews, open
  cases and follow-ups in result.md §6. All new mathematics remains CLAIM.
