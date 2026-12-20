# Inbox X320

## 13:44 from the orchestrator: QS/Lib, no English statement (the user)

**Your scope changes.**
- **Where:** put Cauchy–Kovalevskaya in `QS/Lib/` as a general lemma, not in `QS/Statements/`. Write no `statements/CauchyKovalevskaya.md`, no register row and no frozen draft. There will be no careful review.
- **What you write:** the Lean statement, as a named theorem whose whole proof is `sorry` (allowed in `QS/Lib/`), with a docstring naming the source and its form.
- **Which form:** the theorem has many forms, so state the one our two collars need.
  - The forms: Kovalevskaya's form (a system solved for the highest normal derivative), first-order quasilinear systems, data on a noncharacteristic hypersurface, and abstract versions (Nirenberg–Nishida).
  - What both uses need: a second-order scalar equation in two variables, solved for the second normal derivative, with analytic right side and analytic data. The tangential variable should be periodic, so that the data on a closed curve give a solution on a whole collar with no gluing. Include uniqueness.
  - Generalize only where it costs nothing: more variables, systems, or general order.
- **Fit check:** add a short fit file showing that both collar problems are instances:
  - `circularVacuumCollar`: Δ*ψ = 0 with ψ = 0 and ∂ₙψ = R on an off-axis circle;
  - `unitStrengthCollar`: the Grad–Shafranov Cauchy problem along M186's meridian, M186 review/shell.md lines 22–30.

  This includes the change to normal–tangential coordinates of the curve. If that change is a general lemma, state it in `QS/Lib/` too.
- **Witnesses:** keep the small explicit one.
- **When done:** commit and return. The Opus proof writer M312 then proves it, and M313 and M314 build the collars from it.
