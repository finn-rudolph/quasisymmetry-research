STATUS 13:19 | now: review edits applied (E1-E6; commits e4aadc1 English, 7537351 Lean); stage 4 done: QS.CertA1 PROVED (A1 = A1L4, 24012 products; five decide +kernel checks, soundness, ChartRing; 40 s, 4.0 GB); check.sh PASS (39 rows, all M169 proofs proved, no sorry) | since last: CertA1 data (lean/gen/cert_a1.py), QS/Lib/CertChart, QS/Statements+Proofs/CertA1, witnesses CertTable_witness_chart, CertDeriv_witness_chart, CertSum_witness_ctl_carry, CertTable_witness_borrow, CertDeriv_witness_carry, CertDeriv_witness_repeat | next: result.md (format, statements, cost of A1, template for certificate lanes, what is left for M167-b)

# M169 notes

Start 2026-12-09 12:21, limit 18:21. Worktree ~/Code/mhd_wt/M169, branch M169. Cores 8-11, 6 GB.

## Done
- design.md (format, meaning, three checks, bridge, extensions; S5's inventory read 12:39, its "one format" question
  answered in "For the user" item 6).
- lean/statements/CertSound.md (English, committed a6c6ca0 before the Lean).
- QS/Defs/CertPoly.lean (meaning: digit, mono, eval, dropVar), CertCheck.lean (kernel checker, List.rec style),
  CertTable.lean (bridge from X91's TermTable), CertChart.lean (chartVal, chartSymbols).
- QS/Statements/CertSumSound, CertDerivSound, CertTableSound (+ 7 witness statements), QS/Proofs: witnesses proved
  by decide +kernel (each a few seconds); the three soundness proofs PROVED 12:47 (QS/Lib/CertSum, CertTable,
  CertDeriv).
- Review (careful referee, 13:05, all FAITHFUL): E1-E6 applied 13:19 (six more witnesses, CertWitness regenerated
  with ctl_carry, sha256 92cdc9d9…).
- Stage 4: QS.CertA1 proved 13:13 (QS/Data/CertA1Rows.lean 933 kB + CertA1.lean 1.2 MB; QS/Lib/CertChart.lean;
  QS/Proofs/CertA1.lean: check_sum 4.8 s, bridges R0 5.4 s, R1 9.0 s, R3 16.5 s, R4 14.7 s; file 40 s, 4.0 GB).
- QS/Data/CertWitness.lean from lean/gen/cert_witness.py (uses lean/gen/certfmt.py: encoder + exact emulation of
  the kernel checks). Rows registered in lean/STATEMENTS.md (draft M169).

## Dead ends
- Algebra directly in ChartRing after the generic soundness lemmas (simp + linear_combination on the evaluated
  identity): the kernel reports deep recursion, and with maxRecDepth 100000 it went above 6 GB. Cause: terms from
  the generic lemmas instantiated at ChartRing carry instance paths via `Ideal.Quotient.commRing`, simp-made
  numerals via `Ideal.Quotient.instRingQuotient`, the elaborated statement via `Ideal.Quotient.semiring`; the
  elaborator unifies them, the kernel unfolds the large numerals (49152, 196608, ...). Fix: all arithmetic in one
  lemma over any commutative ℚ-algebra (`a1_generic`, instance a variable), applied in ChartRing only at the end.

## Next
1. QS/Lib/CertSum.lean: eval_addP, eval_shiftP (no carry), eval_sumAll, eval_mulP, orAll bound, noCarry -> digits,
   mono_add; then CertSumSound.proof.
2. QS/Lib/CertTable.lean: decode lemma vs TStar.factors; CertTableSound.proof.
3. QS/Lib/CertDeriv.lean: Leibniz for mono; derivVar lemmas; CertDerivSound.proof.
4. A1 (A1L4) certificate theorem in ChartRing: generator lean/gen/cert_a1.py, QS/Data/CertA1.lean,
   QS/Statements/CertA1.lean (R4 as a TermTable), proof via bridges.
