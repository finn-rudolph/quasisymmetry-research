+++
id = "3e52eddd"
title = "Near-circle mode-2 variations obstructed at second order, all eta (X30, X35)"
kind = "finite statement"
group = "Near-axis (round 3)"
tags = ["near-axis", "sym", "cert"]
status = "partial"
part_of = "4b1dee36|Q8. Near-axis closed non-planar curves at third order"
updated = "2026-12-01 22:18 by the record's referee of round 13's close (Claude Opus 5.5)"
statement = """
The statement of [[549701ca|Near-circle mode-2 variations obstructed at second order, eta = +-1 (X28, X30)]] for
every real eta nu != 0: no non-zero mode-2 first variation of the unit circular stellarator-symmetric base passes
second order in the axis amplitude (particular beta branch)."""
missing = "A Q certificate for the generic set (X35's toric form)."

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Pure-torsion first variations of modes 2, 3, 4 obstructed for every eta nu != 0: ACCEPTED; Mode 2, non-zero
curvature: the divisors D1 = 2y-1-w, D2 = 2y-2-w, D3 = y-1-w, Z = x(y-1)(3y-2w) - y and E = y-1-3w (including the
pressure degree drop L = 0) are excluded: ACCEPTED (referee_round3 X30, restarted)"""
verdict_refs = ["swarm/ORCH/referee_round3.md#X30"]
covers = "pure-torsion mode-2 variations, and the divisors D1, D2, D3, Z, E of the mode-2 non-zero-curvature chart"
files = ["swarm/X30/result.md", "swarm/X30/resume_modes_torsion_theorem.md", "swarm/X30/resume_d2_proof.md"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
CLAIM (exact mod p at two primes, two equivalent formulations): with X30's exact exclusions of D1, D2, D3, Z, E and
the eta = +-1 theorem, no non-zero mode-2 first variation of a circular stellarator-symmetric base passes second
order in the axis amplitude, for any eta nu != 0 (particular beta branch) (referee_round3, Cluster addendum to X30);
the generic part of the all-eta mode-2 statement is a CLAIM (two primes, two equivalent formulations, char-0
msolve); a Q certificate is still missing (Cluster addendum to X30 / X35)"""
verdict_refs = ["swarm/ORCH/referee_round3.md#Cluster addendum to X30"]
covers = "the generic set x y D1 D2 D3 Z E != 0, y != 1"
primes = "32003, 65521"
engines = "msolve (X30's generic system and X35's toric form)"
note = """
X35's toric model is isomorphic over Q to X30's saturated generic ideal (ACCEPTED, referee_round3 X35), so a Q
certificate for it settles the generic set; exact-Q liftstd timed out at 3 h."""
files = ["swarm/X35/result.md", "swarm/X35/toric_equivalence.md"]
depends_on = ["cf2727dc|msolve"]
+++
Pure-torsion first variations of modes 3 and 4 are obstructed for every eta nu != 0 too (ACCEPTED, referee_round3 X30,
restarted). Modes 3 and 4 at eta = +-1 (full non-zero-curvature chart cover): unit at 32003 and 65521, CLAIM
(referee_round3 X30, restarted). Open: mixed or infinite Fourier support, resonant beta branches, asymmetric bases,
sigma0 != 0. The second part of [[4b1dee36|Q8. Near-axis closed non-planar curves at third order]].
