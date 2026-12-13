# Round 22 close · Review of the record and graph

13 December 2026 · Codex, record referee

**ACCEPTED in the stated smooth angular filling.** The answer to Question 1 includes constant pressure,
and a single rotation group preserves the field and all the specified tori. No claim or grade in the
record needs a downgrade. The implication uses exact computer algebra. Neither vacuum non-ellipticity
(N) nor the vacuum shell theorem is an input.

## Corrections for the drafter

Line numbers refer to `rounds/R22/RESULTS.md` as submitted, SHA-256
`4f6367e45e3d859b7f1e92ad9dbaf3bc678613b05e1c940ca3bfa76f9575ef5b`.
These changes point to the specific proofs and clarify where the order matters.

1. **Line 31.** Use “[S6](strategy/strategy.tex#L732) and [Q5](strategy/REVIEW.md#L30) extend the”.
   The original S6 link lands on the initial pressure hypotheses. The extension is in Appendix C.
2. **Lines 45–46.** Use “A definite Hessian gives a [smooth Boozer disk](../../swarm/X162/geometry.md#L124).
   The [radial coefficient](../../swarm/X162/disk.md#L21) of the magnetic one-form can contain extra modes
   transported”. Keep the continuation on line 47. The disk construction and the coefficient equations
   are in different files.
3. **Lines 48–49.** After “reaching the core.” use “On this disk the mean force equation, Riccati equation
   and ten compatibility conditions through level six (P6) suffice. P6 tests fifth physical order.”
   See [X162 link 5](../../swarm/X162/REVIEW.md#verdicts) and [X164's level convention](../../swarm/X164/REVIEW.md#L24).
4. **Lines 56–59.** Use “A linear term requires integer $w$. At P6 X152 and
   [X160](../../swarm/X160/REVIEW.md) make the axial data algebraic over two independent variables,
   curvature and $e^{i|w|\varphi_B}$. At a curvature pole with the phase free,
   [X161](../../swarm/X161/REVIEW.md#L430) tests four equations already present at P5.” Keep the last coefficient on lines 59–61.
   The [P5 argument](../../swarm/X164/REVIEW.md#L73) still needs the separate treatment of algebraic
   dependence between curvature and phase. The original P6 proof uses X152 R to exclude that case.

## Checks on the record

All 37 local links in the submitted record resolve. The 54 links in `LANES.md` and 21 in
`OPEN_QUESTIONS.md` also resolve. All 68 X162 manifest hashes match their Git blobs at `783b764`.
The only later differences in that manifest are the S6 source, questions and theorem summary.

| Lines | Checks |
|---|---|
| 3–27 | X162 links 1–13 and X164 filling verdicts 1–6 cover smooth nested regular magnetic tori, a nonvanishing field, strength varying on each leaf and the joint Boozer convention. X162 link 1 gives the common frequency line. X164 derives the force-free multiplier profile even on rational bands. |
| 31–43 | Q5 §§1–3 and the X162 independent checks cover the core. The trace at [S6 line 908](strategy/strategy.tex#L908) has the factor $-24/A_0$. X156 uses both subtracted means. The multiplier at [S6 line 945](strategy/strategy.tex#L945) has a smooth representative even when the primitive is flat. X157 uses the actual strength slice in the binormal case. |
| 45–61 | X151 and X153 share local row calculations without assuming one another's conclusions. The X151 quartic test keeps both harmonics. X152 V and X159 allow the later pairs. X160 bounds dimension at P5. X161 and X162 give the final $31A^2/30$ comparison at the last resonance with the second coefficients free. |
| 63–77 | X154 separates all-order agreement from actual equality on a tube. Q5 §5 and X155 include arbitrary pairing zeros. X164's four moving P5 geometries at zero pressure slope have nonzero second derivative and displacement exceeding $0.425m$ after $m$ periods. M178 and X158 distinguish intrinsic repetition from spatial return. |
| 81–99 | X164's [vacuum checks](../../swarm/X164/REVIEW.md#L66) give both endings from a smooth vacuum field and a $C^1$ witness. The particular P5 ending uses $I_2=0$ and closure. No Lean files changed relative to R21. The R20 kernel proof is separate and R22 JOBS records no outcome yet for 32790516. R21 settles vacuum shells. The general shell question and skipped isodynamic levels remain outside the filling theorem. |

## Graph checks and corrections made

Relative to `8e95003173e555ac499205dc2ec18cb3103c8931`, the submitted graph has 54 new facts
(45 proved and 9 open), 24 edited facts and a revised layout. I checked the untracked files too.
Each new ID occurs once in its layout group. I compared statements, scopes, evidence and quoted grades
with M178, M179, X151–X162, X164 and Q5. X163 had no research launch. All evidence and verdict paths
resolve to tracked files or directories containing tracked files.

The tree of `9bf982ee` including its root contains 34 non-tool facts. Each has whole-statement ACCEPTED
evidence. Neither the older vacuum proofs nor X164's P5 sharpening occurs in the tree. Withdrawing
`2f15dd88` in a dry run removes no status or level. Both new routes to (N) carry the exact level through
their finite inputs. The angular goal, rank-one result and physical tests also have the exact cap.
The partial entries retain their wider questions, including unrestricted complex P6 and general flat tubes.
M179's two scale corrections and degree-eight pivot are recorded in `d3bf4be9`. The varying-$T$ census
retains its CLAIM grade, and Q5's stationary-slope argument uses its independent exact affine check.

I changed notes and evidence pointers only. No frozen statement, ID, status or grade changed.

| Fact | Correction and source |
|---|---|
| 2f15dd88, da2ce361 | Qualified the older two-condition closure comments. With unrestricted periodic cell variations at fixed length the rank at closure is six for identity cell motion and two otherwise. M178 verdict 7. The second file is the one additional edited fact. |
| b29712d1 | Made the mean force equation explicit, including the variable-transform derivative convention. X162 disk (1), link 5. |
| b2332274 | Clarified that the local quartic test retains free transform jets. X151 §6 and X162 link 6. |
| dca0c785, ad58b373 | Distinguished X158's local oscillator test, which does not require a rational period, from the plateau condition for an actual filling. X158 Scope, T and S. |
| a2b23219 | Made the absence of degree-one transport explicit for the P4 H1 test. X158 W+ and H1. |
| dd58d814 | Spelled out the conjugate Laurent pair on the common phase and linked the P4 pilot. X161 theorem lines 16–25 and verdicts. |
| cba99382 | Identified the P5 subarguments from X152 and X159 and their source files. X164's order audit replaces the P6 premise before the quadratic test. |

`swarm/sw facts check` passed with 718 facts and zero errors. The two warnings about dependencies of
`b5a0c4ca` and `dc6ef8d6` on superseded `eb941ee0` predate R22.

## Other summaries

`OPEN_QUESTIONS.md` lines 25–29 give the correct answer and scope. `statements/KNOWN_THEOREMS.md`
now includes the mean force equation at lines 155–156. Its cited IDs, pressure hypotheses, continuation
conditions, exact levels and separation of the interior-shell question agree with the reviews.
