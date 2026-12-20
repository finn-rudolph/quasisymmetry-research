STATUS 14:04 | now: done, result.md written | since last: rules 4 and 6 proved; C has no own sorry, only the inherited QS.TranslationDefect.proof (M303) | next: none (lane finished)
Plan: main file `lean-pressure/QS/Proofs/FlatFrontierEstimates.lean` assembles the 8 conjuncts from the part modules
listed in `swarm/M307/result.md`. Axiom check: `swarm/sw lean-pressure M307 lake lean scratch/M307.lean`
(gitignored scratch file importing all parts and printing axioms of the roots).
INBOX.md: absent at every check.

Log
- C.1 Chart.lean, C.2 Interpolate.lean (bootstrap interpolation), C.3 σ/h Physical.lean, C.3 Ψ-ψ Mean.lean.
- C.5 Rotating.lean: B4.5 route; the second-order Taylor step uses a Lipschitz constant of Dv on the
  compact thickening instead of sup |D²v| (nested operator norms hit non-exposed instances).
- C.3 B-B_* Star.lean: interpolation (bound_one_of_order) plus a pointwise Lipschitz estimate on the
  compact core; no rule 3.
- Rule 3 Substitution.lean: interpolation for uniform families (bound_of_family, FGood/FBound in
  Interpolate.lean), Faa di Bruno, mean values in u. Needs a valid collar (rapid F).
- Rule 6 Displaced.lean: same pattern; |f(χ+Δ) - f(χ)| ≤ (|Df(χ)| + C|Δ|)|Δ|, |Df(χ)| from the
  chart derivative and the bounded inverse chart; displaced points stay in W by a cthickening margin.
- Rule 4 Modes.lean: a integrations by parts in the azimuth; edge r = 0 by finite orders + tube lemma
  (smoothness) and continuity from r > 0 (bounds).
- Open: none of our own. Inherited: QS.TranslationDefect.proof (σ and h items of C.3).
