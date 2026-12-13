+++
id = "2a76debd"
title = "qslib.singular"
kind = "tool"
group = "Checkers"
tags = ["tool", "GB", "cert"]
status = "proved"
updated = "2026-12-13 08:57 by the graph merge of round 22 (Codex)"
statement = """
qslib.singular (`qslib/singular.py`, lane M90): a fail-closed runner for Singular and a Groebner-basis check. `run`
sets no address-space limit, kills the process group at the timeout or above an RSS limit, and reports a run as ok
only if Singular exits with status 0 unkilled, prints the end marker the runner appends as its last line, prints no
line starting with `?` and no fatal text, and every value emitted with `emit` is complete and printed once.
`check_basis(G, F)` reports, computed by Singular for the given monomial order over Q, F_p or the field Q(params) /
F_p(params): whether G is a Groebner basis of the ideal (G) (the leading ideals of G and std(G) agree), whether F lies
in (G), and whether G lies in (F).
"""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
P1 `qslib.singular` (`run`, `emit`, `ring`, `poly`, `ideal`, `from_msolve_input`, `check_basis`,
`singular_version`, CLI). ACCEPTED (exact, as a tool; one engine, Singular), after the referee's fixes; as delivered
it had an error that silently falsifies a check (Errors 1). (M90 REVIEW, verdict 1)"""
verdict_refs = ["swarm/M90/REVIEW.md#1", "swarm/M90/REVIEW.md#Errors 1"]
engines = "Singular 4.4.1"
note = """
Code read line by line; 48 tests (fault injection for every fail-closed condition; check_basis against msolve's
bases at 65521, 32003 and over Q, a non-basis, a missing generator, over Q(t)); the referee's probes in
swarm/M90/review/. With params the check is over the field Q(params): generic in the parameters, silent at special
values. Not caught by run: Singular warnings hidden by --no-warn (an invalid characteristic in a hand-written ring
line; reduce modulo an ideal without the standard-basis attribute; REVIEW Errors 3). One engine: a decisive check
keeps its mathematics in the referee's own code (K40)."""
files = ["qslib/singular.py", "qslib/tests/test_singular.py", "swarm/M90/review/ref_log.txt",
         "swarm/M90/REVIEW.md (verdict 1, Errors 1 and 3)"]
depends_on = ["8940ea6a|Singular"]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
ACCEPTED diagnostic ... On this workstation's Singular 4.4.1, for ideals, `sat(I,J)` returns an ideal. Its first
index selects one generator. In `sat_with_exp(I,J)` the first component is the ideal. (X152 REVIEW, Actual
equilibrium and incidental claims)"""
verdict_refs = ["swarm/X152/REVIEW.md#Verdicts"]
covers = "Saturation return types on the installed Singular 4.4.1 only."
note = """
The transcript includes a two-generator test. No conclusion about other installations or any unexamined historical
certificate."""
files = ["swarm/X152/satcheck.py", "swarm/X152/satcheck.txt"]
depends_on = ["8940ea6a|Singular"]
+++
The runner for running and parsing Singular, shared by lanes and referees (the user); usage and pitfalls:
`qslib/README.md`, "Usage: `qslib.singular`"; K31, K40.
