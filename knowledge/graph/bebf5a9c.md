+++
id = "bebf5a9c"
title = "Spherical force-free exceptional family (X81)"
kind = "side result"
group = "Q6 exceptional data"
tags = ["sym", "MHS"]
status = "proved"
updated = "2026-12-05 21:40 by the graph merge of round 16 (Claude Opus 5.5)"
statement = """
Let k(r) solve r k' = k(k^2 - 1)(11k^2 - 1)/(1 + k^2), k not in {0, 1/sqrt(11), 1}. The axisymmetric equilibrium with
spherical normalized flux, s'(r) = -k(r), U = I'(psi) = k'/(1 + k^2) and constant pressure (V = 0, force-free) carries
an invariant non-Killing V(B) mode, given in closed form. The family contains X19's k^2 = 1/11 field and, regularized,
X17's P2 mode at k = 1, where the pitch variation is proportional to r^10 with nonzero dU. Its flux surfaces are
spheres; no member has an elliptic magnetic axis. At X19's k^2 = 1/11 pair the linearized ED tangent has dimension 9
(five gauge directions; profile weights -5/3 and the roots of 11w^3 - 22w^2 - 7w + 2); only the -5/3 line survives
second order; every formal or jointly analytic one-parameter arc through the pair (axisymmetric equilibrium with both
profiles, mode with exponent near 0 and first Killing sources) is this family up to five gauge freedoms, so pressure
never switches on (local at the centre). At k = 1 with the P2 mode the tangent is at most 14 with six profile
coordinates, and the conjugate weights (19 +- sqrt(697))/2 are obstructed at second order."""
missing = """
At k = 1: the weights -4, -2 and the -1 generalized eigenspace ([[2361a749|P2 mode at k^2 = 1: do the weights -4, -2
and the -1 eigenspace integrate? (X81 open question 5)]])."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
(a) The pitch family. Grade: ACCEPTED (exact; own derivation and an independent engine) ... No member has an elliptic
axis (a critical point of a spherical s at R > 0 has Hessian rank <= 1; the orbits do not reach k = 0); (b) First-order
tangent at X19's pair: 9 = 5 gauge + 4 profile directions, weights -5/3 and the roots of 11w^3 - 22w^2 - 7w + 2. Grade:
ACCEPTED (exact); (c) Second-order obstruction ideal (u + 3u'/5, v, v')^2, both Jordan sources and a varying exponent
included. Grade: ACCEPTED (exact, computer-assisted) (X81 REVIEW, verdict 4); (a) The regularized family passes through
k = 1 and carries X17's P2 mode there; the pitch variation is proportional to r^10 with nonzero dU; (1/sqrt(11), 1) is
one ODE orbit. Grade: ACCEPTED (verdict 5)"""
verdict_refs = ["swarm/X81/REVIEW.md#4. Spherical deformation", "swarm/X81/REVIEW.md#5. The k^2 = 1 endpoint"]
covers = """
the family and its mode, its endpoint at k = 1, no elliptic axis; at k^2 = 1/11 the tangent of dimension 9 and the
second-order statement"""
note = """
Check agent: own Lie-derivative equations (inside the ansatz the ODEs are forced); X79's referee engine vjet.py
(Cartesian, mod p) gives germ dimension 7 = 6 + 1 on pitch members (k0 = 1/2, 1/5, 2; three centres; both primes) and 6
on three controls; the lane's log-spherical rows equal the check agent's own rows up to nonzero factors; reruns
identical. These are V(B) (linear strain) statements: no nonsymmetric equilibrium is produced."""
files = ["swarm/X81/spherical_family.md", "swarm/X81/spherical_rigidity.md", "swarm/X81/sphere_exact.txt",
         "swarm/X81/sphere_jordan.txt", "swarm/X81/review/spherical/pitch_symbolic.py",
         "swarm/X81/review/spherical/pitch_vjet.txt", "swarm/X81/review/spherical/logsph_equations.py"]

[[evidence]]
level = "exact"
grade = "accepted in outline"
verdict = """
(d) All orders: every formal or jointly analytic one-parameter arc of (axisymmetric equilibrium with both profiles,
mode with exponent near 0 and first Killing sources) through the pair is the pitch family up to five gauge freedoms;
pressure never switches on. Local at the centre. Grade: accepted in outline (X81 REVIEW, verdict 4); (c) At P2 the
tangent is at most 14 with six profile coordinates; the conjugate weights (19 +- sqrt(697))/2 are obstructed at second
order; weights -4, -2 survive this cutoff. Grade: accepted in outline (verdict 5)"""
verdict_refs = ["swarm/X81/REVIEW.md#4. Spherical deformation", "swarm/X81/REVIEW.md#5. The k^2 = 1 endpoint"]
note = """
(d) read line by line by the check agent (injection of the tangent into nine coordinates by noncharacteristic Cauchy
uniqueness; dilation weights; induction on generalized eigenfunctions; Galois classes of the irreducible cubic); one
step is implicit in the lane (upper semicontinuity of the germ dimension rules out longer Jordan chains near the seed).
At P2 the quadratic terms come from one implementation; the -1 generalized eigenspace is untested. The brief writer's
first test ("X19 at k^2 = 1 is infinitesimally rigid") chose one mode from a three-dimensional quotient and must not be
cited (X81 REVIEW, verdict 5(b), Important 5)."""
files = ["swarm/X81/spherical_rigidity.md", "swarm/X81/spherical_family.md", "swarm/X81/p2_exact.txt",
         "swarm/X81/review/spherical/rerun_p2_exact.txt"]
+++
New exceptional symmetric data, outside class T and without nested tori around an elliptic axis (X81 REVIEW,
Important 4). Seeds it contains: [[4aa51ce0|Axisymmetric vacuum exception k^2 = 1/11: complete nonlinear rigidity
(X19)]] (vacuum, k constant), [[05e4f39e|Axisymmetric vacuum exception k^2 = 1 (chi = phi + arsinh(z/R)): rigidity
except one direction]], the P2 mode of [[906451f7|Exceptional symmetric vacuum data on U exist (X17)]]. Exactly one of
the four profile directions at k^2 = 1/11 integrates (X81 REVIEW, What it answers).
