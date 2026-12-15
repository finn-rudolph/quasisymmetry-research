STATUS 19:33 | now: splitting the two all-orders steps into precise lemmas | since last: assembly of 36 builds, open only through CoreFormal.first_order_step and higher_order_step | next: ambient first-order lemmas (b_1 = u_1 = 0, divergence), prove the easy ones

# M257 · FormalRotation (36)

## Layout

- `lean-pressure/QS/Proofs/FormalRotation.lean`: `QS.FormalRotation.proof`, from
  `CoreFormal.input_of_core` and `CoreFormal.all_orders`.
- `QS/Proofs/CoreFormalInput.lean`: `CoreFormal.Input` (the hypotheses X154/circle actually
  uses) and `CoreFormal.VanishesToOrder S f m` (all derivatives of order < m vanish on S).
- `QS/Proofs/CoreFormalStart.lean`: geometric first steps, all proved:
  orbit of a core point is a constant-speed orbit (adapted from CircleTubeOrbit, not imported),
  orientation n = ±e via 08, `strain_eq` = (80) from 03's `lie_eq` and `[K,B]=0`,
  `input_of_core`.
- `QS/Proofs/CoreFormalOrders.lean`: `first_order_step` (sorry), `higher_order_step` (sorry),
  the induction `orders`/`all_orders` (proved).

## Decisions

- Density hypothesis unused: 03 (second part) gives `ℒ_K B♭ = −h dΨ` on all of U, so (80) holds
  without density. Reported as "hypothesis not needed" (X184 REVIEW already suspected this).
- h = `currentDefect B Φ`; its value on Γ is 0 by 03.
- Build: `swarm/sw lean-pressure M257 lake build QS.Proofs.FormalRotation` (no env-var prefix:
  the permission layer rejects commands starting with `SW_...=`).
