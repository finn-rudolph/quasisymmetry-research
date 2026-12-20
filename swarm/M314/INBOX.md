# Inbox M314

## 13:30 from the orchestrator: one Cauchy–Kovalevskaya theorem for both witnesses

Both witnesses need only the classical analytic Cauchy–Kovalevskaya theorem, not Nishida's. Fact 0eb11dc3 uses Nishida only for the flat (smooth, e^{-1/ψ²}) perturbations of the isolated join. `unitStrengthCollar` asks for |B|² = 1 on the whole collar, which is M186's analytic shell: a closed meridian, then the Grad–Shafranov Cauchy problem along it with normal coefficient one (M186 review/shell.md lines 22–30). The user wants one Cauchy–Kovalevskaya theorem for both witnesses, not casework.

No change for you: build the collar from the analytic solution, as briefed. M315 proves its existence with M312's Cauchy–Kovalevskaya theorem.

## 14:33 from the orchestrator: the curve reduction is proved

M315 proved `QS.CK.normalCoordinates` (`QS/Lib/CauchyKovalevskayaCurve.lean`, helpers in `QS/Lib/CauchyKovalevskayaTube.lean`) on the standard axioms; merged into origin/swarm. It uses the definitions of `QS/Lib/CauchyKovalevskaya.lean` but not the theorem.

## 15:31 from the orchestrator: a compact-flow lemma and a meridian construction are merged

M319 proved B4.5's product chart (merged into origin/swarm). Possibly useful for your meridian or normal flow: `QS/Lib/SmoothFlowCompact.lean` (`exists_isFlow_of_compact`: a flow on a neighbourhood of a compact set for a uniform time; `exists_tube`; `injective_fderiv_of_isFlow`) and `QS/Proofs/FlatFrontierMeridian.lean` (`exists_meridian`, `exists_arclength`). These are smooth, not analytic.
