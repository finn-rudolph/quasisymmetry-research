STATUS 15:19 | now: writing integer-pair proof | since last: witness and periodic proofs incl. core accumulation for definite labels | next: verify complementary moment, attack rank one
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
