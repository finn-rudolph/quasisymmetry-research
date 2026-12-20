# Lean statement lane X320 · the Cauchy–Kovalevskaya theorem

**Rules:** `rules/lean/STATEMENT_LANE.md`.

**Statements:**
- `QS.CauchyKovalevskaya`, in `QS/Statements/CauchyKovalevskaya.lean`, careful.
  - **What it states:** the analytic Cauchy–Kovalevskaya theorem with uniqueness, in the generality of the standard
    theorem, for real-analytic first-order systems in standard form with analytic Cauchy data.
  - **Sources:** a standard text, such as Folland, *Introduction to PDE* (2nd ed.), §1.D, or Evans, *PDE*, §4.6.3.
    Name the source you follow, with its exact form.
  - **Companions:** add the reduction of higher-order equations and of a noncharacteristic analytic hypersurface to
    the standard form as companion statements, if the uses below need them.
- **The uses it must fit:** the two open witness collars of B4.
  - `circularVacuumCollar`: Δ*ψ = 0 with ψ = 0 and ∂ₙψ = R on an off-axis circle.
  - `unitStrengthCollar`: the Grad–Shafranov Cauchy problem along M186's closed meridian.
  - Sources for these: [X317 REVIEW](../X317/REVIEW.md) §4, [M186 review/shell.md](../M186/review/shell.md)
    lines 22–30, and [M308 result](../M308/result.md), "Why the two collar lemmas stay open".
  - The data lie on a closed curve. State what gives a solution on a neighbourhood of a compact noncharacteristic
    curve or hypersurface (local existence, uniqueness and gluing), or say why the local form suffices.
  - Check in English, or with a small fit file, that both collar problems are instances.

**Decisions already taken:**
- The user wants one general theorem rather than special cases.
- Use Mathlib's notions of analyticity (`AnalyticAt`, `AnalyticOnNhd`, ...).
- Frozen files stay unchanged (`lean-pressure/STATEMENTS.md`). `native_decide` stays forbidden.
- No local clean build: build only your own targets from the cache. Lane X315 works on 13 and 20, so leave those
  alone.
- After the freeze, a proof writer proves it (M312, paused until then). M313 and M314 build the two collars from it.

**Small proofs:** witnesses, for instance an explicit Cauchy problem such as ∂ₜu = ∂ₓu with analytic data.

**Setup:** cores 12-13 (shared), memory 4 GB, worktree `~/Code/mhd_wt/X320`, time limit 3 h from the start in
`rounds/R25/LANES.md`.
