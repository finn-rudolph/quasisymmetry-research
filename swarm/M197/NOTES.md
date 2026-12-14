STATUS 05:17 | now: done, result.md final, check.sh PASS on aaeabc0 | since last: no optimal dual makes L block triangular (needs X155's change of variables); comparator --paranoid PASS all six kernels for direct (148 s, 2.37 GB) and truncated (62 s, 2.47 GB), wrong-sign rejected, export replay PASS (113 s), per-part kernel table incl. truncated, module/profile benches redone; home paths removed from replay logs | next: none (final check.sh + sync)

# M197 notes

Lane: exact eight-row determinant of X155 check_det.py at one jet, direct vs factored, in lean-pressure/.

Case ('ordinary',0,3,2,-1) at x=0, theta=0 (A=0 join with A'=3, pressure -1). Data: gen/angular_eight.py
(imports swarm/X155/check_det.py unchanged; copies full_rows up to (C_0, M) and checks it reproduces it)
-> QS/Data/AngularEight{Data,Minors,Jets}.lean.

Lean (lean-pressure/QS/Lib): AngularEightPoly (IPoly, evalI, detI + evalI_detI), AngularEightMinors (memo
table tableOk + det_eq_of_tableOk), AngularEightJets (rowRec, stepOk + step_sound), AngularEightInput
(rowMatrix, fastFactor, slowFactor, EightRowCheck, IsInputJet, angularPoly, EightRowCheckFromInput),
AngularEightDirect (det_rowMatrix), AngularEightFactored (eightRowCheck), AngularEightLink
(eightRowCheck_fromInput). Tests: QS/Tests/AngularEightNegative.

Measurements so far (cores 8-11, 4 GB cgroup, warm Mathlib):
- detI 8 (plain Laplace, ~110k poly products) by decide +kernel: killed at 4 GB after 29 s (censored).
- tableOk (255 minors, 1024 products): module build 10-11 s, peak 2.29 GB (lake process tree).
- sympy Berkowitz control: did not finish in 10 min (censored); replaced by DomainMatrix (seconds).

04:40-04:48 truncated route and hints:
- AngularEightWeights: natDegree_det_le_of_weights, coeff_det_of_weights (general CommRing). Applying them
  directly to rowMatrix at Fin 8 hit max recursion (elaborator) / deep recursion (kernel): instance path
  Rat.semiring vs CommSemiring.toSemiring (CommRing.toCommSemiring Rat.commRing) made both unfold det over
  8! permutations. Fix: specialise to Q[X] at generic Fin m first (_rat lemmas in Truncated).
- Lookup experiments (kernel): 1024 numFun accesses 0.2-0.3 s; 1024 leadFun 0.7 s; all find? sub-minor
  lookups of the lead table 3.8-3.9 s; same with a hand-written Nat.beq list equality 6.7 s (slower);
  positional getElem? lookups 0.16-0.28 s. -> tableOkH with untrusted hints.
- tableOk_rows (hinted) kernel 7.59 s, module 8.2 s, lake lean peak RSS 2.15 GB; tableOk_lead 1.34 s.

05:05-05:15 block structure of L (gen/lead_blocks.py, gen/block_weights.py): with r,c above, C_0..C_2 lead
only in slow columns, C_3, C_4 in both. ILP over all 70 4+4 row splits x 2 off-diagonal blocks: no optimal
dual (sum 21) makes L block triangular in (y d u e | s w h r). The factorisation needs X155's change of
variables (e_old = e_t/a + omega D d, shifts in s,w; C_old = a^-2 C_new) first.
