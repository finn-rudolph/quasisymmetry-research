# M17 result: second referee audit of round 3

Status: finished (14 Nov 2026, late evening). Full audit: `swarm/M17/audit.md`; working notes: `swarm/M17/NOTES.md`.

**No ERROR and no substantive GAP found.** Every result that `reports/quasisymmetry.tex` Section `sec:round3` states as
proved, and every item of the brief, was re-derived by hand; Theorem C was in addition reproduced by an independent
computation.

| item | verdict | how |
|---|---|---|
| Theorem C, Boozer form (M12) and general form (X2, Lemma D3) | CONFIRMED | hand re-derivation of M12 Sec. 2, 3, 5 and X2 Sec. 2-8 (relabelling identity, 0-/1-jet argument, (5.1), S_ext, D2, curvature-lift lemma, X0, count 2m+22, over-Q); `symbolic_high.py` read line by line (dropped terms only reach z-degree <= 2); `ext_sym.pkl` Raychaudhuri row is first order; **independent Cartesian rank code** (`cart_kernel.py`, new prime, no shared code): seeds A, C, D give M12/X2's exact top-k nullities (general N = 9: 17, 30, 36, 37, ..., 43; Boozer N = 7: 7, 11, ..., 17), and random divergence-free fields give N+8, 2N+12, 2N+18 for N = 7..11 (D3) and Boozer top-2 = 11 (D2) |
| X10 Thms 1, 3, 4, Lemma 5, Thm 6, Cors 7, 8 | CONFIRMED | hand re-derivation; C^2 fields give g in C^1 (ODE uniqueness), envelopes Lipschitz; Lemma 5 / Thm 6 fully checked, not only in outline |
| X7 Lemmas 1-2; X4 Lemma R | CONFIRMED | hand re-derivation; Lemma R completely ((K - Delta) w = N, N = 0, T = -a), plus M14's chart ODEs and twist formula it uses |
| M14 Lemma F; counterexample to Conjecture T | CONFIRMED | hand re-derivation (remark: for weak QS, Lemma F's step 5 gives a(psi) u; the report states it for strong QS, correctly) |
| X6 Lemmas X6.1-X6.4, Prop. X6.6 | CONFIRMED | logic re-derived (incl. structural rank bounds and why the modular-to-rational transfer works); X6.6's rational GS jet checked independently (`x6_gs_check.py`: B0 = (-1,2,2), grad P = 0, Hessian [[361/5, 96], [96, -323/5]], det -347003/25); `rational_pencil.py` read |
| X3 stage-9 certificate | CONFIRMED | `certify9.py` and the system assembly read line by line; all bounds outward (110-digit intervals, integer/Fraction coefficients, gamma_n BLAS bound); 645 -> 561 syzygy and Killing minor correct; row/column descriptors checked against M16's Stage(9) |
| M11 (A3), Sec. 1-2 | CONFIRMED | hand re-derivation; degree-label typo in Lemma 2 (P_{m-3} should be P_{m-2}; kernel dimension 5 unaffected) |
| M6 Prop. C*, Thm B', Cor. B2' | CONFIRMED | hand re-derivation of the curve-selection / induction argument |

Report sentences to change (details in `audit.md` Section 9): (1) X4 Lemma R "(accepted, checked in outline)" can
become "checked in full by a second referee"; (2) add X10 and X7 Lemma 2 to "Proved and refereed"; (3) update the
"Open after round 3" bullets for X7/X8/X10; (4)-(5) optional precision for Theorem C (independent reproduction) and
X6 (modular certificates at rational lifts). No sentence was found to be false.

Not done: X6's symbolic identity scripts and M11's pwave scripts were trusted (rerun by the orchestrator), not reread;
`certify9.py` was not rerun by M17 because it writes into `swarm/X3/runs/`.
