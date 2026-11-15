# Residual homotopy: interpretation and safeguards

The direct S5 continuations at K16 did not reach a zero. The residual
homotopy is a separate numerical search, starting from the certified K15
center padded to K16. Let F be the complete K16 planar residual map and
let b be its value at that padded point. The auxiliary problems are

    F(x) = (1 - tau) b,    0 <= tau <= 1.

Only tau = 1 imposes the original equations. Small auxiliary residuals
at tau < 1 are not S5 solutions and do not improve the highest established
Taylor degree. The path is a search device, not a continuation theorem:
rank choices, step sizes, line searches, and parameter guards are numerical.

`solve_homotopy.py` records both `rawmax = max(abs(F))` and
`objective_rawmax = max(abs(F-rhs))`. Every status is prefixed `auxiliary_`
when the supplied right-hand side is nonzero. The affine order4 projection
uses the same right-hand side. An independent Decimal evaluation must pass
before any corrector is labelled converged. `check_homotopy.py` checks the
nonzero-target projection, auxiliary status, and true-zero status separately.

The driver increases tau after an accepted corrector and halves its step
after a failed corrector. It keeps the last accepted point, not a failed
trial, as the next initial point. It saves each exact finite-decimal target
and candidate, plus a summary identifying the last accepted tau. If tau = 1
is reached, the ordinary physical solver refines that candidate at higher
precision. Independent general-tower evaluation and an interval certificate
are still separate tasks.

A stalled or terminated path would establish neither nonexistence nor a
positive residual floor. A partial path with nonzero physical residual
must be reported plainly as such.
