STATUS 15:27 | now: rank-one investigation | since last: A, B and integer case written, core accumulation too, general strict pair reduced to rank one | next: shear moments and higher constraints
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
