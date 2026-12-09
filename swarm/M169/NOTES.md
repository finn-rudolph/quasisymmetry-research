STATUS 12:40 | now: statements build (CertSumSound, CertDerivSound, CertTableSound + 7 witnesses, all witnesses proved by decide +kernel; check.sh passes): ready for the careful referee; design.md written (pointer: swarm/M169/design.md, "For the user") | since last: design, English text lean/statements/CertSound.md (committed first), Defs CertPoly/CertCheck/CertTable/CertChart, data generator lean/gen/cert_witness.py | next: soundness proofs in QS/Lib (sum first, then table, then derivation)

# M169 notes

Start 2026-12-09 12:21, limit 18:21. Worktree ~/Code/mhd_wt/M169, branch M169. Cores 8-11, 6 GB.

## Done
- design.md (format, meaning, three checks, bridge, extensions; S5's inventory read 12:39, its "one format" question
  answered in "For the user" item 6).
- lean/statements/CertSound.md (English, committed a6c6ca0 before the Lean).
- QS/Defs/CertPoly.lean (meaning: digit, mono, eval, dropVar), CertCheck.lean (kernel checker, List.rec style),
  CertTable.lean (bridge from X91's TermTable), CertChart.lean (chartVal, chartSymbols).
- QS/Statements/CertSumSound, CertDerivSound, CertTableSound (+ 7 witness statements), QS/Proofs: witnesses proved
  by decide +kernel (each a few seconds); the three soundness proofs are `sorry` (to do).
- QS/Data/CertWitness.lean from lean/gen/cert_witness.py (uses lean/gen/certfmt.py: encoder + exact emulation of
  the kernel checks). Rows registered in lean/STATEMENTS.md (draft M169).

## Dead ends

## Next
1. QS/Lib/CertSum.lean: eval_addP, eval_shiftP (no carry), eval_sumAll, eval_mulP, orAll bound, noCarry -> digits,
   mono_add; then CertSumSound.proof.
2. QS/Lib/CertTable.lean: decode lemma vs TStar.factors; CertTableSound.proof.
3. QS/Lib/CertDeriv.lean: Leibniz for mono; derivVar lemmas; CertDerivSound.proof.
4. A1 (A1L4) certificate theorem in ChartRing: generator lean/gen/cert_a1.py, QS/Data/CertA1.lean,
   QS/Statements/CertA1.lean (R4 as a TermTable), proof via bridges.
