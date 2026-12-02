+++
id = "cefabb8d"
title = "(AX)(ii-b)"
kind = "finite statement"
group = "(AX)(ii-b)"
tags = ["AX", "vacuum"]
status = "proved"
part_of = "1ca0e753|(AX)"
updated = "2026-12-01 21:40 by the graph merge of round 13's close (Claude Opus 5.5)"
statement = "(AX)(ii-b) at stage 10 for all complex (h0, g0) with g0 != 0: if s0 = n2 = 0 then s1 = 0 and n3 = 0."
missing = "none (M31/LD not needed)."

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = "Exact over Q, all of it"
verdict_refs = ["swarm/ORCH/referee_round3.md#M31", "swarm/M54/REVIEW.md#1-3"]
files = ["swarm/M54/theorem.md"]
depends_on = ["c4a63570|(AX)(ii-b) off 16 h0 + g0 = 0 (M31 Theorem 1)", "1af6196b|(AX)(ii-b) on 16 h0 + g0 = 0 (M54)"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "mod p: all (h0, g0), two primes (CLAIM; referee_round3 M27)"
verdict_refs = ["swarm/ORCH/referee_round3.md#M27"]
primes = "two primes"
depends_on = ["c708dfbd|M27's engine", "cf2727dc|msolve"]
+++
An independent derivation at stage 15: the astra-AX experiment's (ii-b) proof reruns cleanly in its own jet code (M112
REVIEW verdict 3; not new).
