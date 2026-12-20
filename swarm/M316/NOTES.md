STATUS 15:05 | now: A4 IsodynamicJoinInputs proof file building | since last: FiniteOrderFrontier_of proved (standard axioms, bf1bd07); A4 copies of 34 (JoinInputsSetting, JoinInputsMeridian) build | next: A4 build, axioms, result.md
# M316 notes

Brief: swarm/M316/BRIEF.md. Two statements: FiniteOrderFrontier_of (M308 fit), IsodynamicJoinInputs (A4).

## FiniteOrderFrontier_of
`lean-pressure/QS/Proofs/FiniteOrderFrontier_of.lean`: M308's fit (swarm/M308/fit/) moved in.
`#print axioms`: propext, Classical.choice, Quot.sound.

## A4 route (X318 result items 2-3)
* `QS.JoinSetting` = 34's `ZeroJoinSetting` minus `leaves`, minus `pairing_zero`, plus `speed : a t₀ ≠ 0`.
* Copies: `QS/Proofs/JoinInputsSetting.lean` (from ZeroJoinFacts 19-66, ZeroJoinAverage 26-144,
  ZeroJoinReference 57-213, ZeroJoinShrink 27-170, ZeroJoinStrain 50-192, revision 6931591) and
  `QS/Proofs/JoinInputsMeridian.lean` (ZeroJoinMeridianCollar 33-142, ...Reference 74-163,
  ...Segments 215-255, ...Errors 90-214, ...Jets 49-75, ...Inputs 63-87), extracted with `sed -n`,
  `ZeroJoinSetting` -> `JoinSetting`, `α c = 0` -> `α c = A t₀`; patched by hand:
  speed_ne_zero := h.speed; strain_eq via lie_eq_of_band; defect_transport at points with ∇Ψ ≠ 0
  (regular branch); smooth_defect via contDiffOn_currentDefect; transport_bound takes ∇Ψ ≠ 0;
  profile value α c = A t₀.
* A2 speed: `QS.JoinInputs.speed_ne_zero` (M305's x_not_const/top_point restated privately: J1's
  proof file exports nothing else).
* of_adapted/of_inputs from X318 fit.lean.
