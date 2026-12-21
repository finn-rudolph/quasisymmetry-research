
## ORCH 17:42 · one repair from the integrated check

The int-RX check found a merge break: X327 deleted `RowLift.eval_const` from `QS/Lib/RowLiftSound.lean` as unused, but
`QS/Proofs/FullSpeedTestChain.lean` (lines 45 and 53, merged later) uses it. Please restore it as a private lemma in
FullSpeedTestChain, its only user (int-R's version: `theorem eval_const (x : ℕ → A) (c : ℤ) : eval x [(c, 0)] = c := by
simp [mono_zero]`), and compile that module if your cache allows. Do not put it back in RowLiftSound: that rebuilds
2,110 modules. I compared all 837 declarations X326 and X327 removed with the 127 newer files: this is the only one.
A commit after the cutoff is fine. Then flag `URGENT: ready for the cluster at <commit>`.
No int-RX error besides this one so far (16,120 of 16,801 Lake jobs, the heavy modules still running).
