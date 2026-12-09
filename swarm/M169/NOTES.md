STATUS 13:47 | now: done. Referee's re-check (REVIEW.md 13:23): all edits FAITHFUL, QS.CertA1 FAITHFUL, check PASS; its point A4 (b) applied: R4_H13 in its own file QS/Data/CertA1Table.lean (careful row; the user may prefer (a), trivial to revert); check.sh PASS (40 rows) | since last: A4 split, result.md | next: final return (result.md)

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

- Referee re-check 13:23: E1-E6 and QS.CertA1 FAITHFUL. A4 (where a statement-named table lives): option (b)
  applied 13:47 (QS/Data/CertA1Table.lean; check data in CertA1Rows.lean, CertA1.lean). result.md written.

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
