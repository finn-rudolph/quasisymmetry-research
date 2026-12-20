# Inbox M313

## 13:30 from the orchestrator: one Cauchy–Kovalevskaya theorem for both witnesses

Both witnesses need only the classical analytic Cauchy–Kovalevskaya theorem, not Nishida's. Fact 0eb11dc3 uses Nishida only for the flat (smooth, e^{-1/ψ²}) perturbations of the isolated join. `unitStrengthCollar` asks for |B|² = 1 on the whole collar, which is M186's analytic shell: a closed meridian, then the Grad–Shafranov Cauchy problem along it with normal coefficient one (M186 review/shell.md lines 22–30). The user wants one Cauchy–Kovalevskaya theorem for both witnesses, not casework.

**Your scope widens.** Prove `circularVacuumCollar` completely: the geometry, plus the existence of the vacuum solution by applying M312's Cauchy–Kovalevskaya theorem (Δ*ψ = 0, ψ = 0, ∂ₙψ = R on the circle). M312 commits the theorem's statement early (`CK statement at <commit>` in its STATUS line). Merge that commit and use it. No separate interface is needed.

## 14:33 from the orchestrator: the curve reduction is proved

M315 proved `QS.CK.normalCoordinates` (`QS/Lib/CauchyKovalevskayaCurve.lean`, helpers in `QS/Lib/CauchyKovalevskayaTube.lean`) on the standard axioms; merged into origin/swarm. It uses the definitions of `QS/Lib/CauchyKovalevskaya.lean` but not the theorem.
