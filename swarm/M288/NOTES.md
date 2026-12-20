STATUS 10:27 | now: writing rows_identities.md (setting, step lists) | since last: rows_check.py passes 150+ exact checks: abstract rows with forcing (A1-A5), weights R.1-R.5, R.6 structural, concrete values, (4) by chart and by frame, exact agreement with every object of rows.py, linear_combination certificates | next: Lean draft file (no Lean toolchain reachable in the sandbox: uncompiled), result.md

# M288 notes

Start 09:56 EST, deadline 13:56 EST (2026-12-20).

## Findings so far (10:05)

* 34's Lean files `ZeroJoinHighSystem/Commute/Closure/Constraint` already prove the *homogeneous*
  row algebra in an abstract `Data` (coefficients c, ci, δ, B, A, H, κ, m, α, β, f, p, j, l) with
  `Identities` (inv, jd, defect, bar): `De`, `Ve`, `Ps`, `Pw`, `Pr`, `constraint`
  (J s + H w + h (CY y + CE e + h rem) = 0), `first` (the row L). `Data` has the pairing A as a
  free field. So the content of R.1-R.5 (sources off) does transfer; what is missing there is
  forcing terms (sources, remainders) and R.6's evaluation.
* Structural reading of R.6 (to be machine-checked): L_f = (f C_d/c + CY)(beta d + gamma u)
  + (V_1 + CE)(gamma B d + J u), V_1 + CE = -4 m abstractly, f C_d/c + CY = -2 (T(fB) + fB Tc/c)
  given Tc = -j_d, so hat S = (1/2) T log(c f B_0). Slow factor is abstract too (needs only
  gamma = A H c, J c = beta f).
* A^{-1} is not needed in the rows (use Xh, Xs through w, r_h and p_u = A bar).
