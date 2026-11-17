# M37: the pointwise statement of Theorem G, (AXG'_L), by structure

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M37. Your cores are 10-12
(`swarm/sw run M37 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 10-12` and a `timeout`; msolve
and Singular never under `ulimit -v` (they hang), use an RSS watchdog like `swarm/M27/msrun.sh`). **Memory: at most 3 GB
per process, one heavy process at a time.** Large computations go to the MIT cluster: a standalone job in
`swarm/M37/cluster/` with a README and an ASK line on the bulletin; the orchestrator submits it. The cluster is in
maintenance until about 21:00 US Eastern on 17 Nov. msolve caveats (`swarm/ORCH/HANDOFF.md`, cluster facts): reduce
coefficients mod p, put every coefficient first in its monomial, no parentheses.

Parallel lane: **M36** attacks the same statement computationally (components of the stage-9 axis-type variety by
witness sets: slicing the total space of parameters and unknowns). You are the structural side. Read its bulletin lines
and NOTES; exchange results; do not duplicate its computation. M35 (pressure) is paused.

## Read

`reports/guide.tex` (Sections 2.4, 4, 5, 6.5); `swarm/M32/result.md`, `theorem.md`, `NOTES.md` in full (axis lemma, near-axis
dictionary, Theorem G, re-centring Lemma 5, Proposition 6, (TR_9), Corollary 7); the referee section on M32 at the end
of `swarm/ORCH/referee_round3.md` (corrections: the rate in Prop. 6 for general base jets is
d(P + u11)/dl = -2 s2 (T - tau) + u11 (P + u11); "on V_9 the stage-10 conditions read M r = 0" is only one direction;
the evidence for (AXG'_L) is weak because random second-jet slices cannot see components over proper subvarieties);
`swarm/M28/result.md` Section 1 (routes assessed: restriction to the axis R1a, to a closed u-orbit R1b: "the ODE along the
orbit is the re-centring flow of the unknown finite-dimensional solution variety: same algebraic core"; you must say
why your route is not that dead end, or what new ingredient (the axis lemma, W constant on every axis) changes it);
`swarm/M23/result.md` (explicit vacuum third-order near-axis flow: seven numbers in one hypersurface, helices isolated).

## The statement

(AXG'_L): every real stage-L jet (chi, u) at an axis-type point (u(0) x B(0) = 0, kappa = 1, second jet
(P, T, u11, u12, u21)) with W(0) != 0 has S(0) = 0, or P = u11 = 0. By M32's Theorem G (accepted as an implication) it
implies: no vacuum field with a normalised witness has a closed elliptic axis, with NO stellarator symmetry. It would
also replace (AX) for the stellarator-symmetric case. Known: at stage 9 the conditions over a fixed second jet are 11
equations in 9 unknowns (Krull: every component of the total variety has dimension >= 3); the invariant jets over the
symmetric-type locus are one 3-dimensional family; (TR_9) (det M != 0 at invariant jets, mod p on slices) gives
(AXG'_9) locally near the invariant jets, away from an unknown hypersurface H.

## Directions (the orchestrator's; take, refine or drop them)

1. **Invariance under the motion along the axis (a generalised (TR)).** On a real axis every point is an axis-type
   point. So the set E_L of second jets that carry a stage-L jet with strain and W != 0 must contain the second jets
   at all nearby points of any axis through one of them, and these move by the axis lemma's ODEs (rates given by the
   higher jet). Hence at every stage-(L+1) jet, the velocity of its second jet along the axis must be tangent to E_L.
   M32's (TR_9) is exactly this at the invariant locus. Turn it into a statement about ANY component of E_L: a
   component not inside {P = u11 = 0} must be invariant under these velocities; show that no proper subvariety of
   the 5-dimensional second-jet space with this property exists except inside {P = u11 = 0} (or {W = 0}, {S = 0}), or
   find the obstruction. Note the axis lemma's first equations: kappa' = -B0 kappa s1, (P + B0 s1)' = ..., W constant on
   every axis.
2. **Local, then global.** Make the local statement exact: near the invariant jets off H, (AXG'_9) holds (implicit
   function theorem with det M). Compute H (det M on the invariant stage-9 variety with the parameters symbolic; M32's
   next step) and decide what happens over H. Then the global question is the one M36 attacks by witness sets:
   coordinate.
3. **Along the axis to higher order.** With the axis lemma (exact ODEs for kappa, tau, P, T, s1, s2), write the next
   normal orders along the axis as ODEs in arclength and see whether the local system forces S = 0 on the axis (then a
   helix; closed => circle => not elliptic, by Theorem G's argument). M28 estimated the near-axis tower too high (k ~ 15);
   check whether the axis lemma's closed forms lower it.
4. **Reality.** If M36 finds complex components outside {P = u11 = 0}, find the positivity that excludes real points
   (guide Sec. 6.2: the known complex exceptions sit at isotropic vectors).

A result that holds on an open set of second jets, or that reduces (AXG'_L) to a statement with fewer parameters, is
valuable; post it at once. If (AXG'_L) is FALSE somewhere (a real stage-L jet with strain at an axis-type point over a
second jet not of symmetric type, W != 0, passing high stages), that is a first-order finding: verify it exactly, post
it, push it to higher stages.

Whatever is decided only mod p is a CLAIM; a hand proof or an exact identity verified independently is needed for LEMMA.
Final: `swarm/M37/result.md` (each claim with its evidence level), `swarm/M37/theorem.md`, `swarm/M37/NOTES.md` (status
line at top). Jets are not fields: say so where it matters.
