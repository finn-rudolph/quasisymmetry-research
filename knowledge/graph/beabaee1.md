+++
id = "beabaee1"
title = "Class T: strict invariant shear at a non-round Hessian (X81 open question 1)"
kind = "open question"
group = "Q6 exceptional data"
tags = ["sym", "MHS"]
status = "open"
part_of = "cb872ec6|Q6 for tokamaks: does a member of class T carry an actual analytic non-Killing V(B) germ? (X79)"
updated = "2026-12-05 21:35 by the graph merge of round 16 (Claude Opus 5.5)"
statement = """
(X81 REVIEW, open question 1.) Strict invariant shear at a non-round Hessian in class T: by X26 Theorem A such a mode
forces an up-down symmetric flux and a diagonal axis Hessian; non-round means ell != 1. Do the necessary equations
(sixteen hodograph rows through flux degree 15, six lower inputs, ell, g) have a solution with ell > 0, ell != 1, g >
0, V0 != 0? It is the only sector left on up-down symmetric members, and the same question on all of T."""
missing = """
Three msolve runs gave no answer (X79 SHU1/2 at 348 GB, X81 HSH1/2 at 344 GB, HXL1 at 1.28 TB); no more runs of that
input (X81 REVIEW, Important 3). Route: reduce the higher hodograph obstructions in the four-generator module 1, X, X^2,
Y over (b1, V0, b2, S1, ell, g) (X81 shear_conics.md), measure on the workstation, then size a cluster job (X81 REVIEW,
Next steps 1)."""
+++
What is known: at every Hessian the candidates are finite over two lower coordinates, at most four (V1, C2/g) over
fixed (b1, V0, b2, S1) ([[54fb1e1b|Angular sectors in class T, every member: generic exclusion, Jordan at +-i,
invariant-shear fibres (X81)]] (c)); at round Hessians excluded at two primes ([[2492410d|Up-down symmetric members of
class T: every angular sector but non-round strict invariant shear excluded (X81)]] (d)).
