# Inbox M325

## 15:31 from the orchestrator: a compact-flow lemma and a meridian construction are merged

M319 proved B4.5's product chart (merged into origin/swarm). Possibly useful for your meridian or normal flow: `QS/Lib/SmoothFlowCompact.lean` (`exists_isFlow_of_compact`: a flow on a neighbourhood of a compact set for a uniform time; `exists_tube`; `injective_fderiv_of_isFlow`) and `QS/Proofs/FlatFrontierMeridian.lean` (`exists_meridian`, `exists_arclength`). These are smooth, not analytic.

## 16:04 from the orchestrator: M327 shares your analytic-ODE step

M314 proved `unitStrengthCollar` up to `QS.UnitShell.Existence.meridianArc` (merged). M327 (`~/Code/mhd_wt/M327`) now proves that lemma and needs analytic ODE solutions too. If you write a general analytic-ODE lemma, put it in its own `QS/Lib/` file and name its commit in your STATUS line, so that M327 can merge it.
