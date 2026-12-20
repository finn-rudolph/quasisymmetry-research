STATUS 13:43 | now: try rule 4 (modes_of) until about 14:55, then wrap up | since last: B-B_* item, rule 3 and rule 6 proved, all axiom-clean | next: rule 4 by integration by parts in the azimuth, then result.md
Plan: main file `lean-pressure/QS/Proofs/FlatFrontierEstimates.lean` assembles the 8 conjuncts from lemmas in
`QS/Proofs/FlatFrontierEstimatesRules.lean` (generic closure rules, need only 0 ≤ F and F ≤ 1 on short slabs).
INBOX.md: absent at every check so far.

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
- Open (named sorry in FlatFrontierEstimates.lean): modes_of (rule 4). Inherited: QS.TranslationDefect.proof.
