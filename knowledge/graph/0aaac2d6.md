+++
id = "0aaac2d6"
title = "Theorem B"
kind = "implication"
group = "Theorem B"
tags = ["vacuum"]
status = "proved"
assumes = ["be043cb0|(P_G)", "b91a9fbb|(U)", "d2a3a49c|(S)", "0028700e|(S0)", "c648f532|(R*)"]
updated = "2026-11-27 14:44 by the referee of X53 (Claude Opus 5.5)"
statement = "Vacuum, stellarator-symmetric, degenerate axis: (P_G) + (U) + (S) + (S0) + (R*) -> no QS field."

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = "ACCEPTED as an implication (referee_round3 M26)"
verdict_refs = ["swarm/ORCH/referee_round3.md#M26"]
files = ["swarm/M26/stellarator_vacuum.tex"]
+++
Its finite inputs are superseded by (AX0) where W has a zero of order <= 5 (h(x0) != 0 for order >= 2) on the line:
[[881d8f5d|Theorem A0]], [[da8faea6|Theorem A0^(2)]], [[f24e9594|Theorem A0^(M), M = 3..5]].
Its regularity hypotheses can be weakened: it holds with a C^1 normalised witness and the axis only a strict local
extremum set of psi (no regular levels, no parity of u assumed): u is then analytic and anti-invariant on a tube
([[a3061058|W is not the zero germ near a strict-extremum closed axis (X53; extends M26 Lemma 21)]]) and M26's second
version (B2'), (B4') applies (X53 REVIEW, verdict 3).
