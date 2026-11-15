# M17: second referee for the round-3 theorems

Claude lane. Protocol: `swarm/README.md` (all sections), ID M17, cores 12-13 (`swarm/sw run M17 ...`).

## Why

`reports/quasisymmetry.tex` Section `sec:round3` now states several round-3 results as proved. The orchestrator
refereed them (`swarm/ORCH/referee_round3.md`), but several were "checked in outline" or rest on symbolic or
modular certificates whose implementation was only partly inspected. Before these results are relied on, an
independent careful reader should try hard to break them. A found error is a result.

## Items, in priority order (for each: read the proof, re-derive the key steps independently by hand, inspect the
## certificate scripts for whether they compute what the text claims, rerun them, and try to construct a
## counterexample to every step that looks too strong)

1. **Theorem C, general form (X2, `swarm/X2/theorem.md`)** and its base, **M12 `swarm/M12/theorem.md` Sections 1-5**.
   Focus: the curvature-lift lemma (X2 Sec. 3); whether `swarm/X2/symbolic_high.py` really implements the allowedness
   constraints at the stated degrees with the true 2-jet of B and drops only terms of z-degree <= 2 (X2 Sec. 5); the
   count (Sec. 6); the over-Q argument (Sec. 7); whether "kernel of M_N(J) contains Rel(J)" and the 0-jet/1-jet
   argument of M12 Sec. 2 are airtight; the identification of the matrix rows with the stated equations (`m12lib.py`).
2. **X10 (`swarm/X10/theorem.md`)**: Theorem 1 (rank one forces common extrema), Theorem 3 (axis case), Theorem 4
   (vacuum), Lemma 5 / Theorem 6 (accepted only in outline), Corollary 8. Are the regularity assumptions enough
   (C^1 of g for ODE uniqueness, Lipschitz envelopes), and is "G = g(F) locally where dF != 0" justified?
3. **X7 Lemmas 1-2 (`swarm/X7/theorem.md`)** and **X4 Lemma R (`swarm/X4/force_balance.md`; accepted in outline)**.
4. **M14 Lemma F (`swarm/M14/lemma_tori.md`)** and the counterexample to Conjecture T (`counterexample.md`).
5. **X6 Lemmas X6.1-X6.4 and Proposition X6.6 (`swarm/X6/theorem.md`)**, including the modular-to-rational transfer
   via structural rank bounds (accepted in outline).
6. **X3's stage-9 certificate (`swarm/X3/stage9_certificate.md`, `certify9.py`)**: are all bounds outward (interval
   evaluation of f and Df at the centre, the IEEE matrix-product error bound, the Hessian bound), is the 645 -> 561
   row reduction right, does the Killing minor test what is claimed?
7. If time remains: M11's (A3) proof (`swarm/M11/theorem.md` Sections 1-2), M6's Theorem B' (`swarm/M6/theorem.md`).

The new tools are available (bulletin TOOL lines): python-flint (exact mod p / Q / Arb), Singular, msolve,
HomotopyContinuation.jl. Use sympy or Singular for independent symbolic re-derivations where a script is the proof.

## Output

`swarm/M17/audit.md`: per item, a verdict (CONFIRMED / GAP: precise description and whether it is fixable / ERROR:
counterexample or wrong step), what you re-derived, what you reran. Post a bulletin line for every GAP or ERROR as
soon as you find it (tag DEAD for an error, CLAIM for a gap). At the end, list the sentences of
`reports/quasisymmetry.tex` Section `sec:round3` that need changing (do not edit `reports/`). `swarm/M17/NOTES.md`
as usual; `swarm/M17/result.md` at the end.
