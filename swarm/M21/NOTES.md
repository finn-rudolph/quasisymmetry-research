# M21 NOTES (vacuum stage 10 on U: structure / identity among the 28 conditions)

Status (15 Nov, start): reading done (README, MISSION, vacuum_U_background, M18/X12/X13/M16 results, referee, report
sec:round3). Plan below. Nothing proved yet.

## Plan (R0)
1. Adapted orthonormal coframe on U (frame e1 = unit tangent of the flux surface perpendicular to B, e2 = grad psi/|grad psi|,
   n = B/|B|): theta1 = alpha ds + mu dpsi, theta2 = dpsi/(alpha b), theta3 = dchi/b, chi = s + f(psi,t), b^2 = f_t,
   u = d/ds, B = d/dt, unit Jacobian automatically. Unknowns alpha(psi,s,t), mu(psi,s,t), b(psi,t); E <=> flat coframe;
   symmetric <=> alpha_s = mu_s = 0. Aim: the hidden conditions as a closed (finite-type) system in invariants,
   the strain (s,t) as coordinates normal to Sym, stage 10 as algebraic conditions on a 9-dim family.
2. In parallel: exact (mod p) machinery in Cartesian jets (reuse swarm/M16/vj.py, swarm/M18/phi_lemma.py) to test
   every structural guess: second-generation transfer, weights, strain form of the 28 conditions.
